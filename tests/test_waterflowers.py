"""Wi-Fi automatic top-off monitoring (type 86132)."""

from __future__ import annotations

from unittest.mock import AsyncMock, patch

from homeassistant.helpers import entity_registry as er
from homeassistant.helpers import issue_registry as ir
from pytest_homeassistant_custom_component.common import MockConfigEntry

from custom_components.vson_cloud.client import VsonConnectionError
from custom_components.vson_cloud.const import DOMAIN
from custom_components.vson_cloud.repairs import async_reconcile_unknown_devices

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
    assert set(entities) == {
        "online",
        "refresh",
        "top_off_pump",
        "level_probe",
        "water_warning",
        "top_off_timeout",
    }

    def readings():
        return {
            k: hass.states.get(v).state for k, v in entities.items() if k != "refresh"
        }

    # onoff=0 in the account list even though the live unit is connected.
    assert readings() == {
        "online": "on",
        "top_off_pump": "off",
        "level_probe": "on",
        "water_warning": "off",
        "top_off_timeout": "off",
    }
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
    device = (await coordinator._async_update_data())["ato"]
    assert device.family.key == "waterflowers"
    assert device.is_online is None
    mock_client.waterflowers_home.assert_not_awaited()
