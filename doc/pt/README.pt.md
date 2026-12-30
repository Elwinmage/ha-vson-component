# VSON 🐟
> Parte do [**ecossistema de projetos ReefTech**](https://elwinmage.github.io/reeftank/pt.html)
>
> <a href="https://elwinmage.github.io/elwintech/pt/"><img src="https://raw.githubusercontent.com/Elwinmage/elwintech/main/assets/icones/ha-house-view-component.webp" height="24" align="absmiddle" alt="ElwinTech" /></a> O ReefTech é o polo de aquário do [**ElwinTech**](https://elwinmage.github.io/elwintech/pt/) — toda a casa no Home Assistant, com a sua vista 3D animada.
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

Controle os seus dispositivos de aquário VSON a partir do Home Assistant através da API cloud da VSON (`apis.myvsoncloud.com`). Os alimentadores WP8621 e WP8615 são suportados e o repositor automático Wi-Fi (tipo `86132`) é monitorizado só em leitura; qualquer outro dispositivo VSON da sua conta é detetado de forma genérica (estado online + atualização manual), e é fácil acrescentar novas famílias.

> **Prefere dispensar a cloud?** O alimentador WP8621 pode, em alternativa, ser reprogramado com um firmware **ESPHome** local — mesma placa, sem troca de chip, sem cloud. Procedimento completo (primeiro flash por UART, depois atualizações sem fios), cablagem e configuração: **[esphome/README.md](../../esphome/README.md)**.

> A interface da integração existe em inglês e em francês: os nomes das entidades são citados aqui em inglês, tal como aparecem.

---

<!-- ecosystem:start -->

## Projetos relacionados

Os projetos ReefTech encaixam-se entre si: as integrações trazem o seu equipamento para o Home Assistant, o cartão mostra-o e comanda-o, e o backup mantém-no a funcionar durante um corte. Cada um funciona também sozinho.

<p align="center"><a href="https://elwinmage.github.io/reeftank/"><img src="https://raw.githubusercontent.com/Elwinmage/reeftank/main/assets/flower/ecosystem-flower.png" width="480" alt="ReefTech project ecosystem" /></a></p>

<table>
  <tr>
    <th width="100px"></th>
    <th>Projeto</th>
    <th>Função</th>
    <th>Funciona com</th>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-reefbeat-component/main/icon.png" width="64" alt="ha-reefbeat-component" /></td>
    <td>🐠<br /><a href="https://github.com/Elwinmage/ha-reefbeat-component"><b>ha-reefbeat-component</b></a></td>
    <td>Aparelhos Red Sea ReefBeat, comandados localmente sem cloud: ReefATO+, ReefControl, ReefControl-Power, ReefDose, ReefLed, ReefMat, ReefRun e ReefWave.<br />blueprint de alertas para modos anómalos, calibrações e bateria fraca. <a href="https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https://raw.githubusercontent.com/Elwinmage/ha-reefbeat-component/refs/heads/main/blueprints/automation/redsea_alerts.en.yaml"><img src="https://my.home-assistant.io/badges/blueprint_import.svg" alt="Open your Home Assistant instance and show the blueprint import dialog with a specific blueprint pre-filled." /></a></td>
    <td>ha-reef-card</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-aquamedic-component/main/icon.png" width="64" alt="ha-aquamedic-component" /></td>
    <td>🌊<br /><a href="https://github.com/Elwinmage/ha-aquamedic-component"><b>ha-aquamedic-component</b></a></td>
    <td>Bombas Aqua Medic através da API cloud Gizwits: bombas de circulação EcoDrift e SmartDrift, bombas DC Runner de retorno e do escumador, bombas doseadoras Reefdoser EVO 1, EVO 3 e EVO 5.</td>
    <td>ha-reef-card</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-vson-component/main/icon.png" width="64" alt="ha-vson-component" /></td>
    <td>🐟<br /><b>ha-vson-component</b><br /><i>(este repositório)</i></td>
    <td>Alimentadores automáticos VSON através da API cloud VSON: o alimentador WP8621 (alimentar, bateria, aviso de pouca comida) e deteção genérica de qualquer outro dispositivo VSON. O WP8621 também pode funcionar totalmente local com ESPHome.</td>
    <td>ha-reef-card</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-reef-maintenance-component/main/icon.png" width="64" alt="ha-reef-maintenance-component" /></td>
    <td>🐙<br /><a href="https://github.com/Elwinmage/ha-reef-maintenance-component"><b>ha-reef-maintenance-component</b></a></td>
    <td>Acompanhamento da limpeza e do desgaste do equipamento que o Home Assistant não consegue interrogar: bombas de circulação, bombas de retorno, escumadores, reatores, tudo o que trata à mão.</td>
    <td>ha-reef-card</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-reef-card/main/icon.png" width="64" alt="ha-reef-card" /></td>
    <td>🪸<br /><a href="https://github.com/Elwinmage/ha-reef-card"><b>ha-reef-card</b></a></td>
    <td>Vista gráfica interativa de cada aparelho no seu painel, e a única forma de editar os programas avançados. Lê as três integrações através do contrato <code>reef_role</code> comum, sem configuração do lado do cartão. Desenha também os fluxos de energia do reefbeatEnergyBackup. O seu cartão de aquário dá vida ao seu aquário com o ha-reeftank-component.</td>
    <td>as quatro integrações, e o ha-reeftank-component para o aquário</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-reeftank-component/main/icon.png" width="64" alt="ha-reeftank-component" /></td>
    <td>🐟<br /><a href="https://github.com/Elwinmage/ha-reeftank-component"><b>ha-reeftank-component</b></a></td>
    <td>Uma imagem viva do seu aquário no painel: a sua foto, iluminada pelas suas lâmpadas reais, com peixes e corais animados, e os seus dispositivos e entidades. Guarda os aquários e a sua fauna, regista as alimentações.</td>
    <td>ha-reef-card</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/reeftank-catalog/main/icon.png" width="64" alt="reeftank-catalog" /></td>
    <td>🐡<br /><a href="https://github.com/Elwinmage/reeftank-catalog"><b>reeftank-catalog</b></a></td>
    <td>Peixes, corais e texturas do cartão de aquário, transferidos e mantidos atualizados pelo ha-reeftank-component.</td>
    <td>ha-reeftank-component</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/reef-colorimeter/main/icon.png" width="64" alt="reef-colorimeter" /></td>
    <td>🧪<br /><a href="https://github.com/Elwinmage/reef-colorimeter"><b>reef-colorimeter</b></a></td>
    <td>Uma câmara impressa em 3D e uma câmara ESP32-S3 que leem no lugar do olho os testes colorimétricos da água (nitrato, nitrito, iodo…), sozinhas ou a partir do Home Assistant. Valores registados no ha-reeftank-component, com a sua tendência e a dose que uma ReefDose ou um Reefdoser EVO em doseamento assistido propõe a partir deles, aplicada depois do seu sim.</td>
    <td>ha-reeftank-component, e ha-reefbeat-component ou ha-aquamedic-component para o doseamento assistido</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/ha-reef-blueprints/main/icon.png" width="64" alt="ha-reef-blueprints" /></td>
    <td>🐬<br /><a href="https://github.com/Elwinmage/ha-reef-blueprints"><b>ha-reef-blueprints</b></a></td>
    <td>Blueprints de automação comuns a todo o ecossistema: manutenções em atraso encontradas pelo contrato <code>reef_role</code>, aparelhos que ficaram inacessíveis, um teste periódico dos aquecedores e uma vigilância dos relés. Oito idiomas.</td>
    <td>as quatro integrações</td>
  </tr>
  <tr>
    <td><img src="https://raw.githubusercontent.com/Elwinmage/reefbeatEnergyBackup/main/icon.png" width="64" alt="reefbeatEnergyBackup" /></td>
    <td>⚡<br /><a href="https://github.com/Elwinmage/reefbeatEnergyBackup"><b>reefbeatEnergyBackup</b></a></td>
    <td>Backup por bateria em caso de corte. Um pack 24V LiFePO₄ comandado por um Raspberry Pi, com degradação progressiva da velocidade das bombas conforme o estado de carga.</td>
    <td>sozinho, ou a par do ha-reefbeat-component e do ha-reef-card</td>
  </tr>
</table>

Estão todos documentados em conjunto na [página do projeto ReefTech](https://elwinmage.github.io/reeftank/).

<!-- ecosystem:end -->

---

## Dispositivos suportados

| Foto | Dispositivo | `type` do modelo | Entidades |
|:---:|---|---|---|
| <img src="../img/devices/wp8621.webp" width="120" alt="VSON WP8621" /> | **Alimentador automático WP8621** (variantes N/E/H/F/B/P/A/C) | `8621` | Feed now (button), Last feed time, Battery (%), Firmware, Food shortage (problem), Online, Scheduled feeding (switch), Refresh |
| <img src="../img/devices/wp8615.webp" width="120" alt="VSON WP8615" /> | **Alimentador duplo WP8615** | `8615` | Feed left / right (buttons), Last feed time left / right, Scheduled feeding left / right (switches), Firmware, Online, Refresh |
| <!-- devices/86132.webp --> | **Repositor automático Wi-Fi** | `86132` | Pump, probe, water level and timeout warnings, automatic mode, time limit, top-off records and events, Online, Refresh |
|  | **Qualquer outro dispositivo VSON** | *detetado* | Online, Refresh |

O alimentador é comandado pelos endpoints `Bley` da cloud. Outras famílias são acrescentadas em `custom_components/vson_cloud/devices.py` declarando uma nova `DeviceFamily`; não é preciso alterar as plataformas.

O WP8615 usa os endpoints `Blyw` e o repositor os endpoints `Waterflowers`, só em leitura. As horas chegam sem fuso horário: são lidas no do Home Assistant, exceto no WP8615 (hora da China, UTC+8). Detalhes do repositor: [README em inglês](../../README.md#wi-fi-automatic-top-off-86132).

## Como funciona

Tudo passa por simples pedidos HTTPS POST a `apis.myvsoncloud.com`, obtidos por engenharia inversa da aplicação Android oficial da VSON:

- as credenciais são cifradas com 3DES no início de sessão (não existe nenhum protocolo de socket proprietário);
- o token de sessão é transportado, cifrado de novo, num cabeçalho do pedido;
- o estado em tempo real do alimentador (bateria, falta de comida, firmware) é lido de `queryBleyHomepage`, e uma alimentação manual é `updateBleyFeed`.

Nenhuma credencial ou token sai da sua instância do Home Assistant, exceto em direção à cloud da VSON.

## Instalação

### Marketplace (recomendado)

> Desde o Home Assistant 2026.11, o HACS faz parte do Home Assistant como **Marketplace** (*Configuração → Marketplace*): nada a instalar, e uma instalação HACS existente é migrada automaticamente. Num Home Assistant mais antigo, os mesmos passos funcionam no HACS (*repositório personalizado*, categoria *Integração*).

1. Vá a **Configuração → Marketplace**, selecione **Adicionar a partir de ligação** (canto superior direito) e introduza `Elwinmage/ha-vson-component`.
2. Instale **VSON** (com o HACS num Home Assistant mais antigo, reinicie a seguir).
3. Adicione a integração: [![Open your Home Assistant instance and start setting up a new integration.](https://my.home-assistant.io/badges/config_flow_start.svg)](https://my.home-assistant.io/redirect/config_flow_start/?domain=vson_cloud) ou **Configuração → Dispositivos & serviços → Adicionar integração → VSON**.

### Manual

Copie `custom_components/vson_cloud` para a pasta `config/custom_components/` do seu Home Assistant e reinicie.

## Configuração

Inicie sessão com o mesmo **número de telefone ou e-mail** e a mesma **palavra-passe** que usa na aplicação móvel da VSON. Pode ajustar o intervalo de atualização (10–600 s, 30 s por omissão) na configuração inicial e depois nas opções da integração.

## Integração no ecossistema

Cada entidade publica um atributo de estado `reef_role` estável (por exemplo `online`, `food_shortage`, `feed`). É o contrato partilhado que o ecossistema ReefTech usa: o [ha-reef-card](https://github.com/Elwinmage/ha-reef-card) e os blueprints partilhados descobrem as entidades VSON através dele, sem configuração por integração.

<p align="center"><img src="../img/ha-reef-card.png" width="70%" alt="O alimentador VSON WP8621 no ha-reef-card" /></p>
<p align="center"><em>O alimentador WP8621 no <a href="https://github.com/Elwinmage/ha-reef-card">ha-reef-card</a>: próxima refeição, horário e porções por período, e alimentação manual.</em></p>

## FAQ

**É oficial?** Não. É uma integração independente, centrada na interoperabilidade, construída a partir da aplicação móvel pública. Use a sua própria conta.

**O meu alimentador não é detetado como alimentador.** Ative o registo de depuração para `custom_components.vson_cloud` e abra um pedido com o código `type` do dispositivo — poderá ser-lhe associada uma nova `DeviceFamily`.

**Funciona sem a cloud?** Esta integração fala com a cloud da VSON. Se quiser um controlo totalmente local do WP8621, reprograme-o com ESPHome — uma via separada, ao nível do hardware, documentada em **[esphome/README.md](../../esphome/README.md)** (apenas local, sem cloud, mantém o chip original). As duas abordagens são independentes: use a integração cloud daqui *ou* o firmware ESPHome.

## Desenvolvimento

```bash
pip install -r requirements.test.txt
pre-commit install
pytest
```

A CI reproduz os hooks de pre-commit: ruff, hassfest, validação HACS, verificação das traduções e pytest.
