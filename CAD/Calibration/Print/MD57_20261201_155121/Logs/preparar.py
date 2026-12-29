import hashlib
import importlib.util
import json
from pathlib import Path
import shutil

S = Path(__file__).resolve().parents[1]
R = Path("/tmp/.mount_crealiCejKIH/resources/profiles/Creality")
dependencies = []


def resolve(path, stack=()):
    data = json.loads(path.read_text())
    name = data.get("name", path.stem)
    assert name not in stack, ("inheritance cycle", stack, name)
    parent = data.get("inherits", "")
    result = {}
    if parent:
        matches = list(R.rglob(parent+".json"))
        assert len(matches) == 1, (parent, matches)
        result = resolve(matches[0], stack+(name,))
    relative = path.relative_to(R) if path.is_relative_to(R) else Path("custom")/path.name
    dest = S/"Perfis/Dependencias"/relative
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(path, dest)
    dependencies.append({"source": str(path), "copy": str(dest.relative_to(S)),
                         "name": name, "type": data.get("type"),
                         "version": data.get("version"), "inherits": parent,
                         "sha256": hashlib.sha256(path.read_bytes()).hexdigest()})
    result.update(data)
    return result


if __name__ == "__main__":
    machine_path = R/"machine/Creality K1C 0.4 nozzle.json"
    process = json.loads((S/"Entrada/Minidrone57.json").read_text())
    filament = json.loads((S/"Entrada/Minidrone57_ABS_filamento.json").read_text())
    assert process["compatible_printers"] == filament["compatible_printers"] == [
        "Creality K1C 0.4 nozzle"]
    for path, target in [
        (machine_path, "Machine.json"),
        (S/"Entrada/Minidrone57.json", "Minidrone57.json"),
        (S/"Entrada/Minidrone57_ABS_filamento.json", "Minidrone57_ABS_filamento.json"),
    ]:
        data = resolve(path)
        data["inherits"] = ""
        (S/"Perfis"/target).write_text(json.dumps(data, indent=2, ensure_ascii=False))
    machine = json.loads((S/"Perfis/Machine.json").read_text())
    assert machine["printer_model"] == "Creality K1C"
    assert machine["nozzle_diameter"] == ["0.4"]
    (S/"Manifestos/dependencias.json").write_text(json.dumps(dependencies, indent=2))
    (S/"Relatorios/identificacao.json").write_text(json.dumps({
        "machine": machine["name"], "printer_model": machine["printer_model"],
        "nozzle_diameter_mm": machine["nozzle_diameter"],
        "printable_area": machine["printable_area"],
        "printable_height": machine["printable_height"],
        "process_version": process["version"], "filament_version": filament["version"],
        "method": "Herança resolvida recursivamente por sobreposição pai -> filho; "
                  "originais preservados; inherits vazio apenas nas cópias resolvidas.",
    }, indent=2))
    source = Path("~/Minidrone57/CAD/Calibration/Logs/validar_stl.py")
    shutil.copy2(source, S/"Logs/validar_stl_base.py")
    spec = importlib.util.spec_from_file_location("meshcheck", S/"Logs/validar_stl_base.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    mod.ROOT = S
    results = [
        mod.check(S/"Entrada/MD57_Calibracao_Motores.stl",
                  list(zip([-22,-11,0,11,22],[7,7.1,7.2,7.3,7.4])),
                  1153.5421810114753),
        mod.check(S/"Entrada/MD57_Calibracao_FC.stl",
                  list(zip([-16,-8,0,8,16],[2.8,2.9,3,3.1,3.2])),
                  1353.3573284819163),
    ]
    (S/"Relatorios/malhas.json").write_text(json.dumps(results, indent=2))
    print("Machine:", machine["name"], "bico:", machine["nozzle_diameter"])
    print("Dependências registradas:", len(dependencies))
    for r in results:
        print(r["file"], "componentes", r["components"], "volume", r["signed_volume_mm3"],
              "arestas inválidas", r["nonmanifold_or_boundary_edges"])
