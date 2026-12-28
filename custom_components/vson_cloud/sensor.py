"""Sensor platform for VSON devices."""

from __future__ import annotations

import logging
from collections.abc import Callable
from dataclasses import dataclass
from datetime import datetime
from zoneinfo import ZoneInfo

from homeassistant.components.sensor import (
    SensorDeviceClass,
    SensorEntity,
    SensorEntityDescription,
    SensorStateClass,
)
from homeassistant.config_entries import ConfigEntry
from homeassistant.const import PERCENTAGE, EntityCategory, UnitOfTime
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback
from homeassistant.util import dt as dt_util

from .const import BLYW_TIME_ZONE, DOMAIN
from .coordinator import VsonCoordinator
from .devices import (
    CAP_BATTERY,
    CAP_DUAL_FEED,
    CAP_FIRMWARE,
    CAP_LAST_FEED_TIME,
    CAP_TOP_OFF,
    VsonDevice,
)
from .entity import ReefRoleMixin, VsonEntity

_LOGGER = logging.getLogger(__name__)

# (device id, field) pairs whose invalid feed time was already reported.
_INVALID_TIME_REPORTED: set[tuple[str, str]] = set()


def _last_feed_time(
    device: VsonDevice, key: str = "time", time_zone: str | None = None
) -> datetime | None:
    """Parse a last feeding time, sent by the cloud without an offset.

    It is read in Home Assistant's time zone unless ``time_zone`` is given.
    """
    value = device.home.get(key)
    source = (device.device_id, key)
    if not value:
        return None
    try:
        parsed = dt_util.parse_datetime(value)
    except (TypeError, ValueError):
        parsed = None
    if parsed is None:
        # Evaluated on every state write: warn once, then stay at debug level.
        level = logging.DEBUG if source in _INVALID_TIME_REPORTED else logging.WARNING
        _INVALID_TIME_REPORTED.add(source)
        _LOGGER.log(
            level, "Invalid last feed time for device %s: %r", device.device_id, value
        )
        return None
    # Valid again: a later failure is worth a new warning.
    _INVALID_TIME_REPORTED.discard(source)
    if time_zone and parsed.tzinfo is None:
        parsed = parsed.replace(tzinfo=ZoneInfo(time_zone))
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
    VsonSensorDescription(
        key="last_feed_time_left",
        translation_key="last_feed_time_left",
        capability=CAP_DUAL_FEED,
        value_fn=lambda dev: _last_feed_time(dev, "lastTimeL", BLYW_TIME_ZONE),
        device_class=SensorDeviceClass.TIMESTAMP,
        icon="mdi:clock-outline",
    ),
    VsonSensorDescription(
        key="last_feed_time_right",
        translation_key="last_feed_time_right",
        capability=CAP_DUAL_FEED,
        value_fn=lambda dev: _last_feed_time(dev, "lastTimeR", BLYW_TIME_ZONE),
        device_class=SensorDeviceClass.TIMESTAMP,
        icon="mdi:clock-outline",
    ),
    VsonSensorDescription(
        key="last_end",
        translation_key="last_end",
        capability=CAP_TOP_OFF,
        icon="mdi:clock-check-outline",
        value_fn=lambda dev: dev.top_off.get("last_end"),
        device_class=SensorDeviceClass.TIMESTAMP,
    ),
    VsonSensorDescription(
        key="duration",
        translation_key="duration",
        capability=CAP_TOP_OFF,
        icon="mdi:timer-check-outline",
        value_fn=lambda dev: dev.top_off.get("duration"),
        device_class=SensorDeviceClass.DURATION,
        native_unit_of_measurement=UnitOfTime.SECONDS,
    ),
    VsonSensorDescription(
        key="today_count",
        translation_key="today_count",
        capability=CAP_TOP_OFF,
        icon="mdi:counter",
        value_fn=lambda dev: dev.top_off.get("today_count"),
    ),
    VsonSensorDescription(
        key="today_seconds",
        translation_key="today_seconds",
        capability=CAP_TOP_OFF,
        icon="mdi:timer-outline",
        value_fn=lambda dev: dev.top_off.get("today_seconds"),
        device_class=SensorDeviceClass.DURATION,
        native_unit_of_measurement=UnitOfTime.SECONDS,
    ),
    VsonSensorDescription(
        key="limit",
        translation_key="limit",
        capability=CAP_TOP_OFF,
        icon="mdi:timer-alert-outline",
        value_fn=lambda dev: dev.top_off.get("limit"),
        device_class=SensorDeviceClass.DURATION,
        native_unit_of_measurement=UnitOfTime.SECONDS,
    ),
    VsonSensorDescription(
        key="power",
        translation_key="power",
        capability=CAP_TOP_OFF,
        icon="mdi:pump",
        value_fn=lambda dev: dev.top_off.get("power"),
        native_unit_of_measurement=PERCENTAGE,
    ),
    VsonSensorDescription(
        key="quality",
        translation_key="quality",
        capability=CAP_TOP_OFF,
        icon="mdi:water-percent",
        value_fn=lambda dev: dev.top_off.get("quality"),
        native_unit_of_measurement=PERCENTAGE,
        entity_category=EntityCategory.DIAGNOSTIC,
    ),
    VsonSensorDescription(
        key="last_seen",
        translation_key="last_seen",
        capability=CAP_TOP_OFF,
        icon="mdi:cloud-check-outline",
        value_fn=lambda dev: dev.top_off.get("last_seen"),
        device_class=SensorDeviceClass.TIMESTAMP,
        entity_category=EntityCategory.DIAGNOSTIC,
        entity_registry_enabled_default=False,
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

    @property
    def extra_state_attributes(self) -> dict | None:  # type: ignore[override]
        attrs = super().extra_state_attributes
        if self._desc.key == "last_end" and (dev := self._device):
            return {
                **(attrs or {}),
                "recent_records": dev.top_off.get("records", [])[-10:][::-1],
            }
        return attrs
