# MD57-CAD-003 — protótipo MiniDrone57 V2-D

## PROJETO PRELIMINAR — APTO SOMENTE PARA INSPEÇÃO HUMANA

**Protótipo solicitado: `MD57_V2D_T60_M72.sc`.**
Chassi treliçado, anéis com **Ø60 mm interno**, alojamentos de motor com **Ø7,2 mm**.
Não homologado para voo nem liberado para fabricação final. Não houve transferência,
impressão física, alteração de firmware ou acionamento de motores.

Sessão local: `~/Minidrone57/CAD/V2D/20261201_161059`.
Entrega completa junto ao prompt: `Chassis V2/CAD/V2D/20261201_161059/`.
Há cópias de acesso rápido do protótipo .sc, STEP, STL, desenho e imagem
diretamente em `Chassis V2/`.

## 1. Instruções incorporadas durante a execução

1. O roteiro original foi preservado e seu SHA-256 registrado.
2. O operador informou hélices de 57 mm de ponta a ponta e pediu anel de 60 mm.
   Foi adotado **diâmetro interno de 60**, mantendo parede radial de 1,2:
   externo **62,4 mm**, folga radial estática nominal **1,5 mm**.
   A versão inicial de 61/63,4 permanece no histórico, não é a versão final.
3. O operador pediu treliças com diagonais de 45°. Criou-se a variante **T**
   com estrutura Warren **no plano inclinado do braço**: 45° em relação ao
   eixo longitudinal local. Não é 45° medido em relação à mesa nem à vertical.
4. O operador escolheu o furo **7,2 mm**, amostra M3. Aplicado aos quatro motores.
   A tabela do calibrador continua sem medidas físicas; não foi declarada
   calibração experimental concluída. Calibradores e V1-B não foram alterados.

## 2. Ambiente, inventário e preservação

- Host `cadserver`, Debian 13 x86-64; SolidCraft MCP headless, RTK **1.3.0**,
  Creality Print **7.3.3.6465**. Versão, ajuda e comando de leitura RTK foram testados.
- RTK usado explicitamente nos comandos compatíveis e no encaminhamento dos scripts;
  operações CAD executadas diretamente no MCP. Logs completos não foram suprimidos.
- Pastas reais: `~/Minidrone57` e `~/Minidrone57-Windows`; compartilhamento montado
  `vboxsf` com acesso de escrita. Trabalho local e cópia explícita verificada.
- Perfis personalizados foram encontrados em `Perfil Processo Creality Print/`,
  após reorganização dos arquivos pelo usuário. Os calibradores estão em
  `CAD/Calibration/Native/`.
- Nenhum nativo completo V1-B foi localizado. Não se inventou massa ou referência
  estrutural V1-B. A referência efetiva de comparação é a variante A desta sessão.
- Perfis Machine/Process/Filament resolvidos da homologação local anterior foram
  copiados para `Slice/Perfis/`; os parâmetros fornecidos foram comparados às
  cópias resolvidas. Machine identificado: **Creality K1C, bico 0,4 mm**, área
  220 × 220, altura 250. Não houve escolha arbitrária de outra máquina.
- SHA-256 dos originais em `Manifestos/entradas.json` e conferência de preservação
  em `Manifestos/originais_preservados.json`. Nenhum outro MCP ou projeto foi editado.

## 3. Arquitetura e referências Z

True X preservado: diagonal entre motores **95 mm**; centros
**(±33,587572, ±33,587572)**; distância adjacente **67,175144 mm**.
Envelope final **129,575144 × 129,575144 × 26,5 mm**.
Separação entre anéis vizinhos: **4,775144 mm**.

Cada quadrante tem **um único braço principal descendente**. Não há um segundo
chassi inferior. O quadrante mestre foi construído e validado, depois replicado
por **padrão circular de 90°**, e unido a **uma única plataforma central**.
O padrão das aberturas da treliça também é circular, não quatro braços desenhados
manualmente.

