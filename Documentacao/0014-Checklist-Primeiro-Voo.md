# MD57-FC-004 — Checklist para montagem e primeiro voo

**Não é autorização para iniciar voo.** O chassi definitivo está em fabricação;
o operador realizará pessoalmente os primeiros ensaios. Não armar ou acionar
motores automaticamente.

## Antes de energizar

- [ ] Conferir montagem, fixação e orientação física da FC; alinhamento atual
      permanece intacto até essa confirmação.
- [ ] Conferir curtos, polaridade, conectores, bateria LiPo 1S e isolamento.
- [ ] Hélices removidas para configuração e testes iniciais.
- [ ] Conferir ordem, polaridade e sentido dos quatro motores sem hélices.
- [ ] Conferir folgas entre motores, hélices de 57 mm e chassi; giro livre.
- [ ] Medir massa final e centro de gravidade; registrar bateria usada.

## Configuração e rádio

- [ ] Verificar target/build e configuração pós-save; comparar dump/diff com
      baseline prévia e explicar cada divergência.
- [x] Captura pós-save confirma protocolo `BRUSHED`, PWM configurado 16000 Hz,
      PID loop denom 2 (~4 kHz configurado). 16000 Hz é experimental, sem
      homologação física ou térmica.
- [ ] Confirmar CRSF, receiver e TX12; mapear interruptores um a um antes de
      atribuir AUX.
- [ ] Testar ARM/ANGLE/ACRO/failsafe somente com hélices removidas.
- [ ] Validar tensão com multímetro; corrigir `vbat_scale` só com procedimento,
      medidas repetíveis e backup.
- [ ] Determinar se existe sensor de corrente físico e calibrá-lo com instrumento;
      caso contrário manter corrente/consumo ocultos e não reportados como medidos.
- [ ] Confirmar OSD/telemetria visualmente; conferir warning, bateria, timer,
      throttle, modo, RSSI/LQ e ausência de dado falso de corrente.
- [ ] Confirmar Blackbox disponível, preservar logs prévios e medir espaço antes
      de iniciar gravações experimentais.

## Ensaios supervisionados

- [ ] Começar com ensaio de bancada fixada/protegida, limites instrumentais
      definidos a partir de componentes reais; registrar tensão, corrente e
      temperatura sem inventar limites.
- [ ] Interromper diante de ruído, vibração, assimetria, corrente, queda de tensão
      ou temperatura anormais.
- [ ] Só instalar hélices em área apropriada, com proteção e supervisão.
- [ ] Voos curtos e progressivos; baixar Blackbox e revisar gyro/setpoint/PID/
      motor outputs antes de qualquer ajuste.
- [ ] Registrar duração, bateria, massa, instrumento, ambiente e resultado.

Nenhum item físico desta lista foi executado nesta etapa documental/configuração.

Estado da FC: configuração `MD57-FC-004` foi gravada e verificada após reboot.
Todos os itens físicos desta lista continuam pendentes; PWM 16000 Hz não está
homologado e não libera energização de motores ou voo.
