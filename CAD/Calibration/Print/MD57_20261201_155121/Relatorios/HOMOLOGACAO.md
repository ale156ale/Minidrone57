# MiniDrone57 — homologação do fatiamento automatizado

## Parecer: APROVADO COM RESSALVAS

**Aprovação restrita ao fluxo local e à inspeção humana dos arquivos. Não é
homologação física nem autorização para imprimir ou transferir estes arquivos.**
As verificações executadas não identificaram divergências nos parâmetros
personalizados, erro de fatiamento, fechamento geométrico dos furos ou saída da
área útil. Permanecem pendentes o relatório business nativo, a confirmação da
superfície de mesa real, a inspeção humana e a validação física do ABS.

Sessão: `MD57_20261201_155121`. Caminho Linux: `~/PrintCraft/Testes/MD57_20261201_155121`.
Entrega: `~/Minidrone57-Windows/CAD/Calibration/Print/MD57_20261201_155121/`.
Os horários de execução registrados incluem fuso `-05:00`; a data é 01/12/2026.

## 1. Diagnóstico e entradas

- Host `cadserver`, usuário `<usuário>`, Debian 13.8 x86-64.
- Creality Print **7.3.3.6465**, executável `~/bin/creality-print`,
  AppImage `~/opt/creality-print/CrealityPrint.AppImage`.
- `--cli --help` retornou 0. Não foi utilizado Xvfb, interface gráfica ou rede
  da impressora. A variável DISPLAY eventualmente existente não foi utilizada
  como requisito do fluxo; os comandos executaram em modo CLI.
- RTK 1.3.0 revalidado com versão, ajuda e leitura `rtk ls`; saídas geométricas
  e logs do fatiador foram mantidos completos para auditoria.
- Pasta real `Minidrone57-Windows`, montagem `vboxsf` confirmada `rw`.
- Os cinco arquivos de entrada foram copiados com SHA-256 registrado em
  `Manifestos/entradas.json`. JSONs sintaticamente válidos. Os originais e as
  cópias iniciais foram reconferidos, sem alteração, em
  `Manifestos/originais_preservados.json`.

### Impressora e categorias de perfis

Os perfis fornecidos convergem explicitamente em `Creality K1C 0.4 nozzle`.
Não foi escolhida outra máquina. O Machine correspondente da própria instalação
confirma modelo **Creality K1C**, bico **0,4 mm**, volume **220 × 220 × 250 mm**,
linguagem **Klipper**. Não houve identificação física do equipamento de rede:
a compatibilidade aqui estabelecida é com esse preset e seus limites.

| Categoria | Nome do perfil de entrada | Versão de entrada | Herança |
|---|---|---|---|
| Process | MiniDrone57_ABS_V1 | 26.11.25.20 | 0.08mm Standard @Creality K1C 0.4 nozzle |
| Filament | MiniDrone57_ABS_V1_Filamento | 26.11.25.20 | Generic ABS @Creality K1C 0.4 nozzle |
| Machine instalado | Creality K1C 0.4 nozzle | sem campo version no arquivo específico | fdm_creality_common |

As heranças foram resolvidas recursivamente **pai → filho**, usando os arquivos
embarcados na versão instalada, não arquivos baixados da Internet. As cópias
resolvidas em `Perfis/` têm `inherits` vazio e foram efetivamente carregadas pela
CLI. As 11 entradas da cadeia, incluindo cópias dos personalizados e repetições
de dependências comuns, estão em `Manifestos/dependencias.json`; suas fontes
foram preservadas em `Perfis/Dependencias/`. Nenhum perfil original foi editado.

## 2. Exportação e integridade CAD

SolidCraft MCP abriu **as cópias** dos dois nativos com `read_only=true`;
retornou zero erros de abertura, unidades mm e um sólido fechado/uma casca
em cada amostra. Exportação individual STL com desvio solicitado 0,02 mm.
STL é dimensionalmente interpretado em mm e não carrega unidade física.

| Amostra | Envelope CAD, mm | Volume CAD, mm³ | Massa CAD ABS, g | Triângulos STL |
|---|---|---:|---:|---:|
| Motores | 53,5 × 12,75 × 6 | 1153,542181 | 1,199684 | 14266 |
| FC | 42 × 15 × 5,1 | 1353,357328 | 1,407492 | 15140 |

