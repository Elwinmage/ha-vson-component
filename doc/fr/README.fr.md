# VSON 🐟
> Fait partie de l'[**écosystème ReefTech**](https://elwinmage.github.io/reeftank/fr.html)
>
> <a href="https://elwinmage.github.io/elwintech/"><img src="https://raw.githubusercontent.com/Elwinmage/elwintech/main/assets/icones/ha-house-view-component.webp" height="24" align="absmiddle" alt="ElwinTech" /></a> ReefTech est le pôle aquarium d'[**ElwinTech**](https://elwinmage.github.io/elwintech/) — toute la maison dans Home Assistant, avec sa vue 3D animée.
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

Pilotez vos appareils aquariophiles VSON depuis Home Assistant via l'API cloud VSON (`apis.myvsoncloud.com`). Les distributeurs de nourriture WP8621 et WP8615 sont pris en charge, et l'osmolateur Wi-Fi (type `86132`) est suivi en lecture seule ; tout autre appareil VSON de votre compte est détecté de façon générique (état en ligne + rafraîchissement manuel), et de nouvelles familles s'ajoutent facilement.

> **Vous préférez sans cloud ?** Le distributeur WP8621 peut à la place être reflashé avec un firmware **ESPHome** local — même carte, pas de changement de puce, pas de cloud. Procédure complète (premier flash par UART, puis mises à jour sans fil), câblage et configuration : **[esphome/README.md](../../esphome/README.md)**.

---

<!-- ecosystem:start -->

## Projets liés

Les projets ReefTech s'articulent entre eux : les intégrations font entrer votre matériel dans Home Assistant, la carte l'affiche et le pilote, et le secours le maintient en marche pendant une coupure. Chacun fonctionne aussi seul.

<p align="center"><a href="https://elwinmage.github.io/reeftank/"><img src="https://raw.githubusercontent.com/Elwinmage/reeftank/main/assets/flower/ecosystem-flower.png" width="480" alt="ReefTech project ecosystem" /></a></p>

