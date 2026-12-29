# MD57-FPV-001 — Investigação da integração de câmera FPV

> Relatório histórico; ver `FPV-001-Investigacao-r02.md` e FPV-002–004 para a
> revisão vigente. Atualização FC-004: PWM 16000 Hz foi gravado e verificado,
> sem homologação ou ensaio de vídeo/RF.

**Data:** 2026-12-02  
**Escopo:** investigação documental, sem acesso à FC ou intervenção física.  
**Status:** câmera não identificada; compatibilidade elétrica e mecânica pendente.

## Parecer executivo

A instalação de vídeo analógico é **funcionalmente plausível**, pois a captura
histórica Betaflight 4.4.3 reporta OSD MAX7456 (30 × 13) e `feature OSD`. Porém,
não há esquema oficial JHEMCU nem pinout comprovadamente correspondente à
revisão F411 BRUSH do MiniDrone57. Logo, **nenhum pad CAM/VIDEO, VTX, GND ou
alimentação pode ser indicado para soldagem ainda**.

Melhor caminho pretendido, condicionado à identificação da câmera e confirmação
dos pads na mesma revisão: usar o OSD integrado no caminho
`CVBS da câmera → entrada MAX7456 → saída MAX7456 → entrada CVBS do VTX`.
Isso só é possível se a AIO expuser vídeo composto entre câmera e transmissor
e a FC expuser entrada e saída de vídeo utilizáveis. Se a AIO não expuser os
dois lados de vídeo, a alternativa prática é usá-la independente, sem OSD.
Não abrir a câmera, cortar trilhas ou soldar até obter modelo e documentação.

Alimentação direta pela LiPo 1S ou pelo BEC de 5 V não está autorizada por esta
análise: a faixa de entrada e consumo da câmera são desconhecidos. Alegações de
revendedor para a F411 BRUSH indicam BEC 5 V/1,5 A, mas não há datasheet JHEMCU
da revisão nem medida de corrente disponível para provar a capacidade
remanescente. Não usar USB como fonte da câmera/VTX sem especificação do
circuito e verificação elétrica posterior.

## Evidências da controladora

Classificações: `CONFIRMADO_POR_CODIGO_FONTE`,
`CONFIRMADO_POR_DOCUMENTACAO`, `RELATADO_POR_REVENDEDOR`,
`INFERENCIA_TECNICA`, `PENDENTE`.

| Item | Evidência | Estado e limite |
|---|---|---|
| OSD | Dump prévio tem `feature OSD`; `status` histórico reporta `OSD: MAX7456 (30 x 13)` | `CONFIRMADO_POR_DOCUMENTACAO` da captura histórica; não prova pads disponíveis nem funcionamento atual |
| Entrada/saída CVBS | Nenhum esquema/manual oficial específico da F411 BRUSH foi localizado; dump CLI não identifica pads de vídeo | `PENDENTE`; não inferir pads da presença do MAX7456 |
| GND vídeo | Não há pinout específico confirmado | `PENDENTE`; usar somente GND identificado por documentação/foto inequívoca da revisão |
| Alimentação | Anúncio comercial da F411 BRUSH declara entrada de bateria 1–2S (3–8,7 V) e BEC 5 V/1,5 A | `RELATADO_POR_REVENDEDOR`; isso não identifica pads/rails físicos da unidade MiniDrone57, nem confirma corrente disponível em cada pad, topologia do regulador, corrente já consumida, proteção ou saída de alimentação pela USB |
| UART1 | CLI mostra recursos lógicos `SERIAL_TX 1 B06`, `SERIAL_RX 1 B07`; `serial 0 0 ...` sem função serial habilitada | UART1 parece livre **no firmware capturado** (`CONFIRMADO_POR_DOCUMENTACAO`), mas pads físicos e continuidade não confirmados; preservar |
| UART2 | `SERIAL_TX 2 A02`, `SERIAL_RX 2 A03`, `serial 1 64 ...`, `serialrx_provider=CRSF` | Configuração histórica indica UART2 para Serial RX/CRSF; não remapear |
| SmartAudio/IRC Tramp | Betaflight 4.4 documenta controle analógico VTX por periférico UART, TX→controle do VTX e VTX table. A captura inclui task `VTXCTRL` mas `vtxtable bands/channels/powerlevels=0`, `vtx_band/channel/power/freq=0`; UART1 sem função | Compatibilidade disponível no firmware genérico é plausível (`CONFIRMADO_POR_CODIGO_FONTE`); suporte da build/dispositivo e interface física não demonstrados. Sem tabela VTX não configurar controle |
| Firmware | Dump prévio identifica Betaflight 4.4.3, board `JHEF411`; inclui advertências `NO CONFIG FOUND` contextualizadas | Captura histórica; nesta tarefa não foi feito novo acesso à FC |
| Alimentação USB | Sem documentação de rails/pads ou corrente de saída por USB | `PENDENTE`; USB não é fonte presumida para câmera/VTX |

