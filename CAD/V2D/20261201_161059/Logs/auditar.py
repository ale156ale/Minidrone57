"""Auditoria de G-code experimental; não executa macros nem acessa impressora."""
from collections import defaultdict
from pathlib import Path
import json
import math
import re

S = Path(__file__).resolve().parents[1]
META = {"type","name","from","inherits","base_id","version","is_custom_defined",
        "compatible_printers"}
TOKEN = re.compile(r"([XYZEFIJPS])(-?(?:\d+(?:\.\d*)?|\.\d+))")


def audit(folder):
    text = (folder/"plate_1.gcode").read_text()
    cfg = dict(re.findall(r"^; (\w+) = (.*)$",text,re.M))
    execution = json.loads((folder/"execucao.json").read_text())
    process = json.loads((S/"Slice/Perfis"/(
        "Minidrone57_suportes45.json" if execution["experiment"]=="suporte45"
        else "Minidrone57.json")).read_text())
    filament = json.loads((S/"Slice/Perfis/Minidrone57_ABS_filamento.json").read_text())
    requested = json.loads((S/"Logs/entrada_Minidrone57.json").read_text())
    comparison=[]
    for source in (requested,json.loads((S/"Logs/entrada_Minidrone57_ABS_filamento.json").read_text())):
        for key,value in source.items():
            if key in META:
                continue
            expected = (process if source is requested else filament).get(key,value)
            expected = ";".join(expected) if isinstance(expected,list) else expected
            comparison.append({"key":key,"expected":expected,"applied":cfg.get(key),
                               "match":expected==cfg.get(key)})
    # O índice "source is requested" acima é estável para a lista de fontes.
    x=y=z=None
    relative_e=True
    epos=0
    feed=0
    layer=0
    zlayer=0
    fan=0
    role="Custom"
    width=.4
    masses=defaultdict(float)
    speeds=defaultdict(list)
    fans=defaultdict(set)
    bbox_min=[1e9]*3
    bbox_max=[-1e9]*3
    temperature=[]
    layers=[]
    previews=defaultdict(list)
    wanted_preview=(execution["variant"]=="T60_M72" and
                    execution["orientation"]=="invertido" and
                    execution["experiment"]=="suporte45")
    all_z=[float(v) for v in re.findall(r"^;Z:([\d.]+)$",text,re.M)]
    preview_z={min(all_z,key=lambda v:abs(v-target)) for target in (.2,14,20)} if wanted_preview else set()
    area=math.pi*(1.75/2)**2
    for raw in text.splitlines():
        if raw.startswith(";LAYER_CHANGE"):
            layer+=1
        elif raw.startswith(";Z:"):
            zlayer=float(raw[3:]);layers.append(zlayer)
        elif raw.startswith(";TYPE:"):
            role=raw[6:]
        elif raw.startswith(";WIDTH:"):
            width=float(raw[7:])
        line=raw.split(";",1)[0].strip()
        if not line:
            continue
        command=line.split()[0]
        values={k:float(v) for k,v in TOKEN.findall(line)}
        if command in ("M104","M109","M140","M190","START_PRINT"):
            temperature.append(line)
        if command=="M106" and values.get("P",0)==0:
            fan=values.get("S",255)
        if command=="M107":
            fan=0
        if command=="M83":
            relative_e=True
        if command=="M82":
            relative_e=False
        if command=="G92" and "E" in values:
            epos=values["E"]
        if command=="G91":
            raise AssertionError("XYZ relativos inesperados")
        if command not in ("G0","G1","G2","G3"):
            continue
        old=(x,y,z)
        x,y,z=values.get("X",x),values.get("Y",y),values.get("Z",z)
        feed=values.get("F",feed)
        de=values.get("E",0) if relative_e else values.get("E",epos)-epos
        if "E" in values:
            epos=epos+de
        if None in (x,y,z):
            continue
        points=[(x,y)]
        if None not in (old[0],old[1]):
            points.insert(0,(old[0],old[1]))
        if command in ("G2","G3") and None not in (old[0],old[1]):
            cx,cy=old[0]+values.get("I",0),old[1]+values.get("J",0)
            radius=math.hypot(old[0]-cx,old[1]-cy)
            a0=math.atan2(old[1]-cy,old[0]-cx)
            a1=math.atan2(y-cy,x-cx)
            sweep=(a1-a0)%(2*math.pi) if command=="G3" else -((a0-a1)%(2*math.pi))
            if abs(sweep)<1e-10:
                sweep=2*math.pi if command=="G3" else -2*math.pi
            angles=[a0,a0+sweep]
            for aa in (0,math.pi/2,math.pi,math.pi*1.5):
                rel=(aa-a0)%(2*math.pi) if sweep>0 else (a0-aa)%(2*math.pi)
                if rel<=abs(sweep):
                    angles.append(aa)
            points=[(cx+radius*math.cos(a),cy+radius*math.sin(a)) for a in angles]
            if wanted_preview and zlayer in preview_z:
                n=max(2,math.ceil(abs(sweep)/math.radians(4)))
                points=[(cx+radius*math.cos(a0+sweep*j/n),
                         cy+radius*math.sin(a0+sweep*j/n)) for j in range(n+1)]
                points[0],points[-1]=(old[0],old[1]),(x,y)
        for px,py in points:
            for k,v in enumerate((px,py,z)):
                bbox_min[k]=min(bbox_min[k],v);bbox_max[k]=max(bbox_max[k],v)
        printing=(de>0 and layer>0 and len(points)>1 and
                  (command in ("G2","G3") or math.hypot(x-old[0],y-old[1])>1e-8))
        if printing:
            group="support" if role.startswith("Support") else (
                "adhesion" if role in ("Brim","Skirt") else
                "other" if role in ("Custom","Prime tower") else "part")
            masses[group]+=de*area*1.04/1000
            fans[layer].add(fan)
            speeds[(layer==1,role)].append(feed/60)
            if wanted_preview and zlayer in preview_z:
                previews[zlayer].append((points,role,width))
    def stat(pattern):
        m=re.search(pattern,text,re.M)
        return m[1] if m else None
    warning=json.loads((folder/"result.json").read_text())
    warnings=[p.get("warning_message","") for p in warning.get("sliced_plates",[]) if p.get("warning_message")]
    mismatch=[v for v in comparison if not v["match"]]
    within=all(v>=-1e-5 for v in bbox_min) and all(a<=b for a,b in zip(bbox_max,(220,220,250)))
    no_check_log=(folder/"debug.log").read_text()
    rec={"experiment":folder.name,"execution":execution,
         "total_mass_g_from_gcode":float(stat(r"^; total filament used \[g\] = ([\d.]+)")),
         "filament_mm":float(stat(r"^; filament used \[mm\] = ([\d.]+)")),
         "estimated_time":stat(r"^; estimated printing time \(normal mode\) = (.+)"),
         "layer_changes":len(layers),"header_layers":int(stat(r"^; total layer number: (\d+)")),
         "configured_layer_height":cfg.get("layer_height"),"z_max_deposited":max(layers),
         "mass_estimate_by_deposition_role_g":dict(masses),
         "mass_estimate_method":"Soma E positivo em movimentos de deposição XY/arcos, excluindo retração pura; "
                                "área de filamento 1.75 e densidade1.04. Não é pesagem ou estatística business.",
         "business_report_exists":(folder/"business-report.json").exists(),
         "slice_warnings":warnings,"machine":"Creality K1C 0.4 nozzle","bed_type":cfg.get("curr_bed_type"),
         "temperature_commands":sorted(set(temperature)),
         "fan_pwm_during_extrusion_by_layer":{k:sorted(v) for k,v in fans.items()},
         "fan_first_5_layers_zero":all(fans[i]=={0} for i in range(1,6)),
         "explicit_motion_bbox":{"min":bbox_min,"max":bbox_max},
         "motion_inside_machine":within,
         "validity_checks_enabled":("set no_check to 0" in no_check_log),
         "parameter_comparison":comparison,"mismatches":mismatch,
         "observed_speed_mm_s":[{"first":k[0],"role":k[1],"min":min(v),"max":max(v)}
                                for k,v in speeds.items()],
         "effective_config":cfg,
         "status":"REPROVADO SEM SUPORTES: regioes flutuantes" if warnings else
                  "EXPERIMENTAL COM SUPORTES: inspecao humana pendente"}
    assert len(layers)==rec["header_layers"]
    assert execution["exit_code"]==0 and within and not mismatch
    assert rec["validity_checks_enabled"] and rec["fan_first_5_layers_zero"]
    (folder/"auditoria.json").write_text(json.dumps(rec,indent=2,ensure_ascii=False))
    if previews:
        render(previews)
    return rec


