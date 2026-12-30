# VSON 🐟
> Part of the [**ReefTech Project Ecosystem**](https://elwinmage.github.io/reeftank/)
>
> <a href="https://elwinmage.github.io/elwintech/en/"><img src="https://raw.githubusercontent.com/Elwinmage/elwintech/main/assets/icones/ha-house-view-component.webp" height="24" align="absmiddle" alt="ElwinTech" /></a> ReefTech is the aquarium side of [**ElwinTech**](https://elwinmage.github.io/elwintech/en/) — the whole house in Home Assistant, with its animated 3D view.
<p align="center">
  <img src="icon.png"  width="50%"/>
</p>

[![IoT Class](https://img.shields.io/badge/IoT%20Class-Cloud%20Polling-green?style=flat-square)](https://developers.home-assistant.io/docs/architecture_index/#branding)
[![GH-release](https://img.shields.io/github/v/release/Elwinmage/ha-vson-component.svg?style=flat-square)](https://github.com/Elwinmage/ha-vson-component/releases)
[![Ruff Status](https://github.com/Elwinmage/ha-vson-component/actions/workflows/main.yml/badge.svg)](https://github.com/Elwinmage/ha-vson-component/actions/workflows/main.yml)
[![HA & HACS Validation](https://github.com/Elwinmage/ha-vson-component/actions/workflows/hass_and_hacs.yml/badge.svg)](https://github.com/Elwinmage/ha-vson-component/actions/workflows/hass_and_hacs.yml)
[![Coverage](https://raw.githubusercontent.com/Elwinmage/ha-vson-component/main/badges/coverage.svg)](https://app.codecov.io/gh/Elwinmage/ha-vson-component)
[![GH-code-size](https://img.shields.io/github/languages/code-size/Elwinmage/ha-vson-component.svg?color=red&style=flat-square)](https://github.com/Elwinmage/ha-vson-component)
![Installations](https://img.shields.io/badge/dynamic/json?label=Active%20Installs&query=estimated&url=https%3A%2F%2Fraw.githubusercontent.com%2FElwinmage%2Fha-vson-component%2Fmain%2Fbadges%2Fstats.json&color=CE1126&logo=home-assistant)

# Supported Languages: [<img src="https://flagicons.lipis.dev/flags/4x3/gb.svg" width="5%"/>](https://github.com/Elwinmage/ha-vson-component/blob/main/README.md) [<img src="https://flagicons.lipis.dev/flags/4x3/fr.svg" width="5%"/>](https://github.com/Elwinmage/ha-vson-component/blob/main/doc/fr/README.fr.md) [<img src="https://flagicons.lipis.dev/flags/4x3/de.svg" width="5%"/>](https://github.com/Elwinmage/ha-vson-component/blob/main/doc/de/README.de.md) [<img src="https://flagicons.lipis.dev/flags/4x3/es.svg" width="5%"/>](https://github.com/Elwinmage/ha-vson-component/blob/main/doc/es/README.es.md) [<img src="https://flagicons.lipis.dev/flags/4x3/it.svg" width="5%"/>](https://github.com/Elwinmage/ha-vson-component/blob/main/doc/it/README.it.md) [<img src="https://flagicons.lipis.dev/flags/4x3/nl.svg" width="5%"/>](https://github.com/Elwinmage/ha-vson-component/blob/main/doc/nl/README.nl.md) [<img src="https://flagicons.lipis.dev/flags/4x3/pl.svg" width="5%"/>](https://github.com/Elwinmage/ha-vson-component/blob/main/doc/pl/README.pl.md) [<img src="https://flagicons.lipis.dev/flags/4x3/pt.svg" width="5%"/>](https://github.com/Elwinmage/ha-vson-component/blob/main/doc/pt/README.pt.md)

Control your VSON aquarium devices from Home Assistant through the VSON cloud API (`apis.myvsoncloud.com`). The integration supports WP8621 and WP8615 fish feeders and monitors Wi-Fi automatic top-off units (type `86132`). Other devices on your account get an online sensor and a refresh button.

> **Prefer no cloud?** The WP8621 feeder can instead be reflashed with local **ESPHome** firmware — same board, no chip swap, no cloud. Full procedure (UART first flash, then wireless updates), wiring and configuration: **[esphome/README.md](esphome/README.md)**.

---

<!-- ecosystem:start -->

## Related projects

The ReefTech projects fit together: the integrations bring your equipment into Home Assistant, the card displays and drives it, and the backup keeps it running through an outage. Each one also works on its own.

<p align="center"><a href="https://elwinmage.github.io/reeftank/"><img src="https://raw.githubusercontent.com/Elwinmage/reeftank/main/assets/flower/ecosystem-flower.png" width="480" alt="ReefTech project ecosystem" /></a></p>

<table>
  <tr>
    <th width="100px"></th>
    <th>Project</th>
    <th>What it does</th>
    <th>Works with</th>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-reefbeat-component/main/icon.png" width="64" alt="ha-reefbeat-component" /></td>
    <td>🐠<br /><a href="https://github.com/Elwinmage/ha-reefbeat-component"><b>ha-reefbeat-component</b></a></td>
    <td>Red Sea ReefBeat devices, controlled locally with no cloud: ReefATO+, ReefControl, ReefControl-Power, ReefDose, ReefLed, ReefMat, ReefRun and ReefWave.<br />alert blueprint for abnormal modes, calibrations and low battery. <a href="https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https://raw.githubusercontent.com/Elwinmage/ha-reefbeat-component/refs/heads/main/blueprints/automation/redsea_alerts.en.yaml"><img src="https://my.home-assistant.io/badges/blueprint_import.svg" alt="Open your Home Assistant instance and show the blueprint import dialog with a specific blueprint pre-filled." /></a></td>
    <td>ha-reef-card</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-aquamedic-component/main/icon.png" width="64" alt="ha-aquamedic-component" /></td>
    <td>🌊<br /><a href="https://github.com/Elwinmage/ha-aquamedic-component"><b>ha-aquamedic-component</b></a></td>
    <td>Aqua Medic pumps through the Gizwits cloud API: EcoDrift and SmartDrift wavemakers, DC Runner return and skimmer pumps, Reefdoser EVO 1, EVO 3 and EVO 5 dosing pumps.</td>
    <td>ha-reef-card</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-vson-component/main/icon.png" width="64" alt="ha-vson-component" /></td>
    <td>🐟<br /><b>ha-vson-component</b><br /><i>(this repository)</i></td>
    <td>VSON automatic fish feeders through the VSON cloud API: the WP8621 feeder (feed now, battery, low-food alert), plus generic detection of any other VSON device. The WP8621 can also run fully local on ESPHome.</td>
    <td>ha-reef-card</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-reef-maintenance-component/main/icon.png" width="64" alt="ha-reef-maintenance-component" /></td>
    <td>🐙<br /><a href="https://github.com/Elwinmage/ha-reef-maintenance-component"><b>ha-reef-maintenance-component</b></a></td>
    <td>Cleaning and wear tracking for the equipment Home Assistant cannot talk to: flow pumps, return pumps, skimmers, media reactors, anything you service by hand.</td>
    <td>ha-reef-card</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-reef-card/main/icon.png" width="64" alt="ha-reef-card" /></td>
    <td>🪸<br /><a href="https://github.com/Elwinmage/ha-reef-card"><b>ha-reef-card</b></a></td>
    <td>Interactive graphical view of each device on your dashboard, and the only way to edit advanced schedules. Reads the three integrations above through the shared <code>reef_role</code> contract, with no card-side configuration. Also draws the power flows of reefbeatEnergyBackup. Its aquarium card brings your tank to life with ha-reeftank-component.</td>
    <td>all four integrations, and ha-reeftank-component for the aquarium</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-reeftank-component/main/icon.png" width="64" alt="ha-reeftank-component" /></td>
    <td>🐟<br /><a href="https://github.com/Elwinmage/ha-reeftank-component"><b>ha-reeftank-component</b></a></td>
    <td>A living picture of your tank on the dashboard: your photo, lit by your real lamps, with animated fish and corals, and your devices and entities on it. Stores the aquariums and their livestock, records the feedings.</td>
    <td>ha-reef-card</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/reeftank-catalog/main/icon.png" width="64" alt="reeftank-catalog" /></td>
    <td>🐡<br /><a href="https://github.com/Elwinmage/reeftank-catalog"><b>reeftank-catalog</b></a></td>
    <td>Fish, corals and textures of the aquarium card, downloaded and kept up to date by ha-reeftank-component.</td>
    <td>ha-reeftank-component</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/reef-colorimeter/main/icon.png" width="64" alt="reef-colorimeter" /></td>
    <td>🧪<br /><a href="https://github.com/Elwinmage/reef-colorimeter"><b>reef-colorimeter</b></a></td>
    <td>A 3D-printed chamber and an ESP32-S3 camera that read colorimetric water tests (nitrate, nitrite, iodine...) in place of the eye, on its own or from Home Assistant. Values recorded in ha-reeftank-component, with their trend and the dose a ReefDose or Reefdoser EVO in assisted dosing proposes from them, applied after your yes.</td>
    <td>ha-reeftank-component, and ha-reefbeat-component or ha-aquamedic-component for assisted dosing</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-reef-blueprints/main/icon.png" width="64" alt="ha-reef-blueprints" /></td>
    <td>🐬<br /><a href="https://github.com/Elwinmage/ha-reef-blueprints"><b>ha-reef-blueprints</b></a></td>
    <td>Automation blueprints shared by the whole ecosystem: overdue maintenance found through the <code>reef_role</code> contract, devices that went unreachable, a periodic heater test and a relay watch. Eight languages.</td>
    <td>all four integrations</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/reefbeatEnergyBackup/main/icon.png" width="64" alt="reefbeatEnergyBackup" /></td>
    <td>⚡<br /><a href="https://github.com/Elwinmage/reefbeatEnergyBackup"><b>reefbeatEnergyBackup</b></a></td>
    <td>Battery backup for power outages. A 24V LiFePO₄ pack driven by a Raspberry Pi, with pump speed degraded progressively according to the state of charge.</td>
    <td>standalone, or alongside ha-reefbeat-component and ha-reef-card</td>
  </tr>
</table>

All of them are documented together on the [ReefTech project page](https://elwinmage.github.io/reeftank/).

<!-- ecosystem:end -->

---

## Supported devices

| Photo | Device | Model `type` | Entities |
|:---:|---|---|---|
| <img src="doc/img/devices/wp8621.webp" width="120" alt="VSON WP8621" /> | **WP8621 automatic fish feeder** (variants N/E/H/F/B/P/A/C) | `8621` | Feed now (button), Last feed time, Battery (%), Firmware, Food shortage (problem), Online, Scheduled feeding (switch), Refresh |
| <img src="doc/img/devices/wp8615.webp" width="120" alt="VSON WP8615" /> | **WP8615 dual-port fish feeder** | `8615` | Feed left / right (buttons), Last feed time left / right, Scheduled feeding left / right (switches), Firmware, Online, Refresh |
| <!-- devices/86132.webp --> | **Wi-Fi automatic top-off unit** | `86132` | Online, pump, probe, warnings, automatic mode, time limit, top-off records and events, diagnostics, Refresh |
|  | **Any other VSON device** | *detected* | Online, Refresh |

The WP8621 is driven by the cloud's `Bley` endpoints, the WP8615 by the `Blyw` ones and the top-off unit by the `Waterflowers` ones. Other families are added in `custom_components/vson_cloud/devices.py` by declaring a new `DeviceFamily`.

### Wi-Fi automatic top-off (86132)

Automatic filling and pump control stay with the device and its app. Home Assistant reads three endpoints using the existing VSON session.

- **Live state** (`queryWaterflowersHomepage`) includes pump activity, probe connection, water level warning, timeout, pump power setting and the vendor's water quality indicator. The warning is a binary signal and becomes unknown when the probe is disconnected. Only the device's timeout flag raises the timeout sensor. Enable the optional Last confirmed online diagnostic for a timestamp on every successful online poll.
- **Settings** (`queryWaterflowersEquipment`) report automatic mode, the time limit and whether it is enabled. The integration checks these about every ten minutes.
- **Completed runs** (`queryWaterflowersRecords`) include short runs that finish between live polls. The integration checks roughly every 90 seconds and on a transition from running to stopped, subject to the configured poll interval. Last top-off includes up to ten recent records in `recent_records`. Other sensors show the latest duration, today's count and total seconds. VSON supplies times without offsets, so set Home Assistant to the same time zone as the device.

The Top-off activity event entity uses the first successful read as a baseline. It then emits a `refill` event per new completion, oldest first, with `start`, `end` and `seconds` attributes. HA restores the last processed completion time after restart. A `gap` event indicates older runs may be missing. Reads are bounded to four pages. If today's history is incomplete, daily totals become unknown. Live data and record availability have separate diagnostics. HA Recorder keeps entity history.

<details>
<summary>Optional Home Assistant timeout and recovery notifications</summary>

Replace the example entity ID with your Top-off timeout sensor. The automation waits for an explicit clear, including through temporary unknown or unavailable states. Reloading automations or restarting HA cancels an active wait. For other warnings, use separate notification IDs.

```yaml
automation:
  - alias: Tank top-off timeout
    mode: single
    max_exceeded: silent
    triggers:
      - trigger: state
        entity_id: binary_sensor.tank_top_off_timeout
        to: "on"
    actions:
      - action: persistent_notification.create
        data:
          notification_id: tank_top_off_timeout
          message: "The top-off unit reported a timeout. Check the tank."
      - wait_template: "{{ is_state('binary_sensor.tank_top_off_timeout', 'off') }}"
      - action: persistent_notification.create
        data:
          notification_id: tank_top_off_timeout
          message: "The top-off unit cleared its timeout flag."
```

</details>

## How it works

Everything goes through plain HTTPS POST requests against `apis.myvsoncloud.com`, reverse-engineered from the official VSON Android app:

- credentials are 3DES-encrypted at login (there is no proprietary socket protocol);
- the session token is carried, re-encrypted, in a request header;
- the feeder's realtime state (last feed time, battery, low-food, firmware) is polled from `queryBleyHomepage`, and a manual feed is `updateBleyFeed`. Feed times come without a time zone: they are read in Home Assistant's own zone for the WP8621, and in China time (UTC+8) for the WP8615.

No credentials or tokens ever leave your Home Assistant instance except toward the VSON cloud.

## Installation

### Marketplace (recommended)

> Since Home Assistant 2026.11, HACS is part of Home Assistant as the **Marketplace** (*Settings → Marketplace*): nothing to install, and an existing HACS installation is migrated automatically. On an older Home Assistant, the same steps work in HACS (*custom repository*, category *Integration*).

1. Go to **Settings → Marketplace**, select **Add from link** (top right) and enter `Elwinmage/ha-vson-component`.
2. Install **VSON** (with HACS on an older Home Assistant, restart afterwards).
3. Add the integration: [![Open your Home Assistant instance and start setting up a new integration.](https://my.home-assistant.io/badges/config_flow_start.svg)](https://my.home-assistant.io/redirect/config_flow_start/?domain=vson_cloud) or **Settings → Devices & Services → Add Integration → VSON**.

### Manual

Copy `custom_components/vson_cloud` into your Home Assistant `config/custom_components/` folder and restart.

## Configuration

Sign in with the same **phone number or e-mail** and **password** you use in the VSON mobile app. You can tune the refresh interval (10–600 s, default 30 s) at setup and later in the integration options.

## Ecosystem integration

Every entity publishes a stable `reef_role` state attribute (e.g. `online`, `food_shortage`, `feed`). This is the shared contract the ReefTech ecosystem uses: [ha-reef-card](https://github.com/Elwinmage/ha-reef-card) and the shared blueprints discover VSON entities through it, with no per-integration configuration.

<p align="center"><img src="doc/img/ha-reef-card.png" width="70%" alt="The VSON WP8621 fish feeder in ha-reef-card" /></p>
<p align="center"><em>The WP8621 feeder shown in <a href="https://github.com/Elwinmage/ha-reef-card">ha-reef-card</a>: next feeding, per-slot schedule and portions, and manual feed.</em></p>

## FAQ

**Is this official?** No. It is an independent, interoperability-focused integration built from the public mobile app. Use your own account.

**My feeder is not detected as a feeder.** Enable debug logging for `custom_components.vson_cloud` and open an issue with the device's `type` code — a new `DeviceFamily` can be mapped for it.

**Does it work without the cloud?** This integration talks to the VSON cloud. If you want fully local control of the WP8621, reflash it with ESPHome instead — a separate, hardware-level route documented in **[esphome/README.md](esphome/README.md)** (local only, no cloud, keeps the original chip). The two approaches are independent: use the cloud integration here, *or* the ESPHome firmware.

## Development

```bash
pip install -r requirements.test.txt
pre-commit install
pytest
```

The CI mirrors the pre-commit hooks: ruff, hassfest, HACS validation, translation check and pytest.
