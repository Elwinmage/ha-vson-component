"""Wi-Fi automatic top-off monitoring (type 86132)."""

from __future__ import annotations

from datetime import timedelta
from unittest.mock import AsyncMock, patch

import pytest
from homeassistant.core import callback
from homeassistant.helpers import entity_registry as er
from homeassistant.helpers import issue_registry as ir
from homeassistant.util import dt as dt_util
from pytest_homeassistant_custom_component.common import MockConfigEntry

from custom_components.vson_cloud.client import VsonConnectionError
from custom_components.vson_cloud.const import DOMAIN
from custom_components.vson_cloud.devices import VsonDevice
from custom_components.vson_cloud.repairs import async_reconcile_unknown_devices
from custom_components.vson_cloud.waterflowers import TopOff

from .conftest import MOCK_CONFIG_ENTRY_DATA, MOCK_DEVICE, MOCK_GENERIC_DEVICE

UNIT = {"type": "86132", "id": "ato", "name": "Top off", "mac": "MOCK", "onoff": "0"}
HOME = {
    "equipmentState": "0",
    "isOpen": "0",
    "isSensor": "1",
    "isWater": "0",
    "isTimeoutException": "0",
}


async def test_top_off_setup_and_updates(hass, mock_client):
    """Upgrade a generic unit and leave unrelated devices and repairs alone."""
    async_reconcile_unknown_devices(hass, {"86132": UNIT["name"]})
    mock_client.get_devices.return_value = [UNIT, MOCK_GENERIC_DEVICE, MOCK_DEVICE]
    mock_client.waterflowers_home = AsyncMock(return_value=HOME)
    mock_client.waterflowers_equipment = AsyncMock(
        return_value={"isPump": "1", "startTimeIsOpen": "1", "startTime": "120"}
    )
    mock_client.waterflowers_records = AsyncMock(return_value={"recordsList": []})
    entry = MockConfigEntry(domain=DOMAIN, data=MOCK_CONFIG_ENTRY_DATA)
    entry.add_to_hass(hass)
    with patch("custom_components.vson_cloud.VsonClient", return_value=mock_client):
        assert await hass.config_entries.async_setup(entry.entry_id)
        await hass.async_block_till_done()

    mock_client.waterflowers_home.assert_awaited_once_with("MOCK")
    issues = ir.async_get(hass)
    assert issues.async_get_issue(DOMAIN, "unknown_device_86132") is None
    assert issues.async_get_issue(DOMAIN, "unknown_device_9999") is not None

    entities = {
        e.unique_id.removeprefix("ato_"): e.entity_id
        for e in er.async_entries_for_config_entry(er.async_get(hass), entry.entry_id)
        if e.unique_id.startswith("ato_")
    }
    live_keys = {
        "online",
        "top_off_pump",
        "level_probe",
        "water_warning",
        "top_off_timeout",
    }
    assert set(entities) == {
        "online",
        "refresh",
        "auto",
        "limited",
        "limit",
        "history_ok",
        "status_ok",
        "power",
        "quality",
        "last_seen",
        "last_end",
        "duration",
        "today_count",
        "today_seconds",
        "events",
        "top_off_pump",
        "level_probe",
        "water_warning",
        "top_off_timeout",
    }

    def readings():
        return {
            k: hass.states.get(v).state for k, v in entities.items() if k in live_keys
        }

    # onoff=0 in the account list even though the live unit is connected.
    assert readings() == {
        "online": "on",
        "top_off_pump": "off",
        "level_probe": "on",
        "water_warning": "off",
        "top_off_timeout": "off",
    }
    mock_client.waterflowers_equipment.assert_awaited_once_with("ato")
    mock_client.waterflowers_records.assert_awaited_once_with("MOCK", 1)
    assert hass.states.get(entities["auto"]).state == "on"
    assert hass.states.get(entities["limit"]).state == "120"
    assert hass.states.get(entities["today_count"]).state == "0"
    assert hass.states.get(entities["history_ok"]).state == "on"
    assert hass.states.get(entities["status_ok"]).state == "on"
    assert hass.states.get(entities["events"]).state == "unknown"
    assert hass.states.get(entities["last_seen"]) is None
    coord = hass.data[DOMAIN][entry.entry_id]
    mock_client.waterflowers_home.return_value = {
        **HOME,
        "equipmentState": 0,
        "isOpen": 1,
        "isWater": 1,
        "isTimeoutException": "1",
    }
    await coord.async_refresh()
    assert set(readings().values()) == {"on"}

    mock_client.waterflowers_home.return_value = {
        "equipmentState": "0",
        "isOpen": "?",
        "isSensor": "0",
        "isWater": "1",
    }
    await coord.async_refresh()
    assert readings() == {
        "online": "on",
        "top_off_pump": "unknown",
        "level_probe": "off",
        "water_warning": "unknown",
        "top_off_timeout": "unknown",
    }

    mock_client.waterflowers_home.return_value = {**HOME, "equipmentState": "1"}
    await coord.async_refresh()
    offline = readings()
    assert offline.pop("online") == "off"
    assert set(offline.values()) == {"unknown"}

    mock_client.waterflowers_home.side_effect = VsonConnectionError("timeout")
    await coord.async_refresh()
    assert set(readings().values()) == {"unknown"}
    assert hass.states.get("binary_sensor.reef_feeder_online").state == "on"
    mock_client.bley_feed_now.assert_not_awaited()
    assert await hass.config_entries.async_unload(entry.entry_id)


