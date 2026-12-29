# MD57-BASELINE-001 — proposta de configuração inicial

**Estado: baseline documental estabelecida; nenhuma configuração foi aplicada.**

FC idêntica em hardware à do MicroDrone, conforme confirmação do operador;
captura MSP/CLI própria confirmou Betaflight 4.4.3/API 1.45 JHEF411/JHEF,
STM32F411. Dump original completo em
`Configuracoes/Original/20261202T013012Z/dump-all-original.txt`.

Proposta MD57-BASELINE-001: preservar firmware e configuração original
MiniDrone57, usando instrumentação e metodologia MicroDrone como referência.
Os motores brushed 716/717 são idênticos entre os projetos (confirmação do
operador); a diferença propulsiva é hélice 30 mm no MicroDrone versus 57 mm no
MiniDrone57. O chassi foi redimensionado para evitar colisões. A diferença de
carga/inércia e os valores persistidos impedem cópia automática de tuning.
Não há comandos CLI de escrita nesta baseline documental.

Inventário consultivo: mixer QUADX; `motor_pwm_protocol=BRUSHED`,
`motor_pwm_rate=480`, `min_throttle=1070`, `max_throttle=2000`,
`motor_output_limit=100`; PID profile 0 e rate profile 0 observados; quatro
profiles de cada classe no dump; `serialrx_provider=CRSF`;
`blackbox_device=SPIFLASH`, sample rate `1/4`; `vbat_scale=110`,
`vbat_min_cell_voltage=330`, warning 350, battery/current meter ADC. Status USB
reportou bateria ausente; corrente sob carga não validada. São valores
capturados, não recomendações nem calibração certificada.

Rádio: será usado o mesmo RadioMaster TX12 do MicroDrone (confirmação do
operador). `serialrx_provider=CRSF` consta na configuração, mas receiver físico,
mapa de canais, ARM/modes, failsafe e link não foram testados; nenhum ajuste de
rádio será proposto até inspeção funcional supervisionada.

Organização de perfis indicada pelo operador, não aplicada:

- Profile 0: referência conservadora do MicroDrone após comparação
  parâmetro a parâmetro; calibrações não transferíveis.
- Profile 1: referência comercial compatível; nenhum candidato classe A nem
  PID comercial publicado foi localizado, então manter reservado.
- Profile 2: ensaio de estabilidade/eficiência após baseline físico e
  instrumentação; profile 3 permanece reserva.
- `motor_pwm_rate` é global, não representa profiles PID. Frequências futuras
  serão arquivos CLI distintos e versionados.

Toda proposta futura listará valor atual/novo, origem, compatibilidade, risco,
justificativa e reversão. Nenhuma escrita, ARM ou teste de motor foi executado.
