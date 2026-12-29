# MD57-CAD-003 — MiniDrone57 V2-D Diagonal Lightweight

## Missão e limites

Desenvolver no SolidCraft MCP um chassi ABS leve, protegido, para quatro motores brushed 716/717 e hélices de 57 mm. Preservar a geometria XY True X da V1-B e alterar o perfil Z: cada braço único sai da plataforma elevada da controladora e desce diagonalmente até o alojamento inferior do motor, que integra o pé. Não criar um segundo chassi inferior nem duplicar braços. Os anéis devem proteger o envelope real das hélices e ficar aproximadamente na altura da plataforma. A leveza é requisito de projeto, subordinada à integridade e segurança. Meta exploratória de massa ABS 7–9 g, não critério obrigatório de aprovação nem resultado comprovado.

Executar no CadServer com OpenCode/Sol, RTK ativo, SolidCraft MCP e Creality Print 7.3.3.6465 CLI. Consultar AGENTS.md e descobrir ferramentas e assinaturas reais do MCP; não inventar APIs. Não modificar firmware, outros projetos, calibradores ou V1-B. Não iniciar impressão, não transferir arquivos à impressora nesta tarefa. Não realizar trabalho destrutivo. Registrar checkpoints e continuar etapas não bloqueadas.

## 00 — Inventário e preservação

Confirmar capitalização e caminhos reais: ~/Minidrone57-Windows (ou ~/MiniDrone57-Windows), diretório de trabalho local do projeto e CAD/Calibration/Native. Localizar MD57_Calibracao_Motores.sc e MD57_Calibracao_FC.sc, respectivas exportações e relatórios; localizar V1-B, Minidrone57.json, Minidrone57_ABS_filamento.json e perfil Machine correto. Preservar originais, calcular SHA-256, registrar ferramentas e versões. Criar sessão exclusiva CAD/V2D/<timestamp> com Native, STEP, STL, Drawings, Renders, Slice, Reports, Logs, Manifestos. Trabalhar localmente e copiar resultados verificados ao compartilhamento; observar política de backup do projeto. Não presumir que arquivos de calibração contêm resultados físicos.

## 01 — Parâmetros mestres (mm)

| Parâmetro | Valor inicial / condição |
|---|---|
| Diagonal centros motores | 95 |
| Centros | (±33,587572, ±33,587572), Z definido abaixo |
| Distância adjacente | 67,175144 |
| Hélice | Ø57 nominal, medir envelope real |
| Anel ID / OD | 61 / 63,4 |
| Parede radial / altura anel | 1,2 / 5 |
| Folga radial nominal | 2 |
| Envelope XY | 130,575144 × 130,575144 |
| Separação entre anéis | 3,775144 |
| Plataforma FC | 34 × 34, abertura 20 × 20, espessura inicial 1,6 |
| Furação FC | pitch 25,5 × 25,5, centros ±12,75; diâmetro conforme calibrador, provisório Ø3,0 |
| Suportes FC | Ø6,5 e altura 3,5 provisórios; revisar para massa e acesso |
| Motor | Ø7 nominal, corpo 16–17; eixo vertical |
| Alojamento motor | ID provisório 7,1, parametrizado; OD inicial 9,5, altura 6 |
| Braço | largura nominal 5, espessura 2,4, raiz até 8 |
| Fillets | R1,5–3 quando geometricamente admissíveis |
| Desnível braço | 17 nominal, ajustável |

A folga de 2 mm é estática nominal: verificar tolerâncias, excentricidade, deformação e flexão de hélices. Não reduzir ID para economizar massa. Não fechar diâmetro dos furos antes de receber os resultados físicos. Manter tabela de parâmetros e status MEDIDO / NOMINAL / PENDENTE.

## 02 — Referências Z e interfaces

Adotar Z=0 no plano de contato dos quatro pés; Z positivo para cima em posição de voo. Definir plano de referência do braço na raiz e na extremidade pelo mesmo critério (por exemplo, linha média da seção); diferença nominal 17 mm. Documentar offsets da face inferior do pé, base do motor, altura do corpo, plano de montagem FC, componentes FC, hélice e anel. Não confundir desnível de braço com altura absoluta do motor ou da plataforma.

Motor permanece vertical. Determinar plano e envelope axial da hélice a partir de motor com hélice instalada, quando medidas disponíveis. Anel de 5 mm deve conter a faixa axial relevante da hélice com margem, não apenas alinhar visualmente com FC. Plataforma aproximadamente na altura dos anéis; buscar faces coplanares adequadas à impressão invertida apenas se compatível com a proteção. Se medidas faltarem, construir variante preliminar paramétrica, identificar hipóteses e não liberar fabricação final.

