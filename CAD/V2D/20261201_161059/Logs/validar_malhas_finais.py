from collections import Counter
from pathlib import Path
import json
import math
import struct

S=Path(__file__).resolve().parents[1]
CAD={"A60_M72":8851.781090599668,"L60_M72":8615.82662294493,
     "T60_M72":8704.914730132723}


def validate(path, volume):
    raw=path.read_bytes()
    n,=struct.unpack_from("<I",raw,80)
    assert len(raw)==84+50*n
    vertices={}
    edges=Counter()
    directions=Counter()
    parent=[]
    signed=0
    degenerate=0
    def find(i):
        while parent[i]!=i:
            parent[i]=parent[parent[i]]
            i=parent[i]
        return i
    def index(p):
        if p not in vertices:
            vertices[p]=len(parent)
            parent.append(len(parent))
        return vertices[p]
    for i in range(n):
        r=struct.unpack_from("<12fH",raw,84+50*i)
        pts=[tuple(r[j:j+3]) for j in (3,6,9)]
        ids=[index(p) for p in pts]
        a,b,c=pts
        signed+=(a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])
                 +a[2]*(b[0]*c[1]-b[1]*c[0]))/6
        u=[b[k]-a[k] for k in range(3)]
        v=[c[k]-a[k] for k in range(3)]
        cross=[u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0]]
        degenerate+=sum(t*t for t in cross)<1e-20
        for aa,bb in zip(ids,ids[1:]+ids[:1]):
            key=tuple(sorted((aa,bb)))
            edges[key]+=1
            directions[key]+=1 if aa<bb else -1
            parent[find(aa)]=find(bb)
    result={"path":str(path.relative_to(S)),"triangles":n,
            "mesh_volume_mm3":signed,"CAD_volume_mm3":volume,
            "volume_error_pct":100*(signed/volume-1),
            "nonmanifold_or_boundary_edges":sum(v!=2 for v in edges.values()),
            "inconsistent_orientation_edges":sum(v!=0 for v in directions.values()),
            "degenerate_triangles":degenerate,
            "components":len({find(i) for i in parent}),
            "euler_characteristic":len(vertices)-len(edges)+n,
            "bbox":{"min":[min(v[k] for v in vertices) for k in range(3)],
                    "max":[max(v[k] for v in vertices) for k in range(3)]}}
    assert result["components"]==1
    assert result["nonmanifold_or_boundary_edges"]==result["inconsistent_orientation_edges"]==degenerate==0
    assert signed>0 and abs(signed/volume-1)<.002
    return result


if __name__=="__main__":
    rows=[]
    for variant,volume in CAD.items():
        for suffix in ("","_invertido"):
            row=validate(S/f"STL/MD57_V2D_{variant}{suffix}.stl",volume)
            rows.append(row)
            print(variant+suffix,"OK",row["triangles"],"triângulos;",
                  round(row["volume_error_pct"],5),"% de erro volumétrico")
    (S/"Reports/validacao_malhas_finais.json").write_text(json.dumps(rows,indent=2))