| Referência | Z, mm | Status |
|---|---:|---|
| Plano de contato dos quatro pés | 0 | definição CAD; coplanar |
| Base apoiada do motor / batente inferior | 3 | hipótese de montagem |
| Alojamento tubular | 3…9 | geometria CAD |
| Linha média do braço na ponta | 3,5 | referência CAD |
| Linha média do braço na raiz | 20,5 | referência CAD |
| Desnível entre essas linhas médias | 17 | nominal ajustável |
| Plataforma, faces inferior/superior | 19,7 / 21,3 | CAD |
| Plano FC sob os apoios inferiores | 16,2 | hipótese de montagem |
| Topo do corpo de motor de 17 mm | 20 | motor real pendente |
| Plano de hélice | 24 | hipótese, não medição |
| Envelope axial de hélice | 23,3…24,7 | hipótese, não medição |
| Anel de proteção | 21,5…26,5 | contém o envelope assumido |
| Bateria reservada, sem suporte definitivo | 3…11 | placeholder 30 × 18 × 8 |

**Decisão de interface:** apoios FC de Ø6,5 × 3,5 ficam **sob a plataforma**,
preservando pitch 25,5 e furos Ø3,0 provisórios. Isso evita colocar placa e
fixadores na mesma faixa axial presumida das hélices/anéis, pois suas projeções
XY são próximas. Acesso previsto por baixo. Não é alegação de compatibilidade
com a FC real, seus componentes, USB ou bateria: essas interfaces precisam ser medidas.

Braço: raiz alargada até 8, trecho nominal de largura 5. A referência inclinada
tem projeção 23,458369 mm, comprimento 28,970590 mm e ângulo **35,930395°**
em relação à horizontal. A espessura da parte inclinada é medida **normal**
à linha do braço: 2,4 em A/T e 2,0 em L. O pequeno engaste plano na plataforma
tem espessura vertical igual ao parâmetro do braço. As sobreposições de união
foram incluídas, portanto o comprimento livre não é 28,97.

Cada anel tem duas ligações curtas de Ø2,4 à raiz, **abaixo do envelope de
rotação**, não raios no plano da hélice. Nenhuma ponte entre anéis foi necessária
para obter um sólido único; não se atribuiu rigidez comprovada a essa escolha.

## 4. Alojamentos, pés e retenção

- Alojamentos **ID7,2 / OD9,5**, altura 6: parede radial nominal **1,15 mm**.
- Pé integrado de Z0 a3, passagem inferior **Ø5,5** e ombro de apoio do motor.
  Não há fundo maciço fechando os fios.
- Janela radial de fios **3 mm**, Z1…4,5, voltada para fora; raio **0,3** nas
  bordas verticais externas. Reservado caminho acima do chão, sem afirmar que
  terminais e fios reais já foram acomodados.
- O ombro é um batente axial inferior, não um sistema completo de travamento
  superior. Retenção para impactos, remoção do motor e alívio de tração exigem
  inspeção/ensaio. Não confiar exclusivamente em atrito não medido.

## 5. Variantes e treliça

| Variante final | Volume CAD, mm³ | Massa ABS CAD, g | Economia contra A | COM Z, mm |
|---|---:|---:|---:|---:|
| A60_M72 | 8851.781091 | 9.205852 | 0.000% | 19.088900 |
| L60_M72 | 8615.826623 | 8.960460 | 2.666% | 19.202925 |
| T60_M72 | 8704.914730 | 9.053111 | 1.659% | 19.217558 |

V1-B: **indisponível para comparação real**.

- **A60_M72:** referência maciça, largura5, espessura normal2,4, raiz8.
- **L60_M72:** apenas espessura reduzida para2,0; largura preservada. Não houve
  redução simultânea indiscriminada de largura e espessura.
- **T60_M72:** referência A com **três células triangulares arredondadas por braço**,
  duas longarinas contínuas de1,2 e diagonais de1,2, raio de canto0,4.
  As diagonais retas são de45° no plano local. Ponta e raiz permanecem maciças.
  Os vazados não atravessam alojamentos ou engastes críticos.

