# Reprodução BB-002

- Script: `Scripts/analise_bb002.py`
- Entrada: cinco CSVs oficiais decodificados da sessão `MD57-BB-001-20261202-233915/Decodificados/`.
- Decoder/header previamente auditado: Betaflight 4.4.3, I interval 128, P interval 4.
- Frequência estimada por timestamp; expected sample count por duração × cadência real, coerente com PID ~4 kHz e divisor 1/4.
- Gaps: `dt > 1,5 × mediana(dt)`; não houve nenhum nos logs.
- Espectro: Welch, janelas 2 s, overlap 50%; interpolação linear somente dentro de segmentos contínuos.
- Segmentação: média móvel 100 ms da média de quatro saídas motor; limiar “elevado” é P90 ativo por log; episódios menores que 200 ms não listados. Limiares são operacionais, não físicos.
- Dez janelas: registro 05, após 15 s, RC throttle médio >1350, mixer médio >1400, duração fixa 1 s; prioridade baseada em RMS gyro / RMS de comando Roll/Pitch. Não constituem duração detectada de oscilação.
- Campos gyro/setpoint/P/D preservados conforme CSV oficial; yaw D não existe no registro 05.
- Corrente não utilizada. Altitude, RPM, empuxo e trajetória não inferidos.
