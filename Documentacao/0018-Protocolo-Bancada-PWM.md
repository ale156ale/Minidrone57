# MD57-FC-004 — protocolo futuro de bancada e PWM

**Bloqueado:** identificação completa de motores/estágio, limites documentados,
bancada/instrumentos aprovados e autorização de ensaio ainda não disponíveis.

PWM 16000 Hz está gravado; adequação térmica desconhecida. Não testar com hélices
na mão, sem fixação/proteção, nem automaticamente. Estados candidatos estão em
`0006-Matriz-Testes-PWM.md`.

Antes de plano separado: identificar motores, MOSFETs/driver, bateria e revisão;
reunir datasheets; definir limites apenas com dados reais; confirmar contenção,
instrumentos, critério de interrupção e responsável presente. Preservar dump,
manifestos e reversão. Uma frequência por ensaio, com autorização específica.

| Frequência | configuração | tensão/corrente | temperaturas | RPM/empuxo | vibração/ruído | duração |
|---:|---|---|---|---|---|---|
| 16000 Hz | Gravada | Não medidos | Não medidas | Não medidos | Não avaliado | Sem ensaio |

Ensaios sem hélices não representam carga. Interromper perante ruído, vibração,
assimetria, queda de tensão, corrente/temperatura anormais, odor ou fumaça.
