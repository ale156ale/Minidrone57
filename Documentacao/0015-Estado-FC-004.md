# MD57-FC-004 — aplicação e verificação da configuração

**Data/hora UTC:** 2026-12-02, aproximadamente 04:01  
**Estado:** configuração aplicada e confirmada pós-save; homologação física pendente.

## Identidade e evidência

- FC identificada: USB `0483:5740`, serial `0x8000000`; Betaflight 4.4.3,
  board `JHEF411` / fabricante `JHEF`, MCU `004600663431500e20393556`.
- Identidade e segurança física foram confirmadas pelo operador antes da sessão.
- Captura prévia sem escrita: `Configuracoes/Original/20261202T035443Z-PreFC004/`;
  dump SHA-256 `151feac0677f0fda2c5f09080557fe3e5dbe3a947e9f0f5a1d1f98f17f8e98ce`.
- Captura prévia coincide com o backup anterior. `NO CONFIG FOUND` foi
  contextualizado como ausência de custom defaults; versão, target e MCU foram
  conferidos separadamente.
- DFU: duas leituras de 524288 bytes, SHA-256 idêntico
  `daee57fbe34750039590897d2cf0ea230cc5838347fd8d3ba33fac510bbee751`.
  Consistência entre leituras não prova associação física inequívoca à unidade.
- Transação: `Logs/Configuracao/md57-fc004-20261202T040145Z-1796184105001363029.json`;
  dump pós: `Configuracoes/Verificacao/MD57-FC-004-Post-20261202T040144Z-1796184104908860972/`.

## Alterações verificadas

- `BRUSHED`, `motor_pwm_rate=16000`; experimental, sem homologação elétrica/térmica.
- `TELEMETRY` habilitada; CRSF/UART2 preservados.
- PID profiles: 0 original; 1 `MD57STB`; 2 `MD57REF` com ganhos originais;
  3 `MD57EXP`. Detalhes em `0010-Perfis-PID.md`.
- Rate profiles: 0 original; 1 `INDOOR`; 2 `NORMAL`; 3 `ECONOMIA`, SCALE
  85% apenas no profile 3. Seleção ativa 1/1.
- Blackbox `SPIFLASH` / `1/4` / `NORMAL`; failsafe `DROP`.
- Captura semântica pós-save verificou as diferenças autorizadas. Nenhum comando
  ARM/motor, defaults, DFU, erase ou atualização de firmware foi enviado.

Não houve ensaio de motores, RF, câmera, montagem, bancada carregada ou voo.
Antes de operação, concluir checklists 0016–0020 e obter aprovação humana
específica. Reversão seletiva: `Configuracoes/Reversao/MD57-FC-004-reversao.cli`.
