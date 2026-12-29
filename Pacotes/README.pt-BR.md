[🇬🇧 English](README.md) · [🇧🇷 Português](README.pt-BR.md)

# Pacotes de resultados — MD57

`Pacotes/` mantém o **README + SHA256SUMS** de cada pacote de resultados
produzido durante a campanha (as duas sessões do MD57-FC-004). Os zips dos
pacotes (~10–40 MB cada) e seus sidecars `.zip.sha256` e `.manifest.sha256`
são mantidos **somente no disco** (árvore original: `Pacotes/` na raiz); este
diretório documenta exatamente quais pacotes existem, o que contêm e seus
hashes.

## Pacotes (de `SHA256SUMS`)

| Diretório | Conteúdo do pacote |
|---|---|
| `MD57-FC-004-resultados-20261202/` | Resultados e procedimentos do FC-004 (34 entradas: README + 16 documentos de estado + 15 arquivos de configuração + 1 script + 1 log) |
| `MD57-FC-004-resultados-r02-20261202/` | Resultados consolidados do FC-004, revisão 2 (37 entradas: README + 18 documentos de estado + 16 arquivos de configuração + 1 script + 1 log) |

## Verificação

```bash
sha256sum -c SHA256SUMS
```

Cada linha de `SHA256SUMS` referencia seu alvo relativo ao pacote; os
entregáveis listados (`Documentacao/`, `Configuracoes/`, `Scripts/`, `Logs/`)
resolvem para as cópias publicadas neste repositório — hashes coincidem.

## Contrapartes somente no disco (árvore original)

| Item | Localização |
|---|---|
| Zips dos pacotes (`*.zip`) | raiz da árvore do projeto no disco — `Pacotes/` |
| `.zip.sha256` / `.manifest.sha256` | mesmo diretório |
| Cópias dos pacotes de resultados | `Configuracoes/`, `Logs/`, `Manifestos/` (publicados) |