# MD57-FC-001 — Pesquisa de drones comerciais

**Estado: pesquisa preliminar; nenhum candidato equivalente A confirmado.**

Plataformas candidatas (não equivalências confirmadas): Hubsan X4, Eachine H8
Mini/E010/E011, Blade Inductrix/Nano QX, BETAFPV brushed e projetos Silverware.

A comparação deverá registrar URL, fonte, data de consulta, revisão e grau A/B/C.
Não preencher massa, motores, hélices, bateria, corrente, empuxo, autonomia,
PWM, loop, PID ou filtros sem fonte verificável. Presets brushless não são
transferíveis automaticamente para brushed.

## Achados preliminares (consulta 2026-12-02)

| Plataforma/fonte | Dados sustentados pela fonte | Similaridade e utilidade |
|---|---|---|
| [Silverware Wiki](http://sirdomsen.diskstation.me/dokuwiki) | Referência comunitária a builds com motores 0716/17500 KV e hélices H8; sem ficha comparável de massa, frequência, PID ou corrente. | **B** para classe propulsiva/firmware brushed; parâmetros não transferíveis sem confirmar build e hélice exatas. |
| [Happymodel BeeCore Lite](https://www.happymodel.cn/index.php/2018/07/30/beecore-lite-silverware-brushed-flight-controller-w-bayang-protocol-for-tiny-whoop-blade-inductrix) | FC Silverware brushed; suporta motores 6x15/7x20/8x20/8.5x20; receptor Bayang; placa 26×26 mm. | **B** para controlador brushed/whoop; motor 0716 e hélice 57 mm não confirmados. |
| [Blade Inductrix manual](https://www.bhphotovideo.com/lit_files/118654.pdf) | O manual dessa versão lista motores brushed de 6 mm, diâmetro de hélice 65 mm e massa de voo 0,56 oz (~15,9 g). | **B/C**: micro brushed e hélice próxima, mas motor/massa/plataforma diferem; sem transferência de tuning. |
| [BETAFPV Beta65 Pro instruction](https://betafpv.com/pages/instruction-for-use-beta65-pro) | Compara combinações 1S e hélices 31/40 mm em frames 65/75 mm; dados referem versões brushless específicas. | **C** só para metodologia de comparar combinações; não é referência direta brushed. |
| [QuartzComponents 716 + 55 mm](https://quartzcomponents.com/products/716-magnetic-micro-coreless-motor-with-55mm-propeller) | Vendedor declara motor 716, 3,7 V e hélice 55 mm; não é plataforma quad completa nem apresenta ensaio suficiente de corrente/empuxo/autonomia. | **C**; componente avulso, não homologa o conjunto MiniDrone57. |
| Hubsan X4, Eachine H8/E010/E011, Blade Nano QX e BETAFPV brushed | Fontes localizadas nesta consulta não sustentam conjunto completo verificável para massa, 716/717 + ~57 mm, corrente e PWM. | **C/PENDENTE** até obter manual/dados primários da revisão exata. |

Nenhuma plataforma consultada atende comprovadamente classe A (716/717,
hélice ~57 mm, 1S e massa/geometria semelhantes). PID, PWM, loop ou dados
térmicos reproduzíveis para a combinação MiniDrone57 não foram localizados.
Não preencher lacunas com valores de anúncios.