async def test_top_off_without_mac(coordinator, mock_client):
    """A missing MAC prevents polling, even if list flags look usable."""
    mock_client.get_devices.return_value = [{"id": "ato", "type": 86132, "onoff": "1"}]
    mock_client.waterflowers_home = AsyncMock()
    mock_client.waterflowers_equipment = AsyncMock(return_value={})
    device = (await coordinator._async_update_data())["ato"]
    assert device.family.key == "waterflowers"
    assert device.is_online is None
    mock_client.waterflowers_home.assert_not_awaited()


def _run(at, seconds=120):
    stamp = "%Y-%m-%d %H:%M:%S"
    return {
        "startTime": (at - timedelta(seconds=seconds)).strftime(stamp),
        "stopTime": at.strftime(stamp),
        "duration": str(seconds),
    }


async def test_top_off_completed_runs(hass, mock_client):
    """Confirm short fills, skip initial rows, keep one event per completion."""
    today = dt_util.now().replace(hour=12, minute=0, second=0, microsecond=0)
    yesterday = today - timedelta(days=1)
    mock_client.get_devices.return_value = [UNIT, MOCK_DEVICE]
    mock_client.waterflowers_home = AsyncMock(
        return_value={**HOME, "kw": 75, "waterQuality": "90"}
    )
    mock_client.waterflowers_equipment = AsyncMock(
        return_value={"isPump": "1", "startTimeIsOpen": 1, "startTime": 120}
    )
    mock_client.waterflowers_records = AsyncMock(
        return_value={"recordsList": [_run(yesterday)]}
    )
    entry = MockConfigEntry(domain=DOMAIN, data=MOCK_CONFIG_ENTRY_DATA)
    entry.add_to_hass(hass)
    with patch("custom_components.vson_cloud.VsonClient", return_value=mock_client):
        assert await hass.config_entries.async_setup(entry.entry_id)
        await hass.async_block_till_done()
    coord = hass.data[DOMAIN][entry.entry_id]
    entities = {
        e.unique_id.removeprefix("ato_"): e.entity_id
        for e in er.async_entries_for_config_entry(er.async_get(hass), entry.entry_id)
    }

    def state(key):
        return hass.states.get(entities[key])

    assert state("events").state == "unknown"
    assert state("today_count").state == "0"
    assert state("power").state == "75" and state("quality").state == "90"
    assert state("limited").state == "on"
    events = []

    @callback
    def capture(event):
        if (
            event.data["entity_id"] == entities["events"]
            and (new := event.data["new_state"])
            and new.attributes.get("event_type")
        ):
            events.append(new.attributes["event_type"])

    unsub = hass.bus.async_listen("state_changed", capture)
    first = _run(today, 5)
    second = _run(today + timedelta(minutes=5))
    mock_client.waterflowers_records.side_effect = [
        {"recordsList": [second, first], "totalPage": "3"},
        {"recordsList": [first, _run(yesterday)], "totalPage": 3},
    ]
    mock_client.waterflowers_home.return_value = {**HOME, "isOpen": 1}
    await coord.async_refresh()
    assert mock_client.waterflowers_records.await_count == 1
    mock_client.waterflowers_home.return_value = HOME
    await coord.async_refresh()
    await hass.async_block_till_done()
    assert mock_client.waterflowers_records.await_count == 3
    assert events == ["refill", "refill"]
    assert state("events").attributes["seconds"] == 120
    assert state("top_off_timeout").state == "off"
    assert state("today_count").state == "2" and state("today_seconds").state == "125"
    assert state("duration").state == "120"
    assert state("last_end").attributes["reef_role"] == "last_end"
    assert len(state("last_end").attributes["recent_records"]) == 3
    await coord.async_refresh()
    assert len(events) == 2
    mock_client.waterflowers_records.side_effect = None
    mock_client.waterflowers_records.return_value = {"recordsList": [second, first]}
    last_event = state("events").state
    with patch("custom_components.vson_cloud.VsonClient", return_value=mock_client):
        assert await hass.config_entries.async_reload(entry.entry_id)
        await hass.async_block_till_done()
    assert state("events").state == last_event
    assert state("events").attributes["end"] == today.replace(minute=5).isoformat()
    assert (
        state("events").attributes["last_processed"]
        == today.replace(minute=5).isoformat()
    )
    coord = hass.data[DOMAIN][entry.entry_id]
    events.clear()
    mock_client.waterflowers_home.return_value = {**HOME, "isOpen": "1"}
    await coord.async_refresh()
    mock_client.waterflowers_home.return_value = HOME
    mock_client.waterflowers_records.side_effect = VsonConnectionError("test")
    await coord.async_refresh()
    assert (
        state("history_ok").state == "off" and state("today_count").state == "unknown"
    )
    assert state("duration").state == "120"
    assert (
        state("online").state == "on"
        and hass.states.get("binary_sensor.reef_feeder_online").state == "on"
    )
    assert not events
    unsub()
    assert await hass.config_entries.async_unload(entry.entry_id)


