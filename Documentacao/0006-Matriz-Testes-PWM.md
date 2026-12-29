# MD57-FC-004 — matriz de ensaios PWM brushed

| Perfil | Frequência candidata | Estado |
|---|---:|---|
| PWM-00 | Baseline original | 480 Hz, `BRUSHED`, captura documentada |
| PWM-01 | 480 Hz | Configurado no baseline; ensaio físico não executado |
| PWM-02 | 2000 Hz | Não executado |
| PWM-03 | 4000 Hz | Não executado |
| PWM-04 | 8000 Hz | Não executado |
| PWM-05 | 16000 Hz | Configurado em FC-004; experimental, ensaio físico não executado |
| PWM-06 | 24000 Hz (opcional) | Não executado |
| PWM-07 | 32000 Hz (opcional) | Não executado |

16000 Hz é uma configuração gravada, não homologação ou recomendação térmica.
Referência Beta65S 4.2.11 não demonstra adequação à JHEF411. Antes de qualquer
teste, identificar motores, MOSFETs, bateria, estágio, limites documentados e
instrumentação. Cada mudança exige autorização, captura/backup e diff.

Para cada etapa supervisionada registrar frequência configurada e medida,
tensão sob carga, corrente, temperatura de cada motor/MOSFET, RPM, empuxo,
vibração/ruído, throttle e condições. Ensaios sem hélices não representam carga;
com hélices, somente em bancada protegida e fixada. Interromper com tendência
térmica/elétrica anormal. Limites numéricos aguardam especificações dos motores,
MOSFETs, bateria e instrumentos reais.
