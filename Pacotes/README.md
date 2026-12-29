[🇬🇧 English](README.md) · [🇧🇷 Português](README.pt-BR.md)

# Result packages — MD57

`Pacotes/` keeps the **README + SHA256SUMS** of each result package produced
during the campaign (the two MD57-FC-004 sessions). The package zips themselves
(~10–40 MB each) plus their `.zip.sha256` and `.manifest.sha256` sidecars are
kept **on disk only** (original tree root: `Pacotes/`); this directory
documents exactly which packages exist, what they contain and their hashes.

## Packages (from `SHA256SUMS`)

| Directory | Package contents |
|---|---|
| `MD57-FC-004-resultados-20261202/` | FC-004 results and procedures (34 entries: README + 16 state documents + 15 configuration files + 1 script + 1 log) |
| `MD57-FC-004-resultados-r02-20261202/` | FC-004 consolidated results, revision 2 (37 entries: README + 18 state documents + 16 configuration files + 1 script + 1 log) |

## Verification

```bash
sha256sum -c SHA256SUMS
```

Each `SHA256SUMS` line references its package-relative target; the listed
deliverables (`Documentacao/`, `Configuracoes/`, `Scripts/`, `Logs/`) resolve
to the copies published in this repository — hashes match.

## Disk-only counterparts (original tree)

| Item | Location |
|---|---|
| Package zips (`*.zip`) | project tree root on disk — `Pacotes/` |
| `.zip.sha256` / `.manifest.sha256` | same directory |
| Result-package copies | `Configuracoes/`, `Logs/`, `Manifestos/` (published) |