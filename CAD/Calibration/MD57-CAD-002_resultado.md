# MD57-CAD-002 — Resultado da execução no SolidCraft MCP

**AMOSTRAS CAD PRONTAS PARA IMPRESSÃO, CALIBRAÇÃO FÍSICA PENDENTE.**

Data: 2026-12-01. Modelagem efetivamente executada no SolidCraft MCP, em modo headless. Nenhum chassi, controladora, firmware ou outro projeto foi alterado. A preparação final no fatiador e a confirmação do perfil da impressora continuam obrigatórias.

## Entrega

Os caminhos abaixo são relativos a `CAD/Calibration/`, tanto na cópia Linux quanto no compartilhamento:

| Conteúdo | Arquivos |
|---|---|
| Nativos editáveis | `Native/MD57_Calibracao_Motores.sc`, `Native/MD57_Calibracao_FC.sc` |
| CAD de intercâmbio | `STEP/MD57_Calibracao_Motores.step`, `STEP/MD57_Calibracao_FC.step` |
| Malhas para fatiar | `STL/MD57_Calibracao_Motores.stl`, `STL/MD57_Calibracao_FC.stl` |
| Desenhos A4, mm | `Drawings/MD57_Calibracao_Motores.pdf`, `Drawings/MD57_Calibracao_FC.pdf` |
| Imagens reais do modelo | `Renders/MD57_Calibracao_Motores_vistas.png`, `Renders/MD57_Calibracao_FC_vistas.png` |
| Checkpoints de estrutura | `Checkpoints/M_estrutura.sc`, `Checkpoints/F_estrutura.sc` |
| Reconstrução da geometria | `Logs/M_reconstrucao.json`, `Logs/F_reconstrucao.json` |
| Validação independente | `Logs/validar_stl.py`, `Logs/validacao_stl.json` |
| Etiquetas reproduzíveis | `Logs/gerar_etiquetas.py`, `Logs/M_etiquetas.json`, `Logs/F_etiquetas.json` |

Os nativos contêm parâmetros, histórico e desenhos editáveis. Após abrir um nativo, use o desenho de mesmo nome no SolidCraft; a reabertura foi verificada também por `drawing.open`. Os PDFs e PNGs incluem superior, frontal, lateral, isométrica sombreada e corte axial. São vistas CAD reais, não imagens ilustrativas geradas por IA.

Os scripts de reconstrução exportados pelo SolidCraft são complemento: não substituem o nativo com seus desenhos. O exportador informa omissão da marca de face de impressão. Os STL já estão apoiados em Z=0, com furos verticais, sem depender dessa marca.

## Ambiente e preservação

- Caminhos reais: `~/Minidrone57` e `~/Minidrone57-Windows`. Os caminhos com `MiniDrone57` (D maiúsculo) do roteiro não existem neste Linux.
- Host observado: `cadserver`; usuário do processo: UID 1000. Não se presumiu o hostname mencionado no roteiro do chassi.
- Compartilhamento confirmado por `findmnt`: origem `Minidrone57-Windows`, tipo `vboxsf`, opções `rw`. Leitura e criação de subpastas funcionaram.
- Trabalho realizado primeiro na pasta Linux, com cópia explícita ao compartilhamento. Arquivos originais preservados.
- RTK inicialmente não encontrado. Após atualização do ambiente, `~/.local/bin/rtk` foi revalidado: versão 1.3.0, ajuda e teste `rtk ls` bem-sucedidos. Usado explicitamente nas operações Git compatíveis.
- Repositório Git independente limitado a `CAD/Calibration/`, sem incluir arquivos de outros trabalhos.
- Integridade da entrega: `SHA256SUMS.txt`. Evidência de commit, cópia e backup verificável no arquivo irmão `MD57-CAD-002_entrega.json` na raiz compartilhada. O backup inclui este repositório Git.

## Geometria M — motores

- Cinco tubos de diâmetro externo 9,5 mm e altura 6 mm, Z=0…6.
- Centros X = −22, −11, 0, 11, 22 mm; Y=0.
- Furos passantes Ø7,0 / 7,1 / 7,2 / 7,3 / 7,4 mm, do primeiro ao quinto, da esquerda para a direita na vista superior.
- Quatro pontes de 3 × 2,4 × 2,4 mm, centradas entre alojamentos, com sobreposição volumétrica positiva nas paredes. Não invadem os furos.
- Sem placa inferior fechando os alojamentos.
- Abas externas: 7 × 4,2 × 1,6 mm, Y=3,8…8.
- Identificação numérica em sete segmentos: caracteres de 2,8 mm, traços e ponto decimal de 0,4 mm, relevo de 0,32 mm. Etiquetas em Y=4,95…7,75, fora dos tubos.
- Envelope sem abas: 53,5 × 9,5 × 6 mm; com abas: **53,5 × 12,75 × 6 mm**.
- Menor parede radial: **1,05 mm**, no alojamento Ø7,4.

