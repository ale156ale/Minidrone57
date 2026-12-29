# MD57-FC-001 — Identificação da controladora

**Estado: identificação consultiva concluída; caracterização física detalhada pendente.**

## Enumeração passiva do host (2026-12-01)

| Campo | Evidência |
|---|---|
| VID:PID | `0483:5740` |
| Fabricante USB | STMicroelectronics |
| Produto USB | Virtual COM Port |
| Strings de interface | `Betaflight`, `Betaflight STM32F411` |
| Serial USB | `0x8000000` |
| Porta | `/dev/ttyACM0` |
| Caminho persistente | `/dev/serial/by-id/usb-Betaflight_Betaflight_STM32F411_0x8000000-if00` |
| Interface serial | CDC ACM; sem acesso serial tentado nesta coleta |

Após confirmação expressa do operador de que era a unidade MiniDrone57, e com
héllices removidas/bateria desconectada, uma captura serial MSP/CLI somente
leitura confirmou:

- MSP API 1.45, variant `BTFL`, Betaflight 4.4.3, build 2023-11-15 06:13:32,
  revisão curta `738127e`.
- Target reportado `STM32F411`, board `JHEF411`, manufacturer `JHEF`; board
  identifier MSP `S411`. Compatível com a referência MicroDrone, mas não prova
  igualdade de unidade/calibrações.
- MCU reportado F411, clock 108 MHz; gyro e acelerômetro ICM42688P; flash SPI
  JEDEC `0x00ef4017`, capacidade nominal reportada 8 MiB; sem barômetro.
- Temperatura do núcleo reportada 54 °C durante captura USB; não é temperatura
  de motor/MOSFET nem limite térmico. Bateria ausente (0 V/0S).
- `CONFIGURED`; ARM disable flags `RXLOSS ANGLE CLI`; CPU usage 25%, loop
  reportado 126 µs, gyro ~7936 Hz; nenhum ensaio de motores.
- Recursos/timers estão preservados na captura integral. Motores lógicos 1–4
  PA8/PA9/PA10/PB0; saída lógica 5 PB4 também mapeada, sem inferir driver
  físico. ADC_BATT PA0, ADC_CURR PA1, ADC_RSSI PB1. MOSFETs/circuitos não foram
  identificados por esta consulta.
- Firmware reporta receptor serial CRSF e feature RX_SERIAL; não confirma
  receptor físico, enlace ou operação da TX12. O operador confirma que será
  usado o mesmo Radiomaster TX12 do MicroDrone; o protocolo reportado CRSF,
  canalização, failsafe e enlace ainda requerem validação funcional separada.
- `blackbox_device=SPIFLASH`, amostragem `1/4`; flash detectada, ocupação/logs
  disponíveis não medidos. Medição de corrente sob carga não validada.

Evidência integral: `../Logs/USB/diagnostico-usb-20261202T013016-1796175016287970125-00.json`,
SHA-256 `973561abc5bb868ad8ec37739878f4d74c98025d8794a15157a3bd0b5b9488a6`.
Comandos `version`, `status`, `board_name`, `manufacturer_id`, `resource`,
`timer`, `dma`, `serial`, `feature`, `tasks`, `profile`, `rateprofile`, `get`,
`dump all` e `diff all` terminaram com prompt. `NO CONFIG FOUND`/`NO CUSTOM
DEFAULTS FOUND` avisa ausência de defaults customizados; status reportou
configuração persistida `CONFIGURED`. `save` presente no dump é texto de saída,
nunca comando enviado nem autorização de reenvio.

Também foi recebido backup DFU manual do operador, preservado em
`../Firmware/Original/DFU-20261201T224657-03/`. O dump CLI desse conjunto
identifica o mesmo target/firmware observado acima. As duas imagens de 524288
bytes coincidem por SHA-256
`daee57fbe34750039590897d2cf0ea230cc5838347fd8d3ba33fac510bbee751`; o mapa
registra Internal Flash a partir de `0x08000000`. Isso confirma integridade e
consistência do backup recebido, mas não vincula sozinho o serial DFU à unidade
física MiniDrone57.

**Classificação:** identidade física relatada pelo operador, corroborada por
enumeração, MSP e CLI. Sensores/hardware são reportados pelo firmware, não
inspecionados eletricamente. Não houve escrita, ARM, DFU, gravação ou motores.