def render(previews):
    try:
        from PIL import Image,ImageDraw
    except ImportError:
        return
    colors={"Outer wall":"#1b50bf","Inner wall":"#e58326","Internal solid infill":"#299343",
            "Top surface":"#ae2498","Bottom surface":"#188eac","Brim":"#aaaaaa",
            "Support":"#cccccc","Support interface":"#888888","Support transition":"#bbbbbb"}
    for z,segments in previews.items():
        scale=7
        image=Image.new("RGB",(1540,1575),"white");draw=ImageDraw.Draw(image)
        draw.text((15,10),f"T60_M72 invertido suporte45, Z={z:.3f} mm; cinza=suporte",fill="black")
        for points,role,width in segments:
            draw.line([(x*scale,(220-y)*scale+35) for x,y in points],
                      fill=colors.get(role,"#cc3333"),width=max(1,round(width*scale)),joint="curve")
        image.save(S/f"Renders/T60_M72_trajetorias_Z{z:.3f}.png")


if __name__=="__main__":
    results=[]
    for folder in sorted((S/"Slice").iterdir()):
        if "_M72_" in folder.name and (folder/"plate_1.gcode").exists():
            r=audit(folder);results.append({k:v for k,v in r.items()
                                          if k not in ("effective_config","parameter_comparison",
                                                       "fan_pwm_during_extrusion_by_layer")})
            masses=r["mass_estimate_by_deposition_role_g"]
            print(folder.name,r["estimated_time"],"gcode",r["total_mass_g_from_gcode"],
                  "part",round(masses.get("part",0),3),"support",round(masses.get("support",0),3),
                  "warning",bool(r["slice_warnings"]))
    (S/"Reports/comparacao_fatiamento.json").write_text(json.dumps(results,indent=2,ensure_ascii=False))