### Pinagem lógica reportada (não é padout físico)

| Recurso | Mapeamento de firmware | Uso atual/possível |
|---|---|---|
| UART1 | TX PB6 / RX PB7 | Sem periférico configurado no dump; candidato lógico a SmartAudio/Tramp somente após confirmação de pads e protocolo |
| UART2 | TX PA2 / RX PA3 | CRSF/Serial RX; preservar |
| CAM/VIDEO IN, VTX/VIDEO OUT, GND, 5 V/rail | Nenhum pino foi identificado pela captura CLI | Desconhecido; não soldar com base apenas nesta investigação |

O Manual/diagrama oficial encontrado para F411ELVTX é de uma placa brushless
distinta e não é aplicável à F411 BRUSH. Fotos e análises do projeto MicroDrone
mostram contexto de uma placa marcada F411 BRUSH, mas não demonstram que seja a
mesma revisão/unidade; os documentos de origem explicitamente não homologam
trilhas, pads ou tensões.

## Câmera AIO: dados a obter

Sem abrir ou dessoldar, enviar fotos nítidas de todos os lados, etiqueta e
conector/fiação, além de caixa/manual/link de compra. Registrar:

- fabricante e modelo/revisão;
- dimensões, massa da câmera completa, antena e chicote;
- faixa de entrada absoluta e consumo/corrente de pico por tensão;
- potência RF por modo e eventuais limites térmicos;
- PAL/NTSC e saída CVBS;
- bandas/canais/frequências exatos e método de seleção;
- tipo/conector de antena e antena apropriada;
- sinais/documentação dos fios/pads: alimentação, GND, vídeo da câmera, vídeo
  para o VTX, controle (SmartAudio/Tramp) e botões;
- se o conjunto tem entrada externa de vídeo ou se câmera e VTX são ligados
  internamente sem acesso.

Não assumir potência de 25 mW, alimentação 1S direta, compatibilidade
SmartAudio/Tramp ou pinos por cor do fio.

## Opções e diagramas funcionais

Os diagramas são blocos conceituais; nomes entre colchetes são interfaces a
confirmar, não pads afirmados na FC.

### A — AIO independente (menor intervenção)

```text
LiPo 1S ── fonte compatível/medida ──> AIO (câmera + VTX) ──5,8 GHz──> receptor de vídeo
GND comum ───────────────────────────> AIO
Vídeo/OSD da FC: não utilizado
```

Vantagem: mantém FC/UART intactos e reduz intervenções de sinal. Desvantagem:
sem OSD da FC e com alimentação/ruído ainda por validar. Alimentação direta
somente se a faixa do modelo cobrir a bateria 1S plenamente carregada e no
limite inferior previsto, e se a fonte suportar a corrente de pico. BEC da FC
só após identificar pad e confirmar capacidade de corrente residual.

### B — OSD MAX7456 (preferida se AIO expuser os sinais)

```text
[CVBS OUT câmera] ──> [CAM/VIDEO IN FC] ──> MAX7456 ──> [VTX/VIDEO OUT FC]
                                                                  │
                                                 [CVBS IN do VTX da AIO]
AIO +/GND <── fonte aprovada; GND de sinal comum conforme documentação
```

Só usar se a câmera e o transmissor permitirem separar/intercalar esses nós,
com nível de vídeo composto compatível e sem duplicar drivers de vídeo. Se a
AIO não tiver entrada de vídeo exposta, não assumir que um fio de vídeo pode
ser interceptado. Não cortar trilha, remover componente ou modificar a placa
da câmera. Pads da FC também precisam ser identificados na revisão física.

