"""DataUpdateCoordinator for VSON cloud devices."""

from __future__ import annotations

import logging
from collections.abc import Callable
from datetime import timedelta

from homeassistant.core import HomeAssistant
from homeassistant.exceptions import ConfigEntryAuthFailed
from homeassistant.helpers.update_coordinator import DataUpdateCoordinator, UpdateFailed

from .client import VsonApiError, VsonAuthError, VsonClient, VsonConnectionError
from .const import DEFAULT_SCAN_INTERVAL, DOMAIN, FEED_MODE_ROTATE_ID
from .devices import CAP_TOP_OFF, GENERIC_FAMILY, VsonDevice
from .repairs import async_reconcile_unknown_devices
from .waterflowers import TopOff

_LOGGER = logging.getLogger(__name__)


class VsonCoordinator(DataUpdateCoordinator[dict[str, VsonDevice]]):
    """Fetch data from all VSON devices at a configurable interval.

    ``data`` is a dict keyed by device_id -> VsonDevice. Each poll fetches the
    account device list, then the realtime "home" payload for every device
    whose family declares one.
    """

    def __init__(
        self,
        hass: HomeAssistant,
        client: VsonClient,
        scan_interval: int = DEFAULT_SCAN_INTERVAL,
        entry_id: str | None = None,
        on_token_refresh: Callable[[], None] | None = None,
    ) -> None:
        self._client = client
        self._top_off: dict[str, TopOff] = {}
        self.entry_id = entry_id
        # Called after a successful re-login so the new token can be persisted.
        self._on_token_refresh = on_token_refresh
        super().__init__(
            hass,
            _LOGGER,
            name=DOMAIN,
            update_interval=timedelta(seconds=scan_interval),
        )

    @property
    def client(self) -> VsonClient:
        return self._client

    async def _async_reauthenticate(self) -> None:
        """Log in again after the cloud rejected the session token.

        Raises ConfigEntryAuthFailed (which starts the reauth flow) when the
        stored credentials are refused too.
        """
        _LOGGER.info("VSON session rejected, logging in again")
        try:
            await self._client.authenticate()
        except VsonAuthError as exc:
            raise ConfigEntryAuthFailed(
                "VSON credentials rejected, reauthentication required"
            ) from exc
        except VsonConnectionError as exc:
            raise UpdateFailed(f"Failed to renew the VSON session: {exc}") from exc
        if self._on_token_refresh is not None:
            self._on_token_refresh()

    async def _async_fetch_devices(self) -> list[dict]:
        """Fetch the account device list, renewing the session once if needed."""
        try:
            return await self._client.get_devices()
        except VsonAuthError:
            await self._async_reauthenticate()
        try:
            return await self._client.get_devices()
        except VsonAuthError as exc:
            # A freshly issued token was refused as well: stop polling and ask
            # the user to reauthenticate.
            raise ConfigEntryAuthFailed(
                "VSON session rejected right after a new login"
            ) from exc

    async def _async_update_data(self) -> dict[str, VsonDevice]:
        """Pull fresh data from the VSON cloud."""
        try:
            raw_devices = await self._async_fetch_devices()
        except VsonConnectionError as exc:
            raise UpdateFailed(f"Failed to fetch device list: {exc}") from exc

        result: dict[str, VsonDevice] = {}
        for raw in raw_devices:
            device = VsonDevice(raw=raw)
            if not device.device_id:
                continue
            family = device.family
            try:
                device.home = await family.fetch_home(self._client, raw)
            except (VsonConnectionError, VsonApiError, VsonAuthError) as exc:
                # Keep a single misbehaving device from failing the whole poll:
                # its entities simply stay on their previous/unknown state.
                _LOGGER.warning(
                    "Could not fetch home data for %s (%s): %s",
                    device.name,
                    device.device_id,
                    exc,
                )
            if family.has(CAP_TOP_OFF):
                if device.device_id not in self._top_off:
                    self._top_off[device.device_id] = TopOff()
                device.top_off = await self._top_off[device.device_id].poll(
                    self._client, device
                )
            result[device.device_id] = device
            _LOGGER.debug(
                "Updated %s (%s, family=%s): %s",
                device.name,
                device.device_id,
                family.key,
                device.home or device.raw,
            )

        self._reconcile_unknown_devices(result)
        return result

    def _reconcile_unknown_devices(self, devices: dict[str, VsonDevice]) -> None:
        """Raise a repair for each device no family maps yet."""
        unknown = {
            dev.type_code: dev.name
            for dev in devices.values()
            if dev.family.key == GENERIC_FAMILY.key and dev.type_code
        }
        async_reconcile_unknown_devices(self.hass, unknown)

    async def async_feed_now(self, device_id: str) -> None:
        """Trigger a manual feed, picking the endpoint for the device family."""
        device = (self.data or {}).get(device_id)
        if device is None:
            return
        if device.family.feed_mode == FEED_MODE_ROTATE_ID:
            await self._client.bley_rotate(device_id)
        elif device.mac:
            await self._client.bley_feed_now(device.mac)
        else:
            _LOGGER.warning("No feed strategy for %s (%s)", device.name, device_id)
            return
        await self.async_request_refresh()

    async def async_set_schedule(self, device_id: str, enabled: bool) -> None:
        """Enable/disable scheduled feeding on a WP8621, then refresh."""
        await self._client.bley_set_schedule_enabled(device_id, enabled)
        await self.async_request_refresh()

    async def async_feed_port(self, device_id: str, port: str) -> None:
        """Trigger a manual feed on one port of a WP8615, then refresh."""
        device = (self.data or {}).get(device_id)
        if device is None or not device.mac:
            _LOGGER.warning("Cannot feed %s: device or mac unknown", device_id)
            return
        await self._client.blyw_feed_now(device.mac, port)
        await self.async_request_refresh()

    async def async_set_port_schedule(
        self, device_id: str, port: str, enabled: bool
    ) -> None:
        """Enable/disable scheduled feeding on one WP8615 port, then refresh."""
        await self._client.blyw_set_schedule_enabled(device_id, port, enabled)
        await self.async_request_refresh()