Validação independente da malha: um componente por peça, zero arestas abertas
ou não-manifold, zero inconsistências de orientação e triângulos degenerados.
Volumes STL: 1153,339295 mm³ e 1352,917473 mm³; desvios −0,01759% e −0,03250%.
Seções geométricas mantêm livres nove pontos por furo nas alturas testadas.
Dados em `Relatorios/cad_solidcraft.json` e `Relatorios/malhas.json`.

## 3. Execução e resultados

Timeout por execução: **900 s**, não atingido. Duração medida por relógio
monotônico; CPU e memória por `getrusage(RUSAGE_CHILDREN)` do processo executor.

| Peça | Saída CLI | Duração local | Pico RSS | G-code bytes | Tempo estimado | Massa estimada | Filamento | Camadas |
|---|---:|---:|---:|---:|---|---:|---:|---:|
| Motores | 0 | 1.717 s | 117.55 MiB | 1313361 | 17m 57s | 1.37 g | 549.02 mm | 37 |
| FC | 0 | 1.199 s | 115.05 MiB | 1302329 | 16m 51s | 1.56 g | 623.02 mm | 32 |

Volumes de filamento informados: Motores **1,32 cm³**, FC **1,50 cm³**.
Massa e consumo incluem o brim; por isso excedem as massas CAD isoladas.
Estatísticas de CPU, faltas de página e contexto estão em
`Logs/Motores_execucao.json` e `Logs/FC_execucao.json`.

Os dois `result.json` retornam `return_code=0`, `error_string="Success."` e
`warning_message` vazio. Os logs registram `normative_check=1` e
`set no_check to 0`. Não se usou `--no-check` ou outra forma de desabilitar
validação. A CLI normalizou automaticamente a torre de purga para desativada
no trabalho de um filamento; os perfis originais não foram alterados.

### Pendência do business report

**Não foi produzido `business-report.json` em nenhuma das saídas**, embora
`--need-business-report` conste dos comandos e da ajuda da instalação.
`result.json` não o substitui. Não foi criado um business report artificial.
As estimativas desta tabela foram lidas dos comentários estatísticos emitidos
pelo próprio fatiador no G-code e identificadas como tal nos relatórios JSON.
A causa interna da ausência não foi estabelecida.

### Mensagens e ressalvas

- O console usa nível `[error]` para mensagens de inicialização como
  `main start`, verificações Linux e inicialização do Breakpad, também vistas
  no comando de ajuda que retorna 0. Elas foram preservadas nos logs; por si
  só não demonstram falha de fatiamento. Não foi encontrada advertência
  operacional em `result.json`.
- A mesa efetivamente selecionada por herança é **Cool Plate**. O perfil ABS
  fornece 105/100 °C para essa categoria. Confirmar a superfície real antes
  de uso: não se declarou que qualquer placa fria suporta essas temperaturas.
- Fluxo herdado **0,95** e pé de elefante **0,15 mm** foram mantidos. Devem ser
  iguais no chassi e nas amostras, e posteriormente validados com o ABS real.
- Aceleração geral/deslocamentos herdados chegam a **10000 mm/s²**; topo
  herdado **2000 mm/s²**. Os valores explicitamente solicitados para paredes
  externa/interna e primeira camada são 500/1000/500 e foram preservados.
  Não se deve interpretar as velocidades conservadoras como limitação global
  de aceleração.
- Macros **START_PRINT** e **END_PRINT** pertencem ao firmware. O analisador
  não as executa nem comprova seus efeitos de aquecimento, espera, homing
  ou desligamento. Nenhuma impressão foi iniciada.

## 4. Parâmetros solicitados versus aplicados

Cada G-code foi auditado: **66 parâmetros personalizados comparados e zero
divergências por amostra**. A tabela é obtida do bloco de configuração efetivo,
não apenas dos arquivos que foram enviados à CLI.

