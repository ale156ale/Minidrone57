# MD57-FC-004 — validação do TX12 e CRSF

**Estado:** procedimento; nenhuma validação RF executada.

`serialrx_provider=CRSF` e telemetria habilitada são configurações verificadas.
Não identificam receptor, ExpressLRS, versão, binding, enlace, failsafe ou
compatibilidade efetiva com o TX12.

## Preparação segura

1. Remover hélices; manter bateria desconectada durante inspeção.
2. Fotografar modelo/versão do TX12 e módulo RF. Não atualizar EdgeTX, módulo
   RF ou receptor; binding requer decisão/autorização separada.
3. Registrar literalmente protocolo, banda, região e firmware informados pelo
   rádio; não presumir ExpressLRS ou frequência pela aparência da FC.
4. Com motores sem alimentação, observar Receiver tab, canais, centros/extremos,
   `RXLOSS`, LQ e telemetria. Manter ARM desativado.
5. Mover um controle/interruptor por vez; registrar AUX, valores e posição.
6. Não considerar corrente/mAh válidos sem sensor confirmado e calibração.
7. Teste de perda de enlace exige procedimento supervisionado separado, hélices
   removidas e plano de recuperação.

| Data/hora | TX12/módulo/firmware | receptor identificado | canais/AUX | LQ/telemetria | resultado |
|---|---|---|---|---|---|
| Pendente | Pendente | Não | Não medidos | Não medidos | Não executado |

Parar se receptor/protocolo não puder ser identificado, houver `RXLOSS`
persistente ou comportamento inesperado.