A treliça retira **146,866360 mm³ / 0,152741 g**, aproximadamente **1,66%** da massa
total de A. A economia é modesta porque os quatro anéis completos já representam
aproximadamente **4,80 g**, mais de metade da massa do chassi.
Não foi reduzida a parede/altura de proteção para perseguir uma meta de massa.
T está ligeiramente acima da meta exploratória de 9 g; isso não é ocultado por
arredondamento. L fica abaixo de9, mas sua espessura menor exige cautela estrutural.

**Não é demonstrável que retirar material mantenha a mesma resistência.**
As longarinas e diagonais preservam caminhos de carga, mas os vazados criam
redistribuição de tensões, menor rigidez fora do plano e riscos de torção/fadiga.
Não houve FEA nem ensaio. T é o protótipo de inspeção pedido pelo operador;
A deve ser mantida como controle para os ensaios comparativos.

## 6. Validação CAD

- Um corpo e uma casca fechada por variante, volume positivo.
- Nativos finais reabertos; T tem33 features, sete sketches, todos **DOF0**,
  sem erros ou warnings de feature.
- Centros/eixos e diâmetros verificados por `body_topology`: motores verticais
  Ø7,2 em Z3…9; anéis de raio interno30 e externo31,2 em Z21,5…26,5;
  FC em(±12,75,±12,75), Ø3,0.
- STEP das três variantes finais reimportado: zero erros, sólido fechado,
  envelope e volume iguais ao nativo dentro da tolerância de0,001%.
- STL de voo e invertido de cada variante validado independentemente:
  componente único, zero arestas abertas/não-manifold, orientações consistentes,
  zero triângulos degenerados. Desvio volumétrico de malha cerca de0,05%.
- Não se fez reparação indiscriminada da malha. Os modelos vieram de B-rep fechado.
- Teste de interferência em cópia temporária/dry-run: quatro envelopes Ø57 de hélice,
  quatro motores Ø7 ×17, placa FC29 ×29 ×1,6 sob a plataforma e bateria30 ×18 ×8:
  **zero interferências, zero pares pendentes**, nas hipóteses informadas.
  O aumento posterior do furo de7,1 para7,2 somente removeu material e preserva
  essa conclusão geométrica. Isso não valida componentes reais ainda não medidos.
- Centro de massa calculado é **somente do chassi**, não CG do drone completo.

Lofts e fillets reais do MCP foram usados; concordâncias laterais R1,5 e
bordas de fios R0,3 foram concluídas. Cortes/documentação com superior, inferior,
lateral, frontal, isométrica e seções A transversal, B radial, C FC, D motor/anel.
O motor/anel aparece em seção com separação vertical real; não é um vazio
desconectado no sólido, pois a união é pelo braço e ligações fora desse corte.

Limitações de documentação: cortes radiais aparecem girados pela orientação
automática do motor de desenho; existem cota associativa Ø60 e notas dimensionais,
não cotagem toleranciada completa de fabricação. Páginas finais não exportaram
objetos para fora da folha.

## 7. Fatiamento comparativo CLI

Doze experimentos **finais M72**: A/L/T, voo/invertido, perfil original sem
suporte/variante explícita com suporte normal automático a45°. Todos retornaram
**código0**, porém isso **não significa imprimibilidade**.

**Todos os seis casos sem suporte receberam aviso de regiões flutuantes e foram
reprovados para fabricação.** Os seis casos com suporte terminaram sem esse aviso;
continuam experimentais e dependem da inspeção de remoção/acesso e integridade.

