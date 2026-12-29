"""Auditoria independente: configurações, comandos e trajetórias XY (inclui G2/G3).
Não executa macros, não consulta e não controla a impressora.
"""
from collections import Counter, defaultdict
import hashlib
import json
import math
from pathlib import Path
import re

S = Path(__file__).resolve().parents[1]
META = {"type", "name", "from", "inherits", "base_id", "version",
        "is_custom_defined", "compatible_printers"}
PARAM = re.compile(r"([XYZEFIJPST])(-?(?:\d+(?:\.\d*)?|\.\d+))")


def analyze(piece):
    path = S/piece/"plate_1.gcode"
    text = path.read_text()
    cfg = dict(re.findall(r"^; (\w+) = (.*)$", text, re.M))
    comparisons = []
    for filename in ("Minidrone57.json", "Minidrone57_ABS_filamento.json"):
        for key, value in json.loads((S/"Entrada"/filename).read_text()).items():
            if key in META:
                continue
            expected = ";".join(value) if isinstance(value, list) else value
            comparisons.append({"profile": filename, "key": key,
                                "requested": expected, "applied": cfg.get(key),
                                "match": cfg.get(key) == expected})
    x = y = z = None
    feed, epos, layer, fan, role, width = 0., 0., 0, 0., "Custom", .4
    absolute_xy, relative_e = True, True
    layers, segments = [], []
    fans = defaultdict(set)
    speeds = defaultdict(list)
    accel = []
    temps = []
    moves_min, moves_max = [float("inf")]*3, [-float("inf")]*3
    for number, line in enumerate(text.splitlines(), 1):
        if line.startswith(";LAYER_CHANGE"):
            layer += 1
        if line.startswith(";Z:"):
            layers.append(float(line[3:]))
        if line.startswith(";TYPE:"):
            role = line[6:]
        if line.startswith(";WIDTH:"):
            width = float(line[7:])
        raw = line.split(";", 1)[0].strip()
        if not raw:
            continue
        cmd = raw.split()[0]
        vals = {k: float(v) for k, v in PARAM.findall(raw)}
        if cmd == "G90":
            absolute_xy = True
        elif cmd == "G91":
            absolute_xy = False
        elif cmd == "M83":
            relative_e = True
        elif cmd == "M82":
            relative_e = False
        elif cmd == "G92":
            if "E" in vals:
                epos = vals["E"]
        elif cmd in ("M104", "M109", "M140", "M190", "START_PRINT"):
            temps.append({"line": number, "layer_marker": layer, "command": raw})
        elif cmd == "M106":
            if vals.get("P", 0) == 0:
                fan = vals.get("S", 255)
        elif cmd == "M107":
            fan = 0
        elif cmd == "SET_VELOCITY_LIMIT" and "ACCEL=" in raw:
            m = re.search(r"\bACCEL=([\d.]+)", raw)
            accel.append(float(m[1]))
        elif cmd in ("G0", "G1", "G2", "G3"):
            assert absolute_xy, "Unexpected relative XYZ coordinates"
            old = (x, y, z)
            x, y, z = vals.get("X", x), vals.get("Y", y), vals.get("Z", z)
            if "F" in vals:
                feed = vals["F"]
            delta_e = vals.get("E", 0) if relative_e else vals.get("E", epos)-epos
            if "E" in vals:
                epos = epos+delta_e if relative_e else vals["E"]
            if None not in (x, y, z):
                for i, value in enumerate((x, y, z)):
                    moves_min[i] = min(moves_min[i], value)
                    moves_max[i] = max(moves_max[i], value)
            if delta_e <= 0 or None in (old[0], old[1], x, y):
                continue
            points = [(old[0], old[1]), (x, y)]
            if cmd in ("G2", "G3"):
                assert "R" not in raw and ("I" in vals or "J" in vals)
                cx, cy = old[0]+vals.get("I", 0), old[1]+vals.get("J", 0)
                radius = math.hypot(old[0]-cx, old[1]-cy)
                a0 = math.atan2(old[1]-cy, old[0]-cx)
                a1 = math.atan2(y-cy, x-cx)
                sweep = (a1-a0) % (2*math.pi) if cmd == "G3" else -((a0-a1) % (2*math.pi))
                if abs(sweep) < 1e-10:
                    sweep = 2*math.pi if cmd == "G3" else -2*math.pi
                n = max(2, math.ceil(abs(sweep)/math.radians(3)))
                points = [(cx+radius*math.cos(a0+sweep*i/n),
                           cy+radius*math.sin(a0+sweep*i/n)) for i in range(n+1)]
                points[0], points[-1] = (old[0], old[1]), (x, y)
                # Extremos exatos, independentemente da discretização do desenho.
                for angle in (0, math.pi/2, math.pi, 3*math.pi/2):
                    rel = (angle-a0) % (2*math.pi) if sweep > 0 else (a0-angle) % (2*math.pi)
                    if rel <= abs(sweep):
                        px, py = cx+radius*math.cos(angle), cy+radius*math.sin(angle)
                        moves_min[0] = min(moves_min[0], px)
                        moves_min[1] = min(moves_min[1], py)
                        moves_max[0] = max(moves_max[0], px)
                        moves_max[1] = max(moves_max[1], py)
            if math.hypot(points[-1][0]-points[0][0], points[-1][1]-points[0][1]) < 1e-9 and cmd in ("G0", "G1"):
                continue
            if layer:
                fans[layer].add(fan)
                speeds[(layer == 1, role)].append(feed/60)
                segments.append({"layer": layer, "z": layers[-1], "role": role,
                                 "width": width, "points": points})
    geometry = [seg for seg in segments if seg["role"] != "Custom"]
    bead_min = [min(p[i]-seg["width"]/2 for seg in geometry for p in seg["points"]) for i in (0, 1)]
    bead_max = [max(p[i]+seg["width"]/2 for seg in geometry for p in seg["points"]) for i in (0, 1)]
    print_bounds_ok = all(v >= 0 for v in moves_min) and all(
        a <= b for a, b in zip(moves_max, (220, 220, 250)))
    bead_bounds_ok = all(v >= 0 for v in bead_min) and all(v <= 220 for v in bead_max)
    first5_fan_ok = all(fans[i] == {0} for i in range(1, 6))
    normal_fan_ok = max(v for values in fans.values() for v in values) <= 25.5+1e-5
    layers_ok = abs(layers[0]-.2) < 1e-8 and all(abs(b-a-.16) < 1e-8
        for a, b in zip(layers, layers[1:]))
    metrics = {}
    for label, pattern in {
        "filament_mm": r"; filament used \[mm\] = ([\d.]+)",
        "filament_cm3": r"; filament used \[cm3\] = ([\d.]+)",
        "mass_g": r"; total filament used \[g\] = ([\d.]+)",
        "time": r"; estimated printing time \(normal mode\) = (.+)",
        "header_layers": r"; total layer number: (\d+)",
    }.items():
        m = re.search(pattern, text)
        metrics[label] = m[1] if m else None
    summary = {
        "piece": piece, "gcode": str(path.relative_to(S)), "gcode_bytes": path.stat().st_size,
        "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
        "business_report_exists": (S/piece/"business-report.json").is_file(),
        "result": json.loads((S/piece/"result.json").read_text()),
        "execution": json.loads((S/f"Logs/{piece}_execucao.json").read_text()),
        "metrics_from_gcode_not_business_report": metrics,
        "layers": {"count": len(layers), "z_mm": layers, "regular_height_ok": layers_ok},
        "temperature_commands": temps, "bed_type": cfg.get("curr_bed_type"),
        "fan_pwm_by_printed_layer": {k: sorted(v) for k, v in fans.items()},
        "fan_first_5_layers_off": first5_fan_ok,
        "fan_during_extrusion_at_most_10_percent": normal_fan_ok,
        "movement_bbox_mm": {"min": moves_min, "max": moves_max},
        "extruded_bead_bbox_xy_mm": {"min": bead_min, "max": bead_max},
        "movement_inside_machine_limits": print_bounds_ok,
        "extruded_beads_inside_bed": bead_bounds_ok,
        "observed_extrusion_speed_mm_s": [
            {"first_layer": key[0], "role": key[1], "min": min(v), "max": max(v),
             "moves": len(v)} for key, v in sorted(speeds.items())],
        "observed_acceleration_commands_mm_s2": sorted(set(accel)),
        "profile_comparison": comparisons,
        "profile_mismatches": [r for r in comparisons if not r["match"]],
        "configuration": cfg,
        "limits_of_analysis": [
            "Comandos de macros START_PRINT/END_PRINT não são expandidos; seu comportamento depende do firmware.",
            "Temperaturas são setpoints, não medições físicas.",
            "Configuração de 30% para pontes presente; não houve trajetória de ponte para exercitar esse valor.",
            "Imagens de trajetória são reconstruídas do G-code, não renderizações da GUI do fatiador.",
        ],
    }
    assert not summary["profile_mismatches"]
    assert print_bounds_ok and bead_bounds_ok and first5_fan_ok and normal_fan_ok and layers_ok
    assert len(layers) == int(metrics["header_layers"])
    (S/f"Relatorios/{piece}_validacao.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False))
    (S/f"Perfis/{piece}_configuracao_efetiva.json").write_text(json.dumps(cfg, indent=2, ensure_ascii=False))
    render(piece, geometry, (1, 13, len(layers)))
    return summary


def render(piece, segments, selected):
    palette = {"Brim": "#aaaaaa", "Outer wall": "#1245ba", "Inner wall": "#ed7d21",
               "Internal solid infill": "#2d9e40", "Bottom surface": "#289ba2",
               "Top surface": "#c02cbf", "Gap infill": "#e34444"}
    for layer in selected:
        segs = [seg for seg in segments if seg["layer"] == layer]
        pts = [p for seg in segs for p in seg["points"]]
        minx, miny = [min(p[i] for p in pts)-2 for i in (0, 1)]
        maxx, maxy = [max(p[i] for p in pts)+2 for i in (0, 1)]
        w, h = maxx-minx, maxy-miny
        svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="{int(1200*h/w)+50}" viewBox="{minx} {-maxy-3} {w} {h+3}">',
               f'<rect x="{minx}" y="{-maxy-3}" width="{w}" height="{h+3}" fill="white"/>',
               f'<text x="{minx+1}" y="{-maxy-1}" font-size="1.5">{piece} — camada {layer}; Z {segs[0]["z"]:.2f} mm</text>']
        for seg in segs:
            coord = " ".join(f'{x:.4f},{-y:.4f}' for x, y in seg["points"])
            svg.append(f'<polyline points="{coord}" fill="none" stroke="{palette.get(seg["role"],"#666666")}" stroke-width="{seg["width"]}" stroke-linecap="round" stroke-linejoin="round"/>')
        svg.append("</svg>")
        output = S/f"Relatorios/{piece}_camada_{layer}.svg"
        output.write_text("\n".join(svg))
        try:
            from PIL import Image, ImageDraw
        except ImportError:
            continue
        scale = 18
        im = Image.new("RGB", (math.ceil(w*scale), math.ceil(h*scale)+35), "white")
        draw = ImageDraw.Draw(im)
        draw.text((10, 8), f"{piece}: camada {layer}, Z={segs[0]['z']:.2f} mm", fill="black")
        for seg in segs:
            coords = [((x-minx)*scale, (maxy-y)*scale+35) for x, y in seg["points"]]
            draw.line(coords, fill=palette.get(seg["role"], "#666666"),
                      width=max(1, round(seg["width"]*scale)), joint="curve")
        im.save(output.with_suffix(".png"))


if __name__ == "__main__":
    for piece in ("Motores", "FC"):
        r = analyze(piece)
        print(piece, r["metrics_from_gcode_not_business_report"])
        print("Parâmetros comparados:", len(r["profile_comparison"]),
              "divergências:", len(r["profile_mismatches"]))
        print("Limites OK; ventilação inicial OK; camadas regulares OK")
