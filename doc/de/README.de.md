# VSON 🐟
> Teil des [**ReefTech-Projekt-Ökosystems**](https://elwinmage.github.io/reeftank/de.html)
>
> <a href="https://elwinmage.github.io/elwintech/de/"><img src="https://raw.githubusercontent.com/Elwinmage/elwintech/main/assets/icones/ha-house-view-component.webp" height="24" align="absmiddle" alt="ElwinTech" /></a> ReefTech ist der Aquarium-Bereich von [**ElwinTech**](https://elwinmage.github.io/elwintech/de/) — das ganze Haus in Home Assistant, mit seiner animierten 3D-Ansicht.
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

Steuern Sie Ihre VSON-Aquariengeräte aus Home Assistant über die VSON-Cloud-API (`apis.myvsoncloud.com`). Die Futterautomaten WP8621 und WP8615 werden unterstützt, die WLAN-Nachfüllanlage (Typ `86132`) wird rein lesend überwacht; jedes andere VSON-Gerät Ihres Kontos wird generisch erkannt (Online-Status + manuelle Aktualisierung), und neue Familien lassen sich leicht hinzufügen.

> **Lieber ohne Cloud?** Der Futterautomat WP8621 lässt sich stattdessen mit einer lokalen **ESPHome**-Firmware neu flashen — gleiche Platine, kein Chiptausch, keine Cloud. Vollständige Anleitung (erster Flash über UART, danach drahtlose Updates), Verdrahtung und Konfiguration: **[esphome/README.md](../../esphome/README.md)**.

> Die Oberfläche der Integration gibt es auf Englisch und Französisch: Die Entitätsnamen stehen hier auf Englisch, so wie sie angezeigt werden.

---

<!-- ecosystem:start -->

## Verwandte Projekte

Die ReefTech-Projekte greifen ineinander: die Integrationen bringen Ihre Geräte in Home Assistant, die Karte zeigt und steuert sie, und das Backup hält sie bei einem Stromausfall am Laufen. Jedes funktioniert auch für sich allein.

<p align="center"><a href="https://elwinmage.github.io/reeftank/"><img src="https://raw.githubusercontent.com/Elwinmage/reeftank/main/assets/flower/ecosystem-flower.png" width="480" alt="ReefTech project ecosystem" /></a></p>

<table>
  <tr>
    <th width="100px"></th>
    <th>Projekt</th>
    <th>Funktion</th>
    <th>Arbeitet mit</th>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-reefbeat-component/main/icon.png" width="64" alt="ha-reefbeat-component" /></td>
    <td>🐠<br /><a href="https://github.com/Elwinmage/ha-reefbeat-component"><b>ha-reefbeat-component</b></a></td>
    <td>Red Sea ReefBeat-Geräte, lokal gesteuert ohne Cloud: ReefATO+, ReefControl, ReefControl-Power, ReefDose, ReefLed, ReefMat, ReefRun und ReefWave.<br />Alarm-Blueprint für abweichende Modi, Kalibrierungen und niedrigen Akkustand. <a href="https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https://raw.githubusercontent.com/Elwinmage/ha-reefbeat-component/refs/heads/main/blueprints/automation/redsea_alerts.en.yaml"><img src="https://my.home-assistant.io/badges/blueprint_import.svg" alt="Open your Home Assistant instance and show the blueprint import dialog with a specific blueprint pre-filled." /></a></td>
    <td>ha-reef-card</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-aquamedic-component/main/icon.png" width="64" alt="ha-aquamedic-component" /></td>
    <td>🌊<br /><a href="https://github.com/Elwinmage/ha-aquamedic-component"><b>ha-aquamedic-component</b></a></td>
    <td>Aqua Medic-Pumpen über die Gizwits-Cloud-API: EcoDrift- und SmartDrift-Strömungspumpen, DC Runner Rückförder- und Abschäumerpumpen, Reefdoser EVO 1, EVO 3 und EVO 5 Dosierpumpen.</td>
    <td>ha-reef-card</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-vson-component/main/icon.png" width="64" alt="ha-vson-component" /></td>
    <td>🐟<br /><b>ha-vson-component</b><br /><i>(dieses Repository)</i></td>
    <td>VSON-Futterautomaten über die VSON-Cloud-API: der WP8621 (Füttern, Akku, Warnung bei wenig Futter) und generische Erkennung jedes anderen VSON-Geräts. Der WP8621 kann auch vollständig lokal mit ESPHome laufen.</td>
    <td>ha-reef-card</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-reef-maintenance-component/main/icon.png" width="64" alt="ha-reef-maintenance-component" /></td>
    <td>🐙<br /><a href="https://github.com/Elwinmage/ha-reef-maintenance-component"><b>ha-reef-maintenance-component</b></a></td>
    <td>Reinigungs- und Verschleißverfolgung für Geräte, die Home Assistant nicht erreicht: Strömungspumpen, Rückförderpumpen, Abschäumer, Reaktoren, alles was von Hand gewartet wird.</td>
    <td>ha-reef-card</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-reef-card/main/icon.png" width="64" alt="ha-reef-card" /></td>
    <td>🪸<br /><a href="https://github.com/Elwinmage/ha-reef-card"><b>ha-reef-card</b></a></td>
    <td>Interaktive grafische Ansicht jedes Geräts auf Ihrem Dashboard und der einzige Weg, erweiterte Zeitpläne zu bearbeiten. Liest die vier Integrationen über den gemeinsamen <code>reef_role</code>-Vertrag, ohne Konfiguration auf Kartenseite. Zeichnet außerdem die Energieflüsse von reefbeatEnergyBackup. Ihre Aquariumkarte erweckt Ihr Becken mit ha-reeftank-component zum Leben.</td>
    <td>alle vier Integrationen und ha-reeftank-component für das Aquarium</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-reeftank-component/main/icon.png" width="64" alt="ha-reeftank-component" /></td>
    <td>🐟<br /><a href="https://github.com/Elwinmage/ha-reeftank-component"><b>ha-reeftank-component</b></a></td>
    <td>Ein lebendiges Bild Ihres Beckens auf dem Dashboard: Ihr Foto, beleuchtet von Ihren echten Lampen, mit animierten Fischen und Korallen und Ihren Geräten und Entitäten darauf. Speichert die Aquarien und ihren Besatz, protokolliert die Fütterungen.</td>
    <td>ha-reef-card</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/reeftank-catalog/main/icon.png" width="64" alt="reeftank-catalog" /></td>
    <td>🐡<br /><a href="https://github.com/Elwinmage/reeftank-catalog"><b>reeftank-catalog</b></a></td>
    <td>Fische, Korallen und Texturen der Aquariumkarte, von ha-reeftank-component heruntergeladen und aktuell gehalten.</td>
    <td>ha-reeftank-component</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/reef-colorimeter/main/icon.png" width="64" alt="reef-colorimeter" /></td>
    <td>🧪<br /><a href="https://github.com/Elwinmage/reef-colorimeter"><b>reef-colorimeter</b></a></td>
    <td>Eine 3D-gedruckte Kammer und eine ESP32-S3-Kamera, die kolorimetrische Wassertests (Nitrat, Nitrit, Iod…) anstelle des Auges lesen, allein oder aus Home Assistant. Die Werte werden in ha-reeftank-component gespeichert, mit ihrer Tendenz und der Dosis, die eine ReefDose oder ein Reefdoser EVO in assistierter Dosierung daraus vorschlägt, angewendet nach Ihrem Ja.</td>
    <td>ha-reeftank-component, und ha-reefbeat-component oder ha-aquamedic-component für die assistierte Dosierung</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-reef-blueprints/main/icon.png" width="64" alt="ha-reef-blueprints" /></td>
    <td>🐬<br /><a href="https://github.com/Elwinmage/ha-reef-blueprints"><b>ha-reef-blueprints</b></a></td>
    <td>Automatisierungs-Blueprints für das gesamte Ökosystem: überfällige Wartungen, über den <code>reef_role</code>-Vertrag gefunden, nicht mehr erreichbare Geräte, ein regelmäßiger Heizertest und eine Relaisüberwachung. Acht Sprachen.</td>
    <td>alle vier Integrationen</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/reefbeatEnergyBackup/main/icon.png" width="64" alt="reefbeatEnergyBackup" /></td>
    <td>⚡<br /><a href="https://github.com/Elwinmage/reefbeatEnergyBackup"><b>reefbeatEnergyBackup</b></a></td>
    <td>Batterie-Backup bei Stromausfall. Ein 24V LiFePO₄-Pack, gesteuert von einem Raspberry Pi, mit schrittweiser Reduzierung der Pumpendrehzahl je nach Ladezustand.</td>
    <td>eigenständig oder zusammen mit ha-reefbeat-component und ha-reef-card</td>
  </tr>
</table>

Alle zusammen sind auf der [ReefTech-Projektseite](https://elwinmage.github.io/reeftank/) dokumentiert.

<!-- ecosystem:end -->

---

## Unterstützte Geräte

| Foto | Gerät | Modell-`type` | Entitäten |
|:---:|---|---|---|
| <img src="../img/devices/wp8621.webp" width="120" alt="VSON WP8621" /> | **Futterautomat WP8621** (Varianten N/E/H/F/B/P/A/C) | `8621` | Feed now (button), Last feed time, Battery (%), Firmware, Food shortage (problem), Online, Scheduled feeding (switch), Refresh |
| <img src="../img/devices/wp8615.webp" width="120" alt="VSON WP8615" /> | **Doppel-Futterautomat WP8615** | `8615` | Feed left / right (buttons), Last feed time left / right, Scheduled feeding left / right (switches), Firmware, Online, Refresh |
| <!-- devices/86132.webp --> | **Automatische WLAN-Nachfüllanlage** | `86132` | Pump, probe, water level and timeout warnings, automatic mode, time limit, top-off records and events, Online, Refresh |
|  | **Jedes andere VSON-Gerät** | *erkannt* | Online, Refresh |

Der Futterautomat wird über die `Bley`-Endpunkte der Cloud angesteuert. Weitere Familien werden in `custom_components/vson_cloud/devices.py` hinzugefügt, indem eine neue `DeviceFamily` deklariert wird; an den Plattformen muss nichts geändert werden.

Der WP8615 nutzt die `Blyw`-Endpunkte, die Nachfüllanlage die `Waterflowers`-Endpunkte (nur lesend). Zeiten kommen ohne Zeitzone: Sie werden in der Zeitzone von Home Assistant gelesen, beim WP8615 in chinesischer Zeit (UTC+8). Details zur Nachfüllanlage: [englisches README](../../README.md#wi-fi-automatic-top-off-86132).

## Funktionsweise

Alles läuft über einfache HTTPS-POST-Anfragen an `apis.myvsoncloud.com`, per Reverse Engineering aus der offiziellen VSON-Android-App abgeleitet:

- die Zugangsdaten werden bei der Anmeldung mit 3DES verschlüsselt (es gibt kein proprietäres Socket-Protokoll);
- das Sitzungstoken wird, erneut verschlüsselt, in einem Anfrage-Header übertragen;
- der Echtzeitzustand des Futterautomaten (Batterie, Futtermangel, Firmware) wird über `queryBleyHomepage` abgefragt, eine manuelle Fütterung läuft über `updateBleyFeed`.

Zugangsdaten und Tokens verlassen Ihre Home-Assistant-Instanz nie, außer in Richtung der VSON-Cloud.

## Installation

### Marketplace (empfohlen)

> Seit Home Assistant 2026.11 ist HACS als **Marketplace** Teil von Home Assistant (*Einstellungen → Marketplace*): Es muss nichts installiert werden, und eine bestehende HACS-Installation wird automatisch migriert. Auf einem älteren Home Assistant funktionieren dieselben Schritte in HACS (*benutzerdefiniertes Repository*, Kategorie *Integration*).

1. Gehen Sie zu **Einstellungen → Marketplace**, wählen Sie **Über Link hinzufügen** (oben rechts) und geben Sie `Elwinmage/ha-vson-component` ein.
2. Installieren Sie **VSON** (mit HACS auf einem älteren Home Assistant danach neu starten).
3. Fügen Sie die Integration hinzu: [![Open your Home Assistant instance and start setting up a new integration.](https://my.home-assistant.io/badges/config_flow_start.svg)](https://my.home-assistant.io/redirect/config_flow_start/?domain=vson_cloud) oder **Einstellungen → Geräte & Dienste → Integration hinzufügen → VSON**.

### Manuell

Kopieren Sie `custom_components/vson_cloud` in den Ordner `config/custom_components/` Ihres Home Assistant und starten Sie neu.

## Konfiguration

Melden Sie sich mit derselben **Telefonnummer oder E-Mail-Adresse** und demselben **Passwort** an wie in der VSON-App. Das Aktualisierungsintervall (10–600 s, Standard 30 s) lässt sich bei der Einrichtung und später in den Optionen der Integration einstellen.

## Einbindung ins Ökosystem

Jede Entität veröffentlicht ein stabiles Zustandsattribut `reef_role` (z. B. `online`, `food_shortage`, `feed`). Das ist der gemeinsame Vertrag des ReefTech-Ökosystems: [ha-reef-card](https://github.com/Elwinmage/ha-reef-card) und die gemeinsamen Blueprints finden die VSON-Entitäten darüber, ohne Konfiguration je Integration.

<p align="center"><img src="../img/ha-reef-card.png" width="70%" alt="Der VSON-Futterautomat WP8621 in ha-reef-card" /></p>
<p align="center"><em>Der Futterautomat WP8621 in <a href="https://github.com/Elwinmage/ha-reef-card">ha-reef-card</a>: nächste Fütterung, Zeitplan und Portionen je Zeitfenster sowie manuelle Fütterung.</em></p>

## FAQ

**Ist das offiziell?** Nein. Es ist eine unabhängige, auf Interoperabilität ausgerichtete Integration, die aus der öffentlichen Mobil-App entwickelt wurde. Verwenden Sie Ihr eigenes Konto.

**Mein Futterautomat wird nicht als solcher erkannt.** Aktivieren Sie das Debug-Logging für `custom_components.vson_cloud` und eröffnen Sie ein Issue mit dem `type`-Code des Geräts — dafür kann eine neue `DeviceFamily` angelegt werden.

**Funktioniert es ohne Cloud?** Diese Integration spricht mit der VSON-Cloud. Für eine vollständig lokale Steuerung des WP8621 flashen Sie ihn stattdessen mit ESPHome — ein eigener Weg auf Hardware-Ebene, beschrieben in **[esphome/README.md](../../esphome/README.md)** (nur lokal, keine Cloud, der Originalchip bleibt). Die beiden Ansätze sind unabhängig: Nutzen Sie die Cloud-Integration hier *oder* die ESPHome-Firmware.

## Entwicklung

```bash
pip install -r requirements.test.txt
pre-commit install
pytest
```

Die CI spiegelt die pre-commit-Hooks: ruff, hassfest, HACS-Validierung, Übersetzungsprüfung und pytest.
