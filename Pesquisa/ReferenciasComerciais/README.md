# Referências comerciais — MD57-FC-003 / Adendo 02

## Arquivos originais preservados

| Arquivo | Origem / versão declarada | URL de origem | SHA-256 |
|---|---|---|---|
| `BETAFPV-Beta65S-4.2.11-Futaba-original.txt` | BETAFPV Beta65S, Betaflight 4.2.11, Futaba | https://support.betafpv.com/hc/en-us/articles/8582835180185-CLI-for-Beta65S (anexo 8582574726937) | `27df47a7b45d6fcdb220a6f17ec49158820163018aa9a02395419d4dd74620b9` |
| `BETAFPV-Beta65S-4.2.11-FrSky-D8-original.txt` | BETAFPV Beta65S, Betaflight 4.2.11, FrSky D8 | https://support.betafpv.com/hc/en-us/articles/8582835180185-CLI-for-Beta65S (anexo 8582589307289) | `5ba99bb66cf37ce9711fede4759a2a36b8724108cbaaae6355ed90b9884367c4` |
| `BETAFPV-Brushed-Series-3.5-Flysky-original.txt` | BETAFPV Brushed Series, Betaflight 3.5.x, Flysky | https://support.betafpv.com/hc/en-us/articles/900003929346-CLI-for-Brushed-Series (anexo 900008700243) | `0edb083a81ced6ec270de83d9acd5da687f4315e085f183179151c4371a23fe3` |
| `BETAFPV-Brushed-Series-3.5-SPI-FrSky-FCC-original.txt` | BETAFPV Brushed Series, Betaflight 3.5.x, SPI FrSky FCC | https://support.betafpv.com/hc/en-us/articles/900003929346-CLI-for-Brushed-Series (anexo 900008700263) | `b03513427942994f916fbd734894947a6d400a415d4b75cfd43e4104b55b01cb` |
| `BETAFPV-Brushed-Series-3.5-SPI-Futaba-original.txt` | BETAFPV Brushed Series, Betaflight 3.5.x, SPI Futaba | https://support.betafpv.com/hc/en-us/articles/900003929346-CLI-for-Brushed-Series (anexo 900007774466) | `fe4cad7f34e57ce36312189a127eaab9600172ffbf429de76b8ac0a6ee2ec173` |
| `BETAFPV-Brushed-Series-3.5-DSMX-original.txt` | BETAFPV Brushed Series, Betaflight 3.5.x, DSMX | https://support.betafpv.com/hc/en-us/articles/900003929346-CLI-for-Brushed-Series (anexo 900007774426) | `f74dbf4d4d4a4cbe2eb40cde5d8353b075895af9253d114a92fc311d56752d02` |
| `Hubsan-H107-official-manual.pdf` | Manual oficial H107; variantes/modelo devem ser conferidos no manual | https://www.hubsan.com/support/files/products/H107/um/manual-en.pdf | `1ba53e962e001b36c9d0cc6bc6bf5ea358ab4d321ff03ef0672d3c49facfdb9e` |

URLs das páginas de índice:
- https://support.betafpv.com/hc/en-us/sections/900001541643-Brushed-Series
- https://support.betafpv.com/hc/en-us/articles/8582835180185-CLI-for-Beta65S
- https://support.betafpv.com/hc/en-us/articles/900003929346-CLI-for-Brushed-Series
- https://betafpv.com/products/beta75s-bnf-micro-whoop-quadcopter

Os dois anexos 4.2.11 declaram uso com firmware `Betaflight_4.2.11_BETAFPVF411RX`. Os arquivos 3.5 são referências históricas, não fontes de parâmetros para a JHEF411 em Betaflight 4.4.3.

## Achados e limites

- Os dois arquivos Beta65S 4.2.11 contêm `motor_pwm_protocol = BRUSHED` e `motor_pwm_rate = 16000`. Não contêm comandos de ganhos PID, D-min, feedforward, anti-gravity, I-term Relax, TPA, filtros, rates/expo, limite de inclinação ou limite de potência. Portanto, não há valores comerciais desses itens a transcrever ou comparar.
- O CLI completo pertence a outra FC, firmware, receptores e hardware. Não importar recursos, UARTs, orientação, calibrações, OSD ou demais parâmetros específicos.
- A página oficial da Beta75S descreve motores brushed 8x20 mm, bateria 1S de 550 mAh e hélices de três pás de 40 mm; é uma referência complementar de propulsão, não de tuning equivalente aos motores/hélices do MD57.
- A documentação oficial Hubsan consultada é do H107; a relação exata de variante H107L e o diâmetro original da hélice não ficam demonstrados pelo CLI BETAFPV. Não inferir tuning PID a partir de semelhança geométrica.
- “716/717” e “hélice próxima de 57 mm” não são comprovados pelos arquivos CLI baixados. Compatibilidade de motor, hélice, massa, inércia, gyro e montagem não foi estabelecida.

