# MD57-FPV-003 — matriz de interfaces e decisão de integração

Nenhuma conexão está aprovada. A FC reporta MAX7456/OSD no histórico e a câmera
tem identificação incompleta; isso não prova pads acessíveis ou interface
elétrica compatível.

| Interface necessária | Evidência atual | Estado | Evidência que libera avaliação |
|---|---|---|---|
| Alimentação/retorno da câmera | fios vermelho/preto observados, sem pinout | Pendente | Datasheet e identificação por continuidade/documentação; limite de corrente |
| CVBS da câmera | não medido | Pendente | Manual/modelo e sinal composto confirmado |
| Entrada CAM da FC | MAX7456 reportado no CLI | Pendente | Padout exato da revisão física e continuidade documentada |
| Saída VTX da FC | não identificada | Pendente | Padout/diagrama da revisão e caminho MAX7456 |
| Entrada de vídeo da AIO | não conhecida | Pendente | Documentação do modelo; não interceptar trilha |
| GND de sinal | nenhum pad confirmado | Pendente | Identificação inequívoca da placa/revisão |
| Controle VTX/UART | UART1 lógico livre no dump histórico; pads físicos não confirmados | Pendente | Modelo/protocolo suportado e padout físico |
| RF/antena/canais | coaxial observado, frequência desconhecida | Pendente | Modelo, banda/canais, antena compatível e regras locais |

Critério: primeiro avaliar AIO independente com fonte compatível; OSD integrado
somente se houver entrada/saída CVBS documentadas e identificadas, sem duplicar
drivers. Não conectar à FC ou alimentar até fechar identificação, faixa elétrica,
corrente de pico e pinagem. UART2 CRSF deve permanecer intacta.
