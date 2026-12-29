"""Gera lotes SolidCraft MCP; não substitui a execução real no SolidCraft."""
import json
from pathlib import Path

SEG = {
    "a": (0, 6, 4, 7), "b": (3, 3, 4, 7),
    "c": (3, 0, 4, 4), "d": (0, 0, 4, 1),
    "e": (0, 0, 1, 4), "f": (0, 3, 1, 7),
    "g": (0, 3, 4, 4),
}
DIGITS = dict(zip("0123456789", ["abcdef", "bc", "abdeg", "abcdg",
    "bcfg", "acdfg", "acdefg", "abc", "abcdefg", "abcdfg"]))


def area_union(rects):
    xs = sorted({v for r in rects for v in (r[0], r[2])})
    ys = sorted({v for r in rects for v in (r[1], r[3])})
    return sum((x1-x0)*(y1-y0)
        for x0, x1 in zip(xs, xs[1:]) for y0, y1 in zip(ys, ys[1:])
        if any(a <= (x0+x1)/2 <= c and b <= (y0+y1)/2 <= d
               for a, b, c, d in rects))


def labels(kind):
    body = "Motores" if kind == "M" else "FC"
    values = ["7.0", "7.1", "7.2", "7.3", "7.4"] if kind == "M" else [
        "2.8", "2.9", "3.0", "3.1", "3.2"]
    commands = [{"command": "parameters.add", "params": {
        "name": "label_y", "expression": "4.95 mm" if kind == "M" else "5.6 mm"}}]
    area = 0
    for i, text in enumerate(values):
        rects = []
        for digit, offset in [(text[0], 0), (text[2], 7)]:
            rects.extend((a+offset, b, c+offset, d)
                         for a, b, c, d in (SEG[s] for s in DIGITS[digit]))
        rects.append((5, 0, 6, 1))
        area += area_union(rects)*0.4**2
        for j, (x0, y0, x1, y1) in enumerate(rects):
            commands.append({"command": "solid.box", "params": {
                "length": f"{x1-x0}*stroke", "width": f"{y1-y0}*stroke",
                "height": "label_h",
                "corner": [f"{i-2}*pitch + {x0-5.5}*stroke",
                           f"label_y + {y0}*stroke", "tab_h" if kind == "M" else "base_h"],
                "operation": "join", "targets": [body],
                "name": f"Etiqueta_{kind}{i+1}_{text}_segmento{j+1}"}})
    return commands, area*0.32


if __name__ == "__main__":
    folder = Path(__file__).resolve().parent
    for kind in ("M", "F"):
        commands, volume = labels(kind)
        (folder/f"{kind}_etiquetas.json").write_text(
            json.dumps(commands, indent=2), encoding="utf-8")
        print(kind, "volume_relevo_mm3=", volume, "passos=", len(commands))
