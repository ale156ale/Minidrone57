[🇬🇧 English](README.md) · [🇧🇷 Português](README.pt-BR.md)

# MiniDrone 57 — MD57

57 mm brushed micro FPV quadcopter project: flight-controller identification,
original firmware backup, operational configuration, blackbox tuning sessions,
three chassis generations in CAD, motor-diameter calibration and print
profiles — with campaign-numbered evidence (`MD57-*`) and SHA-256 sidecars
throughout.

> ## 🌀 Propeller of record
> **57 mm × 1 mm** (motor shaft bore) — the propeller that delivered the best
> performance of the project so far.

## Hardware

| Component | Item |
|---|---|
| Flight controller | JHEMCU JHEF411 (STM32F411, target `S411`), USB `0483:5740`, serial `0x8000000`, MCU `004600663431500e20393556` |
| Firmware | Betaflight 4.4.3 — `STM32F411 (S411)`, build Nov 15 2023, commit `738127e7e`, MSP API 1.45 |
| Receiver | BETAFPV RX 2400 Lite WiFi (firmware dump `u23Ybg`) + TX12 (CRSF procedure, doc 0016) |
| FPV | Analog micro AIO camera 5.8 GHz — camera `S1214V12` (+ LST-S2 wiring manual) |
| Motors | Brushed; `motor_pwm` BRUSHED 16 kHz experimental (not thermally qualified) |
| Propellers | **57 mm × 1 mm** — best performance of the project so far |
| Chassis | **V3 Ale `MiniDroneAle02DEZ26`** (definitive) |
| Printing | Creality K1C 0.4 nozzle profiles, ABS |

## Chassis generations

| Gen | Design | Campaign | Status |
|---|---|---|---|
| V1B | SolidCraft preliminary plate + frame study | MD57-CAD-001 / 002 | Archive |
| V2D | `T60_M72` (+ A / A60 / A60_M72 / L / L60 / L60_M72 / T60 variants), R02 L-brace Ø1.8 mm | MD57-CAD-003 | Campaign history |
| **V3 Ale** | `MiniDroneAle02DEZ26` | — | **Definitive** |

## Campaigns

| ID | Subject |
|---|---|
| MD57-FC-001…005 | FC identification → baseline → application (FC-002) → pre-FC-003 → **operational config** (FC-004, applied & verified 2026-12-02 04:01 UTC, profiles MD57STB/MD57REF) → dataflash-erase preparation (FC-005) |
| MD57-BASELINE-001 | Initial configuration proposal (documentary baseline) |
| MD57-CAD-001…003 | V1 chassis (SolidCraft) → motor-diameter calibration → V2D T60_M72 |
| MD57-FPV-001…004 | FPV investigation (r01/r02) → S1214V12 identification → interface matrix → safe-evidence protocol |
| MD57-BB-001…003 | Blackbox sessions: oscillation diagnostics, spectrum per power, event analysis |

## Repository map

| Directory | Contents |
|---|---|
| `CAD/` | CAD deliverables: Calibration (CAD-002), V2D T60_M72 (CAD-003), R02 session, SolidCraft test plate (`Prancheta/`) |
| `Calibração diametro motor/` | MD57-CAD-002 calibration report |
| `Chassis V1/` | CAD-001/002 documents + V1B preliminary PDF |
| `Chassis V2/` | CAD-003 documents + `MD57_V2D_T60_M72` exports (3MF/PDF/STEP/STL/PNG) + R02_L 3MF + session summary |
| `Chassis V3 Ale/` | **Definitive chassis** `MiniDroneAle02DEZ26` (SC/STL/3MF) |
| `Configuracoes/` | Betaflight CLI dumps: application, reversal, FC-004 verification, five original snapshots, experimental |
| `Documentacao/` | State documents 0000–0020 + FPV 001–004 |
| `Firmware/` | Original DFU backup (2× 512 KiB) + 2026-12-02 diff/dump + BETAFPV RX dump |
| `Logs/` | USB diagnostics (22, with sidecars) + FC-004 configuration transaction |
| `Manifestos/` | 16 campaign manifests + sidecars |
| `Manuais/` | Camera wiring (LST-S2) + AIO analog camera manual |
| `Pacotes/` | README + SHA256SUMS of the result packages (zips on disk) |
| `Perfil Processo Creality Print/` | Print profiles (K1C) + ABS printing instructions |
| `Pesquisa/` | FPV research + commercial references (BETAFPV/Hubsan manuals with source-URL and SHA-256 table) |
| `Scripts/` | 5 Python tools: `md57_aplicar_operacional`, `md57_comparar_configuracoes`, `md57_dataflash_read`, `md57_diagnostico_usb` (latest, with `flash_info`), `md57_msp_diagnostico` |
| `Testes/Blackbox/` | 5 sessions: reports, charts, original BBLs, metadata, manifests |
| `Referencias/` | Third-party sources with exact download paths and versions/commits |

## Publication scope

**Included:** deliverables, evidence, reports, scripts, CLI dumps, BBL logs,
manifests and sidecars.

**Disk-only (referenced, not published):** Betaflight Configurator 10.9.0
(`Softwares/`), Disaster-Recovery backups (evidence already in `Configuracoes/`),
external-flash mirror of the BB-003 sessions, `BlackBox Saves/` (latest blackbox
log `MD57_20261204_001519`), the three tested commercial chassis
(→ exact sources in [`Referencias/`](Referencias/README.md)), photographs,
decoded blackbox CSVs (~62 MB × 5 sessions), the `blackbox-tools` clone
(→ commit in [`Referencias/`](Referencias/README.md)), `.sc` CAD natives
(kept only for the definitive V3 Ale chassis), slice gcode + slicing logs,
result-package zips, and the two `AGENTS.md` working notes.

**Merges performed at publication:** `BackupFirmwareOriginal/` (8/10 files
byte-identical to the DFU backup; the two unique CLI dumps merged into
`Firmware/DiffDump-20261202/`) · root `md57_diagnostico_usb.py` (newer revision
with `flash_info`) replaced the older copy in `Scripts/` · root SolidCraft test
plate moved to `CAD/Calibration/Prancheta/` · two root USB diagnostic JSONs
(byte-identical to `Logs/USB/` copies) dropped.

## Integrity & sanitization

- **Sidecars:** 86 sidecar files; 750 hash lines recomputed after sanitization,
  0 mismatches; 183 historical lines kept verbatim (targets outside publication
  scope: decoded CSVs, slice gcode/logs, `.sc` natives, package zips, nested
  CAD `.gitignore` files).
- **Sanitization tokens:** `/home/<user>/` → `~/`, username → `<usuário>`,
  hostname → `<host>` (63 files edited).
- **gitleaks:** dir scan 14 detections; git scan of the published commit: 6
  detections — all `generic-api-key` on the Betaflight CLI build key
  `b4ab0dae…` (kept as build evidence, same pattern as the Microdrone project);
  the dir scan additionally had 5× keys inside the excluded Betaflight
  Configurator app. Zero real credentials.

## License

MIT — see [LICENSE](LICENSE).

**Related project:** [Microdrone-118mm](https://github.com/ale156ale/Microdrone-118mm)
— 118 mm sister build, same Betaflight 4.4.3 `738127e7e` and JHEMCU F411 family.