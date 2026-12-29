# MD57-FC-001 — Disaster Recovery (procedimento inicial)

**Destino previsto:** `~/Minidrone57-Windows/Disaster-Recovery/`.

O diretório compartilhado existente já contém trabalhos/CAD do usuário;
preservá-los. Não sincronizar ou sobrescrever até inventariar conteúdo, hashes,
espaço disponível e política de versionamento.

Inspeção inicial encontrou ali `MD57-CAD-002_20261201T202434Z.tar.gz` e
`MD57-CAD-003_V2D_20261201_161059.tar.gz`, com arquivos de hash associados.
Não foram lidos, movidos ou modificados. A pasta não é um destino vazio.

Backup CLI está preservado localmente, com SHA-256, em
`Configuracoes/Original/20261202T013012Z/` e `Logs/USB/`. JSON, dump/diff/get,
relatórios, scripts e instruções foram copiados ao espelho Windows e validados
com o manifesto SHA-256.

Backup binário DFU manual fornecido pelo operador foi incorporado sem
sobrescrever arquivos em `Firmware/Original/DFU-20261201T224657-03/`. As duas
leituras de 524288 bytes são iguais por SHA-256 e todos os arquivos passaram na
verificação do manifesto de origem.

Snapshot integral atualizado após incorporar o backup DFU:
`Disaster-Recovery/MD57-FC-001-20261202T021203Z.tar.gz`. A validação de
integridade e a comparação com a árvore de origem foram executadas; hash em
sidecar externo.

Snapshot integral inicial do diretório Linux foi publicado em
`Disaster-Recovery/MD57-FC-001-20261202T013914Z.tar.gz`; o sidecar SHA-256 está
ao lado. `tar --compare` validou o conteúdo contra a árvore de origem e o hash
foi conferido.

Após atualizar esta documentação e validar o manifesto final3, foi publicado
snapshot integral subsequente
`Disaster-Recovery/MD57-FC-001-20261202T014051Z.tar.gz`, também com sidecar
SHA-256 verificado e `tar --compare` aprovado. O hash é mantido no sidecar
externo para evitar autorreferência do manifesto/arquivo. A imagem binária da
flash da unidade permanece pendente.

Um snapshot futuro deverá conter projeto Linux completo (incluindo ocultos,
scripts, documentação, CAD, firmware original confirmado, configuração e logs),
manifesto SHA-256 e metadados da sessão. Manter gerações identificadas,
incrementais não destrutivos, sem `--delete`; validar hashes antes/depois da
cópia. Não exportar segredos em claro. Configuração CLI não equivale a firmware
binário. SQLite ativo, caso venha a existir, requer cópia consistente própria.

Recuperação em VM Debian nova: instalar dependências documentadas em ambiente
isolado, restaurar snapshot em caminho novo, validar manifesto, testar scripts
sem hardware; reconectar FC somente após confirmar sua identidade e seguir
procedimento de recuperação correspondente. Restore em VM ainda não foi testado.
