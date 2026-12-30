# VSON 🐟
> Onderdeel van het [**ReefTech-projectecosysteem**](https://elwinmage.github.io/reeftank/)
>
> <a href="https://elwinmage.github.io/elwintech/nl/"><img src="https://raw.githubusercontent.com/Elwinmage/elwintech/main/assets/icones/ha-house-view-component.webp" height="24" align="absmiddle" alt="ElwinTech" /></a> ReefTech is het aquariumdeel van [**ElwinTech**](https://elwinmage.github.io/elwintech/nl/) — het hele huis in Home Assistant, met zijn geanimeerde 3D-weergave.
<p align="center">
  <img src="../../icon.png"  width="50%"/>
</p>

[![IoT Class](https://img.shields.io/badge/IoT%20Class-Cloud%20Polling-green?style=flat-square)](https://developers.home-assistant.io/docs/architecture_index/#branding)
[![GH-release](https://img.shields.io/github/v/release/Elwinmage/ha-vson-component.svg?style=flat-square)](https://github.com/Elwinmage/ha-vson-component/releases)
[![Ruff Status](https://github.com/Elwinmage/ha-vson-component/actions/workflows/main.yml/badge.svg)](https://github.com/Elwinmage/ha-vson-component/actions/workflows/main.yml)
[![HA & HACS Validation](https://github.com/Elwinmage/ha-vson-component/actions/workflows/hass_and_hacs.yml/badge.svg)](https://github.com/Elwinmage/ha-vson-component/actions/workflows/hass_and_hacs.yml)
[![Coverage](https://raw.githubusercontent.com/Elwinmage/ha-vson-component/main/badges/coverage.svg)](https://app.codecov.io/gh/Elwinmage/ha-vson-component)
[![GH-code-size](https://img.shields.io/github/languages/code-size/Elwinmage/ha-vson-component.svg?color=red&style=flat-square)](https://github.com/Elwinmage/ha-vson-component)
![Installations](https://img.shields.io/badge/dynamic/json?label=Active%20Installs&query=estimated&url=https%3A%2F%2Fraw.githubusercontent.com%2FElwinmage%2Fha-vson-component%2Fmain%2Fbadges%2Fstats.json&color=CE1126&logo=home-assistant)

# Supported Languages: [<img src="https://flagicons.lipis.dev/flags/4x3/gb.svg" width="5%"/>](https://github.com/Elwinmage/ha-vson-component/blob/main/README.md) [<img src="https://flagicons.lipis.dev/flags/4x3/fr.svg" width="5%"/>](https://github.com/Elwinmage/ha-vson-component/blob/main/doc/fr/README.fr.md) [<img src="https://flagicons.lipis.dev/flags/4x3/de.svg" width="5%"/>](https://github.com/Elwinmage/ha-vson-component/blob/main/doc/de/README.de.md) [<img src="https://flagicons.lipis.dev/flags/4x3/es.svg" width="5%"/>](https://github.com/Elwinmage/ha-vson-component/blob/main/doc/es/README.es.md) [<img src="https://flagicons.lipis.dev/flags/4x3/it.svg" width="5%"/>](https://github.com/Elwinmage/ha-vson-component/blob/main/doc/it/README.it.md) [<img src="https://flagicons.lipis.dev/flags/4x3/nl.svg" width="5%"/>](https://github.com/Elwinmage/ha-vson-component/blob/main/doc/nl/README.nl.md) [<img src="https://flagicons.lipis.dev/flags/4x3/pl.svg" width="5%"/>](https://github.com/Elwinmage/ha-vson-component/blob/main/doc/pl/README.pl.md) [<img src="https://flagicons.lipis.dev/flags/4x3/pt.svg" width="5%"/>](https://github.com/Elwinmage/ha-vson-component/blob/main/doc/pt/README.pt.md)

Bedien uw VSON-aquariumapparaten vanuit Home Assistant via de VSON-cloud-API (`apis.myvsoncloud.com`). De voederautomaten WP8621 en WP8615 worden ondersteund en het wifi-bijvulsysteem (type `86132`) wordt alleen-lezen bewaakt; elk ander VSON-apparaat van uw account wordt generiek gedetecteerd (onlinestatus + handmatig verversen), en nieuwe families zijn eenvoudig toe te voegen.

> **Liever zonder cloud?** De WP8621-voederautomaat kan in plaats daarvan opnieuw worden geflasht met lokale **ESPHome**-firmware — dezelfde printplaat, geen chipwissel, geen cloud. Volledige procedure (eerste flash via UART, daarna draadloze updates), bedrading en configuratie: **[esphome/README.md](../../esphome/README.md)**.

> De interface van de integratie bestaat in het Engels en het Frans: de namen van de entiteiten staan hier in het Engels, zoals ze verschijnen.

---

<!-- ecosystem:start -->

## Verwante projecten

De ReefTech-projecten grijpen in elkaar: de integraties brengen uw apparatuur in Home Assistant, de kaart toont en bedient ze, en de back-up houdt alles draaiend tijdens een stroomuitval. Elk werkt ook op zichzelf.

<p align="center"><a href="https://elwinmage.github.io/reeftank/"><img src="https://raw.githubusercontent.com/Elwinmage/reeftank/main/assets/flower/ecosystem-flower.png" width="480" alt="ReefTech project ecosystem" /></a></p>

<table>
  <tr>
    <th width="100px"></th>
    <th>Project</th>
    <th>Rol</th>
    <th>Werkt samen met</th>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-reefbeat-component/main/icon.png" width="64" alt="ha-reefbeat-component" /></td>
    <td>🐠<br /><a href="https://github.com/Elwinmage/ha-reefbeat-component"><b>ha-reefbeat-component</b></a></td>
    <td>Red Sea ReefBeat-apparaten, lokaal aangestuurd zonder cloud: ReefATO+, ReefControl, ReefControl-Power, ReefDose, ReefLed, ReefMat, ReefRun en ReefWave.<br />blueprint met meldingen voor afwijkende modi, kalibraties en lage accu. <a href="https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https://raw.githubusercontent.com/Elwinmage/ha-reefbeat-component/refs/heads/main/blueprints/automation/redsea_alerts.en.yaml"><img src="https://my.home-assistant.io/badges/blueprint_import.svg" alt="Open your Home Assistant instance and show the blueprint import dialog with a specific blueprint pre-filled." /></a></td>
    <td>ha-reef-card</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-aquamedic-component/main/icon.png" width="64" alt="ha-aquamedic-component" /></td>
    <td>🌊<br /><a href="https://github.com/Elwinmage/ha-aquamedic-component"><b>ha-aquamedic-component</b></a></td>
    <td>Aqua Medic-pompen via de Gizwits-cloud-API: EcoDrift- en SmartDrift-stromingspompen, DC Runner opvoer- en afschuimerpompen, Reefdoser EVO 1, EVO 3 en EVO 5 doseerpompen.</td>
    <td>ha-reef-card</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-vson-component/main/icon.png" width="64" alt="ha-vson-component" /></td>
    <td>🐟<br /><b>ha-vson-component</b><br /><i>(deze repository)</i></td>
    <td>VSON automatische voederautomaten via de VSON-cloud-API: de WP8621-voederautomaat (voeren, accu, waarschuwing bij weinig voer) en generieke detectie van elk ander VSON-apparaat. De WP8621 kan ook volledig lokaal draaien op ESPHome.</td>
    <td>ha-reef-card</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-reef-maintenance-component/main/icon.png" width="64" alt="ha-reef-maintenance-component" /></td>
    <td>🐙<br /><a href="https://github.com/Elwinmage/ha-reef-maintenance-component"><b>ha-reef-maintenance-component</b></a></td>
    <td>Schoonmaak- en slijtageopvolging voor apparatuur die Home Assistant niet kan uitlezen: stromingspompen, opvoerpompen, eiwitafschuimers, reactoren, alles wat u met de hand onderhoudt.</td>
    <td>ha-reef-card</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-reef-card/main/icon.png" width="64" alt="ha-reef-card" /></td>
    <td>🪸<br /><a href="https://github.com/Elwinmage/ha-reef-card"><b>ha-reef-card</b></a></td>
    <td>Interactieve grafische weergave van elk apparaat op uw dashboard, en de enige manier om geavanceerde schema's te bewerken. Leest de drie integraties via het gedeelde <code>reef_role</code>-contract, zonder configuratie aan de kaartzijde. Tekent ook de energiestromen van reefbeatEnergyBackup. De aquariumkaart brengt uw bak tot leven met ha-reeftank-component.</td>
    <td>alle vier de integraties, en ha-reeftank-component voor het aquarium</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-reeftank-component/main/icon.png" width="64" alt="ha-reeftank-component" /></td>
    <td>🐟<br /><a href="https://github.com/Elwinmage/ha-reeftank-component"><b>ha-reeftank-component</b></a></td>
    <td>Een levend beeld van uw bak op het dashboard: uw foto, verlicht door uw echte lampen, met geanimeerde vissen en koralen, en uw apparaten en entiteiten erop. Bewaart de aquaria en hun bezetting, legt de voederingen vast.</td>
    <td>ha-reef-card</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/reeftank-catalog/main/icon.png" width="64" alt="reeftank-catalog" /></td>
    <td>🐡<br /><a href="https://github.com/Elwinmage/reeftank-catalog"><b>reeftank-catalog</b></a></td>
    <td>Vissen, koralen en texturen van de aquariumkaart, gedownload en bijgehouden door ha-reeftank-component.</td>
    <td>ha-reeftank-component</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/reef-colorimeter/main/icon.png" width="64" alt="reef-colorimeter" /></td>
    <td>🧪<br /><a href="https://github.com/Elwinmage/reef-colorimeter"><b>reef-colorimeter</b></a></td>
    <td>Een 3D-geprinte kamer en een ESP32-S3-camera die colorimetrische watertests (nitraat, nitriet, jodium…) lezen in plaats van het oog, zelfstandig of vanuit Home Assistant. Waarden vastgelegd in ha-reeftank-component, met hun trend en de dosis die een ReefDose of Reefdoser EVO in geassisteerd doseren ervan voorstelt, toegepast na uw ja.</td>
    <td>ha-reeftank-component, en ha-reefbeat-component of ha-aquamedic-component voor geassisteerd doseren</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-reef-blueprints/main/icon.png" width="64" alt="ha-reef-blueprints" /></td>
    <td>🐬<br /><a href="https://github.com/Elwinmage/ha-reef-blueprints"><b>ha-reef-blueprints</b></a></td>
    <td>Automatiserings-blueprints voor het hele ecosysteem: achterstallig onderhoud gevonden via het <code>reef_role</code>-contract, apparaten die onbereikbaar zijn geworden, een periodieke verwarmertest en relaisbewaking. Acht talen.</td>
    <td>alle vier de integraties</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/reefbeatEnergyBackup/main/icon.png" width="64" alt="reefbeatEnergyBackup" /></td>
    <td>⚡<br /><a href="https://github.com/Elwinmage/reefbeatEnergyBackup"><b>reefbeatEnergyBackup</b></a></td>
    <td>Accuback-up bij stroomuitval. Een 24V LiFePO₄-pakket aangestuurd door een Raspberry Pi, met de pompsnelheid die geleidelijk zakt met de laadtoestand.</td>
    <td>zelfstandig, of samen met ha-reefbeat-component en ha-reef-card</td>
  </tr>
</table>

Alles staat samen gedocumenteerd op de [ReefTech-projectpagina](https://elwinmage.github.io/reeftank/).

<!-- ecosystem:end -->

---

## Ondersteunde apparaten

| Foto | Apparaat | Model-`type` | Entiteiten |
|:---:|---|---|---|
| <img src="../img/devices/wp8621.webp" width="120" alt="VSON WP8621" /> | **Automatische voederautomaat WP8621** (varianten N/E/H/F/B/P/A/C) | `8621` | Feed now (button), Last feed time, Battery (%), Firmware, Food shortage (problem), Online, Scheduled feeding (switch), Refresh |
| <img src="../img/devices/wp8615.webp" width="120" alt="VSON WP8615" /> | **Dubbele voederautomaat WP8615** | `8615` | Feed left / right (buttons), Last feed time left / right, Scheduled feeding left / right (switches), Firmware, Online, Refresh |
| <!-- devices/86132.webp --> | **Automatisch wifi-bijvulsysteem** | `86132` | Pump, probe, water level and timeout warnings, automatic mode, time limit, top-off records and events, Online, Refresh |
|  | **Elk ander VSON-apparaat** | *gedetecteerd* | Online, Refresh |

De voederautomaat wordt aangestuurd via de `Bley`-endpoints van de cloud. Andere families worden toegevoegd in `custom_components/vson_cloud/devices.py` door een nieuwe `DeviceFamily` te declareren; aan de platforms hoeft niets te veranderen.

De WP8615 gebruikt de `Blyw`-endpoints en het bijvulsysteem de `Waterflowers`-endpoints (alleen lezen). Tijden komen zonder tijdzone: ze worden gelezen in die van Home Assistant, behalve bij de WP8615 (Chinese tijd, UTC+8). Details over het bijvulsysteem: [Engelse README](../../README.md#wi-fi-automatic-top-off-86132).

## Hoe het werkt

Alles verloopt via gewone HTTPS POST-verzoeken naar `apis.myvsoncloud.com`, via reverse engineering afgeleid van de officiële VSON-Android-app:

- de inloggegevens worden bij het inloggen met 3DES versleuteld (er is geen eigen socketprotocol);
- het sessietoken wordt, opnieuw versleuteld, in een header van het verzoek meegestuurd;
- de realtimetoestand van de voederautomaat (batterij, weinig voer, firmware) wordt opgevraagd via `queryBleyHomepage`, en handmatig voeren is `updateBleyFeed`.

Inloggegevens en tokens verlaten uw Home Assistant nooit, behalve richting de VSON-cloud.

## Installatie

### Marketplace (aanbevolen)

> Sinds Home Assistant 2026.11 maakt HACS als **Marketplace** deel uit van Home Assistant (*Instellingen → Marketplace*): er valt niets te installeren, en een bestaande HACS-installatie wordt automatisch gemigreerd. Op een oudere Home Assistant werken dezelfde stappen in HACS (*aangepaste repository*, categorie *Integratie*).

1. Ga naar **Instellingen → Marketplace**, kies **Toevoegen via link** (rechtsboven) en voer `Elwinmage/ha-vson-component` in.
2. Installeer **VSON** (met HACS op een oudere Home Assistant herstart u daarna).
3. Voeg de integratie toe: [![Open your Home Assistant instance and start setting up a new integration.](https://my.home-assistant.io/badges/config_flow_start.svg)](https://my.home-assistant.io/redirect/config_flow_start/?domain=vson_cloud) of **Instellingen → Apparaten en diensten → Integratie toevoegen → VSON**.

### Handmatig

Kopieer `custom_components/vson_cloud` naar de map `config/custom_components/` van uw Home Assistant en herstart.

## Configuratie

Meld u aan met hetzelfde **telefoonnummer of e-mailadres** en hetzelfde **wachtwoord** als in de mobiele VSON-app. Het verversingsinterval (10–600 s, standaard 30 s) stelt u in bij de installatie en later in de opties van de integratie.

## Integratie in het ecosysteem

Elke entiteit publiceert een stabiel toestandsattribuut `reef_role` (bijvoorbeeld `online`, `food_shortage`, `feed`). Dat is het gedeelde contract van het ReefTech-ecosysteem: [ha-reef-card](https://github.com/Elwinmage/ha-reef-card) en de gedeelde blueprints vinden de VSON-entiteiten erdoor, zonder configuratie per integratie.

<p align="center"><img src="../img/ha-reef-card.png" width="70%" alt="De VSON WP8621-voederautomaat in ha-reef-card" /></p>
<p align="center"><em>De WP8621-voederautomaat in <a href="https://github.com/Elwinmage/ha-reef-card">ha-reef-card</a>: volgende voederbeurt, schema en porties per tijdvak, en handmatig voeren.</em></p>

## FAQ

**Is dit officieel?** Nee. Het is een onafhankelijke integratie, gericht op interoperabiliteit, gebouwd op basis van de openbare mobiele app. Gebruik uw eigen account.

**Mijn voederautomaat wordt niet als voederautomaat herkend.** Schakel debuglogging in voor `custom_components.vson_cloud` en open een issue met de `type`-code van het apparaat — er kan een nieuwe `DeviceFamily` voor worden aangemaakt.

**Werkt het zonder de cloud?** Deze integratie praat met de VSON-cloud. Wilt u de WP8621 volledig lokaal bedienen, flash hem dan met ESPHome — een aparte weg op hardwareniveau, beschreven in **[esphome/README.md](../../esphome/README.md)** (alleen lokaal, geen cloud, de originele chip blijft). De twee benaderingen staan los van elkaar: gebruik de cloudintegratie hier *of* de ESPHome-firmware.

## Ontwikkeling

```bash
pip install -r requirements.test.txt
pre-commit install
pytest
```

De CI volgt de pre-commit-hooks: ruff, hassfest, HACS-validatie, vertaalcontrole en pytest.