@pytest.mark.parametrize(
    "payload",
    [
        {"recordsList": "?"},
        {"recordsList": [], "totalPage": 2},
        {
            "recordsList": [
                {
                    "startTime": "2020-01-01 12:00:00",
                    "stopTime": "2020-01-01 11:00:00",
                    "duration": 3,
                }
            ]
        },
        {"recordsList": [None]},
        {"recordsList": [{"startTime": "bad"}]},
        {},
    ],
)
async def test_incomplete_top_off_data(mock_client, payload):
    mock_client.waterflowers_equipment = AsyncMock(
        side_effect=VsonConnectionError("test")
    )
    mock_client.waterflowers_records = AsyncMock(return_value=payload)
    data = await TopOff().poll(
        mock_client,
        VsonDevice(raw=UNIT, home={**HOME, "waterQuality": "101", "kw": True}),
    )
    assert data["status_ok"] and not data["history_ok"]
    assert data["today_count"] is None and data.get("auto") is None
    assert data["quality"] is None and data["power"] is None


async def test_history_window_and_recovery(mock_client):
    dev = VsonDevice(raw={"type": 86132, "mac": "DUMMY"}, home=HOME)
    day = dt_util.now().replace(hour=12, minute=0, second=0, microsecond=0)
    mock_client.waterflowers_records = AsyncMock(
        return_value={"recordsList": [_run(day)], "totalPage": 10}
    )
    tracker = TopOff()
    data = await tracker.poll(mock_client, dev)
    assert not data["history_ok"] and data["today_seconds"] is None
    assert mock_client.waterflowers_records.await_count == 4
    mock_client.waterflowers_records.return_value = {
        "recordsList": [_run(day - timedelta(days=1))]
    }
    tracker.next_records = 0
    data = await tracker.poll(mock_client, dev)
    assert not data["history_ok"] and data["last_end"] == day
    mock_client.waterflowers_records.return_value = {"recordsList": [_run(day)]}
    tracker.next_records = 0
    data = await tracker.poll(mock_client, dev)
    assert data["history_ok"] and data["today_seconds"] == 120


async def test_top_off_gap_after_long_outage(hass, mock_client):
    """Warn once when the maximum page count cannot cover a missed interval."""
    today = dt_util.now().replace(hour=12, minute=0, second=0, microsecond=0)
    old = today - timedelta(days=10)
    mock_client.get_devices.return_value = [UNIT]
    mock_client.waterflowers_home = AsyncMock(return_value={**HOME, "isOpen": "1"})
    mock_client.waterflowers_equipment = AsyncMock(return_value={})
    mock_client.waterflowers_records = AsyncMock(
        return_value={"recordsList": [_run(old)]}
    )
    entry = MockConfigEntry(domain=DOMAIN, data=MOCK_CONFIG_ENTRY_DATA)
    entry.add_to_hass(hass)
    with patch("custom_components.vson_cloud.VsonClient", return_value=mock_client):
        assert await hass.config_entries.async_setup(entry.entry_id)
        await hass.async_block_till_done()
    coord = hass.data[DOMAIN][entry.entry_id]
    events = []

    @callback
    def capture(event):
        if event.data["entity_id"].startswith("event.") and (
            new := event.data["new_state"]
        ):
            events.append(new.attributes["event_type"])

    unsub = hass.bus.async_listen("state_changed", capture)
    mock_client.waterflowers_home.return_value = HOME
    mock_client.waterflowers_records.side_effect = [
        {"recordsList": [_run(today - timedelta(days=i))], "totalPage": 8}
        for i in range(4)
    ]
    await coord.async_refresh()
    await coord.async_refresh()
    await hass.async_block_till_done()
    assert events == ["gap"] + ["refill"] * 4
    unsub()
    assert await hass.config_entries.async_unload(entry.entry_id)
