"""Validação independente da malha e seções geométricas; não é um fatiador."""
import collections
import json
import math
from pathlib import Path
import shutil
import struct

ROOT = Path(__file__).resolve().parents[1]


def check(path, centers, cad_volume):
    raw = path.read_bytes()
    n, = struct.unpack_from("<I", raw, 80)
    assert len(raw) == 84+50*n
    vertices, triangles = {}, []
    edges, orientation = collections.Counter(), collections.Counter()
    for i in range(n):
        data = struct.unpack_from("<12fH", raw, 84+50*i)
        pts = [tuple(data[j:j+3]) for j in (3, 6, 9)]
        ids = [vertices.setdefault(p, len(vertices)) for p in pts]
        triangles.append((pts, ids))
        for a, b in zip(ids, ids[1:]+ids[:1]):
            e = tuple(sorted((a, b)))
            edges[e] += 1
            orientation[e] += 1 if a < b else -1
    parent = list(range(len(vertices)))

    def find(a):
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a

    for a, b in edges:
        parent[find(a)] = find(b)
    components = len({find(i) for i in parent})
    vol = 0
    degenerate = 0
    for pts, ids in triangles:
        a, b, c = pts
        vol += (a[0]*(b[1]*c[2]-b[2]*c[1])
                - a[1]*(b[0]*c[2]-b[2]*c[0])
                + a[2]*(b[0]*c[1]-b[1]*c[0]))/6
        u, v = [b[i]-a[i] for i in range(3)], [c[i]-a[i] for i in range(3)]
        cross = [u[1]*v[2]-u[2]*v[1], u[2]*v[0]-u[0]*v[2], u[0]*v[1]-u[1]*v[0]]
        degenerate += math.sqrt(sum(t*t for t in cross)) < 1e-10
    sections = []
    for z in (0.1, 0.2, 1.0, 3.0, 5.0):
        lines = []
        for pts, _ in triangles:
            cuts = []
            for a, b in zip(pts, pts[1:]+pts[:1]):
                if (a[2] < z) != (b[2] < z):
                    t = (z-a[2])/(b[2]-a[2])
                    cuts.append((a[0]+t*(b[0]-a[0]), a[1]+t*(b[1]-a[1])))
            if len(cuts) == 2:
                lines.append(cuts)

        def solid_at(x, y):
            count = 0
            for (ax, ay), (bx, by) in lines:
                if (ay > y) != (by > y):
                    xx = ax+(y-ay)*(bx-ax)/(by-ay)
                    count += xx > x
            return count % 2 == 1

        # Em cada furo: centro e oito pontos a 95% do raio nominal.
        open_bores = []
        for x, diameter in centers:
            probes = [(x, 0)] + [
                (x+diameter*.475*math.cos(k*math.pi/4),
                 diameter*.475*math.sin(k*math.pi/4)) for k in range(8)]
            open_bores.append(all(not solid_at(px, py) for px, py in probes))
        sections.append({"z_mm": z, "furos_livres_em_9_pontos": open_bores})
    result = {
        "file": str(path.relative_to(ROOT)), "triangles": n,
        "vertices": len(vertices), "edges": len(edges), "components": components,
        "nonmanifold_or_boundary_edges": sum(v != 2 for v in edges.values()),
        "inconsistent_edge_orientation": sum(v != 0 for v in orientation.values()),
        "degenerate_triangles": degenerate,
        "euler_characteristic": len(vertices)-len(edges)+n,
        "signed_volume_mm3": vol, "cad_volume_mm3": cad_volume,
        "volume_error_percent": 100*(vol/cad_volume-1),
        "bbox": {"min": [min(p[i] for p in vertices) for i in range(3)],
                 "max": [max(p[i] for p in vertices) for i in range(3)]},
        "geometric_sections_not_slicer": sections,
    }
    assert components == 1 and not degenerate
    assert result["nonmanifold_or_boundary_edges"] == 0
    assert result["inconsistent_edge_orientation"] == 0
    assert vol > 0 and abs(vol/cad_volume-1) < 0.001
    assert all(all(s["furos_livres_em_9_pontos"]) for s in sections)
    return result


if __name__ == "__main__":
    results = [
        check(ROOT/"STL/MD57_Calibracao_Motores.stl",
              list(zip([-22, -11, 0, 11, 22], [7, 7.1, 7.2, 7.3, 7.4])),
              1153.5421810114753),
        check(ROOT/"STL/MD57_Calibracao_FC.stl",
              list(zip([-16, -8, 0, 8, 16], [2.8, 2.9, 3, 3.1, 3.2])),
              1353.3573284819163),
    ]
    out = {"method": "stdlib Python: topologia STL e seções, sem gerar trajetórias",
           "slicers_available": {s: shutil.which(s) for s in
               ["prusa-slicer", "PrusaSlicer", "OrcaSlicer", "orca-slicer", "CuraEngine"]},
           "results": results}
    (ROOT/"Logs/validacao_stl.json").write_text(
        json.dumps(out, indent=2), encoding="utf-8")
    for r in results:
        print(r["file"], "OK", r["triangles"], "triângulos;",
              r["components"], "componente; erro de volume",
              round(r["volume_error_percent"], 5), "%")
