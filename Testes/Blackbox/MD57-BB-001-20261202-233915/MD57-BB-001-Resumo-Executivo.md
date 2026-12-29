# MD57-BB-001 — resumo executivo

**Data da auditoria:** 2026-12-02. Análise exclusivamente offline.

- Blackbox encontrado: `BTFL_BLACKBOX_LOG_MD57_20261202_233026.BBL`; 8.388.608 bytes.
- SHA-256 origem e cópia: `8b651d5294af60c98d61b3f1228324ad737dc21d229f38f5c6c8e1acbd16e4fe` (iguais).
- O decoder oficial Betaflight `blackbox-tools`, commit `49e18cac31e657f9bdb1ecccc32bd401803f66f6`, recuperou cinco registros.
- Durações reportadas pelo decoder: 6,601 s; 3,499 s; 4,524 s; 10,958 s; 269,263 s. Estes são intervalos registrados, não tempo confirmado de voo sustentado.
- Taxa efetiva mediana próxima de 987 Hz (timestamps, cerca de 1,013 ms entre amostras). Os logs têm aproximadamente 75% de iterações ausentes, com lacunas de vários segundos.
- No espectro bruto, registro 4 mostra pico dominante em Roll e Pitch próximo de 83 Hz; registro 5 mostra picos lentos nos eixos Roll/Pitch e Yaw próximo de 304 Hz. Não são evidência suficiente de ressonância: lacunas, amplitudes/transientes e seleção automática do maior pico limitam a interpretação.
- Classificação de voo/capotamento: **indeterminada** sem contexto visual/hardware e diante da perda de dados. Não se associa o registro 1 ao capotamento.
- Hipóteses mais defensáveis: eventos de movimento/transientes nos registros 4 e 5 (**plausível**); ressonância estrutural (**inconclusiva**); instabilidade de PID/TPA (**inconclusiva**). Corrente não homologada não é usada como medição.
- **Recomendação:** não aplicar tuning com base neste conjunto. Primeiro obter log sem lacunas relevantes e registro sincronizado de uma subida controlada. Manter PWM 16 kHz e perfil MD57STB; variar um único parâmetro somente após validação humana.
- Nenhuma conexão, CLI, armamento, motor, firmware ou configuração da controladora foi acionada/alterada.

Detalhes e limitações em `MD57-BB-001-Relatorio-Tecnico.md`.
