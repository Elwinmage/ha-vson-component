"""Read settings and completed top-offs without inferring equipment alarms."""

from __future__ import annotations

import asyncio
import logging
from datetime import datetime
from time import monotonic

from homeassistant.util import dt as dt_util

from .client import VsonClient, VsonError
from .devices import VsonDevice

_LOGGER = logging.getLogger(__name__)
# Limit the cost of recovering after a long outage on a shared account.
MAX_PAGES = 4
RECORD_INTERVAL = 90
SETTINGS_INTERVAL = 600


def _number(value: object, maximum: int = 86400) -> int | None:
    """Accept integer strings or integers only. Missing readings stay unknown."""
    if len(str(value)) > 10 or not str(value).isdecimal():
        return None
    result = int(str(value))
    return result if result <= maximum else None


def _settings(raw: dict) -> dict:
    """isPump enables automatic filling. Only the live isOpen reports activity."""
    flags = {"0": False, "1": True}
    return {
        "auto": flags.get(str(raw.get("isPump"))),
        "limited": flags.get(str(raw.get("startTimeIsOpen"))),
        "limit": _number(raw.get("startTime")) or None,
    }


def _record(row: dict, now: datetime) -> dict:
    """The vendor sends wall times without offsets. Use HA's local time zone."""

    def parse(key: str) -> datetime:
        return datetime.strptime(row[key], "%Y-%m-%d %H:%M:%S").replace(
            tzinfo=now.tzinfo
        )

    start, end = parse("startTime"), parse("stopTime")
    seconds = _number(row.get("duration"))
    if seconds is None or end < start:
        raise ValueError("Invalid top-off record")
    return {"start": start.isoformat(), "end": end.isoformat(), "seconds": seconds}


class TopOff:
    """Cache the slower cloud reads for one top-off unit between live polls."""

    def __init__(self) -> None:
        self.next_settings = self.next_records = 0.0
        self.settings: dict = {}
        self.records: list[dict] = []
        self.history_ok = False
        self.has_older = False
        self.running = False
        self.last_seen: datetime | None = None

    async def _read_settings(
        self, client: VsonClient, device: VsonDevice, tick: float
    ) -> None:
        if not device.raw.get("id"):
            self.settings = {}
            self.next_settings = 0.0
            return
        if tick < self.next_settings:
            return
        try:
            async with asyncio.timeout(8):
                self.settings = _settings(
                    await client.waterflowers_equipment(device.device_id)
                )
        except (VsonError, TimeoutError, ValueError):
            self.settings = {}
            _LOGGER.debug("Top-off settings unavailable")
        self.next_settings = tick + (
            SETTINGS_INTERVAL if self.settings.get("auto") is not None else 60
        )

    async def _read_records(self, client: VsonClient, mac: str, now: datetime) -> None:
        """Read newest pages until today's totals and any new runs are covered."""
        if not mac:
            self.history_ok = False
            return
        previous = self.records[-1]["end"] if self.records else None
        rows: dict[str, dict] = {}
        more = False
        today = now.date().isoformat()
        try:
            async with asyncio.timeout(8):
                for page in range(1, MAX_PAGES + 1):
                    data = await client.waterflowers_records(mac, page)
                    batch = data["recordsList"]
                    more = page < int(data.get("totalPage") or 1)
                    if not isinstance(batch, list) or (
                        not batch and (more or rows or previous)
                    ):
                        raise ValueError("Invalid top-off history page")
                    for item in batch:
                        record = _record(item, now)
                        rows[record["end"]] = record
                    if not more or (
                        min(rows)[:10] < today
                        and (not previous or min(rows) <= previous)
                    ):
                        break
                if previous and max(rows) < previous:
                    raise ValueError("Top-off history went backwards")
        except (
            VsonError,
            TimeoutError,
            KeyError,
            ValueError,
            TypeError,
            OverflowError,
        ):
            self.history_ok = False
            _LOGGER.debug("Top-off history unavailable")
            return
        self.records = [rows[key] for key in sorted(rows)]
        self.has_older = more
        self.history_ok = not more or min(rows)[:10] < today

    async def poll(self, client: VsonClient, device: VsonDevice) -> dict:
        """Return a fresh snapshot. Auxiliary failures never replace live flags."""
        tick, now = monotonic(), dt_util.now()
        online = device.is_online
        live = online is True
        pump = device.home_flag("isOpen") if live else None
        probe = device.home_flag("isSensor")
        complete = online is False or (
            pump is not None
            and probe is not None
            and device.home_flag("isTimeoutException") is not None
            and (not probe or device.home_flag("isWater") is not None)
        )
        if live and complete:
            self.last_seen = now
        reads = [self._read_settings(client, device, tick)]
        if (
            not device.mac
            or tick >= self.next_records
            or (self.running and pump is False)
        ):
            reads.append(self._read_records(client, device.mac, now))
            self.next_records = tick + RECORD_INTERVAL
        if pump is not None:
            self.running = pump
        await asyncio.gather(*reads)
        last = self.records[-1] if self.records else None
        today = [r for r in self.records if r["end"][:10] == now.date().isoformat()]
        return {
            **self.settings,
            "power": _number(device.home.get("kw"), 100) if live else None,
            "quality": _number(device.home.get("waterQuality"), 100) if live else None,
            "last_seen": self.last_seen,
            "status_ok": complete,
            "history_ok": self.history_ok,
            "last_end": datetime.fromisoformat(last["end"]) if last else None,
            "duration": last["seconds"] if last else None,
            "today_count": len(today) if self.history_ok else None,
            "today_seconds": sum(r["seconds"] for r in today)
            if self.history_ok
            else None,
            "records": self.records,
            "has_older": self.has_older,
        }
