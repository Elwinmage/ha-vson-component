"""Binary sensor platform for VSON devices."""

from __future__ import annotations

import logging
from collections.abc import Callable
from dataclasses import dataclass

from homeassistant.components.binary_sensor import (
    BinarySensorEntity,
    BinarySensorEntityDescription,
)
from homeassistant.config_entries import ConfigEntry
from homeassistant.const import EntityCategory
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback

from .compat import BinarySensorDeviceClass
from .const import DOMAIN
from .coordinator import VsonCoordinator
from .devices import CAP_FOOD_LEVEL, CAP_ONLINE, CAP_TOP_OFF, VsonDevice
from .entity import ReefRoleMixin, VsonEntity

_LOGGER = logging.getLogger(__name__)


def _food_shortage(dev: VsonDevice) -> bool | None:
    """Food-shortage flag for the WP8621 feeder.

    In the app, ``isMaterial == 1`` maps to "shortage_of_material" (food
    missing) and 0 to "no shortage". ``isMaterialRemind`` is only a secondary
    user-reminder toggle, so the shortage state is ``isMaterial == 1``.
    """
    material = dev.value("isMaterial")
    if material is None:
        return None
    try:
        return int(material) == 1
    except (TypeError, ValueError):
        return None


def _top_off_flag(dev: VsonDevice, key: str) -> bool | None:
    """Ignore stale pump/probe readings on an offline unit."""
    if dev.is_online is not True:
        return None
    if key == "isWater" and dev.home_flag("isSensor") is not True:
        return None
    return dev.home_flag(key)


@dataclass(frozen=True, kw_only=True)
class VsonBinaryDescription(BinarySensorEntityDescription):
    capability: str = ""
    value_fn: Callable[[VsonDevice], bool | None] | None = None


BINARY_DESCRIPTIONS: tuple[VsonBinaryDescription, ...] = (
    VsonBinaryDescription(
        key="online",
        translation_key="online",
        capability=CAP_ONLINE,
        device_class=BinarySensorDeviceClass.CONNECTIVITY,
        entity_category=EntityCategory.DIAGNOSTIC,
        value_fn=lambda dev: dev.is_online,
    ),
    VsonBinaryDescription(
        key="food_shortage",
        translation_key="food_shortage",
        capability=CAP_FOOD_LEVEL,
        device_class=BinarySensorDeviceClass.PROBLEM,
        icon="mdi:food-off",
        value_fn=_food_shortage,
    ),
    VsonBinaryDescription(
        key="top_off_pump",
        translation_key="top_off_pump",
        capability=CAP_TOP_OFF,
        device_class=BinarySensorDeviceClass.RUNNING,
        icon="mdi:pump",
        value_fn=lambda dev: _top_off_flag(dev, "isOpen"),
    ),
    VsonBinaryDescription(
        key="level_probe",
        translation_key="level_probe",
        capability=CAP_TOP_OFF,
        device_class=BinarySensorDeviceClass.CONNECTIVITY,
        entity_category=EntityCategory.DIAGNOSTIC,
        value_fn=lambda dev: _top_off_flag(dev, "isSensor"),
    ),
    VsonBinaryDescription(
        key="water_warning",
        translation_key="water_warning",
        capability=CAP_TOP_OFF,
        device_class=BinarySensorDeviceClass.PROBLEM,
        value_fn=lambda dev: _top_off_flag(dev, "isWater"),
    ),
    VsonBinaryDescription(
        key="top_off_timeout",
        translation_key="top_off_timeout",
        capability=CAP_TOP_OFF,
        device_class=BinarySensorDeviceClass.PROBLEM,
        icon="mdi:timer-alert-outline",
        value_fn=lambda dev: _top_off_flag(dev, "isTimeoutException"),
    ),
    VsonBinaryDescription(
        key="auto",
        translation_key="auto",
        capability=CAP_TOP_OFF,
        value_fn=lambda dev: dev.top_off.get("auto"),
    ),
    VsonBinaryDescription(
        key="limited",
        translation_key="limited",
        capability=CAP_TOP_OFF,
        value_fn=lambda dev: dev.top_off.get("limited"),
    ),
    VsonBinaryDescription(
        key="status_ok",
        translation_key="status_ok",
        capability=CAP_TOP_OFF,
        value_fn=lambda dev: dev.top_off.get("status_ok"),
        device_class=BinarySensorDeviceClass.CONNECTIVITY,
        entity_category=EntityCategory.DIAGNOSTIC,
    ),
    VsonBinaryDescription(
        key="history_ok",
        translation_key="history_ok",
        capability=CAP_TOP_OFF,
        value_fn=lambda dev: dev.top_off.get("history_ok"),
        device_class=BinarySensorDeviceClass.CONNECTIVITY,
        entity_category=EntityCategory.DIAGNOSTIC,
    ),
)


async def async_setup_entry(
    hass: HomeAssistant,
    entry: ConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    coordinator: VsonCoordinator = hass.data[DOMAIN][entry.entry_id]
    entities: list[BinarySensorEntity] = []
    for device_id, device in (coordinator.data or {}).items():
        for desc in BINARY_DESCRIPTIONS:
            if device.family.has(desc.capability):
                entities.append(VsonBinarySensor(coordinator, device_id, desc))
    async_add_entities(entities)


class VsonBinarySensor(ReefRoleMixin, VsonEntity, BinarySensorEntity):  # type: ignore[misc]
    """A VSON condition exposed as a binary sensor."""

    def __init__(
        self,
        coordinator: VsonCoordinator,
        device_id: str,
        description: VsonBinaryDescription,
    ) -> None:
        super().__init__(coordinator, device_id, description.key)
        self.entity_description = description
        self._desc = description

    @property
    def available(self) -> bool:  # type: ignore[override]
        # The connectivity sensor must stay available to report "offline".
        if self._desc.key == "online":
            return self.coordinator.last_update_success and self._device is not None
        return super().available

    @property
    def is_on(self) -> bool | None:  # type: ignore[reportIncompatibleVariableOverride]
        dev = self._device
        if dev is None or self._desc.value_fn is None:
            return None
        return self._desc.value_fn(dev)
