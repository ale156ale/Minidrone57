# MD57-FC-004 — Failsafe e modos

## Failsafe

Captura prévia: `failsafe_procedure=DROP`, `failsafe_delay=15`,
`failsafe_off_delay=10`, `failsafe_throttle=1000`, switch mode `STAGE1`.
Valores foram preservados. Não há GPS nem configuração de GPS Rescue a aplicar.
Não realizar perda de enlace com hélices instaladas.

## Modos

Dump prévio possui slots AUX sem intervalos funcionais (900–900) e não autoriza
deduzir a posição física dos interruptores TX12. `RXLOSS` estava ativo na sessão.
Por isso ARM, ANGLE, AIRMODE, PREARM e BEEPER não foram remapeados nem habilitados
em canais arbitrários; configuração original preservada e nenhum ARM foi
comandado.

### Validação posterior pelo operador

Com hélices removidas e motores sem alimentação:

1. Ligar TX12 e confirmar receiver/link CRSF e canais em Receiver tab.
2. Operar cada interruptor individualmente e registrar canal AUX e faixa real.
3. Só então propor intervalos ARM/ANGLE/ACRO/AIRMODE/BEEPER/PREARM, mantendo
   ARM desativado durante ajuste.
4. Testar failsafe em ambiente controlado, sem hélices; nunca presumir DROP
   validado apenas porque consta no CLI.

Nenhum ensaio RF foi realizado nesta sessão.

## Estado pós FC-004

Captura pós-save ainda reporta `failsafe_procedure=DROP`; isso é apenas o
parâmetro configurado. A captura não comprova identidade ExpressLRS do receptor,
binding, enlace, telemetria ou ação failsafe observada. Não remapear AUX/ARM e
não testar perda de enlace com hélices instaladas.
