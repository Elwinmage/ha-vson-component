# VSON 🐟
> Parte del [**ecosistema de proyectos ReefTech**](https://elwinmage.github.io/reeftank/es.html)
>
> <a href="https://elwinmage.github.io/elwintech/es/"><img src="https://raw.githubusercontent.com/Elwinmage/elwintech/main/assets/icones/ha-house-view-component.webp" height="24" align="absmiddle" alt="ElwinTech" /></a> ReefTech es la parte de acuario de [**ElwinTech**](https://elwinmage.github.io/elwintech/es/) — toda la casa en Home Assistant, con su vista 3D animada.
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

Controle sus dispositivos de acuario VSON desde Home Assistant a través de la API cloud de VSON (`apis.myvsoncloud.com`). Los comederos WP8621 y WP8615 están soportados y el rellenador Wi-Fi (tipo `86132`) se supervisa en solo lectura; cualquier otro dispositivo VSON de su cuenta se detecta de forma genérica (estado en línea + actualización manual), y es fácil añadir nuevas familias.

> **¿Prefiere prescindir de la nube?** El comedero WP8621 puede reflashearse con un firmware **ESPHome** local — misma placa, sin cambiar el chip, sin nube. Procedimiento completo (primer flasheo por UART, luego actualizaciones inalámbricas), cableado y configuración: **[esphome/README.md](../../esphome/README.md)**.

> La interfaz de la integración existe en inglés y en francés: los nombres de las entidades se citan aquí en inglés, tal como aparecen.

---

<!-- ecosystem:start -->

## Proyectos relacionados

Los proyectos ReefTech encajan entre sí: las integraciones traen tu equipo a Home Assistant, la tarjeta lo muestra y lo controla, y el respaldo lo mantiene en marcha durante un corte. Cada uno funciona también por su cuenta.

<p align="center"><a href="https://elwinmage.github.io/reeftank/"><img src="https://raw.githubusercontent.com/Elwinmage/reeftank/main/assets/flower/ecosystem-flower.png" width="480" alt="ReefTech project ecosystem" /></a></p>

<table>
  <tr>
    <th width="100px"></th>
    <th>Proyecto</th>
    <th>Función</th>
    <th>Funciona con</th>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-reefbeat-component/main/icon.png" width="64" alt="ha-reefbeat-component" /></td>
    <td>🐠<br /><a href="https://github.com/Elwinmage/ha-reefbeat-component"><b>ha-reefbeat-component</b></a></td>
    <td>Dispositivos Red Sea ReefBeat, controlados localmente sin cloud: ReefATO+, ReefControl, ReefControl-Power, ReefDose, ReefLed, ReefMat, ReefRun y ReefWave.<br />blueprint de alertas para modos anómalos, calibraciones y batería baja. <a href="https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https://raw.githubusercontent.com/Elwinmage/ha-reefbeat-component/refs/heads/main/blueprints/automation/redsea_alerts.en.yaml"><img src="https://my.home-assistant.io/badges/blueprint_import.svg" alt="Open your Home Assistant instance and show the blueprint import dialog with a specific blueprint pre-filled." /></a></td>
    <td>ha-reef-card</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-aquamedic-component/main/icon.png" width="64" alt="ha-aquamedic-component" /></td>
    <td>🌊<br /><a href="https://github.com/Elwinmage/ha-aquamedic-component"><b>ha-aquamedic-component</b></a></td>
    <td>Bombas Aqua Medic a través de la API cloud Gizwits: bombas de movimiento EcoDrift y SmartDrift, bombas DC Runner de retorno y de skimmer, bombas dosificadoras Reefdoser EVO 1, EVO 3 y EVO 5.</td>
    <td>ha-reef-card</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-vson-component/main/icon.png" width="64" alt="ha-vson-component" /></td>
    <td>🐟<br /><b>ha-vson-component</b><br /><i>(este repositorio)</i></td>
    <td>Comederos automáticos VSON a través de la API cloud VSON: el comedero WP8621 (alimentar, batería, aviso de poca comida) y detección genérica de cualquier otro dispositivo VSON. El WP8621 también puede funcionar totalmente local con ESPHome.</td>
    <td>ha-reef-card</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-reef-maintenance-component/main/icon.png" width="64" alt="ha-reef-maintenance-component" /></td>
    <td>🐙<br /><a href="https://github.com/Elwinmage/ha-reef-maintenance-component"><b>ha-reef-maintenance-component</b></a></td>
    <td>Seguimiento de limpieza y desgaste del equipo que Home Assistant no puede consultar: bombas de movimiento, bombas de retorno, skimmers, reactores, todo lo que mantienes a mano.</td>
    <td>ha-reef-card</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-reef-card/main/icon.png" width="64" alt="ha-reef-card" /></td>
    <td>🪸<br /><a href="https://github.com/Elwinmage/ha-reef-card"><b>ha-reef-card</b></a></td>
    <td>Vista gráfica interactiva de cada dispositivo en tu panel, y la única forma de editar programaciones avanzadas. Lee las tres integraciones mediante el contrato <code>reef_role</code> común, sin configuración del lado de la tarjeta. También dibuja los flujos de energía de reefbeatEnergyBackup. Su tarjeta de acuario da vida a su acuario con ha-reeftank-component.</td>
    <td>las cuatro integraciones, y ha-reeftank-component para el acuario</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-reeftank-component/main/icon.png" width="64" alt="ha-reeftank-component" /></td>
    <td>🐟<br /><a href="https://github.com/Elwinmage/ha-reeftank-component"><b>ha-reeftank-component</b></a></td>
    <td>Una imagen viva de su acuario en el panel: su foto, iluminada por sus lámparas reales, con peces y corales animados, y sus dispositivos y entidades encima. Guarda los acuarios y su fauna, registra las alimentaciones.</td>
    <td>ha-reef-card</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/reeftank-catalog/main/icon.png" width="64" alt="reeftank-catalog" /></td>
    <td>🐡<br /><a href="https://github.com/Elwinmage/reeftank-catalog"><b>reeftank-catalog</b></a></td>
    <td>Peces, corales y texturas de la tarjeta de acuario, descargados y mantenidos al día por ha-reeftank-component.</td>
    <td>ha-reeftank-component</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/reef-colorimeter/main/icon.png" width="64" alt="reef-colorimeter" /></td>
    <td>🧪<br /><a href="https://github.com/Elwinmage/reef-colorimeter"><b>reef-colorimeter</b></a></td>
    <td>Una cámara impresa en 3D y una cámara ESP32-S3 que leen en lugar del ojo los tests colorimétricos del agua (nitrato, nitrito, yodo…), solas o desde Home Assistant. Valores registrados en ha-reeftank-component, con su tendencia y la dosis que una ReefDose o una Reefdoser EVO en dosificación asistida propone a partir de ellos, aplicada tras su sí.</td>
    <td>ha-reeftank-component, y ha-reefbeat-component o ha-aquamedic-component para la dosificación asistida</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-reef-blueprints/main/icon.png" width="64" alt="ha-reef-blueprints" /></td>
    <td>🐬<br /><a href="https://github.com/Elwinmage/ha-reef-blueprints"><b>ha-reef-blueprints</b></a></td>
    <td>Blueprints de automatización comunes a todo el ecosistema: mantenimientos vencidos encontrados por el contrato <code>reef_role</code>, dispositivos que dejaron de responder, una prueba periódica de calentadores y una vigilancia de relés. Ocho idiomas.</td>
    <td>las cuatro integraciones</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/reefbeatEnergyBackup/main/icon.png" width="64" alt="reefbeatEnergyBackup" /></td>
    <td>⚡<br /><a href="https://github.com/Elwinmage/reefbeatEnergyBackup"><b>reefbeatEnergyBackup</b></a></td>
    <td>Respaldo por batería ante cortes de luz. Un pack 24V LiFePO₄ gobernado por una Raspberry Pi, con degradación progresiva de la velocidad de las bombas según el estado de carga.</td>
    <td>por su cuenta, o junto a ha-reefbeat-component y ha-reef-card</td>
  </tr>
</table>

Todos están documentados juntos en la [página del proyecto ReefTech](https://elwinmage.github.io/reeftank/).

<!-- ecosystem:end -->

---

## Dispositivos compatibles

| Foto | Dispositivo | `type` del modelo | Entidades |
|:---:|---|---|---|
| <img src="../img/devices/wp8621.webp" width="120" alt="VSON WP8621" /> | **Comedero automático WP8621** (variantes N/E/H/F/B/P/A/C) | `8621` | Feed now (button), Last feed time, Battery (%), Firmware, Food shortage (problem), Online, Scheduled feeding (switch), Refresh |
| <img src="../img/devices/wp8615.webp" width="120" alt="VSON WP8615" /> | **Comedero doble WP8615** | `8615` | Feed left / right (buttons), Last feed time left / right, Scheduled feeding left / right (switches), Firmware, Online, Refresh |
| <!-- devices/86132.webp --> | **Rellenador automático Wi-Fi** | `86132` | Pump, probe, water level and timeout warnings, automatic mode, time limit, top-off records and events, Online, Refresh |
|  | **Cualquier otro dispositivo VSON** | *detectado* | Online, Refresh |

El comedero se controla mediante los endpoints `Bley` de la nube. Otras familias se añaden en `custom_components/vson_cloud/devices.py` declarando una nueva `DeviceFamily`; no hace falta ningún cambio en las plataformas.

El WP8615 usa los endpoints `Blyw` y el rellenador los endpoints `Waterflowers`, en solo lectura. Las horas llegan sin zona horaria: se leen en la de Home Assistant, salvo en el WP8615 (hora de China, UTC+8). Detalles del rellenador: [README en inglés](../../README.md#wi-fi-automatic-top-off-86132).

## Cómo funciona

Todo pasa por simples peticiones HTTPS POST a `apis.myvsoncloud.com`, obtenidas por ingeniería inversa de la aplicación Android oficial de VSON:

- las credenciales se cifran con 3DES al iniciar sesión (no hay ningún protocolo de socket propietario);
- el token de sesión se transmite, cifrado de nuevo, en una cabecera de la petición;
- el estado en tiempo real del comedero (batería, falta de comida, firmware) se consulta con `queryBleyHomepage`, y una alimentación manual es `updateBleyFeed`.

Ninguna credencial ni token sale de su instancia de Home Assistant, salvo hacia la nube de VSON.

## Instalación

### Marketplace (recomendado)

> Desde Home Assistant 2026.11, HACS forma parte de Home Assistant como el **Marketplace** (*Configuración → Marketplace*): no hay nada que instalar, y una instalación de HACS existente se migra automáticamente. En un Home Assistant anterior, los mismos pasos funcionan en HACS (*repositorio personalizado*, categoría *Integración*).

1. Vaya a **Configuración → Marketplace**, seleccione **Añadir desde enlace** (arriba a la derecha) e introduzca `Elwinmage/ha-vson-component`.
2. Instale **VSON** (con HACS en un Home Assistant anterior, reinicie después).
3. Añada la integración: [![Open your Home Assistant instance and start setting up a new integration.](https://my.home-assistant.io/badges/config_flow_start.svg)](https://my.home-assistant.io/redirect/config_flow_start/?domain=vson_cloud) o **Configuración → Dispositivos y servicios → Añadir integración → VSON**.

### Manual

Copie `custom_components/vson_cloud` en la carpeta `config/custom_components/` de su Home Assistant y reinicie.

## Configuración

Inicie sesión con el mismo **número de teléfono o correo electrónico** y la misma **contraseña** que usa en la aplicación móvil de VSON. Puede ajustar el intervalo de actualización (10–600 s, 30 s por defecto) en la configuración inicial y después en las opciones de la integración.

## Integración en el ecosistema

Cada entidad publica un atributo de estado `reef_role` estable (por ejemplo `online`, `food_shortage`, `feed`). Es el contrato compartido que usa el ecosistema ReefTech: [ha-reef-card](https://github.com/Elwinmage/ha-reef-card) y los blueprints compartidos descubren las entidades VSON a través de él, sin configuración por integración.

<p align="center"><img src="../img/ha-reef-card.png" width="70%" alt="El comedero VSON WP8621 en ha-reef-card" /></p>
<p align="center"><em>El comedero WP8621 en <a href="https://github.com/Elwinmage/ha-reef-card">ha-reef-card</a>: próxima toma, horario y raciones por franja, y alimentación manual.</em></p>

## FAQ

**¿Es oficial?** No. Es una integración independiente, centrada en la interoperabilidad, construida a partir de la aplicación móvil pública. Use su propia cuenta.

**Mi comedero no se detecta como comedero.** Active el registro de depuración para `custom_components.vson_cloud` y abra una incidencia con el código `type` del dispositivo — se le podrá asociar una nueva `DeviceFamily`.

**¿Funciona sin la nube?** Esta integración habla con la nube de VSON. Si quiere un control totalmente local del WP8621, reflashéelo con ESPHome — una vía aparte, a nivel de hardware, documentada en **[esphome/README.md](../../esphome/README.md)** (solo local, sin nube, conserva el chip original). Los dos enfoques son independientes: use la integración cloud de aquí *o* el firmware ESPHome.

## Desarrollo

```bash
pip install -r requirements.test.txt
pre-commit install
pytest
```

La CI reproduce los hooks de pre-commit: ruff, hassfest, validación HACS, comprobación de traducciones y pytest.
