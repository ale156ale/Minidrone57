[🇬🇧 English](README.md) · [🇧🇷 Português](README.pt-BR.md)

# Firmware — MD57

| Item | Contents |
|---|---|
| `Original/DFU-20261201T224657-03/` | **Original firmware backup**: 2× 512 KiB DFU images of the JHEMCU JHEF411 (STM32F411, target S411), two identical reads (MD57-FC-001, 2026-12-01) + `SHA256SUMS` |
| `DiffDump-20261202/` | Merged from `BackupFirmwareOriginal/`: the two CLI dumps unique to that folder (8/10 files were byte-identical to the DFU backup) + recomputed `SHA256SUMS` |

## Firmware version

- **Betaflight 4.4.3** — `STM32F411 (S411)`, build **Nov 15 2023**, commit
  [`738127e7e`](https://github.com/betaflight/betaflight/tree/738127e7e), MSP API 1.45.
  Version evidence: `../Configuracoes/Verificacao/MD57-FC-004-Post-20261202T040144Z-*/version-post.txt`.
- The same build is used by the sister project [Microdrone-118mm](https://github.com/ale156ale/Microdrone-118mm).

## Source code

No firmware source is kept in this repository (the DFU backup is the
original image). Rebuild the exact original with:

```bash
git clone https://github.com/betaflight/betaflight
cd betaflight && git checkout 738127e7e
make STM32F411_S411   # or flash via Configurator with the S411 target
```

## Flashing

- Original image restore: `STM32`/DFU flashing of the two 512 KiB images
  (Configurator DFU mode or `dfu-util`).
- Configuration application/verification scripts: `../Scripts/`
  (`md57_aplicar_operacional.py`, `md57_dataflash_read.py`).

Related: [`../Logs/USB/`](../Logs/USB/) (USB diagnostics),
[`../Manifestos/`](../Manifestos/) (campaign manifests).