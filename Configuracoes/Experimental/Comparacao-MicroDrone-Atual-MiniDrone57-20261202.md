# Comparação CLI Betaflight — MicroDrone-latest-capture-2026-12-01 × MiniDrone57-2026-12-02

> Comparação textual offline. Diferenças não são recomendações nem autorização para importar configuração. Verificar firmware, hardware, calibração e semântica de cada parâmetro.

| Parâmetro/comando | MicroDrone-latest-capture-2026-12-01 | MiniDrone57-2026-12-02 |
|---|---|---|
| `global.aux.aux 0 0 0 900 900 0 0` | — | aux 0 0 0 900 900 0 0 |
| `global.aux.aux 0 0 1 1300 1700 0 0` | aux 0 0 1 1300 1700 0 0 | — |
| `global.aux.aux 1 0 0 900 900 0 0` | — | aux 1 0 0 900 900 0 0 |
| `global.aux.aux 1 1 2 1300 1700 0 0` | aux 1 1 2 1300 1700 0 0 | — |
| `global.aux.aux 2 0 0 900 900 0 0` | — | aux 2 0 0 900 900 0 0 |
| `global.aux.aux 2 2 2 1700 2100 0 0` | aux 2 2 2 1700 2100 0 0 | — |
| `global.aux.aux 3 0 0 900 900 0 0` | — | aux 3 0 0 900 900 0 0 |
| `global.aux.aux 3 13 0 1700 2100 0 0` | aux 3 13 0 1700 2100 0 0 | — |
| `global.feature.feature LED_STRIP` | — | feature LED_STRIP |
| `global.feature.feature MOTOR_STOP` | feature MOTOR_STOP | — |
| `global.feature.feature OSD` | — | feature OSD |
| `global.set.acc_calibration` | -52,7,-11,1 | 57,-39,-4139,1 |
| `global.set.ibata_scale` | 3688 | 170 |
| `global.set.rc_smoothing_auto_factor` | 120 | 30 |
| `global.set.rc_smoothing_auto_factor_throttle` | 25 | 30 |
| `global.set.report_cell_voltage` | ON | OFF |
| `profile 0.set.feedforward_averaging` | 2_POINT | OFF |
| `profile 0.set.feedforward_boost` | 18 | 15 |
| `profile 0.set.feedforward_smooth_factor` | 65 | 25 |
| `profile 0.set.i_pitch` | 67 | 84 |
| `profile 0.set.i_roll` | 63 | 80 |
| `profile 0.set.i_yaw` | 63 | 80 |
| `profile 0.set.p_pitch` | 37 | 47 |
| `profile 0.set.p_roll` | 35 | 45 |
| `profile 0.set.p_yaw` | 35 | 45 |
| `profile 0.set.simplified_pi_gain` | 80 | 100 |
| `rateprofile 0.set.pitch_rc_rate` | 2 | 100 |
| `rateprofile 0.set.pitch_srate` | 50 | 70 |
| `rateprofile 0.set.rates_type` | ACTUAL | BETAFLIGHT |
| `rateprofile 0.set.roll_rc_rate` | 2 | 100 |
| `rateprofile 0.set.roll_srate` | 50 | 70 |
| `rateprofile 0.set.yaw_rc_rate` | 2 | 100 |
| `rateprofile 0.set.yaw_srate` | 50 | 70 |

Parâmetros/comandos divergentes ou ausentes: 33.
Chaves reconhecidas: 1218 / 1219.