| Parâmetro | Solicitado | Motores | FC | Resultado |
|---|---|---|---|---|
| `bottom_shell_layers` | `5` | `5` | `5` | OK |
| `bottom_shell_thickness` | `0` | `0` | `0` | OK |
| `bridge_speed` | `20` | `20` | `20` | OK |
| `brim_object_gap` | `0.075` | `0.075` | `0.075` | OK |
| `brim_type` | `outer_only` | `outer_only` | `outer_only` | OK |
| `brim_width` | `8` | `8` | `8` | OK |
| `enable_support` | `0` | `0` | `0` | OK |
| `gap_infill_speed` | `25` | `25` | `25` | OK |
| `infill_wall_overlap` | `15%` | `15%` | `15%` | OK |
| `initial_layer_acceleration` | `500` | `500` | `500` | OK |
| `initial_layer_infill_speed` | `20` | `20` | `20` | OK |
| `initial_layer_line_width` | `0.4` | `0.4` | `0.4` | OK |
| `initial_layer_print_height` | `0.2` | `0.2` | `0.2` | OK |
| `initial_layer_speed` | `20` | `20` | `20` | OK |
| `initial_layer_travel_acceleration` | `300` | `300` | `300` | OK |
| `inner_wall_acceleration` | `1000` | `1000` | `1000` | OK |
| `inner_wall_line_width` | `0.4` | `0.4` | `0.4` | OK |
| `inner_wall_speed` | `45` | `45` | `45` | OK |
| `internal_bridge_speed` | `20` | `20` | `20` | OK |
| `internal_solid_infill_line_width` | `0.4` | `0.4` | `0.4` | OK |
| `internal_solid_infill_pattern` | `zig-zag` | `zig-zag` | `zig-zag` | OK |
| `internal_solid_infill_speed` | `50` | `50` | `50` | OK |
| `layer_height` | `0.16` | `0.16` | `0.16` | OK |
| `line_width` | `0.4` | `0.4` | `0.4` | OK |
| `outer_wall_acceleration` | `500` | `500` | `500` | OK |
| `outer_wall_line_width` | `0.4` | `0.4` | `0.4` | OK |
| `outer_wall_speed` | `30` | `30` | `30` | OK |
| `print_settings_id` | `MiniDrone57_ABS_V1` | `MiniDrone57_ABS_V1` | `MiniDrone57_ABS_V1` | OK |
| `seam_position` | `aligned` | `aligned` | `aligned` | OK |
| `small_perimeter_speed` | `20` | `20` | `20` | OK |
| `sparse_infill_density` | `100%` | `100%` | `100%` | OK |
| `sparse_infill_line_width` | `0.4` | `0.4` | `0.4` | OK |
| `sparse_infill_pattern` | `zig-zag` | `zig-zag` | `zig-zag` | OK |
| `sparse_infill_speed` | `50` | `50` | `50` | OK |
| `support_threshold_angle` | `45` | `45` | `45` | OK |
| `top_shell_layers` | `5` | `5` | `5` | OK |
| `top_shell_thickness` | `0` | `0` | `0` | OK |
| `top_surface_line_width` | `0.4` | `0.4` | `0.4` | OK |
| `top_surface_speed` | `30` | `30` | `30` | OK |
| `travel_speed` | `150` | `150` | `150` | OK |
| `wall_generator` | `arachne` | `arachne` | `arachne` | OK |
| `wall_loops` | `3` | `3` | `3` | OK |
| `xy_contour_compensation` | `0` | `0` | `0` | OK |
| `xy_hole_compensation` | `0` | `0` | `0` | OK |
| `filament_settings_id` | `MiniDrone57_ABS_V1_Filamento` | `MiniDrone57_ABS_V1_Filamento` | `MiniDrone57_ABS_V1_Filamento` | OK |
| `filament_type` | `ABS` | `ABS` | `ABS` | OK |
| `filament_density` | `1.04` | `1.04` | `1.04` | OK |
| `nozzle_temperature_initial_layer` | `250` | `250` | `250` | OK |
| `nozzle_temperature` | `250` | `250` | `250` | OK |
| `cool_plate_temp_initial_layer` | `105` | `105` | `105` | OK |
| `cool_plate_temp` | `100` | `100` | `100` | OK |
| `eng_plate_temp_initial_layer` | `105` | `105` | `105` | OK |
| `eng_plate_temp` | `100` | `100` | `100` | OK |
| `hot_plate_temp_initial_layer` | `105` | `105` | `105` | OK |
| `hot_plate_temp` | `100` | `100` | `100` | OK |
| `textured_plate_temp_initial_layer` | `105` | `105` | `105` | OK |
| `textured_plate_temp` | `100` | `100` | `100` | OK |
| `close_fan_the_first_x_layers` | `5` | `5` | `5` | OK |
| `fan_min_speed` | `0` | `0` | `0` | OK |
| `fan_max_speed` | `10` | `10` | `10` | OK |
| `full_fan_speed_layer` | `6` | `6` | `6` | OK |
| `reduce_fan_stop_start_freq` | `0` | `0` | `0` | OK |
| `enable_overhang_bridge_fan` | `1` | `1` | `1` | OK |
| `overhang_fan_speed` | `30` | `30` | `30` | OK |
| `additional_cooling_fan_speed` | `0` | `0` | `0` | OK |
| `material_flow_dependent_temperature` | `0` | `0` | `0` | OK |

