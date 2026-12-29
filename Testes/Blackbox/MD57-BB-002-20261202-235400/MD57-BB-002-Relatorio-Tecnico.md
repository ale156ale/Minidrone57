# MD57-BB-002 — relatório técnico

## Escopo, origem e reprodução

Análise somente offline. Reutilizadas as cinco séries CSV oficiais decodificadas em MD57-BB-001; nenhuma operação com controladora. Nova sessão independente para preservar a anterior. Firmware identificado no cabeçalho já auditado: Betaflight 4.4.3, target JHEF411; I interval 128, P interval 4; taxa PID histórica ~4 kHz. Script: `Scripts/analise_bb002.py`, execução com Python 3, NumPy, SciPy e Matplotlib. Nenhuma configuração ou dependência global modificada.

## 1. Amostragem e integridade temporal

Estimativa esperada: duração timestamp × frequência amostral (equivalente a ~4 kHz PID / amostragem 1/4), arredondada para os extremos. No log 05: 265.899 recuperadas frente a ~265.891 esperadas (~100,003%). A diferença de poucos pontos vem do arredondamento/extremos. Para os cinco logs, contagens também ficam aproximadamente na expectativa 1/4.

| Log | Amostras recuperadas | Esperadas pela cadência timestamp | fs (Hz) | dt P50/P95/P99/P99,9 (ms) | Máximo (ms) | Intervalos >1,5× mediana |
|---|---:|---:|---:|---|---:|---:|
| 01 | 6.521 | 6.503 | 987,17 | 1,013 / 1,015 / 1,020 / 1,028 | 1,028 | 0 |
| 02 | 3.457 | 3.457 | 987,17 | 1,013 / 1,015 / 1,020 / 1,028 | 1,031 | 0 |
| 03 | 4.469 | 4.454 | 987,17 | 1,013 / 1,015 / 1,020 / 1,028 | 1,028 | 0 |
| 04 | 10.825 | 10.819 | 988,14 | 1,012 / 1,015 / 1,020 / 1,028 | 1,029 | 0 |
| 05 | 265.899 | 265.891 | 987,17 | 1,013 / 1,015 / 1,020 / 1,028 | 1,033 | 0 |

O campo `loopIteration` tem saltos esparsos maiores que quatro sem intervalo correspondente nos timestamps (log 05: 8.309 saltos >4). Como cadência temporal e quantidade de frames concordam com 1/4, esses saltos não foram convertidos em amostras perdidas. São uma anomalia semântica do contador/campo decodificado a investigar, não evidência de lacuna no fluxo Blackbox. Nenhuma interpolação atravessou uma lacuna real; os segmentos PSD/STFT foram calculados em trechos contíguos. Frequência máxima analisável fica abaixo de Nyquist ~493,6 Hz.

## 2. Throttle e segmentação de potência

Valores do log 05: `rcCommand[3]` varia 1000–1508; `setpoint[3]` 0–509 e acompanha aproximadamente o comando deslocado por 1000. Portanto 1000 é baixo, não alto. Os quatro canais `motor[n]` foram resumidos em média, mínimo e máximo; são comandos do mixer (escala raw), não RPM nem empuxo. Para reduzir falsos eventos, média dos motores suavizada em 100 ms; transição exige derivada >80 unidades/s ou <−80, estados inferiores a 150 ms absorvidos no vizinho e só episódios ≥200 ms reportados. “Elevada sustentada” usa limiar relativo ao percentil 90 da média de motor ativa no próprio log (~1468), não limite físico universal. Classes são segmentação operacional de comando.

Registro 05: quatro intervalos classificados como aumento de comando, 20 como potência elevada sustentada após fusão/filtragem temporal, um trecho de redução. Exemplos de elevada sustentada: 116,61–118,01 s (média motor 1472,7); 148,67–150,07 s (1487,4); 193,12–195,29 s (1484,7); 200,95–203,09 s (1495,0). Segmentos exatos estão em `MD57-BB-002-Eventos-Potencia.csv`. A classificação não separa potência necessária para hover de aceleração vertical e não prova voo.

## 3. Espectro segmentado

PSD Welch em janelas de 2 s, sobreposição 50%, taxa derivada de timestamp. Uma interpolação linear uniformiza somente o jitter de ~1 ms dentro dos trechos contíguos; nenhum gap real foi preenchido. Energia integrada nas bandas solicitadas (1–20, 20–60, 60–100, 100–200, 200–280, 280–350, 350–450 Hz) e normalizada pela energia 1–450 Hz. A classificação de potência dos segmentos PSD usa média de motor: parado ≤1020; baixa <1350; intermediária <P90; elevada ≥P90. Gráficos STFT deixam lacunas em branco.

No registro 05, Yaw tem fração média de energia ~0,94 em 280–350 Hz nas janelas intermediárias e ~0,93 nas elevadas; picos locais medianos ~310 Hz e ~313 Hz, respectivamente. Roll/Pitch também exibem picos da banda perto de 320 Hz em intermediário/elevado; no baixo, centros ficam perto de 286–298 Hz. A banda 60–100 Hz tem picos medianos em torno de 66–76 Hz, sem reprodução clara de 83 Hz como máximo. Portanto o ~304 Hz reportado na análise anterior é reforçado como componente real no Yaw, mas a frequência desloca-se com o nível de comando e aparece nos demais eixos. É compatível com fonte rotativa/mecânica e acoplamento estrutural, não diagnóstico exclusivo.

