[🇬🇧 English](CHANGELOG.md) · [🇧🇷 Português](CHANGELOG.pt-BR.md)

# Changelog — MiniDrone 57 (MD57)

Chronology reconstructed from campaign timestamps, sidecar manifests and the
state documents in `Documentacao/`.

## 2026-12-28 — Publication

- Repository published: scope defined (deliverables + evidence), sanitization
  (63 files; tokens `~/`, `<usuário>`, `<host>`), 86 sidecars recomputed
  (750 lines, 0 mismatches, 183 historical lines kept), gitleaks dir/git scans
  clean (14 + 6 benign detections), `BackupFirmwareOriginal` merged into
  `Firmware/DiffDump-20261202/`, root diagnostic script (newer revision)
  merged into `Scripts/`, SolidCraft plate moved to `CAD/Calibration/Prancheta/`.
- Propeller of record confirmed: **57 mm × 1 mm** — best performance of the
  project so far.

## 2026-12-26 — Definitive chassis

- V3 Ale `MiniDroneAle02DEZ26` finalized (`Chassis V3 Ale/`: SC/STL/3MF).

## 2026-12-04 — Dataflash preparation & latest blackbox

- MD57-FC-005: pre-dataflash-erase snapshot (`Configuracoes/Original/20261204T0303Z-PreDataflashErase/`).
- Blackbox Saves: latest log `BTFL_BLACKBOX_LOG_MD57_20261204_001519` (BBL + decoded CSV + 2 download bins).
- USB diagnostics 01:01–03:03 UTC + `msp-dataflash` transaction (`Logs/USB/`).

## 2026-12-03 — Blackbox session MD57-BB-003

- Three external-flash extraction sessions (22:18:51, 22:21:41, 23:06:25):
  BBLs + `Relatorio-Extracao.json`; decoded CSV chunks and the external-flash
  mirror kept on disk.

## 2026-12-02 — Operational configuration & first blackbox analyses

- MD57-BASELINE-001 documentary baseline (doc 0005).
- MD57-FC-002: operational `.cli` applied + ChatGPT analysis package.
- MD57-FC-003: pre-change snapshot 03:06:45Z.
- MD57-FPV-001: investigation r01/r02 (03:26:01Z / 03:26:41Z) + conclusions
  package; FPV-002: camera identified as `S1214V12`.
- **MD57-FC-004**: operational configuration applied 04:01:44Z, verified
  (dump/diff/version + sidecars), r02 04:15:00Z; profiles MD57STB/MD57REF;
  `motor_pwm` BRUSHED 16 kHz experimental (doc 0006 PWM matrix).
- TX12 CRSF procedure (doc 0016); assembly/inspection, PWM bench and first-flight
  procedures (docs 0017–0019); blackbox extraction procedure (doc 0020).
- MD57-BB-001 (23:39:15) and MD57-BB-002 (23:54:00): BBL + reports, charts,
  spectral analysis per power, tuning proposals; `blackbox-tools` clone used
  for decoding; result packages produced.
- Pre-config snapshot 02:34:33Z + pre-alteração manifest.

## 2026-12-01 — Foundation: FC-001 and the three CAD campaigns

- MD57-FC-001: environment implantation (doc 0000), FC identification (doc
  0001), original configuration + DFU backup verified (`DFU-20261201T224657-03`,
  2× 512 KiB identical reads), commercial-drone research (doc 0003), Microdrone
  experience review (doc 0004), progressive tuning plan (doc 0007), Disaster
  Recovery procedure (doc 0008).
- MD57-CAD-002: motor-diameter calibration (SolidCraft plate 80×50×6 mm D10,
  session 15:51:21).
- MD57-CAD-001: V1B preliminary chassis (SolidCraft).
- MD57-CAD-003: V2D T60_M72 (session 16:10:59; variants A/A60/A60_M72/L/L60/
  L60_M72/T60) + R02 session (16:51:15, L-brace Ø1.8 mm).
- Betaflight version confirmed: `STM32F411 (S411) 4.4.3 Nov 15 2023 (738127e7e)`,
  MSP API 1.45.