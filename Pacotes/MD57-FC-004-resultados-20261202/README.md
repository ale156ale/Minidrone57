# MD57-FC-004 — resultados e procedimentos

Pacote compacto com documentação e evidências textuais da aplicação FC-004.
Não inclui dump binário DFU, imagens de referência, firmware ou cópias grandes.

## Resultado confirmado

FC Betaflight 4.4.3 / JHEF411 identificada por USB, target e MCU; baseline
prévia validada; configuração aplicada e verificada após reboot. PWM 16000 Hz
permanece experimental. Nenhum motor foi acionado; nenhum ensaio RF, câmera,
montagem, bancada ou voo foi executado.

## Conteúdo

- `Documentacao/0015-Estado-FC-004.md`: identidade, alterações e ressalvas.
- `Documentacao/0016` a `0020`: procedimentos pendentes de rádio, montagem,
  bancada PWM, primeiro voo e Blackbox.
- `Documentacao/FPV/FPV-001` a `FPV-004`: investigação e pendências S1214V12.
- `Configuracoes/Original`: dump prévio textual e sidecars SHA-256.
- `Configuracoes/Verificacao`: captura pós-save e manifesto.
- `Configuracoes/Aplicacao`, `Reversao`, `Experimental`: CLI revisados.
- `Scripts/md57_aplicar_operacional.py`: aplicação guardada por identidade,
  confirmação explícita, backup semântico e verificação pós-save.
- `Logs/Configuracao`: transcript da transação.

Consultar manifestos anexos/externos para validação de integridade. As capturas
registram `NO CONFIG FOUND` contextualizado; não interpretar isso como ausência
de identidade do target. DFU original fica preservado fora deste ZIP.