## Matriz de comparação/adaptação

| Parâmetro | Valor comercial | JHEF411 original (captura pré-FC003) | Adaptação MD57 | Justificativa / fonte |
|---|---|---|---|---|
| PID Roll/Pitch/Yaw (P/I/D) | Não fornecido nos CLI Beta65S 4.2.11 | Perfis 0–3: Roll 45/80/40; Pitch 47/84/46; Yaw 45/80/0 | Preservar | Sem valores comerciais nem equivalência dinâmica demonstrada; captura `Configuracoes/Original/20261202T030646Z-PreFC003/dump-all-pre.txt`. |
| D-min | Não fornecido | Roll 30, Pitch 34, Yaw 0 em cada perfil | Preservar | Sem base comparativa. |
| Feedforward | Não fornecido | Roll 120, Pitch 125, Yaw 120 em cada perfil | Preservar | Sem base comparativa. |
| Anti-gravity | Não fornecido | 80 em cada perfil | Preservar | Sem base comparativa. |
| I-term Relax | Não fornecido | RP / SETPOINT / cutoff 15 | Preservar | Sem base comparativa. |
| TPA | Não fornecido | D / rate 65 / breakpoint 1350 | Preservar | Sem base comparativa. |
| Filtros gyro/D-term | Não fornecido | Globais gyro LPF1 250 Hz, LPF2 500 Hz; D-term LPF1 75 Hz, LPF2 150 Hz por perfil | Preservar globais previamente definidos | CLI comercial não oferece valores comparáveis; arquiteturas/configurações distintas. |
| PWM brushed | 16000 Hz (Beta65S 4.2.11) | BRUSHED, 480 Hz | 2000 Hz experimental, global | A configuração de origem não comprova segurança/desempenho no MD57. 2000 Hz é escolha experimental autorizada pelo operador, não adaptação validada. |
| Loop PID | Não declarado nos CLI baixados | `pid_process_denom=2` | Preservar | Não há equivalência de execução/MCU suficiente para mudar. |
| Rates/expo | Não fornecido | Rate 0 original; rates 1–3 da captura | Preservar os valores MD57 autorizados | Sem tuning comercial disponível. |
| Limite de inclinação | Não fornecido | `level_limit=55` em cada perfil | Profile 1 permanece `level_limit=30`; demais preservados | Decisão MD57 preexistente, não derivada de BETAFPV. |
| Limite de potência/throttle | Não fornecido | `throttle_limit_type=OFF` nos rates capturados | Preservar | Nenhum limite comercial comparável nos CLI. |

## Diferenças Betaflight 4.2.11 e 4.4.3

Os arquivos BETAFPV declaram 4.2.11, enquanto a JHEF411 está identificada como 4.4.3. A CLI é dependente da versão e da placa; não se deve aplicar um dump entre versões. Os parâmetros usados nesta matriz só seriam comparáveis quando nome, unidade, faixa e significado coincidirem. Como os arquivos 4.2.11 não contêm os parâmetros de tuning solicitados, nenhuma diferença numérica de PID/filtro/rates pode ser estabelecida a partir deles. A escolha PWM 16000→2000 não é equivalência semântica nem comprovação de desempenho.

## Estado operacional

Perfil-alvo do adendo: 0 `ORIGINAL`, 1 `MD57STB`, 2 `COMERCIAL`, 3 `MD57EXP`; seleção final pretendida: PID 1 e Rate 1 `INDOOR`. Profile 2 pode ser rotulado `COMERCIAL` para comparação sem alterar os ganhos originais. Isso não significa que seus valores vieram de um CLI comercial.

**Não aplicado nesta etapa:** a ferramenta existente ainda aponta para MD57-FC-002, exige o hash exato do dump histórico (não o backup atual pré-FC003), não implementa allowlist estrita dos novos perfis e não faz reconexão/verificação pós-save. A FC não recebeu comandos de escrita. Antes de `save`, corrigir e testar o fluxo de aplicação para o backup atual, criar cópia validada Windows e confirmar novamente identidade/segurança física. Depois, registrar dump pós-save e diff semântico. Não armar, acionar motores ou atualizar firmware.
