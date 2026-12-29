[🇬🇧 English](README.md) · [🇧🇷 Português](README.pt-BR.md)

# Firmware — MD57

| Item | Conteúdo |
|---|---|
| `Original/DFU-20261201T224657-03/` | **Backup do firmware original**: 2× imagens DFU de 512 KiB da JHEMCU JHEF411 (STM32F411, target S411), duas leituras idênticas (MD57-FC-001, 2026-12-01) + `SHA256SUMS` |
| `DiffDump-20261202/` | Fundido de `BackupFirmwareOriginal/`: os dois dumps CLI únicos dessa pasta (8/10 arquivos eram byte-idênticos ao backup DFU) + `SHA256SUMS` recalculado |

## Versão do firmware

- **Betaflight 4.4.3** — `STM32F411 (S411)`, build **Nov 15 2023**, commit
  [`738127e7e`](https://github.com/betaflight/betaflight/tree/738127e7e), MSP API 1.45.
  Evidência de versão: `../Configuracoes/Verificacao/MD57-FC-004-Post-20261202T040144Z-*/version-post.txt`.
- O mesmo build é usado pelo projeto irmão [Microdrone-118mm](https://github.com/ale156ale/Microdrone-118mm).

## Código-fonte

Nenhum código-fonte de firmware é mantido neste repositório (o backup DFU é a
imagem original). Reconstrua o original exato com:

```bash
git clone https://github.com/betaflight/betaflight
cd betaflight && git checkout 738127e7e
make STM32F411_S411   # ou grave via Configurator com o target S411
```

## Gravação

- Restauração da imagem original: gravação `STM32`/DFU das duas imagens de
  512 KiB (modo DFU do Configurator ou `dfu-util`).
- Scripts de aplicação/verificação de configuração: `../Scripts/`
  (`md57_aplicar_operacional.py`, `md57_dataflash_read.py`).

Relacionados: [`../Logs/USB/`](../Logs/USB/) (diagnósticos USB),
[`../Manifestos/`](../Manifestos/) (manifestos de campanha).