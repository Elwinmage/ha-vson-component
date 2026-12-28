"""Switch platform for VSON devices: scheduled feeding."""

from __future__ import annotations

import logging
from typing import Any

from homeassistant.components.switch import SwitchEntity, SwitchEntityDescription
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback

from .const import BLYW_PORT_LEFT, BLYW_PORT_RIGHT, DOMAIN
from .coordinator import VsonCoordinator
from .devices import CAP_DUAL_FEED, CAP_SCHEDULE
from .entity import ReefRoleMixin, VsonEntity

_LOGGER = logging.getLogger(__name__)

SCHEDULE_DESCRIPTION = SwitchEntityDescription(
    key="schedule",
    translation_key="schedule",
    icon="mdi:calendar-clock",
)


# WP8615: (port code, state field in the settings payload, description).
PORT_SCHEDULES = (
    (
        BLYW_PORT_LEFT,
        "lIsOpen",
        SwitchEntityDescription(
            key="schedule_left",
            translation_key="schedule_left",
            icon="mdi:calendar-clock",
        ),
    ),
    (
        BLYW_PORT_RIGHT,
        "rIsOpen",
        SwitchEntityDescription(
            key="schedule_right",
            translation_key="schedule_right",
            icon="mdi:calendar-clock",
        ),
    ),
)


async def async_setup_entry(
    hass: HomeAssistant,
    entry: ConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    coordinator: VsonCoordinator = hass.data[DOMAIN][entry.entry_id]
    entities: list[SwitchEntity] = []
    for device_id, device in (coordinator.data or {}).items():
        if device.family.has(CAP_SCHEDULE):
            entities.append(VsonScheduleSwitch(coordinator, device_id))
        if device.family.has(CAP_DUAL_FEED):
            entities.extend(
                VsonPortScheduleSwitch(coordinator, device_id, *port)
                for port in PORT_SCHEDULES
            )
    async_add_entities(entities)


class VsonScheduleSwitch(ReefRoleMixin, VsonEntity, SwitchEntity):  # type: ignore[misc]
    """Enable or disable a WP8621's scheduled feeding.

    The home payload does not report the schedule-enabled flag, so the switch
    is optimistic (assumed state): toggling it sends the command and remembers
    the chosen state until the entity is reloaded.
    """

    _attr_assumed_state = True

    def __init__(self, coordinator: VsonCoordinator, device_id: str) -> None:
        super().__init__(coordinator, device_id, SCHEDULE_DESCRIPTION.key)
        self.entity_description = SCHEDULE_DESCRIPTION
        self._attr_is_on: bool | None = None

    @property
    def is_on(self) -> bool | None:  # type: ignore[reportIncompatibleVariableOverride]
        return self._attr_is_on

    async def async_turn_on(self, **kwargs: Any) -> None:
        await self.coordinator.async_set_schedule(self._device_id, True)
        self._attr_is_on = True
        self.async_write_ha_state()

    async def async_turn_off(self, **kwargs: Any) -> None:
        await self.coordinator.async_set_schedule(self._device_id, False)
        self._attr_is_on = False
        self.async_write_ha_state()


class VsonPortScheduleSwitch(ReefRoleMixin, VsonEntity, SwitchEntity):  # type: ignore[misc]
    """Scheduled feeding of one WP8615 port, with its state read back."""

    def __init__(
        self,
        coordinator: VsonCoordinator,
        device_id: str,
        port: str,
        attr: str,
        description: SwitchEntityDescription,
    ) -> None:
        super().__init__(coordinator, device_id, description.key)
        self.entity_description = description
        self._port = port
        self._attr = attr

    @property
    def is_on(self) -> bool | None:  # type: ignore[reportIncompatibleVariableOverride]
        dev = self._device
        return dev.home_flag(self._attr) if dev else None

    async def async_turn_on(self, **kwargs: Any) -> None:
        await self.coordinator.async_set_port_schedule(
            self._device_id, self._port, True
        )

    async def async_turn_off(self, **kwargs: Any) -> None:
        await self.coordinator.async_set_port_schedule(
            self._device_id, self._port, False
        )