### C — Alimentação filtrada (opção posterior, após medir)

```text
rail aprovado ──> filtro LC dimensionado ──> AIO
       └──────── GND comum ────────────────> AIO e referência de vídeo
```

Filtro só se medições isolarem ruído conduzido na alimentação; dimensionar
indutor, capacitor, corrente de pico, queda DC, corrente de ripple e
ressonância com dados da câmera e fonte. Um filtro inadequado pode causar
queda de tensão/reinício. Capacitor de desacoplamento deve respeitar
especificação/polaridade/tensão e ser montado próximo à carga. Nenhum valor de
componente pode ser escolhido antes de conhecer o modelo, tensão e consumo.

## OSD atual e proposta de layout

Valores do backup histórico `dump-all-pre.txt`; não foram aplicados:

- `feature OSD`; hardware reportado MAX7456; `vcd_video_system=AUTO`.
- Canvas reportado 30×13 (formato efetivo NTSC no estado detectado, mas depende
  de sinal/standard da câmera). Confirmar PAL/NTSC da câmera antes de ajustar.
- `osd_vbat_pos=2282` (posição habilitada no perfil OSD 1).
- `osd_tim_1_pos=2392` (timer 1 habilitado no perfil OSD 1).
- `osd_warnings_pos=14665` (avisos habilitados nos perfis OSD, conforme flags
  de visibilidade do Betaflight 4.4).
- RSSI, LQ, modo, throttle e nome da aeronave estão sem posição habilitada no
  dump (`234`); telemetria/link e canais não foram validados.
- `current_meter=ADC`, `ibata_scale=170` e `osd_current_pos=2434` indicam que
  corrente aparece configurada para exibição no OSD 1; **a calibração e a
  medição física não estão confirmadas**. Ocultar corrente e mAh até comparar
  com instrumento calibrado; não tratá-los como dados válidos.
- `osd_avg_cell_voltage_pos=355` sem flag de visibilidade; não aparece ativa.
- Horizonte artificial não está habilitado (`osd_ah_pos=78`, sem flag de perfil).

Layout minimalista proposto para indoor, sem aplicar:

| Região | Elementos |
|---|---|
| Superior esquerdo | Nome curto `MD57` e modo (quando o modo estiver efetivamente configurado) |
| Superior direito | Tensão de bateria; alerta de baixa tensão |
| Inferior esquerdo | Timer de voo |
| Inferior direito | Throttle, se ajudar no ensaio |
| Centro/área segura | Warnings, sem sobrepor o centro da imagem |
| Opcional | Link Quality CRSF, apenas após validar tráfego e métrica recebida |

Deixar corrente/consumo ocultos até calibrar; RSSI não substitui LQ sem verificar
qual métrica o receptor fornece. Horizonte artificial é opcional para indoor e
depende de acelerômetro calibrado; manter fora do layout inicial para reduzir
poluição visual. Margens, safe area e legibilidade devem ser conferidas em
óculos/monitor e com a câmera no formato real.

## Massa, consumo, energia e calor

**Estimativa da unidade do operador:** indeterminada, pois modelo e dados da
câmera são desconhecidos. Não calcular autonomia total com valores genéricos.
Pesar o conjunto real (câmera + VTX + antena + cabo + suporte). Massa total
adicionada = soma desses componentes, descontando suportes/cabos removidos.

Como exemplo exclusivamente ilustrativo de classe, a página comercial da
Eachine TX06 anuncia aproximadamente 2,8 g, faixa 3,3–5,5 V e 280 mA. Não
atribuir esses números à câmera do operador nem tratá-los como especificação
validada. A 3,7 V, 280 mA corresponderiam a cerca de 1,04 W elétrico
(estimativa aritmética); não incluem consumo do FC, motores nem perdas do
regulador. Aumento de autonomia deve ser medido:

`fração de capacidade consumida pela câmera = I_câmera × tempo / capacidade útil da bateria`.

### Procedimento futuro, sem execução nesta etapa

1. Identificar câmera e controladora/revisão visualmente; pesar câmera, antena,
   chicote e suporte em balança adequada; registrar bateria/capacidade/estado.
2. Com FC/motores sem acionamento, medir corrente da FC sem câmera, corrente da
   câmera isolada em fonte dentro da faixa oficial, e corrente total após
   integração. Usar medidor calibrado em série; registrar tensão na carga,
   corrente média/pico e duração. Não confiar em ADC da FC até calibrar.
