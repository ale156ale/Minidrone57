# MD57-FC-001 — Implantação do ambiente

**Estado:** implantação e diagnóstico inicial concluídos; homologação pendente.  
**Data da inspeção:** 2026-12-01.

## Caminhos e preservação

- Diretório Linux existente: `~/Minidrone57` (M maiúsculo,
  `inidrone` minúsculo; não existe `~/MiniDrone57`).
- Compartilhamento host/Windows: `~/Minidrone57-Windows`.
- Referência: `~/Microdrone`; inspecionada sem alterações.
- Diretório Linux já continha CAD, chassis, calibração, recuperação e outros
  trabalhos. Foram preservados; nenhuma estrutura preexistente foi removida.
- Criadas apenas as pastas de trabalho ausentes desta missão sob o diretório
  Linux. A estrutura CAD/chassis do espelho Windows foi preservada.

## Ambiente observado

- Host `<host>`, Debian GNU/Linux 13 (trixie), x86-64, kernel
  `6.12.118+deb13-amd64`, usuário `<usuário>`, grupo `dialout`.
- VirtualBox evidenciado por dispositivo USB VirtualBox.
- USB enumerado: VID:PID `0483:5740`, classe STMicroelectronics Virtual COM
  Port; strings USB `Betaflight` / `Betaflight STM32F411`, serial
  `0x8000000`. Porta `/dev/ttyACM0`; link
  `/dev/serial/by-id/usb-Betaflight_Betaflight_STM32F411_0x8000000-if00`.
- O operador confirmou que a nova unidade é idêntica em hardware à FC do
  MicroDrone e confirmou que a FC MiniDrone57 estava conectada, com hélices
  removidas e bateria desconectada. A consulta MSP/CLI somente leitura foi
  executada pelo coletor adaptado do MiniDrone57 e identificou Betaflight
  4.4.3/JHEF411/API 1.45. Ver relatório 0001 e evidência JSON com hash em
  `Logs/USB/`.
- O operador confirmou que o rádio usado será o mesmo RadioMaster TX12 do
  MicroDrone; configuração de receiver/canais permanece a validar na nova
  montagem.
- As permissões atuais permitem acesso serial pelo grupo `dialout`.
- Encontrados no host: Python 3.13, pyserial 3.5, `dfu-util` 0.11, `picocom`,
  `minicom`, `lsusb` e `udevadm`. `betaflight-configurator`,
  `stm32flash` e `blackbox_decode` não foram localizados pelo PATH; isso não
  exclui instalação por outros meios. Não foi instalada dependência.
- `rtk verify`: 151/151 testes passaram; hook global ausente (não instalado).
- RTK 1.2.1 consultado e documentado nos AGENTS global e local; instruções
  globais aplicam-se a todos os projetos. Nenhum hook foi instalado.

## Estrutura implantada

Foram criados os diretórios Firmware, Configuracoes, Hardware, Ferramentas,
Scripts, Testes (USB/MSP/Radio/Motores/PWM/Termicos/Empuxo/Blackbox/Voo),
Pesquisa, Documentacao, Logs, Backups e Manifestos. `CAD/` foi preservado.

## Segurança

Foram enviados somente quadros MSP de identificação e comandos Betaflight CLI
na allowlist de leitura. Nenhuma escrita, DFU, gravação, ARM ou acionamento de
motores foi executado. O backup de configuração original foi coletado após
identificação validada.

O diretório Disaster-Recovery do compartilhamento já continha dois pacotes CAD
tar.gz e seus arquivos SHA-256; foram preservados sem alteração. Snapshot
integral `MD57-FC-001-20261202T013914Z.tar.gz` foi publicado e validado
(comparação tar com origem e hash verificado).

O operador forneceu backup DFU manual: duas leituras de 524288 bytes, iguais
por SHA-256, mais dump CLI, mapa e manifestos verificados. Cópia oficial
preservada em `Firmware/Original/DFU-20261201T224657-03/`. Nenhuma nova leitura
DFU ou interação com a controladora foi feita.

## Próximos passos

1. Concluir inventário seletivo dos recursos MicroDrone e localizar configs
   experimentais adicionais, se houver.
2. Expandir pesquisa de plataformas comerciais 716/717 + hélices ~57 mm.
3. Completar testes de restauração numa VM Debian separada.
4. Planejar ensaios físicos com instrumentação e autorização humana; não houve
   escrita, ARM, teste de motor ou voo.