| Variante | Orientação | Experimento | Peça estimada, g | Suporte estimado, g | Brim estimado, g | Consumo total, g | Tempo | Camadas emitidas | Avaliação |
|---|---|---|---:|---:|---:|---:|---|---:|---|
| A60_M72 | invertido | sem_suporte | 8.505 | 0.000 | 1.130 | 9.64 | 1h 40m 57s | 165 | FLUTUANTE / REPROVADO |
| A60_M72 | invertido | suporte45 | 8.505 | 5.503 | 0.984 | 14.99 | 2h 5m 59s | 293 | experimental; sem aviso |
| A60_M72 | voo | sem_suporte | 8.544 | 0.000 | 0.341 | 8.88 | 1h 33m 35s | 165 | FLUTUANTE / REPROVADO |
| A60_M72 | voo | suporte45 | 8.544 | 23.992 | 0.175 | 32.71 | 3h 7m 1s | 279 | experimental; sem aviso |
| L60_M72 | invertido | sem_suporte | 8.277 | 0.000 | 1.130 | 9.41 | 1h 38m 52s | 165 | FLUTUANTE / REPROVADO |
| L60_M72 | invertido | suporte45 | 8.277 | 5.522 | 0.984 | 14.78 | 2h 4m 24s | 294 | experimental; sem aviso |
| L60_M72 | voo | sem_suporte | 8.301 | 0.000 | 0.341 | 8.64 | 1h 31m 35s | 165 | FLUTUANTE / REPROVADO |
| L60_M72 | voo | suporte45 | 8.301 | 23.989 | 0.175 | 32.47 | 3h 5m 14s | 279 | experimental; sem aviso |
| T60_M72 | invertido | sem_suporte | 8.367 | 0.000 | 1.130 | 9.50 | 1h 41m 47s | 165 | FLUTUANTE / REPROVADO |
| T60_M72 | invertido | suporte45 | 8.367 | 5.617 | 0.984 | 14.97 | 2h 9m 11s | 293 | experimental; sem aviso |
| T60_M72 | voo | sem_suporte | 8.407 | 0.000 | 0.341 | 8.75 | 1h 34m 25s | 165 | FLUTUANTE / REPROVADO |
| T60_M72 | voo | suporte45 | 8.407 | 24.150 | 0.175 | 32.73 | 3h 11m 9s | 279 | experimental; sem aviso |

Massas **por peça/suporte/brim** foram reconstruídas somando a extrusão positiva
dos movimentos com deposição, por `TYPE`, usando filamento1,75 e densidade1,04.
São estimativas de deposição, não pesagem nem relatório business. O consumo
total e o tempo vieram do rodapé estatístico do próprio G-code. Pequenas diferenças
de soma decorrem de arredondamentos. Fluxo0,95, geometria de trajetórias e tesselação
explicam diferenças entre massa CAD e massa prevista de deposição.

Camadas emitidas com suporte são mais numerosas porque a base herdada permite
altura independente de suporte; o parâmetro nominal do modelo permanece0,16.
Não se confundiram essas camadas com aumento de altura ou mudança de escala.

### Parâmetros e verificações efetivas

- Machine **K1C 0,4**, Process original e Filament ABS: heranças preservadas nas
  fontes e resolvidas nas cópias. Variante suporte altera `enable_support=1`,
  nome/id do experimento e limiar45; os demais parâmetros pedidos são mantidos.
- Comparação dos parâmetros personalizados com o bloco efetivo de cada G-code:
  **zero divergências**, considerando a alteração de suporte explicitamente identificada.
- Camada0,16 / primeira0,20; linhas0,40; Arachne; três paredes; cinco camadas
  topo/fundo;100% retilíneo; brim8 com distância0,075.
- Bico250; mesa105 inicialmente/100 demais; ventilador inicial0 nas cinco primeiras
  camadas, faixa normal0–10 e pontes/balanços30 conforme configuração.
- Externa30, interna45, sólido/esparso50, topo30, pontes20, primeira20 mm/s.
  Acelerações externa500, interna1000, primeira500. Velocidades/acelerações de
  suporte e deslocamento continuam herdadas, não foram homologadas fisicamente.
- Todos os movimentos explícitos XY/Z interpretados, incluindo arcos G2/G3,
  permanecem nos limites220 ×220 ×250. As macros do firmware não foram expandidas.
- Verificações de validade habilitadas, `no_check=0`; nunca usado `--no-check`.
  Timeout900 s por trabalho, não atingido. Comandos, duração, CPU e pico RSS
  estão em cada `Slice/*/execucao.json`; logs completos preservados.
- A CLI novamente **não gerou business-report.json**, apesar da opção solicitada.
  Foram preservados `result.json`, estatísticas do G-code e auditorias; não se
  fabricou um business report substituto.
- Mesa herdada **Cool Plate**: confirmar material real da superfície e compatibilidade
  com105°C. Macros `START_PRINT`/`END_PRINT` exigem revisão no firmware real.