<table>
  <tr>
    <th width="100px"></th>
    <th>Projet</th>
    <th>Rôle</th>
    <th>Fonctionne avec</th>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-reefbeat-component/main/icon.png" width="64" alt="ha-reefbeat-component" /></td>
    <td>🐠<br /><a href="https://github.com/Elwinmage/ha-reefbeat-component"><b>ha-reefbeat-component</b></a></td>
    <td>Appareils Red Sea ReefBeat, pilotés en local sans cloud : ReefATO+, ReefControl, ReefControl-Power, ReefDose, ReefLed, ReefMat, ReefRun et ReefWave.<br />blueprint d'alertes pour les modes anormaux, les calibrations et les batteries faibles. <a href="https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https://raw.githubusercontent.com/Elwinmage/ha-reefbeat-component/refs/heads/main/blueprints/automation/redsea_alerts.en.yaml"><img src="https://my.home-assistant.io/badges/blueprint_import.svg" alt="Open your Home Assistant instance and show the blueprint import dialog with a specific blueprint pre-filled." /></a></td>
    <td>ha-reef-card</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-aquamedic-component/main/icon.png" width="64" alt="ha-aquamedic-component" /></td>
    <td>🌊<br /><a href="https://github.com/Elwinmage/ha-aquamedic-component"><b>ha-aquamedic-component</b></a></td>
    <td>Pompes Aqua Medic via l'API cloud Gizwits : brasseurs EcoDrift et SmartDrift, pompes DC Runner de remontée et d'écumeur, pompes doseuses Reefdoser EVO 1, EVO 3 et EVO 5.</td>
    <td>ha-reef-card</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-vson-component/main/icon.png" width="64" alt="ha-vson-component" /></td>
    <td>🐟<br /><b>ha-vson-component</b><br /><i>(ce dépôt)</i></td>
    <td>Distributeurs de nourriture VSON via l'API cloud VSON : le distributeur WP8621 (nourrir, batterie, alerte réserve basse) et la détection générique de tout autre appareil VSON. Le WP8621 peut aussi fonctionner 100 % en local sous ESPHome.</td>
    <td>ha-reef-card</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-reef-maintenance-component/main/icon.png" width="64" alt="ha-reef-maintenance-component" /></td>
    <td>🐙<br /><a href="https://github.com/Elwinmage/ha-reef-maintenance-component"><b>ha-reef-maintenance-component</b></a></td>
    <td>Suivi du nettoyage et de l'usure du matériel que Home Assistant ne peut pas interroger : pompes de brassage, pompes de remontée, écumeurs, réacteurs, tout ce que vous entretenez à la main.</td>
    <td>ha-reef-card</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-reef-card/main/icon.png" width="64" alt="ha-reef-card" /></td>
    <td>🪸<br /><a href="https://github.com/Elwinmage/ha-reef-card"><b>ha-reef-card</b></a></td>
    <td>Vue graphique interactive de chaque appareil sur votre tableau de bord, et seul moyen d'éditer les programmes avancés. Lit les quatre intégrations ci-dessus via le contrat <code>reef_role</code> commun, sans configuration côté carte. Dessine aussi les flux d'énergie de reefbeatEnergyBackup. Sa carte aquarium donne vie à votre bac avec ha-reeftank-component.</td>
    <td>les quatre intégrations, et ha-reeftank-component pour l'aquarium</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-reeftank-component/main/icon.png" width="64" alt="ha-reeftank-component" /></td>
    <td>🐟<br /><a href="https://github.com/Elwinmage/ha-reeftank-component"><b>ha-reeftank-component</b></a></td>
    <td>Une image vivante de votre bac sur le tableau de bord : votre photo, éclairée par vos vraies lampes, avec des poissons et des coraux animés, et vos appareils et entités dessus. Stocke les aquariums et leur population, enregistre les nourrissages.</td>
    <td>ha-reef-card</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/reeftank-catalog/main/icon.png" width="64" alt="reeftank-catalog" /></td>
    <td>🐡<br /><a href="https://github.com/Elwinmage/reeftank-catalog"><b>reeftank-catalog</b></a></td>
    <td>Poissons, coraux et textures de la carte aquarium, téléchargés et tenus à jour par ha-reeftank-component.</td>
    <td>ha-reeftank-component</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/reef-colorimeter/main/icon.png" width="64" alt="reef-colorimeter" /></td>
    <td>🧪<br /><a href="https://github.com/Elwinmage/reef-colorimeter"><b>reef-colorimeter</b></a></td>
    <td>Une chambre imprimée en 3D et une caméra ESP32-S3 qui lisent à la place de l'œil les tests d'eau colorimétriques (nitrate, nitrite, iode…), seules ou depuis Home Assistant. Valeurs enregistrées dans ha-reeftank-component, avec leur tendance et la dose qu'une ReefDose ou une Reefdoser EVO en dosage assisté en déduit, appliquée après votre accord.</td>
    <td>ha-reeftank-component, et ha-reefbeat-component ou ha-aquamedic-component pour le dosage assisté</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-reef-blueprints/main/icon.png" width="64" alt="ha-reef-blueprints" /></td>
    <td>🐬<br /><a href="https://github.com/Elwinmage/ha-reef-blueprints"><b>ha-reef-blueprints</b></a></td>
    <td>Blueprints d'automatisation communs à tout l'écosystème : entretiens en retard trouvés via le contrat <code>reef_role</code>, appareils devenus injoignables, test périodique des chauffages et surveillance des relais. Huit langues.</td>
    <td>les quatre intégrations</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/reefbeatEnergyBackup/main/icon.png" width="64" alt="reefbeatEnergyBackup" /></td>
    <td>⚡<br /><a href="https://github.com/Elwinmage/reefbeatEnergyBackup"><b>reefbeatEnergyBackup</b></a></td>
    <td>Secours sur batterie en cas de coupure. Pack 24V LiFePO₄ piloté par un Raspberry Pi, avec dégradation progressive de la vitesse des pompes selon l'état de charge.</td>
    <td>seul, ou avec ha-reefbeat-component et ha-reef-card</td>
  </tr>
</table>

L'ensemble est documenté sur la [page du projet ReefTech](https://elwinmage.github.io/reeftank/).

<!-- ecosystem:end -->

---

## Appareils pris en charge

| Photo | Appareil | `type` du modèle | Entités |
|:---:|---|---|---|
| <img src="../img/devices/wp8621.webp" width="120" alt="VSON WP8621" /> | **Distributeur automatique WP8621** (variantes N/E/H/F/B/P/A/C) | `8621` | Nourrir maintenant (bouton), Dernière distribution, Batterie (%), Micrologiciel, Manque de nourriture (problème), En ligne, Distribution programmée (interrupteur), Rafraîchir |
| <img src="../img/devices/wp8615.webp" width="120" alt="VSON WP8615" /> | **Distributeur double WP8615** | `8615` | Nourrir à gauche / à droite (boutons), Dernière distribution gauche / droite, Distribution programmée gauche / droite (interrupteurs), Micrologiciel, En ligne, Rafraîchir |
| <!-- devices/86132.webp --> | **Osmolateur automatique Wi-Fi** | `86132` | Pompe, sonde, alertes de niveau d'eau et de dépassement de temps, mode automatique, limite de temps, historique et événements de remplissage, En ligne, Rafraîchir |
|  | **Tout autre appareil VSON** | *détecté* | En ligne, Rafraîchir |

