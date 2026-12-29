[🇬🇧 English](README.md) · [🇧🇷 Português](README.pt-BR.md)

# Testes — MD57

Sessões de blackbox, cada uma em `Blackbox/MD57-BB-<NNN>-<timestamp>/` com
relatórios, gráficos, logs BBL originais, metadados, scripts e manifestos.

## Sessões

| Sessão | Data | Arquivos | Conteúdo |
|---|---|---|---|
| MD57-BB-001-20261202-233915 | 2026-12-02 | 87 | Diagnóstico de oscilações: BBL, relatório técnico, resumo executivo, proposta de tuning, CSVs de análise espectral, gráficos (`Graficos/`), metadados, scripts |
| MD57-BB-002-20261202-235400 | 2026-12-02 | 61 | Espectro por potência + análise de eventos: BBL, relatórios, 10 CSVs de eventos em `Series/`, gráficos, metadados, scripts |
| MD57-BB-003-20261203-221851 | 2026-12-03 | 1 | Extração pela flash externa, sessão 1 (1 BBL, 136 KiB) |
| MD57-BB-003-20261203-222141 | 2026-12-03 | 3 | Extração pela flash externa, sessão 2 (2 BBLs) |
| MD57-BB-003-20261203-230625 | 2026-12-03 | 4 | Extração pela flash externa, sessão 3 (3 BBLs + `Relatorio-Extracao.json`) |

## Layout por sessão

```
MD57-BB-<NNN>-<timestamp>/
├── MD57-BB-<NNN>-*.md / *.csv   # relatórios, resumos, propostas de tuning
├── Original/                    # logs BBL originais (não modificados)
├── Graficos/                    # gráficos espectrais
├── Logs/                        # logs de extração/processamento
├── Manifestos/                  # manifestos + sidecars SHA256SUMS
├── Metadados/                   # metadados da sessão
├── Scripts/                     # scripts de processamento
└── Series/                      # BB-002: 10 CSVs de eventos (~1.1 MB)
```

## Mantido vs. somente no disco (por sessão)

**Mantido:** relatórios (md/csv), gráficos, BBLs originais,
manifestos/sidecars, metadados/scripts/logs, séries de eventos.

**Somente no disco:** chunks de CSV decodificados (`Decodificados/`,
`CSV-Decodificados/`, `Decoded/`, ~62 MB × 5 sessões), o clone do
`blackbox-tools` (→ [commit `49e18cac`](../Referencias/README.md)),
`BlackBox Saves/` (BBLs + CSVs + bins de download; log mais recente
`MD57_20261204_001519`), diretórios vazios.

## Decodificação

```bash
git clone https://github.com/betaflight/blackbox-tools
cd blackbox-tools && git checkout 49e18cac31e657f9bdb1ecccc32bd401803f66f6
node blackbox_decode.js <arquivo>.BBL
```

Relacionados: [`../Documentacao/0020-Procedimento-Extracao-Blackbox.md`](../Documentacao/)
(procedimento), [`../Documentacao/0012-Telemetria-Blackbox.md`](../Documentacao/).