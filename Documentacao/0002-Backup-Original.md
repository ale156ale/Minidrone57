# MD57-FC-001 — Preservação da configuração original

**Estado: configuração original e backup binário recebidos e verificados.**

Sessão `20261202T013012Z`, após confirmação do operador e captura MSP/CLI
validada. Evidência JSON integral e SHA-256 estão em `Logs/USB/`. Respostas
textuais `dump all`, `diff all` e `get` com sidecars SHA-256 estão em
`Configuracoes/Original/20261202T013012Z/`.

## Backup binário recebido

O operador informa que realizou manualmente a leitura DFU do firmware original
JHEMCU F411 BRUSH com `dfu-util`. Foram inspecionados
`~/Minidrone/BackupFirmwareOriginal/` e
`~/Minidrone57-Windows/BackupFirmwareOriginal/`. Ambos contêm
duas leituras de 524288 bytes, dump CLI, mapa DFU e `SHA256SUMS`; todos os itens
listados passaram na verificação SHA-256 em ambos os diretórios.

As duas leituras binárias têm SHA-256 idêntico
`daee57fbe34750039590897d2cf0ea230cc5838347fd8d3ba33fac510bbee751`, portanto
coincidem byte a byte pelo hash. O dump CLI identifica Betaflight 4.4.3,
JHEF411/JHEF, STM32F411 e MCU ID `004600663431500e20393556`; o mapa registra
interface DFU `0483:df11`, serial USB `207F35BC3431` e alt 0 “Internal Flash”
em `0x08000000`.

Cópia integral preservada sem sobrescrita em
`Firmware/Original/DFU-20261201T224657-03/`, incluindo leituras, CLI, mapa e
manifestos auxiliares. O manifesto original copiado foi validado no destino.
Não houve nova leitura DFU nem interação com a controladora nesta tarefa.
Integridade do conjunto não associa, por si só, o serial DFU à unidade física
MiniDrone57; essa associação depende do registro do operador.

Não confundir:
- dump/diff CLI: configuração serializada pelo firmware;
- imagem binária: conteúdo de flash do MCU, que exige método compatível e
  avaliação própria de risco.

Identificação e coleta CLI ocorreram sem escrita. Cópias Windows do JSON,
dump/diff/get, relatórios e scripts foram validadas pelo manifesto SHA-256.
O backup DFU manual fornecido foi verificado e preservado; nenhuma nova leitura
foi feita. Renovar o snapshot Disaster-Recovery para incluir essa incorporação.
Não alterar option bytes, RDP ou bootloader.
