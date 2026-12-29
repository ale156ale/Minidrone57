[🇬🇧 English](CHANGELOG.md) · [🇧🇷 Português](CHANGELOG.pt-BR.md)

# Changelog — MiniDrone 57 (MD57)

Cronologia reconstruída a partir dos carimbos de campanha, manifestos com
sidecar e documentos de estado em `Documentacao/`.

## 2026-12-28 — Publicação

- Repositório publicado: escopo definido (entregáveis + evidências),
  sanitização (63 arquivos; tokens `~/`, `<usuário>`, `<host>`), 86 sidecars
  recalculados (750 linhas, 0 divergências, 183 linhas históricas mantidas),
  scans gitleaks dir/git limpos (14 + 6 detecções benignas), `BackupFirmwareOriginal`
  fundido em `Firmware/DiffDump-20261202/`, script de diagnóstico da raiz
  (revisão mais recente) fundido em `Scripts/`, prancheta SolidCraft movida
  para `CAD/Calibration/Prancheta/`.
- Hélice de referência confirmada: **57 mm × 1 mm** — melhor performance do
  projeto até o momento.

## 2026-12-26 — Chassi definitivo

- V3 Ale `MiniDroneAle02DEZ26` finalizado (`Chassis V3 Ale/`: SC/STL/3MF).

## 2026-12-04 — Preparação do dataflash & blackbox mais recente

- MD57-FC-005: snapshot pré-apagamento do dataflash
  (`Configuracoes/Original/20261204T0303Z-PreDataflashErase/`).
- BlackBox Saves: log mais recente `BTFL_BLACKBOX_LOG_MD57_20261204_001519`
  (BBL + CSV decodificado + 2 bins de download).
- Diagnósticos USB 01:01–03:03 UTC + transação `msp-dataflash` (`Logs/USB/`).

## 2026-12-03 — Sessão blackbox MD57-BB-003

- Três sessões de extração pela flash externa (22:18:51, 22:21:41, 23:06:25):
  BBLs + `Relatorio-Extracao.json`; chunks CSV decodificados e espelho da flash
  externa mantidos no disco.

## 2026-12-02 — Configuração operacional & primeiras análises de blackbox

- MD57-BASELINE-001: baseline documental (doc 0005).
- MD57-FC-002: `.cli` operacional aplicado + pacote de análise ChatGPT.
- MD57-FC-003: snapshot pré-alteração 03:06:45Z.
- MD57-FPV-001: investigação r01/r02 (03:26:01Z / 03:26:41Z) + pacote de
  conclusões; FPV-002: câmera identificada como `S1214V12`.
- **MD57-FC-004**: configuração operacional aplicada 04:01:44Z, verificada
  (dump/diff/version + sidecars), r02 04:15:00Z; perfis MD57STB/MD57REF;
  `motor_pwm` BRUSHED 16 kHz experimental (matriz PWM, doc 0006).
- Procedimento TX12 CRSF (doc 0016); montagem/inspeção, bancada PWM e
  primeiro voo (docs 0017–0019); procedimento de extração blackbox (doc 0020).
- MD57-BB-001 (23:39:15) e MD57-BB-002 (23:54:00): BBL + relatórios, gráficos,
  análise espectral por potência, propostas de tuning; clone do `blackbox-tools`
  usado para decodificação; pacotes de resultados produzidos.
- Snapshot pré-configuração 02:34:33Z + manifesto de pré-alteração.

## 2026-12-01 — Fundação: FC-001 e as três campanhas de CAD

- MD57-FC-001: implantação do ambiente (doc 0000), identificação da FC (doc
  0001), configuração original + backup DFU verificados
  (`DFU-20261201T224657-03`, 2× leituras de 512 KiB idênticas), pesquisa de
  drones comerciais (doc 0003), aproveitamento da experiência do Microdrone
  (doc 0004), plano progressivo de tuning (doc 0007), procedimento Disaster
  Recovery (doc 0008).
- MD57-CAD-002: calibração do diâmetro dos motores (prancheta SolidCraft
  80×50×6 mm D10, sessão 15:51:21).
- MD57-CAD-001: chassi preliminar V1B (SolidCraft).
- MD57-CAD-003: V2D T60_M72 (sessão 16:10:59; variantes A/A60/A60_M72/L/L60/
  L60_M72/T60) + sessão R02 (16:51:15, brace L Ø1.8 mm).
- Versão do Betaflight confirmada: `STM32F411 (S411) 4.4.3 Nov 15 2023
  (738127e7e)`, MSP API 1.45.