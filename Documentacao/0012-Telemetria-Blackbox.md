# MD57-FC-004 — Telemetria, OSD e Blackbox

## Captura prévia

- Estado reportado: MAX7456 30×13 detectado; feature OSD habilitada; beeper
  atribuído ao recurso `C14`.
- Blackbox configurado em flash SPI `SPIFLASH`, amostragem `1/4` do PID;
  `blackbox_disable_pids`, `rc`, `setpoint`, `bat`, `gyro`, `motors` e campos
  relacionados observados `OFF` (campos registrados).
- JEDEC `0x00ef4017`, 8 MiB nominal reportado pelo firmware. Nenhum erase foi
  enviado. A consulta de ocupação/duração estimada não foi concluída; não há
  log de voo MD57 para calcular taxa real. Preservar logs existentes.
- Monitor de tensão/corrente está configurado como ADC e pinos ADC_BATT/ADC_CURR
  estão mapeados. Corrente física e calibração não foram confirmadas. Estado USB
  sem bateria informa 0S; não é leitura de uma LiPo conectada.
- Telemetria CRSF de tensão/corrente está habilitada por configuração, mas
  `RXLOSS` foi reportado e a disponibilidade no TX12 não foi validada.

## Estado pós FC-004 — 2026-12-02

Captura pós-save confirma `feature TELEMETRY`, CRSF preservado em UART2,
Blackbox `SPIFLASH` / `1/4` / `NORMAL`, `failsafe_procedure=DROP` e profiles
1/1 ativos. Isso confirma configuração persistida, não enlace RF, telemetria
visível no TX12, calibração elétrica, espaço livre, gravação ou ensaio de voo.
Não foi apagada memória Blackbox nem acionado motor.

## Propostas históricas do CLI MD57-FC-002

Manter Blackbox/flash/taxa/campos já existentes, sem escrever parâmetros nem
apagar conteúdo. Nome de modelo `MD57` e posições OSD de bateria, flight mode,
throttle, RSSI e link quality são preparados. Corrente OSD é ocultada enquanto
não houver confirmação de sensor e calibração. Layout depende de teste de vídeo.

Não declarar amperagem, mAh consumidos, telemetria de enlace ou espaço livre
como medidos. Extração Blackbox deverá ocorrer após montagem, preservando mídia
original e calculando hashes antes de análise.
