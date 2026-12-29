# MD57-FC-004 — Rate profiles

Betaflight 4.4.3 expõe quatro rate profiles (0–3). `rates_type` oferece
Betaflight, RaceFlight, KISS, Actual e Quick; o tipo original é `BETAFLIGHT` no
índice 0 e `ACTUAL` nos índices 1–3.

`ACTUAL` foi verificado no código Betaflight 4.4.3 (`fc/rc.c`): sensibilidade
central em graus/s = `rc_rate × 10`; máximo de eixo = `srate × 10`. Assim, no
profile 1, valores 15/30 dão centro 150 °/s e máximo 300 °/s para roll/pitch;
17/35 dão 170 °/s central e 350 °/s máximo para yaw. Expo 30 é parâmetro de
curva, não unidade de velocidade. Faixas do source: RC rate 1–200 para Actual,
srate 0–200, expo 0–100; throttle limit 25–100 e tipo Off/Scale/Clip.

| Índice | Nome | Conteúdo |
|---|---|---|
| 0 | original preservado | Betaflight rates e valores originais; sem edição |
| 1 | `INDOOR` | Actual 300/300/350 °/s máximo, expo 30; throttle OFF/100% |
| 2 | `NORMAL` | Valores numéricos pré-existentes mantidos; throttle sem limitação |
| 3 | `ECONOMIA` | Valores numéricos pré-existentes mantidos; throttle SCALE 85%, experimental |

Rate profile 1 selecionado e verificado pós-save. O limite de 85% está somente
no índice 3 e não representa garantia de empuxo ou proteção térmica. A resposta
dos sticks permanece pendente de validação com rádio.
