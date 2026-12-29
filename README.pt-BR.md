[🇬🇧 English](README.md) · [🇧🇷 Português](README.pt-BR.md)

# MiniDrone 57 — MD57

Projeto de quadcopter micro FPV brushed de 57 mm: identificação da
controladora, backup do firmware original, configuração operacional, sessões
de tuning por blackbox, três gerações de chassi em CAD, calibração do diâmetro
dos motores e perfis de impressão — com evidências numeradas por campanha
(`MD57-*`) e sidecars SHA-256 em todo o acervo.

> ## 🌀 Hélice de referência
> **57 mm × 1 mm** (furo do eixo do motor) — a hélice que deu a melhor
> performance do projeto até o momento.

## Hardware

| Componente | Item |
|---|---|
| Controladora | JHEMCU JHEF411 (STM32F411, target `S411`), USB `0483:5740`, serial `0x8000000`, MCU `004600663431500e20393556` |
| Firmware | Betaflight 4.4.3 — `STM32F411 (S411)`, build Nov 15 2023, commit `738127e7e`, MSP API 1.45 |
| Receptor | BETAFPV RX 2400 Lite WiFi (dump de firmware `u23Ybg`) + TX12 (procedimento CRSF, doc 0016) |
| FPV | Microcâmera AIO analógica 5.8 GHz — câmera `S1214V12` (+ manual de fiação LST-S2) |
| Motores | Brushed; `motor_pwm` BRUSHED 16 kHz experimental (não homologado termicamente) |
| Hélices | **57 mm × 1 mm** — melhor performance do projeto até o momento |
| Chassi | **V3 Ale `MiniDroneAle02DEZ26`** (definitivo) |
| Impressão | Perfis Creality K1C bocal 0.4, ABS |

## Gerações de chassi

| Geração | Projeto | Campanha | Status |
|---|---|---|---|
| V1B | Prancheta preliminar SolidCraft + estudo de frame | MD57-CAD-001 / 002 | Arquivo |
| V2D | `T60_M72` (+ variantes A / A60 / A60_M72 / L / L60 / L60_M72 / T60), brace R02 Ø1.8 mm | MD57-CAD-003 | Histórico de campanha |
| **V3 Ale** | `MiniDroneAle02DEZ26` | — | **Definitivo** |

## Campanhas

| ID | Assunto |
|---|---|
| MD57-FC-001…005 | Identificação da FC → baseline → aplicação (FC-002) → pre-FC-003 → **configuração operacional** (FC-004, aplicada e verificada em 2026-12-02 04:01 UTC, perfis MD57STB/MD57REF) → preparação para apagamento do dataflash (FC-005) |
| MD57-BASELINE-001 | Proposta de configuração inicial (baseline documental) |
| MD57-CAD-001…003 | Chassi V1 (SolidCraft) → calibração do diâmetro dos motores → V2D T60_M72 |
| MD57-FPV-001…004 | Investigação FPV (r01/r02) → identificação S1214V12 → matriz de interfaces → protocolo de evidências seguras |
| MD57-BB-001…003 | Sessões blackbox: diagnóstico de oscilações, espectro por potência, análise de eventos |

## Mapa do repositório

