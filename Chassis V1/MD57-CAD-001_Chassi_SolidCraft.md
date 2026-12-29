# MD57-CAD-001 | MiniDrone57 V1-B
## Prompt operacional para OpenCode + SolidCraft MCP

Atue como engenheiro mecânico especializado em CAD paramétrico e fabricação FDM. Desenvolva efetivamente o chassi protegido MiniDrone57 V1-B, não apenas uma descrição ou um script sem execução. Use SolidCraft MCP para construir, inspecionar e exportar a geometria. Trabalhe por etapas, com checkpoints e evidências. Execute automaticamente as etapas não bloqueadas; não solicite aprovação a cada operação.

## 00 — Ambiente e preservação
- Projeto independente: `~/MiniDrone57`; compartilhamento Windows: `~/MiniDrone57-Windows`. Confirme hostname <host>, usuário, permissões e montagem real do compartilhamento antes de criar arquivos. Não escreva no diretório compartilhado se não estiver montado.
- Use RTK quando compatível, sem truncar erros ou resultados geométricos essenciais. Headroom desativado. Descubra as ferramentas MCP e seus esquemas reais; não invente nomes de comandos, operações ou capacidades.
- Crie, se necessário, `CAD/Native`, `CAD/STEP`, `CAD/STL`, `CAD/Drawings`, `CAD/Renders`, `CAD/Checkpoints`, `Logs`, `Docs`. Inicialize Git se inexistente. Preserve trabalhos anteriores; não altere MicroDrone, BFC ou BFC-F722. Não acesse nem altere controladoras.
- Preserve arquivos nativos e histórico de construção. Faça backup integral verificável, incluindo Git e dependências necessárias à recuperação, em `MiniDrone57-Windows/Disaster-Recovery/` quando a montagem estiver confirmada. Use SHA-256 e teste restauração em diretório separado. Não declare sucesso sem evidência.

## 01 — Parâmetros mestres (mm)
| Nome | Valor inicial | Observação |
|---|---:|---|
| wheelbase | 95 | diagonal entre eixos |
| prop_d | 57 | disco nominal |
| prop_clearance | 2 | radial nominal |
| ring_wall | 1.2 | três linhas de 0.4 |
| ring_h | 5 | altura axial |
| motor_d | 7 | nominal |
| motor_length | 17 | provisório |
| motor_bore | 7.1 | substituir após calibração |
| motor_outer | 9.5 | diâmetro externo |
| motor_mount_h | 6 | altura do alojamento |
| wire_exit | 3 | abertura provisória |
| arm_w | 5 | largura |
| arm_h | 2.4 | espessura |
| arm_root_w | 8 | raiz |
| arm_root_r | 3 | concordância |
| aux_w | 2.4 | reforços auxiliares |
| aux_h | 1.6 | espessura |
| bridge_w | 4 | pontes entre anéis |
| bridge_h | 2 | provisório |
| ring_fillet | 1.5 | apenas onde geometricamente viável |
| fc_platform | 34 | quadrada |
| fc_opening | 20 | abertura central |
| fc_base_h | 1.6 | espessura |
| fc_board_x / fc_board_y | 29 / 29 | referência não confirmada |
| fc_pitch_x / fc_pitch_y | 25.5 / 25.5 | provisório |
| fc_hole | 3 | nominal, calibrar |
| fc_standoff_h | 3.5 | provisório |
| abs_density | 1.04 | g/cm³, confirmar filamento |

Parâmetros derivados: `s=wheelbase/sqrt(2)`, `a=s/2`, `ring_id=prop_d+2*prop_clearance=61`, `ring_od=ring_id+2*ring_wall=63.4`. Distância adjacente 67.1751; coordenadas ±33.5876; folga entre discos 10.1751; entre anéis 3.7751; envelope XY nominal 130.5751 × 130.5751. Origem no centro, +Y frente, +Z para cima; base dos braços Z=0. Furos FC em (±12.75, ±12.75). Use expressões vinculadas quando suportadas. Caso não haja parametrização nativa, mantenha tabela de parâmetros e gerador reproduzível usando operações MCP reais; declare a limitação.

## 02 — Resolver empilhamento vertical antes da geometria final
A posição axial das hélices ainda não foi medida. Crie parâmetros `motor_bottom_z`, `shaft_exposed`, `hub_height`, `prop_plane_z`, `prop_axial_envelope`, `ring_z`. Não invente medidas como verificadas. Para estudo provisório, motor atravessando alojamento de Z=0 a 6, corpo de Z=0 a 17, plano de hélice Z=18, anel Z=15.5 a 20.5. Estes valores são apenas hipótese visual e devem ser substituídos pelas medições. Verifique se o envelope axial real fica protegido; aumente altura se necessário. Fios precisam de saída inferior e espaço livre, sem esmagamento pela bateria. Preveja retenção axial sem pressionar eixo ou tampa do motor. A montagem não pode depender apenas de atrito não validado.

## 03 — Quadrante mestre (+X,+Y)
1. Crie referências do eixo do motor em (a,a), do disco Ø57 e do envelope axial da hélice como corpos auxiliares não exportáveis.
2. Modele alojamento tubular Ø9.5/Ø7.1, altura 6. Faça corte de saída de fios de 3 mm, sem eliminar a retenção. Garanta furo passante ou abertura inferior apropriada.
3. Modele braço radial do centro em direção ao motor, largura 5, altura 2.4, raiz alargada a 8. Use transição suave e raio 3 onde couber. Termine com sobreposição volumétrica positiva no alojamento e na futura plataforma; não use contato tangencial.
4. Modele anel concêntrico Ø61 interno, Ø63.4 externo, altura 5, na posição Z parametrizada. Não preencha o disco. Não arredonde arestas internas de modo a reduzir a folga nominal.
5. Conecte anel ao braço/alojamento por reforços inclinados e/ou nervuras externas. Reforços auxiliares 2.4 × 1.6 como ponto de partida. Nenhum reforço pode atravessar o volume varrido pela hélice. Preferir inclinações imprimíveis (até 45° em relação à vertical); não assumir que um anel suspenso inteiro é imprimível sem suporte.
6. Una os elementos do quadrante. Verifique sólido válido, volume positivo, conectividade, dimensões e interferências. Inspecione vistas superior, lateral e isométrica. Salve checkpoint Q1.