**Diferença para o chassi:** só foram encontrados os roteiros MD57-CAD-001 e MD57-CAD-002, não um chassi CAD com retenção local já definida. Manteve-se a passagem inferior totalmente aberta. Não foi inventada retenção axial nem entalhe lateral de fios de 3 mm. Esta amostra calibra ajuste diametral; não valida uma saída lateral nem a retenção final. A interface deverá ser repetida se a geometria de retenção do chassi modificar o ajuste.

## Geometria F — fixação FC

- Base 42 × 12 × 1,6 mm, quatro cantos verticais R2.
- Cinco apoios Ø6,5 mm, com 3,5 mm acima da base: Z=1,6…5,1.
- Centros X = −16, −8, 0, 8, 16 mm; Y=0.
- Furos passantes Ø2,8 / 2,9 / 3,0 / 3,1 / 3,2 mm, atravessando base e apoio, Z=0…5,1.
- Abas externas de 6 × 4 × 1,6 mm, Y=5…9. Envelope final: **42 × 15 × 5,1 mm**.
- Mesma identificação em sete segmentos, traço 0,4 mm e relevo 0,32 mm.
- Menor parede radial do apoio: 1,65 mm, no furo Ø3,2.
- Nenhuma rosca impressa. O fixador, pino ou grommet real determinará a seleção.
- Gabarito opcional 25,5 mm não criado: não necessário para os dois corpos de prova solicitados e placa física não confirmada.

## Parametrização e etapas executadas

Primeiro foi construído e medido um alojamento M, depois um apoio F sobre a base. As demais posições foram instanciadas com as mesmas expressões de geometria externa, mudando os parâmetros de diâmetro interno. Não se usou espelhamento para produzir diâmetros distintos.

- M: `motor_outer`, `motor_h`, `motor_bore_1`…`motor_bore_5`, `pitch`, `bridge_l/w/h`, `tab_w/y/d/h`, `label_h`, `stroke`, `label_y`.
- F: `base_l/w/h`, `corner_r`, `boss_outer`, `boss_h`, `fc_hole_1`…`fc_hole_5`, `pitch`, `tab_w/y/d`, `label_h`, `stroke`, `label_y`.
- Todas as posições repetidas seguem expressões em `pitch`. Primitivas nativas dispensaram sketches; não há sketches sub-restringidos.
- Etiquetas têm geometria numérica fixa para esta série nominal. Posição, traço e altura são paramétricos, mas mudar o diâmetro não troca automaticamente seus algarismos. Para outra série nominal, atualizar também o gerador/etiquetas e as notas dos desenhos.
- Checkpoints em memória após as etapas principais e arquivos de estrutura gravados antes do acabamento.
- Teste M: `pitch=11,5` e último furo 7,45; envelope X=55,5 mm e volume 1161,563232 mm³, sem erros. Retorno a 11 e 7,4 restaurou o volume nominal.
- Teste F: `pitch=8,2` e último furo 3,25; volume 1352,082715 mm³, sólido fechado e sem erros. Retorno a 8 e 3,2 restaurou o volume nominal.
- Nativos finais reabertos: M com 61 features, F com 73; sem erro ou warning em features.

## Validação dimensional e massa

Material físico personalizado `MD57_ABS_1p04`, densidade **1,04 g/cm³**, atribuído aos nativos. Massa teórica sem brim, purga, variação de extrusão ou tolerâncias do filamento:

| Verificação | M — motores | F — FC |
|---|---:|---:|
| Volume CAD, mm³ | 1153,542181 | 1353,357328 |
| Massa ABS, g | **1,199684** | **1,407492** |
| Sólidos finais / cascas | 1 / 1 | 1 / 1 |
| Estado | fechado | fechado |
| Envelope XYZ, mm | 53,5 × 12,75 × 6 | 42 × 15 × 5,1 |
| Triângulos STL | 14266 | 15140 |
| Volume STL, mm³ | 1153,339295 | 1352,917473 |
| Erro volumétrico STL/CAD | −0,01759% | −0,03250% |

Fórmula da massa: `volume_mm3 × 1,04 / 1000`. Os volumes intermediários foram comparados a fórmulas analíticas, incluindo sobreposições das pontes/abas e volumes das etiquetas. No acabamento M, o teste de volume revelou interseção de parte da etiqueta com a parede do tubo; o parâmetro `label_y` foi corrigido antes de salvar/exportar. O volume final coincide com o analítico.

