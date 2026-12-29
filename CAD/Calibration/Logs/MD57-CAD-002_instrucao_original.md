# MD57-CAD-002 | Calibração dimensional ABS
## Prompt operacional para SolidCraft MCP

Desenvolva dois corpos de prova independentes, paramétricos e imprimíveis para o MiniDrone57 V1-B. Use operações reais do SolidCraft MCP, descubra capacidades e esquemas antes de executar. Não apenas descreva a modelagem. Trabalhe em etapas com checkpoints. Não altere o chassi principal nem controladoras.

## 00 — Ambiente
Confirme `~/MiniDrone57` e compartilhamento `~/MiniDrone57-Windows`. Use RTK se compatível. Preserve arquivos existentes. Salve em `CAD/Calibration/` com subpastas Native, STEP, STL, Drawings, Renders. Use Git e backup SHA-256 no Disaster-Recovery somente após confirmar montagem real. Não altere outros projetos.

## 01 — Corpo de prova M: alojamentos de motores
Reproduza a geometria local do chassi, não apenas furos em uma placa grossa: cinco alojamentos tubulares de altura 6 mm, diâmetro externo 9.5 mm, diâmetros internos 7.0, 7.1, 7.2, 7.3 e 7.4 mm. Eixos verticais Z, furos passantes. Centros em X=-22,-11,0,11,22 mm, Y=0. Envelope nominal 53.5 × 9.5 mm, sem etiquetas; limite inicial 55 × 12 mm, podendo ampliar para etiquetas. Conecte os alojamentos por pequenas pontes de 2.4 mm de altura, sem invadir os furos. Reproduza a saída de fios de 3 mm e a geometria de retenção local adotada no chassi, se já definida; caso contrário, mantenha passagem inferior aberta e registre a diferença. Evite base fechando os furos. A menor parede radial será 1.05 mm no furo 7.4; inspecione no fatiador se há linhas contínuas.

Identifique cada diâmetro em abas externas, com gravação ou relevo legível (altura 0.32 mm, traço mínimo 0.4 mm), sem alterar o interior dos alojamentos. Se necessário, aumente envelope Y para 16 mm. Verifique que a primeira camada não fecha os furos e que os cinco alojamentos estão conectados. Salve `MD57_Calibracao_Motores`.

## 02 — Corpo de prova F: furos da FC
Crie cinco apoios de diâmetro externo 6.5 mm e altura 3.5 mm sobre base de 1.6 mm, reproduzindo a orientação do chassi. Furos passantes verticais nominais 2.8, 2.9, 3.0, 3.1, 3.2 mm. Centros em X=-16,-8,0,8,16 mm, Y=0. Base 42 × 12 mm, cantos R2, com etiquetas externas legíveis; ampliar se necessário. Não usar rosca impressa como pressuposto. O diâmetro correto depende do parafuso, pino ou grommet real. Caso a fixação final seja diferente, parametrizar e repetir a amostra.

Opcional: criar terceira amostra `MD57_Gabarito_FC_25p5` com plataforma 34 × 34 × 1.6, abertura 20 × 20, quatro apoios em X/Y ±12.75, furos Ø3 provisórios. Serve para verificar espaçamento e encaixe da placa sem energizá-la. Verificar conectividade, ligamentos e acesso USB após confirmação da placa. Não forçar montagem.

## 03 — Validação e exportação
Modele primeiro um alojamento e um apoio, depois replique por padrão linear ou instâncias parametrizadas, alterando apenas os diâmetros internos. Não use espelhamento para criar diâmetros diferentes sem editar parâmetros. Verifique sólidos fechados, furos passantes, dimensões, etiquetas, volume e massa teórica ABS (1.04 g/cm³). Gere vistas superior, lateral, isométrica e corte axial de cada tipo. Exporte arquivos nativos editáveis, STEP e STL em mm, sem corpos auxiliares. Reabra exportações se possível. Se recurso não existir, documente a limitação.

## 04 — Impressão experimental
Use exatamente o perfil do chassi: ABS, bico 0.4 mm, camada 0.16, primeira 0.20, largura 0.40, Arachne, 3 paredes, 5 camadas superiores/inferiores, 100% retilíneo, bico 250°C, mesa 105°C inicial/100°C demais, ventilação 0% primeiras 5 camadas e 0–10% normal, parede externa 30 mm/s, interna 45, preenchimento 50, primeira camada 20, brim 8 mm, distância 0.05–0.10 mm. Compensação XY inicialmente zero; mesma compensação de pé de elefante e fluxo do chassi. Orientação base na mesa, furos verticais. Ajustar temperaturas ao fabricante, usar câmara fechada com exaustão adequada. Não produzir G-code sem perfil confirmado.

## 05 — Protocolo de medição (a executar pelo proprietário)
Deixar esfriar completamente. Remover brim sem alterar furos. Medir diâmetro real dos motores e fixadores; medir furos com pinos calibrados ou instrumento adequado (paquímetro interno pode ser impreciso em furos pequenos). Testar motor desligado, sem hélice, sem forçar ou deformar carcaça. Verificar retenção, facilidade de inserção, folga e saída dos fios. Testar fixador/grommet real sem energizar FC. Não alargar amostras antes de registrar resultados. Repetir a amostra escolhida se houver variação significativa.

| Amostra | Nominal mm | Medido mm | Encaixe | Observações |
|---|---:|---|---|---|
| M1 | 7.0 | | | |
| M2 | 7.1 | | | |
| M3 | 7.2 | | | |
| M4 | 7.3 | | | |
| M5 | 7.4 | | | |
| F1 | 2.8 | | | |
| F2 | 2.9 | | | |
| F3 | 3.0 | | | |
| F4 | 3.1 | | | |
| F5 | 3.2 | | | |

Selecionar o menor alojamento que permita inserção segura e retenção adequada, sem deformação. Selecionar furo FC conforme fixador e isolamento pretendidos, não necessariamente o menor. Registrar diâmetro CAD escolhido, erro dimensional, lote de ABS, impressora e perfil. Não aplicar compensação global automaticamente; atualizar parâmetros locais `motor_bore` e `fc_hole` do MD57-CAD-001 somente após autorização e evidência física.

## 06 — Encerramento
Entregar arquivos, desenhos, imagens reais se suportadas e `MD57-CAD-002_resultado.md` com validações, massa, limitações e tabela de medições em branco. Commit e backup verificável. Estado final: AMOSTRAS CAD PRONTAS PARA IMPRESSÃO, CALIBRAÇÃO FÍSICA PENDENTE. Não declarar calibração concluída sem medições. Se bloqueado, preservar checkpoint e relatar erro concreto.
