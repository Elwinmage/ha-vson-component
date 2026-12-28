"""Tests for the WP8615 dual-port feeder (type 8615)."""

from __future__ import annotations

import logging
from datetime import UTC, datetime
from unittest.mock import AsyncMock

import pytest
from homeassistant.helpers import entity_registry as er
from pytest_homeassistant.common import MockConfigEntry

from custom_components.vson_cloud.client import VsonApiError, VsonClient
from custom_components.vson_cloud.const import DOMAIN
from custom_components.vson_cloud.devices import (
    WP8615_FAMILY,
    VsonDevice,
    resolve_family,
)
from custom_components.vson_cloud.sensor import _INVALID_TIME_REPORTED, _last_feed_time

from .conftest import MOCK_CONFIG_ENTRY_DATA

DID = "feeder-8615"
MAC = "AA:BB:CC:00:86:15"
DEVICE = {"id": DID, "mac": MAC, "type": "8615", "name": "Dual", "onoff": "0"}
HOME = {
    "equipmentState": 0,
    "lastTimeL": "2026-12-28 16:00:00",
    "lastTimeR": "",
    "version": "1.2",
    "battery": 3,
}


@pytest.fixture
def client(mock_client):
    mock_client.get_devices = AsyncMock(return_value=[DEVICE])
    mock_client.blyw_home = AsyncMock(return_value=dict(HOME))
    mock_client.blyw_equipment = AsyncMock(
        return_value={"lIsOpen": "1", "rIsOpen": "0", "version": "ignored"}
    )
    mock_client.blyw_feed_now = AsyncMock()
    mock_client.blyw_set_schedule_enabled = AsyncMock()
    return mock_client


@pytest.fixture
async def setup(hass, client, monkeypatch):
    """Set the integration up and return a unique-id suffix -> entity id map."""
    monkeypatch.setattr(
        "custom_components.vson_cloud.VsonClient", lambda *a, **k: client
    )
    entry = MockConfigEntry(domain=DOMAIN, data=MOCK_CONFIG_ENTRY_DATA)
    entry.add_to_hass(hass)
    assert await hass.config_entries.async_setup(entry.entry_id)
    await hass.async_block_till_done()
    yield {
        ent.unique_id.removeprefix(f"{DID}_"): ent.entity_id
        for ent in er.async_entries_for_config_entry(er.async_get(hass), entry.entry_id)
    }
    assert await hass.config_entries.async_unload(entry.entry_id)


async def test_entities_and_states(hass, setup):
    assert resolve_family(8615) is WP8615_FAMILY
    assert set(setup) == {
        "online",
        "refresh",
        "firmware",
        "feed_left",
        "feed_right",
        "last_feed_time_left",
        "last_feed_time_right",
        "schedule_left",
        "schedule_right",
    }

    def state(key):
        return hass.states.get(setup[key]).state

    assert state("online") == "on"
    assert state("firmware") == "1.2"
    # China time: 16:00 in Shanghai is 08:00 UTC, whatever HA's own zone is.
    assert datetime.fromisoformat(state("last_feed_time_left")) == datetime(
        2026, 12, 28, 8, tzinfo=UTC
    )
    assert state("last_feed_time_right") == "unknown"
    assert state("schedule_left") == "on"
    assert state("schedule_right") == "off"


@pytest.mark.parametrize(("side", "port"), [("left", "0"), ("right", "1")])
async def test_controls_target_the_right_port(hass, client, setup, side, port):
    await hass.services.async_call(
        "button", "press", {"entity_id": setup[f"feed_{side}"]}, blocking=True
    )
    client.blyw_feed_now.assert_awaited_once_with(MAC, port)
    client.bley_feed_now.assert_not_awaited()

    for service, enabled in (("turn_on", True), ("turn_off", False)):
        await hass.services.async_call(
            "switch",
            service,
            {"entity_id": setup[f"schedule_{side}"]},
            blocking=True,
        )
        client.blyw_set_schedule_enabled.assert_awaited_with(DID, port, enabled)


async def test_settings_failure_keeps_live_state(client):
    client.blyw_equipment.side_effect = VsonApiError(500)
    assert await WP8615_FAMILY.fetch_home(client, DEVICE) == HOME


async def test_missing_identifiers(client, coordinator):
    assert await WP8615_FAMILY.fetch_home(client, {"id": DID}) == {}
    assert await WP8615_FAMILY.fetch_home(client, {"mac": MAC}) == HOME
    client.blyw_equipment.assert_not_awaited()
    await coordinator.async_feed_port("unknown", "0")
    client.blyw_feed_now.assert_not_awaited()


async def test_client_requests(monkeypatch):
    client = VsonClient(None, "test@example.com", "secret")  # type: ignore[arg-type]
    post = AsyncMock(return_value={"ok": 1})
    monkeypatch.setattr(client, "_post", post)
    assert await client.blyw_home(MAC) == {"ok": 1}
    assert await client.blyw_equipment(DID) == {"ok": 1}
    await client.blyw_feed_now(MAC, "1")
    await client.blyw_set_schedule_enabled(DID, "0", True)
    await client.blyw_set_schedule_enabled(DID, "1", False)
    assert [call.args[1:] for call in post.await_args_list] == [
        ("queryBlywHomepage", {"mac": MAC}),
        ("queryBlywEquipment", {"id": DID}),
        ("updateBlywFeed", {"mac": MAC, "type": "1"}),
        ("updateBlywFeedIsOpen", {"id": DID, "isOpen": "1", "type": "0"}),
        ("updateBlywFeedIsOpen", {"id": DID, "isOpen": "0", "type": "1"}),
    ]


async def test_settings_win_over_live_schedule_flags(client):
    client.blyw_home.return_value = {**HOME, "lIsOpen": "0", "rIsOpen": "1"}
    client.blyw_equipment.return_value = {"lIsOpen": "1", "rIsOpen": None}
    home = await WP8615_FAMILY.fetch_home(client, DEVICE)
    assert home == {**HOME, "lIsOpen": "1", "rIsOpen": "1"}


def test_invalid_time_warns_once_until_valid_again(caplog):
    _INVALID_TIME_REPORTED.clear()
    caplog.set_level(logging.DEBUG)

    def read(value, key="lastTimeL"):
        caplog.clear()
        device = VsonDevice(raw=DEVICE, home={key: value})
        _last_feed_time(device, key)
        return [record.levelname for record in caplog.records]

    assert read("n/a") == ["WARNING"]
    assert read("n/a") == ["DEBUG"]
    # Each port is reported on its own.
    assert read("n/a", "lastTimeR") == ["WARNING"]
    assert read("2026-12-28 16:00:00") == []
    assert read("n/a") == ["WARNING"]
    _INVALID_TIME_REPORTED.clear()