Garantir saída dos fios sem esmagamento: janela inicial 3 mm revisável, caminho livre, sem arestas vivas, sem contato com chão ou hélice. Pé integrado ao alojamento/terminação do braço, com passagem para fios e retenção do motor; evitar apoiar diretamente o motor ou seus terminais no chão. Verificar acesso de montagem e remoção sem forçar motor. Reservar envelope da bateria sob plataforma, sem projetar suporte definitivo sem medidas reais; bateria não pode tocar solo, hélices ou fios móveis.

## 03 — Modelagem do quadrante mestre

Construir Q1 (+X,+Y) com plano radial vertical ao longo de X=Y. Raiz parte da região do canto da plataforma; projeção nominal canto-centro = 47,5 − 17√2 = 23,458 mm, comprimento inclinado teórico ≈28,98 mm, ângulo ≈35,93° em relação à horizontal. Valores são referências, não comprimento livre: descontar sobreposições e transições reais. Manter projeção XY original.

Modelar braço único de seção variável, preferencialmente maciça e simples na primeira variante; largura 8 na raiz, transição suave para 5 no trecho central, espessura nominal 2,4 medida normal à seção ou explicitamente definida. Fazer transição arredondada para alojamento. Não criar quinas internas, paredes de espessura zero, contatos tangenciais ou volumes desconectados. Usar loft/sweep ou método realmente suportado pelo MCP. Se indisponível, empregar sólido inclinado com transições booleanas e fillets válidos.

Alojamento tubular vertical ID conforme parâmetro, OD9,5 inicial, altura6, abertura inferior/fios e pé integrado. Validar inserção, retenção e acesso. Não usar fundo maciço que aprisione fios. Garantir interseção volumétrica real com braço.

Anel concêntrico ao motor, ID61 OD63,4 altura5. Conectar estruturalmente ao braço/plataforma/apoios por ligações curtas e leves, sem invadir envelope da hélice: preferir ligações abaixo da faixa de rotação ou pelo exterior do anel. Não acrescentar raios no plano de rotação. Explorar posição e quantidade mínima de ligações com rigidez suficiente; a geometria não pode ficar pendurada nem depender apenas de contatos tangenciais. Analisar colisão com hélice montada, motor, FC, fios e ferramenta de montagem. Registrar cortes e render do quadrante antes de replicar.

## 04 — Otimização de massa orientada à fabricação

Gerar V2D-A de referência robusta (braço 5 × 2,4, raiz 8) e V2D-L leve, mantendo interfaces e XY. Testar reduções graduais (por exemplo largura intermediária 4,5 ou espessura 2,0), não reduzir ambas indiscriminadamente. Priorizar retirada de material de regiões pouco solicitadas, plataforma aberta, suportes FC compactos, pés mínimos e ligações curtas. Não perfurar raízes, alojamentos ou junções críticas; não usar treliça decorativa nem paredes finas que o fatiador ignore. Perfil arredondado ou chanfrado, adaptado à orientação de impressão. Considerar torção, flexão vertical, impactos laterais nos anéis, pousos e fadiga nas interfaces de camada. Não alegar resistência validada sem ensaio ou análise apropriada.

Anel completo de referência tem volume π(31,7²−30,5²)×5 ≈1172,5 mm³ por unidade; quatro anéis ≈4,69 cm³, cerca de 4,9 g a 1,04 g/cm³. Portanto meta total 7 g é agressiva. Manter anel de referência inicialmente; qualquer variante de anel mais leve exige análise separada, preservando ID e cobertura axial. Se explorar parede menor, verificar extrusão real com bico 0,4, Arachne, número de linhas contínuas e resistência. Evitar redução automática de proteção. Calcular massa CAD pela densidade real do ABS do perfil (ou hipótese explicitada), massa estimada pelo G-code e massa de suportes separadamente. Não confundir consumo total com massa final da peça.

## 05 — Replicação e plataforma

Validar quadrante mestre, espelhar no plano YZ (X→−X) e em seguida XZ (Y→−Y), ou padrão circular de 90° se equivalente e suportado. Não reproduzir quatro braços manualmente. Plataforma central única com furação e abertura; não quadruplicar a plataforma. Unir sólidos com sobreposição positiva. Se necessário, ligações entre anéis adjacentes curtas no exterior do envelope de hélices; comparar massa e rigidez com/sem essas ligações. Manter layout XY, simetria dos motores e coplanaridade dos quatro pés. Verificar um único sólido fechado se monobloco; não mascarar defeitos por reparação indiscriminada de malha.