No Creality Print, `zig-zag` corresponde a **Retilíneo**. Os suportes estão
desativados; estas amostras têm base plana e furos verticais. Isso não estabelece
ausência de necessidade de suporte para os anéis elevados do chassi.

## 5. Verificação dos comandos e trajetórias

- `START_PRINT EXTRUDER_TEMP=250 BED_TEMP=105`, seguido de `M104 S250`;
  `M140 S100` aplica o setpoint da mesa para as demais camadas.
- Os comandos de ventilação da peça durante extrusão ficam entre 0 e 22/255,
  ou **0–8,63%**. As cinco primeiras camadas permanecem em **0%**.
  Ventilador lateral P2 é mantido em 0. A configuração de pontes/balanços é
  30%, mas não houve trajetória identificada como ponte nestas amostras,
  portanto esse caso não foi exercitado.
- Primeira camada em 0,20 mm; incrementos seguintes de 0,16 mm verificados.
  Último Z depositado: Motores **5,96 mm**, FC **5,16 mm**; diferenças para o CAD
  de −0,04/+0,06 mm são quantização de camadas. Saltos Z de deslocamento
  chegam a 6,36/5,56 mm; não são camadas extras.
- A CLI centralizou as peças e rotacionou-as apenas no plano XY. A FC fica
  aproximadamente girada 90° na mesa. Bases continuam apoiadas, sem alteração
  de escala detectada pelos envelopes e camadas.
- Foram interpretados movimentos lineares e arcos G2/G3; todos os movimentos
  explícitos e os limites dos cordões extrudados ficam na área da máquina.
  Isso não inclui movimentos ocultos dentro das macros do firmware.

| Peça | Cordões X, mm (inclui brim) | Cordões Y, mm (inclui brim) | Último Z depositado | Máximo Z de movimento |
|---|---|---|---:|---:|
| Motores | 75.304…144.696 | 95.576…124.416 | 5.96 | 6.36 |
| FC | 94.548…125.452 | 81.048…138.952 | 5.16 | 5.56 |

### Velocidades efetivamente comandadas em movimentos com extrusão

São velocidades nominais de avanço do G-code, não medições da velocidade
instantânea física. Reduções locais pela lógica do fatiador são admissíveis.

| Peça | Camada | Tipo de trajetória | Intervalo, mm/s |
|---|---|---|---:|
| Motores | demais | Gap infill | 25.00–25.00 |
| Motores | demais | Inner wall | 45.00–45.00 |
| Motores | demais | Internal solid infill | 50.00–50.00 |
| Motores | demais | Outer wall | 30.00–30.00 |
| Motores | demais | Top surface | 30.00–30.00 |
| Motores | primeira | Bottom surface | 20.00–20.00 |
| Motores | primeira | Brim | 20.00–20.00 |
| Motores | primeira | Gap infill | 20.00–20.00 |
| Motores | primeira | Inner wall | 20.00–20.00 |
| Motores | primeira | Outer wall | 20.00–20.00 |
| FC | demais | Gap infill | 25.00–25.00 |
| FC | demais | Inner wall | 28.95–45.00 |
| FC | demais | Internal solid infill | 50.00–50.00 |
| FC | demais | Outer wall | 28.95–30.00 |
| FC | demais | Top surface | 30.00–30.00 |
| FC | primeira | Bottom surface | 20.00–20.00 |
| FC | primeira | Brim | 20.00–20.00 |
| FC | primeira | Gap infill | 20.00–20.00 |
| FC | primeira | Inner wall | 20.00–20.00 |
| FC | primeira | Outer wall | 20.00–20.00 |