## 04 — Replicação simétrica
Espelhe Q1 no plano YZ (X=0) para obter (-a,+a). Espelhe os dois quadrantes no plano XZ (Y=0) para obter os traseiros. Alternativa: padrão circular de quatro instâncias a 90° se o MCP não suportar espelhamento e a geometria permitir. Não replique a plataforma central nem pontes nesta etapa. Verifique centros, orientação dos furos, volumes iguais, folgas e ausência de duplicatas. Preserve a simetria estrutural; exceções de USB e bateria serão feitas depois. Salve checkpoint Q4.

## 05 — Plataforma central e controladora
Crie uma única plataforma 34 × 34 × 1.6, abertura central 20 × 20, cantos suavizados. Quatro apoios em (±12.75,±12.75), altura provisória 3.5 acima da plataforma, furos Ø3 passantes, diâmetro externo inicial dos apoios 6.5 (ajustar se necessário). Verifique ligamento mínimo em torno dos furos e conexão dos apoios à plataforma. Modele FC de referência 29 × 29 como corpo auxiliar; altura de componentes e posição USB ainda desconhecidas. Reserve acesso ao conector e cabo, isolamento por grommets quando compatível, folga inferior para componentes e parafusos sem contato elétrico. Não presuma que a FC adicional seja idêntica à JHEMCU F411 BRUSH. Crie corte vertical passando por dois apoios e pela FC. Una plataforma aos braços com sobreposição positiva. Salve checkpoint.

## 06 — Pontes, bateria e acabamento
Crie quatro pontes únicas entre anéis adjacentes, largura 4, altura inicial 2, com transições suaves e sem invadir Ø61 interno. Aplique filetes apenas em arestas identificadas por posição/geometria; não selecione índices arbitrários. Se filete falhar, reduza raio local e registre. Crie suporte inferior de bateria com dimensões parametrizadas, rasgos para cinta e retenção; como dimensões da bateria são desconhecidas, use módulo provisório claramente identificado ou deixe a interface preparada. Não bloquear fios, USB ou ventilação. Verifique folga ao solo. Não faça cortes cegos que interrompam braços.

## 07 — Validação CAD e fabricação
- Verifique sólido final único, fechado, sem autointerseções, espessura nula ou componentes desconectados. Se houver peças removíveis, exporte cada uma separadamente.
- Meça entre-eixos, quatro diâmetros internos, furos FC, envelope XY/Z, espessuras, folgas radiais e axiais. Verifique interferência usando corpos auxiliares; considere flexão, tolerâncias e empenamento. A folga nominal não é garantia de segurança.
- Calcule volume real em mm³ e massa = volume × 1.04/1000 g. Anéis isolados têm aproximadamente 4.88 g; meta inicial chassi 9–11 g, otimização futura 7–8 g. Não sacrifique integridade estrutural para cumprir massa. Não declare resistência comprovada sem ensaio.
- Inspecione orientação horizontal, balanços, ilhas suspensas e necessidade de suporte. Se anel elevado exigir suporte excessivo, proponha variante com anéis removíveis impressos planos ou geometria de apoio revisada. Não altere silenciosamente a arquitetura.
- Perfil ABS inicial: bico 0.4, camada 0.16, primeira 0.20, linha 0.40, Arachne, 3 paredes, 5 camadas superiores/inferiores, 100% preenchimento retilíneo, sobreposição 15%, bico 250°C, mesa 105°C inicial/100°C demais, ventilação 0% primeiras 5 camadas e 0–10% normal, pontes até 30%, parede externa 30 mm/s, interna 45, preenchimento 50, primeira camada 20, pontes 20, aceleração externa/primeira 500 e interna 1000 mm/s², brim 8 mm, distância 0.05–0.10 mm. Ajustar ao fabricante e impressora; câmara fechada com exaustão adequada. Não gerar G-code sem perfil real da máquina.

## 08 — Entregáveis
Salve `MiniDrone57_V1B` em formato nativo editável suportado, STEP e STL em mm (malha fina, desvio alvo 0.05 mm se suportado). Exclua corpos auxiliares da exportação de fabricação. Reabra e valide STEP/STL quando possível. Gere desenho dimensionado com vistas superior, frontal, lateral, isométrica e cortes A-A transversal do braço (5×2.4), B-B longitudinal da raiz (8 e R3), C-C FC/apoios/USB, D-D motor/anel/altura de hélice. Gere imagens renderizadas reais do modelo, se disponível. Se ferramenta não suportar desenho ou render, declare e entregue alternativa verificável, sem fingir execução.

Registre em `Docs/MD57-CAD-001_resultado.md` parâmetros finais, alterações, operações executadas, verificações, massa, arquivos e pendências. Faça commit e backup conforme etapa 00. Classifique resultado como PROTÓTIPO CAD PRELIMINAR, NÃO HOMOLOGADO PARA VOO. Não iniciar impressão, firmware ou ensaios físicos. Se bloqueado, preserve checkpoint e informe exatamente o erro e a ação necessária.
