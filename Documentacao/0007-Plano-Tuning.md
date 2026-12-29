# MD57-FC-001 — plano progressivo de tuning

1. Identificar plataforma, FC, rádio e firmware; preservar configuração.
2. Confirmar orientação, mixer, sentido/mapeamento de motores e failsafe sem
   armar; inspeções e testes com motores apenas sob supervisão.
3. Criar baseline a partir da configuração original validada.
4. Alterar uma família de parâmetros por ensaio; manter cópia e diff.
5. Perfis planejados: PID-00 original; PID-01 conservador; PID-02 estabilidade
   indoor; PID-03 eficiência; PID-04 resposta dinâmica.
6. Repetir ensaios comparáveis e registrar massa total, bateria, estado de carga,
   duração, ambiente, dados elétricos/térmicos e qualidade de voo.
7. Usar Blackbox somente se armazenamento e firmware forem identificados;
   inspecionar gyro, setpoint, erro/PID, motores, vibração e saturação.
8. Homologar apenas com evidência repetível, estabilidade, resposta, temperatura
   e autonomia aceitáveis e recuperação demonstrada.

Não desabilitar filtros indiscriminadamente. Não aplicar presets comerciais,
RPM Filter dependente de DShot ou parâmetros de versão diferente sem prova de
compatibilidade. Nenhum teste de voo foi executado.