As imagens PNG/SVG `Relatorios/*_camada_*` foram reconstruídas das trajetórias
reais: azul = parede externa; laranja = interna; verde = sólido interno;
ciano = fundo; magenta = topo; vermelho = gap fill; cinza = brim.
Na primeira camada das duas peças observam-se os cinco furos abertos.
Na camada 13 de Motores observam-se trajetórias contínuas das paredes e pontes
de ligação; Arachne adapta a quantidade/largura de linhas às paredes finas.
Isso não comprova adesão intercamadas ou resistência após impressão.

## 6. Comandos executados

Preparação e auditoria reproduzíveis:

```bash
python3 Logs/preparar.py
python3 Logs/fatiar.py Motores
python3 Logs/fatiar.py FC
python3 Logs/validar_gcode.py
python3 Logs/relatar_entregar.py
```

Os caminhos de montagem embutidos em `preparar.py` representam esta instalação
e devem ser redescobertos se a AppImage for remontada. As cópias resolvidas de
`Perfis/` já entregues não dependem dessa montagem para o fatiamento.
`--datadir` foi adicionado para isolar dados do usuário por sessão.

### Motores

```bash
~/bin/creality-print --cli --slice 0 --load-settings '~/PrintCraft/Testes/MD57_20261201_155121/Perfis/Machine.json;~/PrintCraft/Testes/MD57_20261201_155121/Perfis/Minidrone57.json' --load-filaments ~/PrintCraft/Testes/MD57_20261201_155121/Perfis/Minidrone57_ABS_filamento.json --need-gcode-file --need-business-report --outputdir ~/PrintCraft/Testes/MD57_20261201_155121/Motores --debug 4 --logfile ~/PrintCraft/Testes/MD57_20261201_155121/Logs/Motores_debug.log --datadir ~/PrintCraft/Testes/MD57_20261201_155121/Logs/cli-datadir ~/PrintCraft/Testes/MD57_20261201_155121/Entrada/MD57_Calibracao_Motores.stl
```

### FC

```bash
~/bin/creality-print --cli --slice 0 --load-settings '~/PrintCraft/Testes/MD57_20261201_155121/Perfis/Machine.json;~/PrintCraft/Testes/MD57_20261201_155121/Perfis/Minidrone57.json' --load-filaments ~/PrintCraft/Testes/MD57_20261201_155121/Perfis/Minidrone57_ABS_filamento.json --need-gcode-file --need-business-report --outputdir ~/PrintCraft/Testes/MD57_20261201_155121/FC --debug 4 --logfile ~/PrintCraft/Testes/MD57_20261201_155121/Logs/FC_debug.log --datadir ~/PrintCraft/Testes/MD57_20261201_155121/Logs/cli-datadir ~/PrintCraft/Testes/MD57_20261201_155121/Entrada/MD57_Calibracao_FC.stl
```

## 7. Conclusão e inspeção humana

**APROVADO COM RESSALVAS:** os dois trabalhos podem seguir para inspeção humana
dos arquivos, não para transferência automática ou impressão.

1. Confirmar fisicamente K1C, bico 0,4 mm e superfície/temperatura de mesa.
2. Abrir os G-codes no visualizador; conferir primeira camada, furos, linhas
   contínuas na parede mínima de 1,05 mm, etiquetas e brim.
3. Conferir fluxo, pé de elefante, ABS real e acelerações herdadas.
4. Revisar macros locais da impressora, câmara fechada e exaustão adequada.
5. Registrar a limitação do business report antes de considerar o fluxo
   completamente homologado para esse artefato.

Nenhum arquivo foi enviado à impressora, nenhuma impressão foi iniciada e
nenhum firmware/configuração permanente foi alterado. Outros MCPs e projetos
foram preservados.

## 8. Manifesto SHA-256 e entrega

`Manifestos/SHA256SUMS.txt` cobre todos os arquivos entregues, exceto o próprio
manifesto e seu comprovante de verificação. `Manifestos/entrega_verificada.json`
registra a cópia byte a byte e o número de arquivos conferidos. Preservam-se
STL, nativos copiados, perfis originais/resolvidos/bases, G-code, logs completos,
relatórios e scripts. Não foram fabricados business reports ausentes.

Para conferir a entrega a partir da raiz da sessão:

```bash
sha256sum -c Manifestos/SHA256SUMS.txt
```
