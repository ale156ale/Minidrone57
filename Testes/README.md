[🇬🇧 English](README.md) · [🇧🇷 Português](README.pt-BR.md)

# Testes — MD57

Blackbox flight-log sessions, each under `Blackbox/MD57-BB-<NNN>-<timestamp>/`
with reports, charts, original BBL logs, metadata, scripts and manifests.

## Sessions

| Session | Date | Files | Contents |
|---|---|---|---|
| MD57-BB-001-20261202-233915 | 2026-12-02 | 87 | Oscillation diagnosis: BBL, technical report, executive summary, tuning proposal, spectral-analysis CSVs, charts (`Graficos/`), metadata, scripts |
| MD57-BB-002-20261202-235400 | 2026-12-02 | 61 | Spectrum-per-power + event analysis: BBL, reports, 10 event CSVs in `Series/`, charts, metadata, scripts |
| MD57-BB-003-20261203-221851 | 2026-12-03 | 1 | External-flash extraction session 1 (1 BBL, 136 KiB) |
| MD57-BB-003-20261203-222141 | 2026-12-03 | 3 | External-flash extraction session 2 (2 BBLs) |
| MD57-BB-003-20261203-230625 | 2026-12-03 | 4 | External-flash extraction session 3 (3 BBLs + `Relatorio-Extracao.json`) |

## Per-session layout

```
MD57-BB-<NNN>-<timestamp>/
├── MD57-BB-<NNN>-*.md / *.csv   # reports, summaries, tuning proposals
├── Original/                    # original BBL logs (unmodified)
├── Graficos/                    # spectral charts
├── Logs/                        # extraction/processing logs
├── Manifestos/                  # manifests + SHA256SUMS sidecars
├── Metadados/                   # session metadata
├── Scripts/                     # processing scripts
└── Series/                      # BB-002: 10 event CSVs (~1.1 MB)
```

## Kept vs. disk-only (per session)

**Kept:** reports (md/csv), charts, original BBLs, manifests/sidecars,
metadata/scripts/logs, event series.

**Disk-only:** decoded CSV chunks (`Decodificados/`, `CSV-Decodificados/`,
`Decoded/`, ~62 MB × 5 sessions), the `blackbox-tools` clone (→
[commit `49e18cac`](../Referencias/README.md)), `BlackBox Saves/` (BBLs + CSVs
+ download bins; latest log `MD57_20261204_001519`), empty directories.

## Decoding

```bash
git clone https://github.com/betaflight/blackbox-tools
cd blackbox-tools && git checkout 49e18cac31e657f9bdb1ecccc32bd401803f66f6
node blackbox_decode.js <file>.BBL
```

Related: [`../Documentacao/0020-Procedimento-Extracao-Blackbox.md`](../Documentacao/)
(procedure), [`../Documentacao/0012-Telemetria-Blackbox.md`](../Documentacao/).