| Diretório | Conteúdo |
|---|---|
| `CAD/` | Entregáveis de CAD: Calibração (CAD-002), V2D T60_M72 (CAD-003), sessão R02, prancheta de teste SolidCraft (`Prancheta/`) |
| `Calibração diametro motor/` | Relatório de calibração MD57-CAD-002 |
| `Chassis V1/` | Documentos CAD-001/002 + PDF preliminar V1B |
| `Chassis V2/` | Documentos CAD-003 + exportações `MD57_V2D_T60_M72` (3MF/PDF/STEP/STL/PNG) + R02_L 3MF + resumo da sessão |
| `Chassis V3 Ale/` | **Chassi definitivo** `MiniDroneAle02DEZ26` (SC/STL/3MF) |
| `Configuracoes/` | Dumps CLI Betaflight: aplicação, reversão, verificação FC-004, cinco snapshots originais, experimentais |
| `Documentacao/` | Documentos de estado 0000–0020 + FPV 001–004 |
| `Firmware/` | Backup DFU original (2× 512 KiB) + diff/dump de 2026-12-02 + dump do RX BETAFPV |
| `Logs/` | Diagnósticos USB (22, com sidecars) + transação de configuração FC-004 |
| `Manifestos/` | 16 manifestos de campanha + sidecars |
| `Manuais/` | Fiação da câmera (LST-S2) + manual da microcâmera AIO analógica |
| `Pacotes/` | README + SHA256SUMS dos pacotes de resultados (zips no disco) |
| `Perfil Processo Creality Print/` | Perfis de impressão (K1C) + instruções de impressão ABS |
| `Pesquisa/` | Pesquisa FPV + referências comerciais (manuais BETAFPV/Hubsan com tabela de URL de origem e SHA-256) |
| `Scripts/` | 5 ferramentas Python: `md57_aplicar_operacional`, `md57_comparar_configuracoes`, `md57_dataflash_read`, `md57_diagnostico_usb` (revisão mais recente, com `flash_info`), `md57_msp_diagnostico` |
| `Testes/Blackbox/` | 5 sessões: relatórios, gráficos, BBLs originais, metadados, manifestos |
| `Referencias/` | Fontes de terceiros com caminho de download exato e versão/commit |

## Escopo da publicação

**Incluído:** entregáveis, evidências, relatórios, scripts, dumps CLI, logs
BBL, manifestos e sidecars.

**Somente no disco (referenciados, não publicados):** Betaflight Configurator
10.9.0 (`Softwares/`), backups Disaster-Recovery (evidência já em
`Configuracoes/`), espelho da flash externa das sessões BB-003, `BlackBox
Saves/` (log blackbox mais recente `MD57_20261204_001519`), os três chassis
comerciais testados (→ fontes exatas em [`Referencias/`](Referencias/README.pt-BR.md)),
fotografias, CSVs decodificados do blackbox (~62 MB × 5 sessões), o clone do
`blackbox-tools` (→ commit em [`Referencias/`](Referencias/README.pt-BR.md)),
nativos `.sc` de CAD (mantidos apenas para o chassi definitivo V3 Ale), gcode
de fatiamento + logs de slicing, zips dos pacotes de resultados e as duas
notas de trabalho `AGENTS.md`.

**Fusões realizadas na publicação:** `BackupFirmwareOriginal/` (8/10 arquivos
byte-idênticos ao backup DFU; os dois dumps CLI únicos fundidos em
`Firmware/DiffDump-20261202/`) · `md57_diagnostico_usb.py` da raiz (revisão
mais recente, com `flash_info`) substituiu a cópia antiga em `Scripts/` ·
prancheta de teste SolidCraft da raiz movida para `CAD/Calibration/Prancheta/`
· dois JSONs de diagnóstico USB da raiz (byte-idênticos às cópias em
`Logs/USB/`) descartados.

## Integridade & sanitização

- **Sidecars:** 86 arquivos sidecar; 750 linhas de hash recalculadas após a
  sanitização, 0 divergências; 183 linhas históricas mantidas verbatim (alvos
  fora do escopo público: CSVs decodificados, gcode/logs de slicing, nativos
  `.sc`, zips dos pacotes, `.gitignore` aninhados de CAD).
- **Tokens de sanitização:** `/home/<usuário>/` → `~/`, nome de usuário →
  `<usuário>`, hostname → `<host>` (63 arquivos editados).
- **gitleaks:** dir scan 14 detecções; git scan do commit publicado: 6
  detecções — todas `generic-api-key` na chave de build da CLI Betaflight
  `b4ab0dae…` (mantida como evidência de build, mesmo padrão do projeto
  Microdrone); o scan de diretório somava 5× chaves dentro do app Betaflight
  Configurator excluído. Zero credenciais reais.

## Licença

MIT — ver [LICENSE](LICENSE).

**Projeto relacionado:** [Microdrone-118mm](https://github.com/ale156ale/Microdrone-118mm)
— build irmão de 118 mm, mesmo Betaflight 4.4.3 `738127e7e` e família JHEMCU F411.