O log 04 mostrou pico pontual próximo de 83 Hz em Roll e Pitch no espectro integral anterior; no 05 há energia em 60–100 Hz, mas máximo local típico em ~70–76 Hz. Não se afirma que 83 Hz seja uma ressonância fixa. Faixa 350–450 Hz é observável em princípio, mas perto de Nyquist; aliasing/filtros já aplicados limitam qualquer interpretação acima de 450 Hz. `gyroADC` é o campo fornecido pelo firmware/decoder; o Blackbox não demonstra neste relatório se amostra corresponde a gyro não filtrado.

## 4. Dez janelas candidatas e causalidade

Foram selecionadas dez janelas contíguas de 1 s do log 05, depois de 15 s, com throttle comandado >1350 e média de motor >1400, priorizando gyro RMS relativo ao movimento RC. São **janelas comparáveis para auditoria**, não duração detectada de oscilação. Cada CSV em `Series/` contém o sinal completo de cada janela para análise independente. Tabela consolidada contém gyro RMS, diferença setpoint–gyro (campo raw, sem conversão), P/D RMS disponíveis, potência, tensão, correlações e coerência.

Os dez segmentos têm comandos de throttle médios ~1400–1453, média mixer ~1442–1491. Componentes dominantes por janela são frequentemente ~300–337 Hz em todos os eixos; gyro RMS muda significativamente entre trechos. Isso demonstra atividade oscilatória/espectral repetida durante comandos mais altos. Porém a seleção inclui comandos do piloto e não prova oscilação não comandada. Correlações e coerência calculadas em janelas de 1 s têm poucos graus de liberdade/resolução limitada; não são evidência de causalidade ou estabilidade. Os termos D do eixo Yaw estão ausentes no CSV e aparecem como NaN; não interpretáveis. Os valores `gyroADC` e setpoints diferem em semântica/unidade possível: RMS da diferença é apenas comparação numérica dos campos, não erro calibrado de controle sem validação da escala.

Os sinais apresentam gyro, P, D e comando de motor; correlações por janela foram calculadas, mas não se conclui que a resposta é de controle ou que o motor causou vibração. O registro 05 não apresenta comando de motor chegando a 2000; isso afasta saturação numérica plena observada, mas não prova margem física de empuxo.

## 5. Tensão

Mínimo registrado 3,12 V aos 228,725 s relativos ao início do log, amostra 225.872 (~84,95% do registro). RC throttle 1482, média motor 1518,25 e extremos 1459–1576. Não coincide com final do log: aos 269,26 s, RC throttle 1000, média motor 1070, tensão ~3,71 V. Referências aproximadas do registro: início ~4,16 V; 60 s ~3,45 V; 120 s ~3,32 V; 180 s ~3,22 V; queda mínima sob comando elevado e recuperação final quando comando/motores retornam ao mínimo. Queda progressiva sob carga é plausível, mas leitura depende da calibração. Corrente não usada.

## 6. Resposta e tuning

**As oscilações relatadas podem ser identificadas nos sinais existentes?** Há uma componente repetida 280–350 Hz, destacada no Yaw e presente também em Roll/Pitch, durante níveis intermediários e elevados do comando; a posição de pico sobe de ~290 para ~320 Hz com comando. Portanto há evidência do tipo de vibração rápida observada, mas não é possível provar que corresponde especificamente à oscilação relatada durante a subida, nem atribuir causa mecânica, controle ou movimento comandado.

Classificações: componente espectral repetida — **fortemente sustentada**; relação com comando/potência — **plausível/fortemente sustentada como associação**; origem mecânica/motor — **plausível**; ressonância estrutural confirmada — **inconclusiva**; P excessivo/D insuficiente/TPA — **inconclusiva**; tensão mínima no trecho elevado — **confirmada pelo campo gravado, calibração pendente**; altitude/subida e empuxo — **não mensuráveis**.

Nenhum parâmetro é recomendado para alteração: manter o baseline e coletar/interpretar evidência antes de tuning; isso não depende da estatística de 75% (que é esperada por divisor 1/4). Nenhum comando CLI para FC, alteração, conexão ou armamento foi realizado.

## 7. Correção do relato experimental do operador

Correção relatada pelo operador em 2026-12-04: a descrição inicial das oscilações
estava equivocada. O comportamento observado é estável durante aceleração
vertical e retomada de potência; vibrações ocorrem em determinadas condições de
sustentação e durante redução de throttle, ficam mais perceptíveis na perda de
sustentação/descida e vêm acompanhadas de alterações acústicas perceptíveis.
Não interpretar esse relato como inversão causada pelos ajustes PID. Esta
correção orienta a segmentação da próxima análise Blackbox; não altera os dados
nem as conclusões espectrais deste relatório.
