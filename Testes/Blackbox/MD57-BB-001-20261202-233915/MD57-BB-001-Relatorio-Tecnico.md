# MD57-BB-001 — relatório técnico

## Auditoria e método

Arquivo localizado no diretório compartilhado `Backup Flash Externa`, sem duplicação de diretório. Original preservado; cópia Linux integral com tamanho e SHA-256 iguais. Hash: `8b651d5294af60c98d61b3f1228324ad737dc21d229f38f5c6c8e1acbd16e4fe`.

Foi compilado `blackbox_decode` do repositório oficial Betaflight `blackbox-tools`, commit `49e18cac31e657f9bdb1ecccc32bd401803f66f6`. Decodificação executada em todos os logs e CSVs guardados separadamente. Identificação por cabeçalhos: Betaflight 4.4.3 (`738127e7e`), STM32F411, JHEF/JHEF411, ICM/gyro dados disponíveis; `motor_pwm_protocol=4`, `motor_pwm_rate=16000`, intervalo I=128 e P=4. Amostragem média calculada pelos timestamps CSV, não confundida com loop PID: aproximadamente 987 Hz.

O decoder reportou 75% de iterações ausentes em cada log (por exemplo, log 5: 797.664 iterações, 201,944 s acumulados). Há 5 logs recuperáveis. O arquivo é um dump de flash inteira, não cinco voos completos garantidos; o espaço sem registros e possíveis dados residuais não permitem declarar logs intactos/voos completos apenas pelo tamanho.

## Inventário e leitura

| Log | Duração (s) | Amostras | Classificação cautelosa |
|---|---:|---:|---|
| 01 | 6,601 | 6.521 | Indeterminado; sinais quase estacionários, throttle baixo; não associar ao capotamento |
| 02 | 3,499 | 3.457 | Indeterminado/possível bancada ou tentativa breve |
| 03 | 4,524 | 4.469 | Indeterminado; aceleração/movimento aparente, cenário não provado |
| 04 | 10,958 | 10.825 | Possível evento de voo/manobra; comando chega a 1180 e gyro/aceleração têm amplitudes altas |
| 05 | 269,263 | 265.899 | Log longo com comandos e movimentos variados; voo sustentado é possível, mas não demonstrado por Blackbox isolado |

“Duração” é janela entre timestamps de amostras decodificadas; não equivale a tempo efetivo sustentado. Os valores de motor são comandos do mixer, não RPM/empuxo. Amperagem exportada pelo decoder é não homologada e não deve ser tratada como medição calibrada. Tensão registrada é telemetria conforme escala configurada, sujeita a calibração e quedas/células.

## Oscilações e espectro

Welch e STFT aplicados aos campos gyroADC fornecidos pelo decoder, sem afirmar que são dados crus não filtrados. Banda limitada por Nyquist a ~493–494 Hz; filtros/aliasing do firmware e a taxa de quadros incompleta restringem conclusões. Picos anotados na tabela CSV são o maior máximo espectral por eixo, não necessariamente uma frequência física de oscilação. O destaque de ~83 Hz simultâneo em Roll/Pitch no registro 4 merece inspeção em nova captura com melhor continuidade; não confirma ressonância. Frequência de ~304 Hz em Yaw do registro 5 é igualmente preliminar.

Dados indisponíveis ou insuficientes para estabelecer: fase subida/hover por altitude, RPM, frequência mecânica de motor, saturação física, coerência motor-gyro confiável, filtro interno/telemetria do gyro, parâmetros completos por log, ou TPA efetivamente ativo em uma condição comparável. Throttle comandado não substitui throttle/motor aplicado. Campos de setpoint, PID e motor existem, mas não há contextualização sincronizada suficiente para atribuir causalidade. A corrente está explicitamente não homologada.

## Hipóteses (classificação)

| Hipótese | Classificação | Fundamentação/limitação |
|---|---|---|
| Transientes/movimento elevado em registros 4–5 | Plausível | Amplitudes de gyro, acelerômetro, P/D e mixer maiores; faltam contexto e continuidade |
| Ressonância estrutural | Inconclusiva | Pico ~83 Hz no log 4, mas não demonstrado como estreito/repetível e dependente de potência em dados contínuos |
| P excessivo | Inconclusiva | Sem comparação equivalente de erro/setpoint e resposta em logs íntegros |
| Amortecimento D insuficiente / TPA excessivo | Inconclusiva | TPA histórico reportado, mas parâmetros/header completo por voo e comparação sob throttle equivalente não estabelecidos |
| Filtros insuficientes / notch dinâmico | Inconclusiva | Não elevar Q/notch sem espectro limpo; a resolução útil é limitada |
| Assimetria/saturação | Inconclusiva | Saídas têm intervalos distintos e chegam a 2000 em registros; não é prova de saturação sustentada nem assimetria de empuxo |
| Alimentação causa oscilação | Não confirmada | Há tensão registrada, mas nenhuma correlação/evento reproduzível demonstrado; corrente não homologada |
| Frequência de vibração acima de Nyquist ou RPM | Não mensurável | ~987 Hz nominal limita análise a ~493 Hz e aliasing |

## Ferramentas e reprodutibilidade

`blackbox_decode` compilou. `blackbox_render` não compilou por ausência de `cairo`/`cairo.h` e `freetype2`; nenhuma dependência foi instalada. Python 3, NumPy, SciPy e Matplotlib disponíveis; Pandas não disponível e não necessário. Script `Scripts/analisar.py` gera tabelas espectrais e gráficos dos sinais presentes. Logs do decoder e build em `Logs/`. O decoder produziu CSV completo para cada log. Gráficos inexistentes de grandezas não disponíveis não foram fabricados.

Os offsets históricos preliminares (0, 170079, 262373, 381838, 731136) não foram validados por extração direta dos limites binários nesta etapa e não são afirmados como fatos. Também não foi possível declarar integridade de registro completo/incompleto nem percentagem de flash não utilizada de forma forense precisa. Estes itens permanecem pendentes.

## Conclusão

Os dados comprovam cinco registros decodificáveis, não a causa das oscilações relatadas durante subida. A falta de 75% das iterações esperadas invalida a interpretação de fenômenos de curta duração e exige cautela com PSD, correlação e classificação dos voos. Nenhum tuning é recomendado como decisão final a partir deste arquivo. Produzir nova captura com logging íntegro, bateria/configuração anotadas e ensaio humano supervisionado; a análise permanece offline.