`body_topology` confirmou eixos +Z, centros, raios internos 3,50…3,70 mm em M e 1,40…1,60 mm em F, e profundidades passantes. Confirmou também os apoios e os raios R2.

STEPs reabertos no SolidCraft, ambos com zero erros e avisos, volumes e envelopes iguais aos nativos. STL exportado em coordenadas milimétricas com desvio solicitado de 0,02 mm e reaberto explicitamente em mm. **STL não armazena uma unidade física**; selecionar mm ao importar no fatiador.

Validação independente dos STL: um componente conectado por amostra, zero arestas abertas/não-manifold, zero inconsistências de orientação, zero triângulos degenerados, volume positivo e característica de Euler −8 (cinco furos). Seções em Z=0,1 / 0,2 / 1 / 3 / 5 mm confirmaram ausência de material em nove pontos por furo. Isso verifica geometricamente a passagem na primeira camada; **não equivale a simular trajetórias de extrusão**.

`drawing.check` não encontrou referências perdidas ou objetos fora da folha. Os desenhos trazem vistas, seção, cota associativa de altura/base e notas dimensionais; não são uma especificação de fabricação totalmente toleranciada para todos os recursos.

## Limitações e impressão experimental

Nenhum PrusaSlicer, OrcaSlicer ou CuraEngine foi encontrado neste ambiente. Não se declarou inspeção de linhas no Arachne, compensação de pé de elefante, fluxo ou perfil físico confirmados. Conferir no fatiador a continuidade das linhas da parede de 1,05 mm e dos caracteres, a primeira camada, o brim e a ausência de fechamento dos furos.

Usar exatamente o perfil confirmado do chassi:

| Configuração | Valor inicial do roteiro |
|---|---|
| Material, bico | ABS, 0,4 mm |
| Camada / primeira | 0,16 / 0,20 mm |
| Largura, gerador | 0,40 mm, Arachne |
| Paredes / topo / fundo | 3 / 5 / 5 |
| Preenchimento | 100%, retilíneo |
| Bico | 250 °C, ajustar ao fabricante |
| Mesa | 105 °C inicial / 100 °C demais |
| Ventilação | 0% primeiras 5 camadas; 0–10% normal |
| Velocidade externa / interna | 30 / 45 mm/s |
| Preenchimento / primeira camada | 50 / 20 mm/s |
| Brim / distância | 8 mm / 0,05–0,10 mm |
| Compensação XY | inicialmente zero |
| Pé de elefante e fluxo | mesmos valores do perfil real do chassi, ainda não fornecidos |
| Orientação | base em Z=0 na mesa; furos verticais |

Câmara fechada com exaustão adequada. Conferir requisitos do fabricante do ABS. **Nenhum G-code foi produzido, nenhuma impressão ou montagem foi iniciada.**

## Protocolo de medição pelo proprietário

1. Confirmar impressora, perfil, lote de ABS, fluxo e compensações; registrar antes de imprimir.
2. Deixar esfriar completamente. Remover brim sem alterar os furos.
3. Medir motores e fixadores reais. Medir furos preferencialmente com pinos calibrados/instrumento adequado; paquímetro interno pode ser impreciso em furos pequenos.
4. Testar motor desligado, sem hélice, sem forçar nem deformar a carcaça. Registrar inserção, folga, retenção e passagem de fios.
5. Testar fixador/grommet real sem energizar FC. Não alargar furos antes de registrar.
6. Escolher o menor alojamento que permita inserção segura e retenção adequada, sem deformação. Escolher furo FC conforme fixador e isolamento, não necessariamente o menor.
7. Repetir a amostra se houver variação significativa. Não aplicar compensação global automaticamente.

| Amostra | Nominal mm | Medido mm | Encaixe | Observações |
|---|---:|---|---|---|
| M1 | 7,0 | | | |
| M2 | 7,1 | | | |
| M3 | 7,2 | | | |
| M4 | 7,3 | | | |
| M5 | 7,4 | | | |
| F1 | 2,8 | | | |
| F2 | 2,9 | | | |
| F3 | 3,0 | | | |
| F4 | 3,1 | | | |
| F5 | 3,2 | | | |

Impressora: ______  ABS/lote: ______  Perfil/versão: ______

Motor real Ø: ______  Fixador/grommet: ______  Fluxo: ______

Compensação XY: ______  Pé de elefante: ______  Temperaturas: ______

Data/operador: ______  Diâmetro escolhido e erro CAD/real: ______

**Não atualizar `motor_bore` ou `fc_hole` do MD57-CAD-001 sem autorização e evidência física. Calibração física não concluída.**
