# MD57-BB-001 — proposta de tuning (não aplicada)

**Recomendação atual: não mudar PID/TPA/filtros** com base no Blackbox analisado. Os dados têm ~75% das iterações esperadas ausentes e não estabelecem condição de subida nem causalidade. Preservar MD57STB como baseline, PWM 16000 Hz. Nenhum comando abaixo foi executado.

| Experimento futuro | Evidência | Original → candidato | Benefício/risco |
|---|---|---|---|
| P Roll/Pitch | Inconclusiva neste dataset | 40/42 → hipotético 36/38 | Pode reduzir resposta oscilatória se P excessivo; resposta mais lenta/menos firme |
| D Min/TPA | Inconclusiva; não há comparação equivalente validada | manter Dmin 22/25 e TPA D 65 @1350 inicialmente | Reduzir TPA pode reter amortecimento em throttle alto, mas aumenta atividade/aquecimento; monitoramento térmico instrumental necessário |
| Dynamic Notch | Inconclusiva; pico isolado ~83 Hz não sustenta alteração | Count 1, Q 500, 100–600 Hz: manter | Segundo notch/faixa mais ampla pode adicionar atraso/ruído; não justificado |
| Anti-gravity/Throttle Boost | Sem segmentação confiável de transientes | manter valores atuais | Alterar só com capturas contínuas, separando transiente e oscilação persistente |
| Filtros gyro/D-term | Não mensurável causalmente | manter | Alteração indiscriminada pode aumentar ruído ou latência |

Qualquer ensaio exige aprovação humana específica, inspeção de hélices/motores/chassi, hélices removidas em teste de bancada, condições seguras, captura íntegra, comparação de um parâmetro por vez e verificação térmica. Interromper diante de comportamento anormal; não há limite térmico inferido neste relatório. A proposta hipotética P=36/38 não é recomendação de aplicação antes de uma nova análise.

Comandos CLI de aplicação/reversão são deliberadamente omitidos: não foi identificada nem verificada a identidade física atual, o perfil disponível nem a configuração atual da FC. Antes de qualquer futuro comando, validar a identidade e salvar a configuração vigente conforme as regras do projeto.
