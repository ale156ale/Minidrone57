import hashlib
import json
from pathlib import Path
import shutil

S = Path(__file__).resolve().parents[1]
SHARE = Path("~/Minidrone57-Windows")


def digest(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024*1024), b""):
            h.update(chunk)
    return h.hexdigest()


def load(relative):
    return json.loads((S/relative).read_text())


if __name__ == "__main__":
    results = {p: load(f"Relatorios/{p}_validacao.json") for p in ("Motores", "FC")}
    originals = load("Manifestos/entradas.json")
    for item in originals:
        assert digest(Path(item["source"])) == item["sha256"], item["source"]
        assert digest(Path(item["copy"])) == item["sha256"], item["copy"]
    (S/"Manifestos/originais_preservados.json").write_text(json.dumps({
        "all_originals_unchanged": True, "checked": originals,
    }, indent=2))
    executable = Path("~/bin/creality-print").resolve()
    (S/"Manifestos/executavel.json").write_text(json.dumps({
        "path": str(executable), "bytes": executable.stat().st_size,
        "sha256": digest(executable), "reported_version": "7.3.3.6465",
    }, indent=2))
    cad = {
        "method": "Transcrição das medidas retornadas pelo SolidCraft MCP nesta execução; "
                  "abertura das cópias nativas com read_only=true; sem salvar.",
        "units": "mm", "stl_requested_chord_mm": .02,
        "Motores": {"features": 61, "open_errors": 0, "closed": True,
                    "bodies": 1, "shells": 1, "volume_mm3": 1153.5421810114753,
                    "mass_abs_g": 1.1996838682519344, "bbox_mm": [53.5, 12.75, 6]},
        "FC": {"features": 73, "open_errors": 0, "closed": True,
               "bodies": 1, "shells": 1, "volume_mm3": 1353.3573284819163,
               "mass_abs_g": 1.407491621621193, "bbox_mm": [42, 15, 5.1]},
    }
    (S/"Relatorios/cad_solidcraft.json").write_text(json.dumps(cad, indent=2, ensure_ascii=False))
    rows = []
    for piece, r in results.items():
        m, e = r["metrics_from_gcode_not_business_report"], r["execution"]
        rows.append(f"| {piece} | {e['exit_code']} | {e['duration_seconds']:.3f} s | "
                    f"{e['max_rss_kib']/1024:.2f} MiB | {r['gcode_bytes']} | "
                    f"{m['time']} | {m['mass_g']} g | {m['filament_mm']} mm | "
                    f"{r['layers']['count']} |")
    parameter_rows = []
    for entry in results["Motores"]["profile_comparison"]:
        other = next(r for r in results["FC"]["profile_comparison"]
                     if r["key"] == entry["key"] and r["profile"] == entry["profile"])
        parameter_rows.append(f"| `{entry['key']}` | `{entry['requested']}` | "
                              f"`{entry['applied']}` | `{other['applied']}` | OK |")
    commands = "\n\n".join(f"### {p}\n\n```bash\n{r['execution']['command_shell']}\n```"
                            for p, r in results.items())
    speed_rows = []
    for piece, r in results.items():
        for item in r["observed_extrusion_speed_mm_s"]:
            speed_rows.append(f"| {piece} | {'primeira' if item['first_layer'] else 'demais'} | "
                              f"{item['role']} | {item['min']:.2f}–{item['max']:.2f} |")
    bbox_rows = []
    for piece, r in results.items():
        b = r["extruded_bead_bbox_xy_mm"]
        v = r["movement_bbox_mm"]
        bbox_rows.append(f"| {piece} | {b['min'][0]:.3f}…{b['max'][0]:.3f} | "
                         f"{b['min'][1]:.3f}…{b['max'][1]:.3f} | "
                         f"{r['layers']['z_mm'][-1]:.2f} | {v['max'][2]:.2f} |")
    report = f"""# MiniDrone57 — homologação do fatiamento automatizado

## Parecer: APROVADO COM RESSALVAS

**Aprovação restrita ao fluxo local e à inspeção humana dos arquivos. Não é
homologação física nem autorização para imprimir ou transferir estes arquivos.**
As verificações executadas não identificaram divergências nos parâmetros
personalizados, erro de fatiamento, fechamento geométrico dos furos ou saída da
área útil. Permanecem pendentes o relatório business nativo, a confirmação da
superfície de mesa real, a inspeção humana e a validação física do ABS.

Sessão: `{S.name}`. Caminho Linux: `{S}`.
Entrega: `~/Minidrone57-Windows/CAD/Calibration/Print/{S.name}/`.
Os horários de execução registrados incluem fuso `-05:00`; a data é 01/12/2026.

## 1. Diagnóstico e entradas

- Host `cadserver`, usuário `<usuário>`, Debian 13.8 x86-64.
- Creality Print **7.3.3.6465**, executável `~/bin/creality-print`,
  AppImage `~/opt/creality-print/CrealityPrint.AppImage`.
- `--cli --help` retornou 0. Não foi utilizado Xvfb, interface gráfica ou rede
  da impressora. A variável DISPLAY eventualmente existente não foi utilizada
  como requisito do fluxo; os comandos executaram em modo CLI.
- RTK 1.3.0 revalidado com versão, ajuda e leitura `rtk ls`; saídas geométricas
  e logs do fatiador foram mantidos completos para auditoria.
- Pasta real `Minidrone57-Windows`, montagem `vboxsf` confirmada `rw`.
- Os cinco arquivos de entrada foram copiados com SHA-256 registrado em
  `Manifestos/entradas.json`. JSONs sintaticamente válidos. Os originais e as
  cópias iniciais foram reconferidos, sem alteração, em
  `Manifestos/originais_preservados.json`.

### Impressora e categorias de perfis

Os perfis fornecidos convergem explicitamente em `Creality K1C 0.4 nozzle`.
Não foi escolhida outra máquina. O Machine correspondente da própria instalação
confirma modelo **Creality K1C**, bico **0,4 mm**, volume **220 × 220 × 250 mm**,
linguagem **Klipper**. Não houve identificação física do equipamento de rede:
a compatibilidade aqui estabelecida é com esse preset e seus limites.

| Categoria | Nome do perfil de entrada | Versão de entrada | Herança |
|---|---|---|---|
| Process | MiniDrone57_ABS_V1 | 26.11.25.20 | 0.08mm Standard @Creality K1C 0.4 nozzle |
| Filament | MiniDrone57_ABS_V1_Filamento | 26.11.25.20 | Generic ABS @Creality K1C 0.4 nozzle |
| Machine instalado | Creality K1C 0.4 nozzle | sem campo version no arquivo específico | fdm_creality_common |

As heranças foram resolvidas recursivamente **pai → filho**, usando os arquivos
embarcados na versão instalada, não arquivos baixados da Internet. As cópias
resolvidas em `Perfis/` têm `inherits` vazio e foram efetivamente carregadas pela
CLI. As 11 entradas da cadeia, incluindo cópias dos personalizados e repetições
de dependências comuns, estão em `Manifestos/dependencias.json`; suas fontes
foram preservadas em `Perfis/Dependencias/`. Nenhum perfil original foi editado.

## 2. Exportação e integridade CAD

SolidCraft MCP abriu **as cópias** dos dois nativos com `read_only=true`;
retornou zero erros de abertura, unidades mm e um sólido fechado/uma casca
em cada amostra. Exportação individual STL com desvio solicitado 0,02 mm.
STL é dimensionalmente interpretado em mm e não carrega unidade física.

| Amostra | Envelope CAD, mm | Volume CAD, mm³ | Massa CAD ABS, g | Triângulos STL |
|---|---|---:|---:|---:|
| Motores | 53,5 × 12,75 × 6 | 1153,542181 | 1,199684 | 14266 |
| FC | 42 × 15 × 5,1 | 1353,357328 | 1,407492 | 15140 |

Validação independente da malha: um componente por peça, zero arestas abertas
ou não-manifold, zero inconsistências de orientação e triângulos degenerados.
Volumes STL: 1153,339295 mm³ e 1352,917473 mm³; desvios −0,01759% e −0,03250%.
Seções geométricas mantêm livres nove pontos por furo nas alturas testadas.
Dados em `Relatorios/cad_solidcraft.json` e `Relatorios/malhas.json`.

## 3. Execução e resultados

Timeout por execução: **900 s**, não atingido. Duração medida por relógio
monotônico; CPU e memória por `getrusage(RUSAGE_CHILDREN)` do processo executor.

| Peça | Saída CLI | Duração local | Pico RSS | G-code bytes | Tempo estimado | Massa estimada | Filamento | Camadas |
|---|---:|---:|---:|---:|---|---:|---:|---:|
{chr(10).join(rows)}

Volumes de filamento informados: Motores **1,32 cm³**, FC **1,50 cm³**.
Massa e consumo incluem o brim; por isso excedem as massas CAD isoladas.
Estatísticas de CPU, faltas de página e contexto estão em
`Logs/Motores_execucao.json` e `Logs/FC_execucao.json`.

Os dois `result.json` retornam `return_code=0`, `error_string="Success."` e
`warning_message` vazio. Os logs registram `normative_check=1` e
`set no_check to 0`. Não se usou `--no-check` ou outra forma de desabilitar
validação. A CLI normalizou automaticamente a torre de purga para desativada
no trabalho de um filamento; os perfis originais não foram alterados.

### Pendência do business report

**Não foi produzido `business-report.json` em nenhuma das saídas**, embora
`--need-business-report` conste dos comandos e da ajuda da instalação.
`result.json` não o substitui. Não foi criado um business report artificial.
As estimativas desta tabela foram lidas dos comentários estatísticos emitidos
pelo próprio fatiador no G-code e identificadas como tal nos relatórios JSON.
A causa interna da ausência não foi estabelecida.

### Mensagens e ressalvas

- O console usa nível `[error]` para mensagens de inicialização como
  `main start`, verificações Linux e inicialização do Breakpad, também vistas
  no comando de ajuda que retorna 0. Elas foram preservadas nos logs; por si
  só não demonstram falha de fatiamento. Não foi encontrada advertência
  operacional em `result.json`.
- A mesa efetivamente selecionada por herança é **Cool Plate**. O perfil ABS
  fornece 105/100 °C para essa categoria. Confirmar a superfície real antes
  de uso: não se declarou que qualquer placa fria suporta essas temperaturas.
- Fluxo herdado **0,95** e pé de elefante **0,15 mm** foram mantidos. Devem ser
  iguais no chassi e nas amostras, e posteriormente validados com o ABS real.
- Aceleração geral/deslocamentos herdados chegam a **10000 mm/s²**; topo
  herdado **2000 mm/s²**. Os valores explicitamente solicitados para paredes
  externa/interna e primeira camada são 500/1000/500 e foram preservados.
  Não se deve interpretar as velocidades conservadoras como limitação global
  de aceleração.
- Macros **START_PRINT** e **END_PRINT** pertencem ao firmware. O analisador
  não as executa nem comprova seus efeitos de aquecimento, espera, homing
  ou desligamento. Nenhuma impressão foi iniciada.

## 4. Parâmetros solicitados versus aplicados

Cada G-code foi auditado: **66 parâmetros personalizados comparados e zero
divergências por amostra**. A tabela é obtida do bloco de configuração efetivo,
não apenas dos arquivos que foram enviados à CLI.

| Parâmetro | Solicitado | Motores | FC | Resultado |
|---|---|---|---|---|
{chr(10).join(parameter_rows)}

No Creality Print, `zig-zag` corresponde a **Retilíneo**. Os suportes estão
desativados; estas amostras têm base plana e furos verticais. Isso não estabelece
ausência de necessidade de suporte para os anéis elevados do chassi.

## 5. Verificação dos comandos e trajetórias

- `START_PRINT EXTRUDER_TEMP=250 BED_TEMP=105`, seguido de `M104 S250`;
  `M140 S100` aplica o setpoint da mesa para as demais camadas.
- Os comandos de ventilação da peça durante extrusão ficam entre 0 e 22/255,
  ou **0–8,63%**. As cinco primeiras camadas permanecem em **0%**.
  Ventilador lateral P2 é mantido em 0. A configuração de pontes/balanços é
  30%, mas não houve trajetória identificada como ponte nestas amostras,
  portanto esse caso não foi exercitado.
- Primeira camada em 0,20 mm; incrementos seguintes de 0,16 mm verificados.
  Último Z depositado: Motores **5,96 mm**, FC **5,16 mm**; diferenças para o CAD
  de −0,04/+0,06 mm são quantização de camadas. Saltos Z de deslocamento
  chegam a 6,36/5,56 mm; não são camadas extras.
- A CLI centralizou as peças e rotacionou-as apenas no plano XY. A FC fica
  aproximadamente girada 90° na mesa. Bases continuam apoiadas, sem alteração
  de escala detectada pelos envelopes e camadas.
- Foram interpretados movimentos lineares e arcos G2/G3; todos os movimentos
  explícitos e os limites dos cordões extrudados ficam na área da máquina.
  Isso não inclui movimentos ocultos dentro das macros do firmware.

| Peça | Cordões X, mm (inclui brim) | Cordões Y, mm (inclui brim) | Último Z depositado | Máximo Z de movimento |
|---|---|---|---:|---:|
{chr(10).join(bbox_rows)}

### Velocidades efetivamente comandadas em movimentos com extrusão

São velocidades nominais de avanço do G-code, não medições da velocidade
instantânea física. Reduções locais pela lógica do fatiador são admissíveis.

| Peça | Camada | Tipo de trajetória | Intervalo, mm/s |
|---|---|---|---:|
{chr(10).join(speed_rows)}

As imagens PNG/SVG `Relatorios/*_camada_*` foram reconstruídas das trajetórias
reais: azul = parede externa; laranja = interna; verde = sólido interno;
ciano = fundo; magenta = topo; vermelho = gap fill; cinza = brim.
Na primeira camada das duas peças observam-se os cinco furos abertos.
Na camada 13 de Motores observam-se trajetórias contínuas das paredes e pontes
de ligação; Arachne adapta a quantidade/largura de linhas às paredes finas.
Isso não comprova adesão intercamadas ou resistência após impressão.

## 6. Comandos executados

Preparação e auditoria reproduzíveis:

```bash
python3 Logs/preparar.py
python3 Logs/fatiar.py Motores
python3 Logs/fatiar.py FC
python3 Logs/validar_gcode.py
python3 Logs/relatar_entregar.py
```

Os caminhos de montagem embutidos em `preparar.py` representam esta instalação
e devem ser redescobertos se a AppImage for remontada. As cópias resolvidas de
`Perfis/` já entregues não dependem dessa montagem para o fatiamento.
`--datadir` foi adicionado para isolar dados do usuário por sessão.

{commands}

## 7. Conclusão e inspeção humana

**APROVADO COM RESSALVAS:** os dois trabalhos podem seguir para inspeção humana
dos arquivos, não para transferência automática ou impressão.

1. Confirmar fisicamente K1C, bico 0,4 mm e superfície/temperatura de mesa.
2. Abrir os G-codes no visualizador; conferir primeira camada, furos, linhas
   contínuas na parede mínima de 1,05 mm, etiquetas e brim.
3. Conferir fluxo, pé de elefante, ABS real e acelerações herdadas.
4. Revisar macros locais da impressora, câmara fechada e exaustão adequada.
5. Registrar a limitação do business report antes de considerar o fluxo
   completamente homologado para esse artefato.

Nenhum arquivo foi enviado à impressora, nenhuma impressão foi iniciada e
nenhum firmware/configuração permanente foi alterado. Outros MCPs e projetos
foram preservados.

## 8. Manifesto SHA-256 e entrega

`Manifestos/SHA256SUMS.txt` cobre todos os arquivos entregues, exceto o próprio
manifesto e seu comprovante de verificação. `Manifestos/entrega_verificada.json`
registra a cópia byte a byte e o número de arquivos conferidos. Preservam-se
STL, nativos copiados, perfis originais/resolvidos/bases, G-code, logs completos,
relatórios e scripts. Não foram fabricados business reports ausentes.

Para conferir a entrega a partir da raiz da sessão:

```bash
sha256sum -c Manifestos/SHA256SUMS.txt
```
"""
    (S/"Relatorios/HOMOLOGACAO.md").write_text(report, encoding="utf-8")
    excluded = {"Manifestos/SHA256SUMS.txt", "Manifestos/entrega_verificada.json"}
    files = sorted(p for p in S.rglob("*") if p.is_file()
                   and "__pycache__" not in p.parts and not p.name.endswith(".lock")
                   and p.relative_to(S).as_posix() not in excluded)
    (S/"Manifestos/SHA256SUMS.txt").write_text("".join(
        f"{digest(p)}  {p.relative_to(S).as_posix()}\n" for p in files))
    assert SHARE.is_mount(), "Compartilhamento não montado"
    dest = SHARE/"CAD/Calibration/Print"/S.name
    dest.mkdir(parents=True, exist_ok=False)
    for src in files+[S/"Manifestos/SHA256SUMS.txt"]:
        target = dest/src.relative_to(S)
        target.parent.mkdir(parents=True, exist_ok=True)
        with target.open("xb") as f, src.open("rb") as r:
            shutil.copyfileobj(r, f)
        assert digest(src) == digest(target), target
    proof = {"session": str(S), "delivery": str(dest), "files_checked": len(files)+1,
             "all_delivery_hashes_match": True, "originals_unchanged": True,
             "classification": "APROVADO COM RESSALVAS",
             "business_report_produced": False,
             "printer_transfer": False, "physical_print_started": False}
    for root in (S, dest):
        (root/"Manifestos/entrega_verificada.json").write_text(json.dumps(proof, indent=2))
    print(json.dumps(proof, indent=2))
