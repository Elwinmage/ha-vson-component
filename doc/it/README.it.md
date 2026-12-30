# VSON 🐟
> Parte dell'[**ecosistema di progetti ReefTech**](https://elwinmage.github.io/reeftank/it.html)
>
> <a href="https://elwinmage.github.io/elwintech/it/"><img src="https://raw.githubusercontent.com/Elwinmage/elwintech/main/assets/icones/ha-house-view-component.webp" height="24" align="absmiddle" alt="ElwinTech" /></a> ReefTech è il polo acquario di [**ElwinTech**](https://elwinmage.github.io/elwintech/it/) — tutta la casa in Home Assistant, con la sua vista 3D animata.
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

Controllate i vostri dispositivi per acquario VSON da Home Assistant tramite l'API cloud VSON (`apis.myvsoncloud.com`). Le mangiatoie WP8621 e WP8615 sono supportate e il rabbocco automatico Wi-Fi (tipo `86132`) è monitorato in sola lettura; ogni altro dispositivo VSON del vostro account viene rilevato in modo generico (stato online + aggiornamento manuale), ed è facile aggiungere nuove famiglie.

> **Preferite fare a meno del cloud?** La mangiatoia WP8621 può invece essere riflashata con un firmware **ESPHome** locale — stessa scheda, nessun cambio di chip, niente cloud. Procedura completa (primo flash via UART, poi aggiornamenti senza fili), cablaggio e configurazione: **[esphome/README.md](../../esphome/README.md)**.

> L'interfaccia dell'integrazione esiste in inglese e in francese: i nomi delle entità sono citati qui in inglese, così come compaiono.

---

<!-- ecosystem:start -->

## Progetti correlati

I progetti ReefTech si incastrano tra loro: le integrazioni portano la tua attrezzatura in Home Assistant, la scheda la mostra e la pilota, e il backup la mantiene in funzione durante un blackout. Ognuno funziona anche da solo.

<p align="center"><a href="https://elwinmage.github.io/reeftank/"><img src="https://raw.githubusercontent.com/Elwinmage/reeftank/main/assets/flower/ecosystem-flower.png" width="480" alt="ReefTech project ecosystem" /></a></p>

<table>
  <tr>
    <th width="100px"></th>
    <th>Progetto</th>
    <th>Ruolo</th>
    <th>Funziona con</th>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-reefbeat-component/main/icon.png" width="64" alt="ha-reefbeat-component" /></td>
    <td>🐠<br /><a href="https://github.com/Elwinmage/ha-reefbeat-component"><b>ha-reefbeat-component</b></a></td>
    <td>Dispositivi Red Sea ReefBeat, pilotati in locale senza cloud: ReefATO+, ReefControl, ReefControl-Power, ReefDose, ReefLed, ReefMat, ReefRun e ReefWave.<br />blueprint di allerta per modalità anomale, calibrazioni e batteria scarica. <a href="https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https://raw.githubusercontent.com/Elwinmage/ha-reefbeat-component/refs/heads/main/blueprints/automation/redsea_alerts.en.yaml"><img src="https://my.home-assistant.io/badges/blueprint_import.svg" alt="Open your Home Assistant instance and show the blueprint import dialog with a specific blueprint pre-filled." /></a></td>
    <td>ha-reef-card</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-aquamedic-component/main/icon.png" width="64" alt="ha-aquamedic-component" /></td>
    <td>🌊<br /><a href="https://github.com/Elwinmage/ha-aquamedic-component"><b>ha-aquamedic-component</b></a></td>
    <td>Pompe Aqua Medic tramite l'API cloud Gizwits: pompe di movimento EcoDrift e SmartDrift, pompe DC Runner di risalita e dello schiumatoio, pompe dosometriche Reefdoser EVO 1, EVO 3 ed EVO 5.</td>
    <td>ha-reef-card</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-vson-component/main/icon.png" width="64" alt="ha-vson-component" /></td>
    <td>🐟<br /><b>ha-vson-component</b><br /><i>(questo repository)</i></td>
    <td>Alimentatori automatici VSON tramite l'API cloud VSON: l'alimentatore WP8621 (alimenta, batteria, avviso cibo scarso) e rilevamento generico di qualsiasi altro dispositivo VSON. Il WP8621 può anche funzionare totalmente in locale con ESPHome.</td>
    <td>ha-reef-card</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-reef-maintenance-component/main/icon.png" width="64" alt="ha-reef-maintenance-component" /></td>
    <td>🐙<br /><a href="https://github.com/Elwinmage/ha-reef-maintenance-component"><b>ha-reef-maintenance-component</b></a></td>
    <td>Tracciamento di pulizia e usura per l'attrezzatura che Home Assistant non può interrogare: pompe di movimento, pompe di risalita, schiumatoi, reattori, tutto ciò che curi a mano.</td>
    <td>ha-reef-card</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-reef-card/main/icon.png" width="64" alt="ha-reef-card" /></td>
    <td>🪸<br /><a href="https://github.com/Elwinmage/ha-reef-card"><b>ha-reef-card</b></a></td>
    <td>Vista grafica interattiva di ogni dispositivo sulla tua dashboard, e unico modo per modificare le programmazioni avanzate. Legge le quattro integrazioni tramite il contratto <code>reef_role</code> comune, senza configurazione lato scheda. Disegna anche i flussi di energia di reefbeatEnergyBackup. La sua scheda acquario dà vita alla vostra vasca con ha-reeftank-component.</td>
    <td>tutte e quattro le integrazioni, e ha-reeftank-component per l'acquario</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-reeftank-component/main/icon.png" width="64" alt="ha-reeftank-component" /></td>
    <td>🐟<br /><a href="https://github.com/Elwinmage/ha-reeftank-component"><b>ha-reeftank-component</b></a></td>
    <td>Un'immagine viva della vostra vasca sulla plancia: la vostra foto, illuminata dalle vostre vere lampade, con pesci e coralli animati, e sopra i vostri dispositivi ed entità. Conserva gli acquari e la loro fauna, registra le alimentazioni.</td>
    <td>ha-reef-card</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/reeftank-catalog/main/icon.png" width="64" alt="reeftank-catalog" /></td>
    <td>🐡<br /><a href="https://github.com/Elwinmage/reeftank-catalog"><b>reeftank-catalog</b></a></td>
    <td>Pesci, coralli e texture della scheda acquario, scaricati e tenuti aggiornati da ha-reeftank-component.</td>
    <td>ha-reeftank-component</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/reef-colorimeter/main/icon.png" width="64" alt="reef-colorimeter" /></td>
    <td>🧪<br /><a href="https://github.com/Elwinmage/reef-colorimeter"><b>reef-colorimeter</b></a></td>
    <td>Una camera stampata in 3D e una fotocamera ESP32-S3 che leggono al posto dell'occhio i test colorimetrici dell'acqua (nitrato, nitrito, iodio…), da sole o da Home Assistant. Valori registrati in ha-reeftank-component, con la loro tendenza e la dose che una ReefDose o una Reefdoser EVO in dosaggio assistito ne ricava, applicata dopo il vostro sì.</td>
    <td>ha-reeftank-component, e ha-reefbeat-component o ha-aquamedic-component per il dosaggio assistito</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-reef-blueprints/main/icon.png" width="64" alt="ha-reef-blueprints" /></td>
    <td>🐬<br /><a href="https://github.com/Elwinmage/ha-reef-blueprints"><b>ha-reef-blueprints</b></a></td>
    <td>Blueprint di automazione comuni a tutto l'ecosistema: manutenzioni scadute trovate tramite il contratto <code>reef_role</code>, dispositivi diventati irraggiungibili, un test periodico dei riscaldatori e una sorveglianza dei relè. Otto lingue.</td>
    <td>tutte e quattro le integrazioni</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/reefbeatEnergyBackup/main/icon.png" width="64" alt="reefbeatEnergyBackup" /></td>
    <td>⚡<br /><a href="https://github.com/Elwinmage/reefbeatEnergyBackup"><b>reefbeatEnergyBackup</b></a></td>
    <td>Backup a batteria in caso di blackout. Un pacco 24V LiFePO₄ gestito da un Raspberry Pi, con degrado progressivo della velocità delle pompe in base allo stato di carica.</td>
    <td>da solo, o insieme a ha-reefbeat-component e ha-reef-card</td>
  </tr>
</table>

Sono tutti documentati insieme sulla [pagina del progetto ReefTech](https://elwinmage.github.io/reeftank/).

<!-- ecosystem:end -->

---

## Dispositivi supportati

| Foto | Dispositivo | `type` del modello | Entità |
|:---:|---|---|---|
| <img src="../img/devices/wp8621.webp" width="120" alt="VSON WP8621" /> | **Mangiatoia automatica WP8621** (varianti N/E/H/F/B/P/A/C) | `8621` | Feed now (button), Last feed time, Battery (%), Firmware, Food shortage (problem), Online, Scheduled feeding (switch), Refresh |
| <img src="../img/devices/wp8615.webp" width="120" alt="VSON WP8615" /> | **Mangiatoia doppia WP8615** | `8615` | Feed left / right (buttons), Last feed time left / right, Scheduled feeding left / right (switches), Firmware, Online, Refresh |
| <!-- devices/86132.webp --> | **Rabbocco automatico Wi-Fi** | `86132` | Pump, probe, water level and timeout warnings, automatic mode, time limit, top-off records and events, Online, Refresh |
|  | **Qualsiasi altro dispositivo VSON** | *rilevato* | Online, Refresh |

La mangiatoia è comandata dagli endpoint `Bley` del cloud. Altre famiglie si aggiungono in `custom_components/vson_cloud/devices.py` dichiarando una nuova `DeviceFamily`; non serve alcuna modifica alle piattaforme.

La WP8615 usa gli endpoint `Blyw` e il rabbocco gli endpoint `Waterflowers`, in sola lettura. Gli orari arrivano senza fuso: sono letti in quello di Home Assistant, tranne per la WP8615 (ora cinese, UTC+8). Dettagli sul rabbocco: [README inglese](../../README.md#wi-fi-automatic-top-off-86132).

## Come funziona

Tutto passa attraverso semplici richieste HTTPS POST verso `apis.myvsoncloud.com`, ricavate per reverse engineering dall'app Android ufficiale di VSON:

- le credenziali sono cifrate in 3DES al login (non esiste alcun protocollo socket proprietario);
- il token di sessione è trasmesso, cifrato di nuovo, in un'intestazione della richiesta;
- lo stato in tempo reale della mangiatoia (batteria, cibo in esaurimento, firmware) è letto da `queryBleyHomepage`, e un'erogazione manuale è `updateBleyFeed`.

Nessuna credenziale e nessun token lascia la vostra istanza di Home Assistant, se non verso il cloud VSON.

## Installazione

### Marketplace (consigliato)

> Da Home Assistant 2026.11, HACS fa parte di Home Assistant come **Marketplace** (*Impostazioni → Marketplace*): nulla da installare, e un'installazione HACS esistente viene migrata automaticamente. Su un Home Assistant precedente, gli stessi passaggi funzionano in HACS (*repository personalizzato*, categoria *Integrazione*).

1. Andate in **Impostazioni → Marketplace**, selezionate **Aggiungi da link** (in alto a destra) e inserite `Elwinmage/ha-vson-component`.
2. Installate **VSON** (con HACS su un Home Assistant precedente, riavviate subito dopo).
3. Aggiungete l'integrazione: [![Open your Home Assistant instance and start setting up a new integration.](https://my.home-assistant.io/badges/config_flow_start.svg)](https://my.home-assistant.io/redirect/config_flow_start/?domain=vson_cloud) oppure **Impostazioni → Dispositivi e servizi → Aggiungi integrazione → VSON**.

### Manuale

Copiate `custom_components/vson_cloud` nella cartella `config/custom_components/` del vostro Home Assistant e riavviate.

## Configurazione

Accedete con lo stesso **numero di telefono o e-mail** e la stessa **password** che usate nell'app mobile VSON. L'intervallo di aggiornamento (10–600 s, 30 s predefinito) si regola in fase di configurazione e poi nelle opzioni dell'integrazione.

## Integrazione nell'ecosistema

Ogni entità pubblica un attributo di stato `reef_role` stabile (per esempio `online`, `food_shortage`, `feed`). È il contratto condiviso dell'ecosistema ReefTech: [ha-reef-card](https://github.com/Elwinmage/ha-reef-card) e i blueprint comuni scoprono le entità VSON tramite questo attributo, senza configurazione per singola integrazione.

<p align="center"><img src="../img/ha-reef-card.png" width="70%" alt="La mangiatoia VSON WP8621 in ha-reef-card" /></p>
<p align="center"><em>La mangiatoia WP8621 in <a href="https://github.com/Elwinmage/ha-reef-card">ha-reef-card</a>: prossima erogazione, orari e porzioni per fascia, ed erogazione manuale.</em></p>

## FAQ

**È ufficiale?** No. È un'integrazione indipendente, orientata all'interoperabilità, costruita a partire dall'app mobile pubblica. Usate il vostro account.

**La mia mangiatoia non viene rilevata come tale.** Attivate il log di debug per `custom_components.vson_cloud` e aprite una segnalazione con il codice `type` del dispositivo — potrà esserle associata una nuova `DeviceFamily`.

**Funziona senza il cloud?** Questa integrazione parla con il cloud VSON. Per un controllo totalmente locale del WP8621, riflashatelo invece con ESPHome — una strada separata, a livello hardware, documentata in **[esphome/README.md](../../esphome/README.md)** (solo locale, niente cloud, il chip originale resta). I due approcci sono indipendenti: usate l'integrazione cloud qui, *oppure* il firmware ESPHome.

## Sviluppo

```bash
pip install -r requirements.test.txt
pre-commit install
pytest
```

La CI rispecchia gli hook di pre-commit: ruff, hassfest, validazione HACS, controllo delle traduzioni e pytest.
