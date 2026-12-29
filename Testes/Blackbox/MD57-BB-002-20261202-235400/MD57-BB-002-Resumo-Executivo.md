# MD57-BB-002 — resumo executivo

## Resultado central

A auditoria está correta: no registro 05, 265.899 amostras decodificadas correspondem a aproximadamente 1.063.562 iterações PID com divisor 1/4. A amostragem efetiva é ~987 Hz e os timestamps não mostram lacunas reais pelo critério de 1,5× o intervalo mediano: P50 1,013 ms, P95 1,015 ms, P99 1,020 ms, P99,9 1,028 ms e máximo 1,033 ms. A indicação do decoder de 75% de iterações não gravadas é compatível com amostragem 1/4, não evidência de perda de 75% das amostras.

## Registro 05 e comandos

O registro 05 é candidato consistente ao voo longo: 269,263 s e comandos de mixer em operação por boa parte do arquivo; isso não prova sozinho voo sustentado nem subida/altitude. O erro anterior foi tratar `rcCommand[3]=1000` como throttle alto. Neste firmware/log, 1000 é o extremo baixo observado; `setpoint[3]` acompanha aproximadamente `rcCommand[3]-1000`. A interpretação de potência usa os quatro comandos de motor em conjunto e limiares relativos ao próprio registro, nunca empuxo real.

Foram encontrados trechos de potência elevada sustentada e aumentos de comando, especialmente entre ~116–118 s, ~148,7–150,1 s e vários episódios entre ~193–229 s. Esses tempos são relativos ao começo do log 05. O pico de tensão mínima ocorre em **228,725 s: 3,12 V na escala/ajuste do Blackbox**; naquele ponto `rcCommand[3]=1482`, média dos motores 1518,3 e extremos 1459–1576. O valor é tardio no registro e sob comando elevado, não no fim: no final, os motores estavam no mínimo observado e a tensão registrava ~3,71 V. Isso é compatível com queda sob carga e recuperação, mas a calibração não foi validada. Corrente não usada como medição.

## Oscilação

Sim: a análise segmentada identifica componentes repetidos de gyro no registro 05, inclusive energia marcada em **280–350 Hz**. A banda é mais destacada em Yaw nos níveis intermediário/elevado; picos locais da banda ficam em torno de 310–325 Hz em nível elevado, com componentes também visíveis em Roll e Pitch. A banda 60–100 Hz mostra picos locais em torno de 70–76 Hz; o ~83 Hz do registro 04 não se repete como pico dominante no registro 05. A frequência característica de 280–350 Hz desloca-se de ~290 Hz em comandos menores para ~320 Hz em intermediários/elevados, sugerindo dependência com o comando/potência.

Isso torna **plausível** vibração mecânica/motor-relacionada, mas não confirma ressonância estrutural nem prova que a componente é a oscilação percebida durante subida. Não há altitude nem identificação inequívoca da fase de subida; comandos Roll/Pitch podem contribuir. Sem rotação RPM medida, sincronização externa e análise dos sinais filtrados de origem, não se separa rotação, harmônico, vibração do chassi e resposta do controle. Não foi demonstrada saturação no log 05; máximo observado do motor é abaixo de 2000.

## Recomendação

Não alterar tuning com estes dados. Manter configuração/FC intocadas. As séries temporais dos dez segmentos candidatos, gráficos, CSVs e método estão no diretório desta sessão. São janelas de 1 s escolhidas por gyro RMS em comandos altos, não duração medida de oscilações nem prova de movimento não comandado. O yaw D-term não aparece no CSV decodificado e é reportado ausente, nunca estimado.