### Orientação recomendada para estudo

Para T, **invertida com suporte45** reduz consumo de32,73 para14,97 g contra voo
com o mesmo suporte. Tempo estimado2h09m11s, contra3h11m09s.
Isso é melhor para estudo de fabricação, não uma liberação para impressão.
Há suporte dentro/próximo de alojamentos, pés e vazados; sua remoção pode danificar
paredes de1,15 e diagonais de1,2. Conferir visualmente as interfaces e acessos.

Renders `T60_M72_trajetorias_Z*.png` são reconstruções das trajetórias do G-code,
com suportes em cinza. As malhas invertidas têm rotação rígida de180° em X e
translação paraZ0, sem espelhamento, alteração de escala ou inversão das normais.

## 8. Arquivos e reprodução

- **Protótipo principal:** `Native/MD57_V2D_T60_M72.sc`, STEP/STL homônimos.
- Referências A e L: mesmos caminhos com `A60_M72` e `L60_M72`.
- `Drawings/`: PDFs; `Renders/`: vistas e cortes reais do modelo.
- `Reports/parametros_finais.json`: valores finais; `validacao_solidcraft.json`,
  `validacao_malhas_finais.json`, `comparacao_fatiamento.json`: evidências.
- `Logs/MD57_V2D_*_M72_reconstrucao.json`: scripts exportados pelo SolidCraft
  para reconstrução da **geometria final**. Usar esses, não o gerador histórico
  `modelo.py`, que documenta a variante inicial61/7,1 anterior às correções do operador.
- O plano do sketch Warren acompanha a orientação nominal do braço; alterar
  desnível/comprimento exige reorientá-lo e repetir as verificações.
- `Checkpoints/`: quadrante antes da replicação; `Slice/`: G-code experimental,
  perfis, logs, comando/recursos e auditoria de cada caso.
- Arquivos sem sufixoM72 e os fatiamentos anteriores correspondem a etapas históricas
  com motor7,1, preservadas para rastreabilidade. **Não são a seleção final.**
- Nenhum corpo auxiliar de hélice, placa, motor ou bateria acompanha os STL finais.
- Nativos mantêm parâmetros e desenhos. Seu nome interno histórico pode ser
  `MD57_V2D_A`; o arquivo, as notas e parâmetros identificam a variante real.

## 9. Pendências obrigatórias e ensaios posteriores

| Item | Situação |
|---|---|
| Hélice57 / anel interno60 | diâmetros informados/definidos pelo operador; validar folga sob flexão |
| Alojamento7,2 | seleção do operador, M3; falta medição registrada/ensaio desta geometria com pé |
| FC pitch25,5, furo3, placa29 | provisórios; medir placa, componentes, USB e fixadores |
| Corpo motor17, plano hélice24 | hipóteses; medir motor com hélice instalada e envelope axial real |
| Bateria30 ×18 ×8 | envelope reservado, não medida real nem suporte definitivo |
| Retenção axial e fios | verificar sem força, sem hélice e sem alimentação |
| Rigidez/fadiga/impacto | não comprovadas; não há FEA nem ensaios |
| Remoção de suportes e linhas da treliça | inspecionar visualizador e peça antes de usar |

Ensaios propostos, não executados: encaixe com calibradores e motores reais;
pesagem; inspeção de camadas; flexão vertical e torção A/T/L com carga comparável;
pouso controlado sem motores ativos; teste de alívio de tração; giro manual da
hélice sem alimentação verificando folga em todo o curso e sob pequena flexão.
**Nenhum voo autorizado.**

## 10. Integridade, Git e backup

Os originais foram reconferidos por SHA-256. `Manifestos/SHA256SUMS.txt` cobre
os arquivos do pacote, exceto o próprio manifesto, Git e comprovantes posteriores.
O pacote tem repositório Git independente, commit e backup completo com SHA-256
e restauração verificada. Os caminhos, hashes e contagens finais são registrados
no comprovante de entrega junto ao prompt. Não se declarou sucesso apenas pela
existência de G-code.
