"""Report completed top-offs, including runs between two live polls."""

from __future__ import annotations

from homeassistant.components.event import EventEntity
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant, callback
from homeassistant.helpers.entity_platform import AddEntitiesCallback
from homeassistant.helpers.start import async_at_started

from .const import DOMAIN
from .coordinator import VsonCoordinator
from .devices import CAP_TOP_OFF
from .entity import ReefRoleMixin, VsonEntity


async def async_setup_entry(
    hass: HomeAssistant, entry: ConfigEntry, async_add_entities: AddEntitiesCallback
) -> None:
    coordinator: VsonCoordinator = hass.data[DOMAIN][entry.entry_id]
    async_add_entities(
        TopOffEvent(coordinator, key, "events")
        for key, dev in coordinator.data.items()
        if dev.family.has(CAP_TOP_OFF)
    )


class TopOffEvent(ReefRoleMixin, VsonEntity, EventEntity):  # type: ignore[misc]
    """Use HA restore state to avoid replaying existing records on startup."""

    _attr_translation_key = "top_off"
    _attr_event_types = ["refill", "gap"]
    _attr_icon = "mdi:water-check-outline"
    _cursor: str | None = None

    async def async_added_to_hass(self) -> None:
        await super().async_added_to_hass()
        if previous := await self.async_get_last_state():
            self._cursor = previous.attributes.get("last_processed")
            self._attr_extra_state_attributes = {"last_processed": self._cursor}
        self.async_on_remove(async_at_started(self.hass, self._publish))

    @callback
    def _handle_coordinator_update(self) -> None:
        super()._handle_coordinator_update()
        if self.hass.is_running:
            self._publish(self.hass)

    @callback
    def _publish(self, _hass: HomeAssistant) -> None:
        device = self._device
        if not device or not device.top_off.get("history_ok"):
            return
        rows = device.top_off["records"]
        if self._cursor is None:
            # The first successful page establishes a baseline, even if empty.
            self._cursor = rows[-1]["end"] if rows else ""
            self._attr_extra_state_attributes = {"last_processed": self._cursor}
            self.async_write_ha_state()
            return
        if rows and device.top_off["has_older"] and rows[0]["end"] > self._cursor:
            self._trigger_event("gap")
            self.async_write_ha_state()
        for row in rows:
            if row["end"] > self._cursor:
                self._cursor = row["end"]
                self._attr_extra_state_attributes = {"last_processed": self._cursor}
                self._trigger_event("refill", row)
                self.async_write_ha_state()
