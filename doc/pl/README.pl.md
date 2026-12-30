# VSON 🐟
> Część [**ekosystemu projektów ReefTech**](https://elwinmage.github.io/reeftank/pl.html)
>
> <a href="https://elwinmage.github.io/elwintech/pl/"><img src="https://raw.githubusercontent.com/Elwinmage/elwintech/main/assets/icones/ha-house-view-component.webp" height="24" align="absmiddle" alt="ElwinTech" /></a> ReefTech to akwarystyczna część [**ElwinTech**](https://elwinmage.github.io/elwintech/pl/) — cały dom w Home Assistant, z animowanym widokiem 3D.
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

Steruj swoimi urządzeniami akwarystycznymi VSON z Home Assistant przez chmurowe API VSON (`apis.myvsoncloud.com`). Karmniki WP8621 i WP8615 są obsługiwane, a automatyczna dolewka Wi-Fi (typ `86132`) jest monitorowana tylko do odczytu; każde inne urządzenie VSON na Twoim koncie jest wykrywane ogólnie (stan online + ręczne odświeżanie), a nowe rodziny łatwo dodać.

> **Wolisz bez chmury?** Karmnik WP8621 można zamiast tego przeflashować lokalnym firmware **ESPHome** — ta sama płytka, bez wymiany układu, bez chmury. Pełna procedura (pierwszy flash przez UART, potem aktualizacje bezprzewodowe), okablowanie i konfiguracja: **[esphome/README.md](../../esphome/README.md)**.

> Interfejs integracji jest dostępny po angielsku i po francusku: nazwy encji są tu podane po angielsku, tak jak się wyświetlają.

---

<!-- ecosystem:start -->

## Powiązane projekty

Projekty ReefTech uzupełniają się: integracje wprowadzają sprzęt do Home Assistant, karta go wyświetla i steruje nim, a zasilanie awaryjne utrzymuje go w ruchu podczas przerwy w zasilaniu. Każdy działa również samodzielnie.

<p align="center"><a href="https://elwinmage.github.io/reeftank/"><img src="https://raw.githubusercontent.com/Elwinmage/reeftank/main/assets/flower/ecosystem-flower.png" width="480" alt="ReefTech project ecosystem" /></a></p>

<table>
  <tr>
    <th width="100px"></th>
    <th>Projekt</th>
    <th>Rola</th>
    <th>Współpracuje z</th>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-reefbeat-component/main/icon.png" width="64" alt="ha-reefbeat-component" /></td>
    <td>🐠<br /><a href="https://github.com/Elwinmage/ha-reefbeat-component"><b>ha-reefbeat-component</b></a></td>
    <td>Urządzenia Red Sea ReefBeat, sterowane lokalnie bez chmury: ReefATO+, ReefControl, ReefControl-Power, ReefDose, ReefLed, ReefMat, ReefRun i ReefWave.<br />blueprint alertów dla nietypowych trybów, kalibracji i niskiego poziomu baterii. <a href="https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https://raw.githubusercontent.com/Elwinmage/ha-reefbeat-component/refs/heads/main/blueprints/automation/redsea_alerts.en.yaml"><img src="https://my.home-assistant.io/badges/blueprint_import.svg" alt="Open your Home Assistant instance and show the blueprint import dialog with a specific blueprint pre-filled." /></a></td>
    <td>ha-reef-card</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-aquamedic-component/main/icon.png" width="64" alt="ha-aquamedic-component" /></td>
    <td>🌊<br /><a href="https://github.com/Elwinmage/ha-aquamedic-component"><b>ha-aquamedic-component</b></a></td>
    <td>Pompy Aqua Medic przez chmurowe API Gizwits: pompy cyrkulacyjne EcoDrift i SmartDrift, pompy DC Runner obiegowe i do odpieniacza, pompy dozujące Reefdoser EVO 1, EVO 3 i EVO 5.</td>
    <td>ha-reef-card</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-vson-component/main/icon.png" width="64" alt="ha-vson-component" /></td>
    <td>🐟<br /><b>ha-vson-component</b><br /><i>(to repozytorium)</i></td>
    <td>Automatyczne karmniki VSON przez chmurowe API VSON: karmnik WP8621 (karmienie, bateria, alert niskiego poziomu karmy) i generyczne wykrywanie dowolnego innego urządzenia VSON. WP8621 może też działać w pełni lokalnie na ESPHome.</td>
    <td>ha-reef-card</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-reef-maintenance-component/main/icon.png" width="64" alt="ha-reef-maintenance-component" /></td>
    <td>🐙<br /><a href="https://github.com/Elwinmage/ha-reef-maintenance-component"><b>ha-reef-maintenance-component</b></a></td>
    <td>Śledzenie czyszczenia i zużycia sprzętu, do którego Home Assistant nie ma dostępu: pompy cyrkulacyjne, pompy obiegowe, odpieniacze, reaktory, wszystko co obsługujesz ręcznie.</td>
    <td>ha-reef-card</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-reef-card/main/icon.png" width="64" alt="ha-reef-card" /></td>
    <td>🪸<br /><a href="https://github.com/Elwinmage/ha-reef-card"><b>ha-reef-card</b></a></td>
    <td>Interaktywny widok graficzny każdego urządzenia na pulpicie i jedyny sposób edycji zaawansowanych harmonogramów. Odczytuje trzy integracje przez wspólny kontrakt <code>reef_role</code>, bez konfiguracji po stronie karty. Rysuje też przepływy energii z reefbeatEnergyBackup. Jej karta akwarium ożywia Twój zbiornik dzięki ha-reeftank-component.</td>
    <td>wszystkie cztery integracje oraz ha-reeftank-component dla akwarium</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-reeftank-component/main/icon.png" width="64" alt="ha-reeftank-component" /></td>
    <td>🐟<br /><a href="https://github.com/Elwinmage/ha-reeftank-component"><b>ha-reeftank-component</b></a></td>
    <td>Żywy obraz Twojego zbiornika na pulpicie: Twoje zdjęcie, oświetlone prawdziwymi lampami, z animowanymi rybami i koralowcami oraz Twoimi urządzeniami i encjami. Przechowuje akwaria i ich obsadę, rejestruje karmienia.</td>
    <td>ha-reef-card</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/reeftank-catalog/main/icon.png" width="64" alt="reeftank-catalog" /></td>
    <td>🐡<br /><a href="https://github.com/Elwinmage/reeftank-catalog"><b>reeftank-catalog</b></a></td>
    <td>Ryby, koralowce i tekstury karty akwarium, pobierane i aktualizowane przez ha-reeftank-component.</td>
    <td>ha-reeftank-component</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/reef-colorimeter/main/icon.png" width="64" alt="reef-colorimeter" /></td>
    <td>🧪<br /><a href="https://github.com/Elwinmage/reef-colorimeter"><b>reef-colorimeter</b></a></td>
    <td>Komora wydrukowana w 3D i kamera ESP32-S3, które zamiast oka odczytują kolorymetryczne testy wody (azotany, azotyny, jod…), samodzielnie lub z Home Assistant. Wartości zapisywane w ha-reeftank-component, z trendem i dawką, którą proponuje z nich ReefDose lub Reefdoser EVO w dozowaniu wspomaganym, stosowaną po twoim „tak”.</td>
    <td>ha-reeftank-component, oraz ha-reefbeat-component lub ha-aquamedic-component do dozowania wspomaganego</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-reef-blueprints/main/icon.png" width="64" alt="ha-reef-blueprints" /></td>
    <td>🐬<br /><a href="https://github.com/Elwinmage/ha-reef-blueprints"><b>ha-reef-blueprints</b></a></td>
    <td>Blueprinty automatyzacji wspólne dla całego ekosystemu: zaległe konserwacje znajdowane przez kontrakt <code>reef_role</code>, urządzenia, które przestały odpowiadać, okresowy test grzałek i nadzór przekaźników. Osiem języków.</td>
    <td>wszystkie cztery integracje</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/reefbeatEnergyBackup/main/icon.png" width="64" alt="reefbeatEnergyBackup" /></td>
    <td>⚡<br /><a href="https://github.com/Elwinmage/reefbeatEnergyBackup"><b>reefbeatEnergyBackup</b></a></td>
    <td>Zasilanie awaryjne na wypadek przerw w zasilaniu. Pakiet 24V LiFePO₄ sterowany przez Raspberry Pi, ze stopniowym obniżaniem prędkości pomp zależnie od stanu naładowania.</td>
    <td>samodzielnie lub razem z ha-reefbeat-component i ha-reef-card</td>
  </tr>
</table>

Wszystkie są udokumentowane razem na [stronie projektu ReefTech](https://elwinmage.github.io/reeftank/).

<!-- ecosystem:end -->

---

## Obsługiwane urządzenia

| Zdjęcie | Urządzenie | `type` modelu | Encje |
|:---:|---|---|---|
| <img src="../img/devices/wp8621.webp" width="120" alt="VSON WP8621" /> | **Automatyczny karmnik WP8621** (warianty N/E/H/F/B/P/A/C) | `8621` | Feed now (button), Last feed time, Battery (%), Firmware, Food shortage (problem), Online, Scheduled feeding (switch), Refresh |
| <img src="../img/devices/wp8615.webp" width="120" alt="VSON WP8615" /> | **Podwójny karmnik WP8615** | `8615` | Feed left / right (buttons), Last feed time left / right, Scheduled feeding left / right (switches), Firmware, Online, Refresh |
| <!-- devices/86132.webp --> | **Automatyczna dolewka Wi-Fi** | `86132` | Pump, probe, water level and timeout warnings, automatic mode, time limit, top-off records and events, Online, Refresh |
|  | **Każde inne urządzenie VSON** | *wykryty* | Online, Refresh |

Karmnikiem sterują chmurowe endpointy `Bley`. Inne rodziny dodaje się w `custom_components/vson_cloud/devices.py`, deklarując nową `DeviceFamily`; platformy nie wymagają żadnych zmian.

WP8615 korzysta z endpointów `Blyw`, a dolewka z endpointów `Waterflowers` (tylko odczyt). Godziny przychodzą bez strefy czasowej: są odczytywane w strefie Home Assistant, a dla WP8615 w czasie chińskim (UTC+8). Szczegóły dolewki: [angielskie README](../../README.md#wi-fi-automatic-top-off-86132).

## Jak to działa

Wszystko odbywa się przez zwykłe żądania HTTPS POST do `apis.myvsoncloud.com`, odtworzone metodą inżynierii wstecznej z oficjalnej aplikacji VSON na Androida:

- dane logowania są szyfrowane 3DES przy logowaniu (nie ma żadnego własnościowego protokołu gniazd);
- token sesji jest przesyłany, ponownie zaszyfrowany, w nagłówku żądania;
- bieżący stan karmnika (bateria, mało karmy, firmware) jest odczytywany z `queryBleyHomepage`, a ręczne karmienie to `updateBleyFeed`.

Żadne dane logowania ani tokeny nie opuszczają Twojego Home Assistant, poza komunikacją z chmurą VSON.

## Instalacja

### Marketplace (zalecane)

> Od Home Assistant 2026.11 HACS jest częścią Home Assistant jako **Marketplace** (*Ustawienia → Marketplace*): nie trzeba niczego instalować, a istniejąca instalacja HACS jest migrowana automatycznie. W starszym Home Assistant te same kroki działają w HACS (*niestandardowe repozytorium*, kategoria *Integracja*).

1. Przejdź do **Ustawienia → Marketplace**, wybierz **Dodaj z linku** (w prawym górnym rogu) i wpisz `Elwinmage/ha-vson-component`.
2. Zainstaluj **VSON** (z HACS w starszym Home Assistant uruchom go potem ponownie).
3. Dodaj integrację: [![Open your Home Assistant instance and start setting up a new integration.](https://my.home-assistant.io/badges/config_flow_start.svg)](https://my.home-assistant.io/redirect/config_flow_start/?domain=vson_cloud) lub **Ustawienia → Urządzenia oraz usługi → Dodaj integrację → VSON**.

### Ręcznie

Skopiuj `custom_components/vson_cloud` do folderu `config/custom_components/` swojego Home Assistant i uruchom go ponownie.

## Konfiguracja

Zaloguj się tym samym **numerem telefonu lub adresem e-mail** i tym samym **hasłem**, których używasz w aplikacji mobilnej VSON. Interwał odświeżania (10–600 s, domyślnie 30 s) można ustawić przy konfiguracji, a później w opcjach integracji.

## Integracja z ekosystemem

Każda encja publikuje stabilny atrybut stanu `reef_role` (np. `online`, `food_shortage`, `feed`). To wspólny kontrakt ekosystemu ReefTech: [ha-reef-card](https://github.com/Elwinmage/ha-reef-card) i wspólne blueprinty odnajdują dzięki niemu encje VSON, bez konfiguracji dla poszczególnych integracji.

<p align="center"><img src="../img/ha-reef-card.png" width="70%" alt="Karmnik VSON WP8621 w ha-reef-card" /></p>
<p align="center"><em>Karmnik WP8621 w <a href="https://github.com/Elwinmage/ha-reef-card">ha-reef-card</a>: następne karmienie, harmonogram i porcje dla każdego przedziału oraz karmienie ręczne.</em></p>

## FAQ

**Czy to oficjalne?** Nie. To niezależna integracja nastawiona na interoperacyjność, zbudowana na podstawie publicznej aplikacji mobilnej. Używaj własnego konta.

**Mój karmnik nie jest wykrywany jako karmnik.** Włącz logowanie debug dla `custom_components.vson_cloud` i otwórz zgłoszenie z kodem `type` urządzenia — będzie można przypisać mu nową `DeviceFamily`.

**Czy działa bez chmury?** Ta integracja komunikuje się z chmurą VSON. Jeśli chcesz w pełni lokalnego sterowania WP8621, przeflashuj go ESPHome — to osobna droga, na poziomie sprzętu, opisana w **[esphome/README.md](../../esphome/README.md)** (tylko lokalnie, bez chmury, oryginalny układ zostaje). Oba podejścia są niezależne: używaj integracji chmurowej stąd *albo* firmware ESPHome.

## Rozwój

```bash
pip install -r requirements.test.txt
pre-commit install
pytest
```

CI odwzorowuje hooki pre-commit: ruff, hassfest, walidację HACS, kontrolę tłumaczeń i pytest.