3. Avaliar queda de tensão na bateria e no ponto de alimentação da câmera com
   carga eletrônica ou cenário controlado; verificar reinicializações por
   observação de vídeo. Nunca ultrapassar limites publicados dos componentes.
4. Medir temperatura da câmera/VTX, FC e regulador em repouso e na condição de
   ensaio autorizada; usar sensor de contato ou IR com emissividade adequada.
   Comparar exclusivamente com limites documentados dos componentes reais.
5. Testar ruído de vídeo primeiro com motores parados e depois, em campanha
   física separada, com montagem protegida/supervisionada. Para comparação PWM,
   usar a matriz 16000, 8000, 4000, 2000 e 480 Hz **somente após autorização
   específica**; esta investigação não muda PWM nem aciona motores.
6. Registrar canal/frequência, potência, antenas, distância, orientação,
   bateria, frame rate/standard, exposição, imagem base e critério qualitativo
   de ruído. Evitar conflito RF com terceiros.
7. Nunca energizar VTX sem antena adequada conectada e compatível. Não iniciar
   testes RF automaticamente.

Ruído de motores brushed pode ser conduzido pela alimentação e irradiado pelos
cabos; chaveamento a 16 kHz e harmônicos podem aparecer no espectro, mas não
permitem prever interferência sem medição. O PWM de 16 kHz está planejado,
não confirmado como valor atualmente gravado nem homologado.

## Requisitos mecânicos do suporte futuro

- Medir a câmera real e o envelope completo, massa e centro de gravidade antes
  de desenhar o suporte final.
- Manter a lente protegida sem obstruir FOV; proteger antena sem blindá-la nem
  forçar seu conector/cabo.
- Centralizar massa perto do CG e não invadir hélices, motores, receptor ou
  acesso aos conectores.
- Prever ventilação para VTX e reguladores; não envolver transmissor em espuma
  ou material isolante térmico.
- Reduzir vibração sem tornar a câmera móvel; começar, quando montagem permitir,
  com inclinação baixa entre 0° e 15° para indoor.
- Aguardar chassi homologado e medição real para CAD definitivo.

## Pendências para decisão

1. Modelo/fabricante da AIO e fotos nítidas sem desmontagem.
2. Datasheet/manual da câmera: faixa de tensão, corrente média/pico, RF,
   standard, canais, antena, vídeo e controle.
3. Foto frente/verso da F411 BRUSH efetivamente instalada no MiniDrone57,
   revisão/serigrafia legível e macro das bordas/pads; identificar se coincide
   com a placa das fotos do MicroDrone.
4. Documento/pinout correspondente à revisão, ou evidência visual inequívoca
   das marcações CAM/VTX/GND/rails. Não extrapolar a F411ELVTX/F411ELRS.
5. Corrente realmente disponível no BEC depois do consumo próprio da FC e do
   receptor; tensão sob carga e comportamento em 1S.
6. Validação de vídeo CVBS pela entrada/saída do MAX7456 e compatibilidade do
   formato de vídeo.
7. Confirmação posterior de UART1 físico livre e de protocolo de controle
   suportado pela câmera/VTX. UART2 CRSF permanece intacta.

## Fontes e fotografias técnicas

URLs, classificações e documentos consultados estão em
`Pesquisa/FPV/README.md`. A pesquisa anterior do MicroDrone registra ausência
de esquema oficial encontrado especificamente para a F411 BRUSH; as fotos
`IMG_20261129_142550163_HDR.jpg` e `Detalhes f411/IMG_20261130_144525142_HDR.jpg`
mostram componentes/pads de uma unidade de referência, mas não resolvem revisão,
pinagem de vídeo nem tensão. A documentação JHEMCU F411ELVTX encontrada descreve
outra placa brushless e não deve ser usada para ligação.

## Segurança e estado da execução

Nenhuma configuração Betaflight, recurso, UART, firmware ou receptor foi
alterado; não houve ARM, motores, energização de câmera ou teste RF nesta
investigação. O valor PWM 16000 Hz permanece apenas plano experimental, sem
medição/homologação física. A instalação não está pronta para soldagem até
identificar a AIO e confirmar a revisão/pinagem física da FC.
