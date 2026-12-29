# MD57-FC-004 — Configuração operacional

> **Atualização:** o restante deste relatório descreve o estado e propostas da
> fase FC-002 e foi mantido como histórico. Foi supersedido pela aplicação e
> verificação FC-004 documentada em `0015-Estado-FC-004.md`. Não usar os valores
> propostos abaixo como estado atual.

**Estado na fase FC-002:** diagnóstico pré-configuração capturado; backup textual e
cópia Linux/Windows verificados.  
**Autorização de escrita:** condicionada à confirmação explícita do operador no
momento da execução do script; nenhuma escrita foi executada por este relatório.  
**Segurança atual confirmada pelo operador:** FC MiniDrone57 conectada, hélices
removidas, bateria desconectada, alimentação USB.  
**Ainda não homologado:** montagem, rádio, motores, sensores analógicos, OSD em
vídeo e voo.

## Identidade e baseline pré-alteração

- Host `<host>`, Debian 13; VID:PID `0483:5740`, serial USB `0x8000000`,
  porta `/dev/serial/by-id/usb-Betaflight_Betaflight_STM32F411_0x8000000-if00`.
- MSP 1.45, Betaflight 4.4.3 (`738127e`), target `JHEF411`/manufacturer `JHEF`,
  STM32F411, ICM42688P, MAX7456 e flash SPI JEDEC `0x00ef4017` nominal 8 MiB.
- `mcu_id` da captura atual `004600663431500e20393556` coincide com o ID
  registrado no dump CLI incluído no backup DFU manual. Isso corrobora que o
  backup e a FC conectada são a mesma unidade, além da confirmação física do
  operador.
- `status` reporta `CONFIGURED`, `RXLOSS`, 0S/bateria ausente, taxa de gyro
  ~7936 Hz e ciclo de 126 µs. O `RXLOSS` impede afirmar enlace CRSF ativo.
- Configuração reporta `QUADX`, `BRUSHED`, PWM 480 Hz, `pid_process_denom=2`,
  CRSF na configuração serial, Blackbox `SPIFLASH` a `1/4` e ADC para tensão/
  corrente. A existência física/calibração do sensor de corrente não foi
  verificada. A tensão não foi calibrada com multímetro.
- Captura integral: `Logs/USB/diagnostico-usb-20261202T023433-1796178873278301516-00.json`,
  SHA-256 `0e0a6e7029fa0e6779bd4df9aa6d24ab87bc0d791f3396e30f98a1b81bf383ec`.
- `dump all`, `diff all` e `get` extraídos para
  `Configuracoes/Original/20261202T023433Z-PreConfiguracao/`. Dump SHA-256
  `151feac0677f0fda2c5f09080557fe3e5dbe3a947e9f0f5a1d1f98f17f8e98ce`.
  Cópias Linux e Windows passaram em
  `Manifestos/MD57-PreAlteracao-20261202T023433Z.sha256`.
- Uma consulta posterior ficou incompleta antes de entrar no CLI; a tentativa
  manual `flash_info` recebeu `UNKNOWN COMMAND`. As evidências brutas foram
  preservadas em `Logs/USB/`; não se infere ocupação da flash dessas tentativas.

## Propostas históricas FC-002 (supersedidas)

- Nenhuma escrita foi executada nesta etapa. Não gravar firmware,
  receiver/ExpressLRS, resource, timer, DMA, mixer,
  orientação, ADC, calibração, failsafe, modos ou filtros sem evidência.
- Manter PWM 480 Hz. A documentação MicroDrone descreve 2000 Hz como etapa de
  ensaio ainda não realizada, sem medição elétrica/termal reprodutível. Portanto
  não há evidência suficiente para aplicar 2000 Hz a hélices de 57 mm. Script de
  reversão explicita 480 Hz.
- Manter `pid_process_denom=2`; com gyro ~7936 Hz, o PID já opera perto de
  3968 Hz (~4 kHz).
- PID profile 1: PIDs/filtros originais; só nome e `level_limit=30` diferem.
  Profile 2: nome `MD57EXP`, sem alterações numéricas até haver logs/ensaios.
- Rate profile 1: `ACTUAL`, velocidades máximas aproximadas 300/300/350 °/s,
  expo 30 e `SCALE` 85% experimental. Rate profiles 2 e 3 mantêm valores
  numéricos; nomes são `NORMAL`/`EXPERIM`. A limitação de throttle não é
  proteção térmica nem deve ser usada antes de validar autoridade de controle.
- Blackbox SPI flash e taxa `1/4` já estavam habilitadas; campos de PID, RC,
  setpoint, bateria, gyro e motores estavam ativos. Não executar erase.
  Capacidade nominal do chip é 8 MiB; ocupação disponível/duração de gravação
  não foram determinadas.
- Bateria LiPo 1S informada. Max 4,30 V, warning 3,50 V e min 3,30 V já
  correspondiam ao pedido; mantidos. `vbat_scale=110` permanece sem calibração.
- Telemetria CRSF de tensão/corrente consta habilitada por configuração; o
  enlace não está validado (`RXLOSS`) e corrente/consumo não são declarados
  medidos. Sensor de corrente ocultado no OSD até comprovação física.
- OSD MAX7456 detectado e feature OSD ativa; layout preparado para nome, bateria,
  modo, throttle, RSSI/LQ e timers. Corrente fica oculta. Vídeo/layout ainda não
  validados em tela.
- Modos ARM/ANGLE e AUX permanecem como estavam; nenhum canal foi arbitrado.
  Failsafe `DROP` e atrasos originais preservados.

## Histórico de gravação FC-002

Arquivos de aplicação e reversão estão em
`Configuracoes/Aplicacao/MD57-FC-002-aplicacao.cli` e
`Configuracoes/Reversao/MD57-FC-002-reversao-imediata.cli`. A ferramenta
`Scripts/md57_aplicar_operacional.py` exige VID/PID/serial, confirmações
explícitas, firmware/target, MCU ID e igualdade do dump prévio antes de enviar
qualquer escrita. O único comando de persistência é `save`; não contém ARM,
motor, defaults, firmware ou DFU.

Esse bloco documenta somente o fluxo planejado na fase FC-002. A fase FC-004
usou baseline verificada, transação guardada e captura pós-save; resultado e
hashes estão em `0015-Estado-FC-004.md`. Estado atual: PWM 16000 Hz experimental,
profiles PID/rate 1/1 ativos, telemetry habilitada e Blackbox mantida em
SPIFLASH/1/4/NORMAL. Nenhum teste físico ou voo foi executado.
