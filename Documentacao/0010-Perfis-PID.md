# MD57-FC-004 — Perfis PID

Betaflight 4.4.3 contém quatro profiles PID (índices 0–3). A captura prévia
mostra que os perfis 0–3 têm valores P/I/D/feedforward equivalentes. Dados de
faixa consultados em `Upstream/Betaflight-4.4.3/src/main/cli/settings.c`:
ganhos P/I/D `0–250`, feedforward `0–1000`, `level_limit` `10–90`; nomes de
profile limitados a 8 caracteres.

| Índice | Rótulo | Alterações numéricas autorizadas | Estado |
|---|---|---|---|
| 0 | ORIGINAL (valores originais) | Nenhuma; preservado integralmente | Referência pré-alteração |
| 1 | `MD57STB` | Roll P/I/D/F 40/80/30/80; pitch 42/84/34/85; yaw 45/80/0/80; D-min 22/25; `level_limit=30` | Gravado, não validado em voo |
| 2 | `MD57REF` | Ganhos originais mantidos | Gravado; referência |
| 3 | `MD57EXP` | Roll 45/80/35/100; pitch 47/84/40/105; yaw 45/80/0/100; D-min 26/30; `level_limit=35` | Gravado; experimental |

Não existem medições Blackbox do MiniDrone57 nem chassi montado. Logo não há
base para reduzir/aumentar PIDs, feedforward, D-term ou anti-gravity com
justificativa experimental. Profile 1 selecionado ao final da sequência
solicitada; profile 0 continua disponível para retorno.

Não executar ARM, motores ou voo automaticamente. Após montagem, validar
primeiro em bancada apropriada e sob supervisão, com hélices removidas para
ensaios de motor.

## Adendo 02 — referências comerciais (proveniência limitada)

O usuário solicitou a nomenclatura Profile 0 `ORIGINAL`, Profile 1
`MD57STB`, Profile 2 `COMERCIAL` e Profile 3 `MD57EXP`, com seleção final
Profile 1 / Rate Profile 1 `INDOOR`. Profile 2 poderá ser renomeado para
`COMERCIAL`, mas seus ganhos devem permanecer iguais aos originais enquanto
não houver fonte de tuning comparável. O rótulo não indica que os valores
vieram de uma aeronave comercial.

Os arquivos oficiais Beta65S Betaflight 4.2.11 preservados em
`Pesquisa/ReferenciasComerciais/` só fornecem, entre os itens comparados,
protocolo `BRUSHED` e PWM 16000 Hz. Não fornecem PID, D-min, feedforward,
anti-gravity, I-term Relax, TPA, filtros, loop PID, rates/expo, limites de
inclinação ou potência. Portanto, não há adaptação comercial tecnicamente
demonstrada; preserve os valores numéricos de todos os perfis. O PWM 2000 Hz
continua sendo experimental, não uma adaptação de 16000 Hz nem valor
homologado.

Estado em 2026-12-02: FC-004 gravada e verificada após reboot. A execução
aplicou a lista numérica autorizada descrita na tabela acima; nenhuma alteração
posterior ou ensaio foi feito. A referência comercial não é origem dos ganhos.
