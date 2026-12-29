# MD57-FC-004 — extração Blackbox e tuning

Configuração pós-save: `SPIFLASH`, taxa `1/4`, `NORMAL`. Espaço livre não foi
medido, nenhum log MD57 foi criado e memória não foi apagada.

## Após ensaio autorizado

1. Desarmar manualmente, desconectar bateria e inspecionar a aeronave.
2. Exportar logs sem apagar a origem; preservar bruto e criar cópia de trabalho.
3. Calcular SHA-256 e registrar firmware, profiles, PWM, bateria, massa, duração,
   local e instrumentos.
4. Verificar integridade/continuidade; analisar gyro, setpoint, PID, motores,
   saturação, tensão e eventos, distinguindo dados ausentes de zero.
5. Alterar uma família de parâmetros por vez, com backup, diff e voos comparáveis.

| Log/hash | ensaio | integridade | análise | proposta |
|---|---|---|---|---|
| Nenhum | — | — | — | Nenhuma |

Sem log válido e evidência repetível, manter os perfis e não declarar tuning.

## Recuperação de comunicação e leitura da Dataflash (MD57-BB-003-R02)

Após consultas CLI, não presumir que a mesma instância de `/dev/ttyACM*`
permanece válida. Um `exit` pode derrubar e reenumerar a CDC USB; fechar a
conexão, refazer inventário USB/by-id e só então abrir a porta identificada.
Não interagir com dispositivo DFU separado.

A consulta independente MSPv1 bem-sucedida em 2026-12-04 validou comandos 1, 2,
3, 4, 101 e 70, inclusive direção, comprimento, comando, XOR e frames brutos.
O resumo reportou Dataflash pronta/suportada, 128 setores, 8.388.608 bytes
totais e ocupados. O Configurator 10.10 usa MSP_DATAFLASH_READ com endereço
uint32, tamanho uint16, compressão Huffman opcional, endereço de retorno
validado e blocos de 4096 bytes com repetição limitada. O leitor do projeto
usa MSPv1, blocos de 128 bytes sem compressão, valida endereço/continuidade e
faz duas leituras SHA-256 independentes para preservar bytes sem transformação.
Não enviar comando 72 (erase), comandos de escrita ou `save`.

O relato experimental foi corrigido pelo operador: estabilidade na aceleração
vertical e retomada de potência; vibrações em certas condições de sustentação,
na redução de throttle e mais perceptíveis na perda de sustentação/descida,
acompanhadas de alterações acústicas. Não atribuir inversão aos ajustes PID.