Le distributeur est piloté par les endpoints `Bley` du cloud. On ajoute d'autres familles dans `custom_components/vson_cloud/devices.py` en déclarant une nouvelle `DeviceFamily` ; aucune modification des plateformes n'est nécessaire.

Le WP8615 utilise les endpoints `Blyw` et l'osmolateur les endpoints `Waterflowers`, en lecture seule. Les heures arrivent sans fuseau : elles sont lues dans celui de Home Assistant, sauf pour le WP8615 (heure de Chine, UTC+8). Détails de l'osmolateur : [README anglais](../../README.md#wi-fi-automatic-top-off-86132).

## Fonctionnement

Tout passe par de simples requêtes HTTPS POST vers `apis.myvsoncloud.com`, rétro-conçues à partir de l'application Android officielle de VSON :

- les identifiants sont chiffrés en 3DES à la connexion (il n'y a aucun protocole socket propriétaire) ;
- le jeton de session est transmis, rechiffré, dans un en-tête de requête ;
- l'état en temps réel du distributeur (batterie, manque de nourriture, micrologiciel) est lu par `queryBleyHomepage`, et une distribution manuelle passe par `updateBleyFeed`.

Aucun identifiant ni jeton ne quitte votre Home Assistant, sauf vers le cloud VSON.

## Installation

### Marketplace (recommandé)

> Depuis Home Assistant 2026.11, HACS fait partie de Home Assistant sous le nom de **Marketplace** (*Paramètres → Marketplace*) : rien à installer, et une installation HACS existante est migrée automatiquement. Sur un Home Assistant plus ancien, les mêmes étapes fonctionnent dans HACS (*dépôt personnalisé*, catégorie *Intégration*).

1. Allez dans **Paramètres → Marketplace**, choisissez **Ajouter depuis un lien** (en haut à droite) et saisissez `Elwinmage/ha-vson-component`.
2. Installez **VSON** (avec HACS sur un Home Assistant plus ancien, redémarrez ensuite).
3. Ajoutez l'intégration : [![Open your Home Assistant instance and start setting up a new integration.](https://my.home-assistant.io/badges/config_flow_start.svg)](https://my.home-assistant.io/redirect/config_flow_start/?domain=vson_cloud) ou **Paramètres → Appareils et services → Ajouter une intégration → VSON**.

### Manuelle

Copiez `custom_components/vson_cloud` dans le dossier `config/custom_components/` de votre Home Assistant, puis redémarrez.

## Configuration

Connectez-vous avec le **numéro de téléphone ou l'e-mail** et le **mot de passe** que vous utilisez dans l'application mobile VSON. L'intervalle de rafraîchissement (10–600 s, 30 s par défaut) se règle à l'installation, puis dans les options de l'intégration.

## Intégration à l'écosystème

Chaque entité publie un attribut d'état `reef_role` stable (par exemple `online`, `food_shortage`, `feed`). C'est le contrat partagé de l'écosystème ReefTech : [ha-reef-card](https://github.com/Elwinmage/ha-reef-card) et les blueprints communs découvrent les entités VSON grâce à lui, sans configuration propre à chaque intégration.

<p align="center"><img src="../img/ha-reef-card.png" width="70%" alt="Le distributeur VSON WP8621 dans ha-reef-card" /></p>
<p align="center"><em>Le distributeur WP8621 vu dans <a href="https://github.com/Elwinmage/ha-reef-card">ha-reef-card</a> : prochaine distribution, horaires et portions par créneau, et distribution manuelle.</em></p>

## FAQ

**Est-ce officiel ?** Non. C'est une intégration indépendante, tournée vers l'interopérabilité, construite à partir de l'application mobile publique. Utilisez votre propre compte.

**Mon distributeur n'est pas détecté comme tel.** Activez les journaux de débogage pour `custom_components.vson_cloud` et ouvrez un ticket avec le code `type` de l'appareil — une nouvelle `DeviceFamily` pourra lui être associée.

**Ça marche sans le cloud ?** Cette intégration parle au cloud VSON. Pour un pilotage entièrement local du WP8621, reflashez-le plutôt avec ESPHome — une voie distincte, au niveau matériel, documentée dans **[esphome/README.md](../../esphome/README.md)** (local seulement, pas de cloud, la puce d'origine est conservée). Les deux approches sont indépendantes : utilisez l'intégration cloud d'ici, *ou* le firmware ESPHome.

## Développement

```bash
pip install -r requirements.test.txt
pre-commit install
pytest
```

La CI reprend les hooks du pre-commit : ruff, hassfest, validation HACS, contrôle des traductions et pytest.
