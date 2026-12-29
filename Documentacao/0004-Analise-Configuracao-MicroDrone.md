# MD57-FC-001 — Aproveitamento da experiência do Microdrone

**Fonte examinada somente leitura:** `~/Microdrone`.

O operador confirma que a FC MiniDrone57 é idêntica em hardware à FC do
MicroDrone e determina que as salvaguardas/metodologia de segurança sejam
reaproveitadas daquele projeto. A captura própria da unidade confirma Betaflight
4.4.3/API 1.45, JHEF411/JHEF, STM32F411 e ICM42688P, coerentes com as evidências
da referência. A identidade de hardware equivalente não torna idênticas as
calibrações, a configuração persistida, nem as cargas mecânica/propulsiva.

O operador também confirma motores brushed 716/717 idênticos nos dois projetos.
A diferença propulsiva relevante é a hélice: 30 mm no MicroDrone contra 57 mm
no MiniDrone57. O chassi MiniDrone57 é redimensionado para evitar
colisões/interferências dos motores. Firmware, FC e motores são referências
fortes de compatibilidade; carga/inércia das hélices, geometria, massa total e
dinâmica estrutural ainda exigem baseline e tuning próprios.

O rádio será o mesmo Radiomaster TX12 usado no MicroDrone (confirmação do
operador). Portanto, metodologia/mapeamento de canais podem ser referência;
receptor físico, configuração da unidade, failsafe, RSSI/LQ, telemetria e
enlace RF do MiniDrone57 permanecem por validar. CLI reporta CRSF, não um teste
de rádio.

O Microdrone tem AGENTS.md com procedimentos de segurança, evidência,
classificação de afirmações, hashes e preservação. Seu coletor
`Scripts/microdrone_diagnostico_usb.py` inventaria USB sem abrir porta por
padrão e exige confirmação para captura serial. Foi adaptado seletivamente
como `Scripts/md57_diagnostico_usb.py`, com evidências em `Logs/USB/`; o
original permaneceu intocado.

Também estão disponíveis no MicroDrone scripts de backup, catálogo e
sincronização, fontes Betaflight, firmware de referência, toolchain,
documentação de recuperação, tuning, PWM, Blackbox, receiver e ensaios
térmicos. A reutilização ocorrerá seletivamente, sem duplicar upstream/toolchain
nem importar calibrações. Backups binários e imagens da FC de referência não
são automaticamente imagens da nova unidade.

Comparações automatizadas, somente leitura:

- `Configuracoes/Experimental/Comparacao-MicroDrone-MiniDrone57-20261202-v2.md`
  compara baseline documental MicroDrone 0074 ao dump MiniDrone57.
- `Configuracoes/Experimental/Comparacao-MicroDrone-Atual-MiniDrone57-20261202.md`
  compara a captura MicroDrone mais recente localizada (2026-12-01) à captura
  MiniDrone57 (2026-12-02). Cada relatório registra 33 diferenças/ausências
  textuais em AUX/features, calibração ACC, escala amperimétrica, smoothing,
  telemetria/bateria, PID/feedforward e rates. Comparação textual não valida
  semântica nem compatibilidade.

O MicroDrone 0078 descreve quatro profiles PID; profile 0 tem ganhos P/I menores
que profiles 1–3. O checkpoint 0136 informa que homologação física continua
pendente; não há profile homologado comprovado. A captura MiniDrone observa
profile/rate profile 0 e enumera quatro de cada. Não inferir homologação da
seleção observada.

Classificação: **diretamente reutilizável** metodologia e scripts de consulta,
com caminhos/evidências adaptados; **reutilizável após adaptação** mapas de
recursos/timers e configurações de receiver, modos, Blackbox/alimentação,
validando periféricos; **não transferir** `acc_calibration`, escala/calibração
de corrente, nem tuning em bloco; **sem evidência** melhor PWM, estabilidade,
eficiência, temperatura e autonomia com hélice 57 mm. 2000 Hz é candidato
experimental, não parâmetro aplicado.
