"""Sensor platform for VSON devices."""

from __future__ import annotations

import logging
from collections.abc import Callable
from dataclasses import dataclass
from datetime import datetime

from homeassistant.components.sensor import (
    SensorDeviceClass,
    SensorEntity,
    SensorEntityDescription,
    SensorStateClass,
)
from homeassistant.config_entries import ConfigEntry
from homeassistant.const import PERCENTAGE, EntityCategory
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback
from homeassistant.util import dt as dt_util

from .const import DOMAIN
from .coordinator import VsonCoordinator
from .devices import CAP_BATTERY, CAP_FIRMWARE, CAP_LAST_FEED_TIME, VsonDevice
from .entity import ReefRoleMixin, VsonEntity

_LOGGER = logging.getLogger(__name__)


def _last_feed_time(device: VsonDevice) -> datetime | None:
    """Parse the feeder's local last feeding time."""
    value = device.home.get("time")
    if not value:
        return None
    try:
        parsed = dt_util.parse_datetime(value)
    except (TypeError, ValueError):
        parsed = None
    if parsed is None:
        _LOGGER.warning(
            "Invalid last feed time for device %s: %r", device.device_id, value
        )
        return None
    return dt_util.as_local(parsed)


@dataclass(frozen=True, kw_only=True)
class VsonSensorDescription(SensorEntityDescription):
    """A sensor bound to a device-home attribute and a required capability."""

    capability: str = ""
    attr: str = ""
    value_fn: Callable[[VsonDevice], object] | None = None


SENSOR_DESCRIPTIONS: tuple[VsonSensorDescription, ...] = (
    VsonSensorDescription(
        key="battery",
        translation_key="battery",
        capability=CAP_BATTERY,
        attr="battery",
        device_class=SensorDeviceClass.BATTERY,
        state_class=SensorStateClass.MEASUREMENT,
        native_unit_of_measurement=PERCENTAGE,
        entity_category=EntityCategory.DIAGNOSTIC,
    ),
    VsonSensorDescription(
        key="firmware",
        translation_key="firmware",
        capability=CAP_FIRMWARE,
        attr="version",
        entity_category=EntityCategory.DIAGNOSTIC,
        icon="mdi:chip",
    ),
    VsonSensorDescription(
        key="last_feed_time",
        translation_key="last_feed_time",
        capability=CAP_LAST_FEED_TIME,
        value_fn=_last_feed_time,
        device_class=SensorDeviceClass.TIMESTAMP,
        icon="mdi:clock-outline",
    ),
)


async def async_setup_entry(
    hass: HomeAssistant,
    entry: ConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    coordinator: VsonCoordinator = hass.data[DOMAIN][entry.entry_id]
    entities: list[SensorEntity] = []
    for device_id, device in (coordinator.data or {}).items():
        for desc in SENSOR_DESCRIPTIONS:
            if not device.family.has(desc.capability):
                continue
            # Attribute-backed sensors are only created when the model actually
            # reports that field (e.g. mains-powered feeders have no "battery").
            if desc.attr and device.value(desc.attr) is None:
                continue
            entities.append(VsonSensor(coordinator, device_id, desc))
    async_add_entities(entities)


class VsonSensor(ReefRoleMixin, VsonEntity, SensorEntity):  # type: ignore[misc]
    """A VSON attribute exposed as a sensor."""

    def __init__(
        self,
        coordinator: VsonCoordinator,
        device_id: str,
        description: VsonSensorDescription,
    ) -> None:
        super().__init__(coordinator, device_id, description.key)
        self.entity_description = description
        self._desc = description

    @property
    def native_value(self):  # type: ignore[override]
        dev = self._device
        if dev is None:
            return None
        if self._desc.value_fn is not None:
            return self._desc.value_fn(dev)
        return dev.value(self._desc.attr)
