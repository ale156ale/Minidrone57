# MD57-BB-002 — proposta de tuning

## Recomendação atual: não alterar

Os dados BB-002 mostram componente repetida na banda 280–350 Hz dependente do nível de comando, mas não identificam se a causa é motor/estrutura, controle ou movimento comandado. Não fundamentam mudança isolada de P, D, TPA, anti-gravity, throttle boost ou filtros. Manter MD57STB e PWM 16 kHz como referência; sem comandos CLI propostos/aplicados.

O pico estreito ~304 Hz e energia em ~280–350 Hz merecem monitoramento em novas análises, mas não justificam adicionar/alterar notch sem confirmar frequência/causa com medições independentes. Redução de P 40/42 para 36/38 permanece não aprovada e não recomendada como primeiro ajuste. Alterações de D/TPA podem aumentar atividade do motor e aquecimento; não há dados térmicos que autorizem inferir limites.

Se tuning for avaliado posteriormente, exigir aprovação humana específica, configuração atual salva e perfil experimental preservado; alterar um parâmetro por vez, manter PWM constante, medir temperatura conforme instrumentação real e comparar segmentos equivalentes. Critério de aprovação/interrupção deverá ser definido antes do ensaio, não inferido retrospectivamente deste log.