## 06 — Validação geométrica e documentação

Verificar dimensões XY/Z, distâncias entre centros, diâmetros, espessuras mínimas, alinhamento de motores, folgas radiais e axiais, colisões, volume, número de sólidos, integridade B-rep e malha fechada. Usar envelopes auxiliares de motor/FC/hélice/bateria apenas para análise, excluindo-os da peça exportada. Verificar pés coplanares e centro de massa CAD (somente chassi); não confundir com centro de gravidade do drone completo. Gerar vista superior, lateral, inferior, isométrica e cortes A-A transversal braço, B-B longitudinal radial, C-C FC, D-D alojamento e anel. Cotar ângulo, desnível, interfaces, fios, parede e altura do anel. Registrar parâmetros pendentes.

Exportar arquivos nativos .sc (ou extensão real), STEP e STL em mm, com tesselação suficiente para alojamentos e anéis. Validar reimportação e dimensões. Gerar arquivos para cada variante, sem sobrescrever anteriores. Relatar limitações reais do SolidCraft caso não consiga gerar loft, fillets, cortes ou exportações.

## 07 — Fatiamento comparativo headless

Usar Creality Print CLI 7.3.3.6465, já confirmado para --cli --help. Fatiamento completo ainda requer confirmação por resultados locais. Identificar Machine correto e bico, resolver heranças dos JSONs sem alterar originais. Utilizar os perfis Minidrone57.json e Minidrone57_ABS_filamento.json após validação. Não escolher impressora arbitrariamente. Testar orientação de voo e invertida (anéis/plataforma para mesa quando viável), verificando balanços, ilhas, início de extrusões, suportes, pontes, anisotropia e aderência. A inclinação nominal de 35,93° em relação à mesa pode exigir suporte; não presumir impressão sem suporte. Se preciso avaliar chanfros e orientação alternativa. Não alterar geometria XY para facilitar impressão sem registrar variante.

Comando modelo (variáveis com caminhos reais, saída exclusiva por variante/orientação):

```bash
creality-print --cli --slice 0 \
  --load-settings "$MACHINE_JSON;$PROCESS_JSON" \
  --load-filaments "$FILAMENT_JSON" \
  --need-gcode-file --need-business-report \
  --outputdir "$OUTPUT_DIR" --debug 3 \
  --logfile "$LOG_FILE" "$MODEL_STL"
```

Não usar --no-check. Registrar timeout, código de saída, logs, G-code, business-report.json e configurações efetivas. Comparar variantes sob o mesmo perfil e orientação; se alterar parâmetros, identificar experimento distinto. Conferir paredes realmente fatiadas, camadas, suportes, temperaturas, velocidade, brim e limites da impressora. Não enviar arquivos à impressora nem iniciar impressão. Se perfis ou Machine faltarem, concluir CAD e registrar bloqueio do fatiamento.

## 08 — Relatório e entrega

Tabela V1-B (se disponível), V2D-A, V2D-L: massa CAD, massa fatiada da peça, suporte, consumo total, tempo, espessuras, folgas, orientação, advertências, integridade, riscos e pendências. Quantificar economia percentual relativa à referência real; não inventar medições. Selecionar variante recomendada equilibrando leveza, rigidez presumida, proteção e fabricabilidade. Propor ensaios físicos posteriores: encaixe dos calibradores, pesagem, inspeção de camadas, flexão e torção comparativas em bancada, pouso controlado sem motores ativos, checagem de folga com hélice girada manualmente e sem alimentação. Nenhum voo autorizado por esta entrega.

Entregar relatório Markdown, parâmetros, arquivos nativos e exportados, renders, cortes, logs, G-code experimental se válido, manifesto SHA-256 e resumo no compartilhamento Windows. Verificar hashes das cópias. Registrar commit/checkpoint quando Git disponível. Classificar como PROJETO PRELIMINAR, APTO PARA INSPEÇÃO HUMANA ou BLOQUEADO, sem declarar aptidão para voo. Informar expressamente resultados físicos ainda necessários: diâmetros escolhidos pelos calibradores, geometria real FC, altura do motor com hélice, envelope da bateria e desempenho estrutural. Não interromper etapas independentes por ausência desses dados; manter parâmetros provisórios identificados.
