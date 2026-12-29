"""Revisão incremental do nativo R01, sem reconstrução dos 33 recursos originais."""
from pathlib import Path
import json
import math

S=Path(__file__).resolve().parents[1]


def cmd(command,**params):
    return {"command":command,"params":params}


PARAMS={
    "r02_bridge_w":"3 mm","r02_bridge_h":"1.6 mm","r02_bridge_overlap":"0.8 mm",
    "r02_brace_d":"1.6 mm","r02_brace_anchor_r":"4.5 mm",
    "r02_brace_anchor_z":"3.8 mm","r02_brace_tip_z":"ring_z+0.2 mm",
    "r02_fc_gap":"1 mm","r02_fc_lower_components":"2 mm",
    "r02_fc_hardware_h":"1.6 mm","r02_fc_hardware_gap":"0.4 mm",
    "r02_pcb_t":"1.6 mm","r02_fc_upper_components":"3 mm",
    "r02_fc_clear_h":"max(r02_fc_lower_components,r02_fc_hardware_h+r02_fc_hardware_gap)",
    "r02_fc_mount_z":"ring_z+ring_h+r02_fc_gap+r02_fc_clear_h",
    "r02_riser_od":"4 mm","r02_riser_id":"2 mm",
    "r02_riser_x":"fc_opening/2+r02_riser_od/2","r02_riser_y":"7 mm",
    "r02_riser_lower_top":"ring_z+ring_h+r02_fc_gap",
    "r02_upper_boss_d":"5 mm","r02_upper_boss_h":"2 mm",
    "r02_riser_link_w":"3.2 mm","r02_riser_link_t":"1.2 mm",
}


def generate():
    params=[cmd("parameters.add",name=k,expression=v) for k,v in PARAMS.items()]
    params.append(cmd("timeline.suppress",features=[23,25,27,29],suppressed=True))
    params.extend([cmd("measure"),cmd("edit.checkpoint")])
    (S/"Logs/01_parametros.json").write_text(json.dumps(params,indent=2))
    bridges=[
        cmd("solid.box",length="2*a-ring_od+2*r02_bridge_overlap",width="r02_bridge_w",
            height="r02_bridge_h",center=[0,"a","ring_z+r02_bridge_h/2"],
            operation="join",targets=["Chassi"],name="R02_Ponte_entre_aneis_Q1_Q2"),
        cmd("solid.pattern.circular",features=["R02_Ponte_entre_aneis_Q1_Q2"],axis="Z",
            count=4,name="R02_Quatro_pontes",join=True),
        cmd("measure"),cmd("edit.checkpoint"),
    ]
    (S/"Logs/02_pontes.json").write_text(json.dumps(bridges,indent=2))
    braces=[]
    features=[]
    for i,degrees in enumerate((345,105),1):
        ca,sa=math.cos(math.radians(degrees)),math.sin(math.radians(degrees))
        ux=f"{ca:.15g}";uy=f"{sa:.15g}"
        x=f"a+r02_brace_anchor_r*({ux})"
        y=f"a+r02_brace_anchor_r*({uy})"
        dx=f"(tie_ring_r-r02_brace_anchor_r)*({ux})"
        dy=f"(tie_ring_r-r02_brace_anchor_r)*({uy})"
        dz="r02_brace_tip_z-r02_brace_anchor_z"
        L=f"sqrt(({dx})^2+({dy})^2+({dz})^2)"
        name=f"R02_Reforco_obliquo_120_{i}"
        braces.append(cmd("solid.cylinder",diameter="r02_brace_d",height=L,
            base=[x,y,"r02_brace_anchor_z"],axis=[f"({dx})/({L})",f"({dy})/({L})",f"({dz})/({L})"],
            operation="join",targets=["Chassi"],name=name))
        features.append(name)
        for end,point in [
            ("motor",[x,y,"r02_brace_anchor_z"]),
            ("anel",[f"a+tie_ring_r*({ux})",f"a+tie_ring_r*({uy})","r02_brace_tip_z"]),
        ]:
            name=f"R02_Terminal_arredondado_{i}_{end}"
            braces.append(cmd("solid.sphere",diameter="r02_brace_d",center=point,
                              operation="join",targets=["Chassi"],name=name))
            features.append(name)
    braces.extend([
        cmd("solid.pattern.circular",features=features,axis="Z",count=4,join=True,
            name="R02_Oito_reforcos_120"),
        # Garantia geométrica de acesso ao motor: remover qualquer intrusão do terminal
        # no cilindro funcional de Ø7.2 (não alterar o diâmetro).
    ])
    for i,(sx,sy) in enumerate(((1,1),(-1,1),(-1,-1),(1,-1)),1):
        braces.append(cmd("solid.cylinder",diameter="motor_bore",height="motor_mount_h",
            base=[f"{sx}*a",f"{sy}*a","motor_base"],operation="cut",targets=["Chassi"],
            name=f"R02_Acesso_motor_preservado_{i}"))
    braces.extend([cmd("measure"),cmd("edit.checkpoint")])
    (S/"Logs/03_reforcos120.json").write_text(json.dumps(braces,indent=2))
    holes=[
        cmd("solid.cylinder",diameter="r02_riser_id",height="fc_t",
            base=["r02_riser_x","r02_riser_y","root_z-fc_t/2"],operation="cut",
            targets=["Chassi"],name="R02_Interface_M2_espacejador"),
        cmd("solid.pattern.circular",features=["R02_Interface_M2_espacejador"],
            axis="Z",count=4,name="R02_Interfaces_espacejadores"),
        cmd("measure"),cmd("edit.checkpoint"),
    ]
    (S/"Logs/04_interfaces_fc.json").write_text(json.dumps(holes,indent=2))
    # Espaçador deslocado removível: pedestal interno + travessa oblíqua curta +
    # boss superior, sem manter uma coluna atravessando anel/hélice.
    dx,dy=.75,5.75
    length=math.hypot(dx,dy)
    v=(-dy/length,dx/length,0)
    riser=[
        cmd("solid.cylinder",diameter="r02_riser_od",
            height="r02_riser_lower_top-(root_z+fc_t/2)",
            base=["r02_riser_x","r02_riser_y","root_z+fc_t/2"],
            operation="new",body_name="Espacador_FC",name="R02_Espacador_base"),
    ]
    for name,origin in [
        ("R02_Travessa_inicio",["r02_riser_x","r02_riser_y",
                              "r02_riser_lower_top-r02_riser_link_t/2"]),
        ("R02_Travessa_fim",["fc_pitch/2","fc_pitch/2",
                           "r02_fc_mount_z-r02_upper_boss_h/2"]),
    ]:
        riser.extend([
            cmd("sketch.create",name=name,plane={"origin":origin,"x_dir":list(v),"y_dir":[0,0,1]}),
            cmd("sketch.rectangle.two_point",
                p0=["-r02_riser_link_w/2","-r02_riser_link_t/2"],
                p1=["r02_riser_link_w/2","r02_riser_link_t/2"]),
            cmd("sketch.solve"),cmd("sketch.finish"),
        ])
    riser.extend([
        cmd("solid.loft",sections=[{"sketch":"R02_Travessa_inicio"},{"sketch":"R02_Travessa_fim"}],
            operation="join",targets=["Espacador_FC"],name="R02_Travessa_FC_deslocada"),
        cmd("solid.cylinder",diameter="r02_upper_boss_d",height="r02_upper_boss_h",
            base=["fc_pitch/2","fc_pitch/2","r02_fc_mount_z-r02_upper_boss_h"],
            operation="join",targets=["Espacador_FC"],name="R02_Boss_superior_FC"),
        cmd("solid.cylinder",diameter="r02_riser_id",
            height="r02_riser_lower_top-(root_z+fc_t/2)+0.1 mm",
            base=["r02_riser_x","r02_riser_y","root_z+fc_t/2"],operation="cut",
            targets=["Espacador_FC"],name="R02_Fixacao_inferior_M2"),
        cmd("solid.cylinder",diameter="fc_hole",height="r02_upper_boss_h",
            base=["fc_pitch/2","fc_pitch/2","r02_fc_mount_z-r02_upper_boss_h"],
            operation="cut",targets=["Espacador_FC"],name="R02_Furo_FC_elevado"),
        cmd("solid.pattern.circular",bodies=["Espacador_FC"],axis="Z",count=4,
            name="R02_Quatro_espacadores_independentes"),
        cmd("material.assign",bodies=["Espacador_FC","Espacador_FC (2)",
                                     "Espacador_FC (3)","Espacador_FC (4)"],material="ABS_MD57"),
        cmd("measure"),cmd("edit.checkpoint"),
    ])
    (S/"Logs/05_espacejadores.json").write_text(json.dumps(riser,indent=2))
    print("Lotes incrementais preparados. PCB Z29.5 condicionado a componentes inferiores2mm.")
    print("Reforço: projeção",30.6-4.5,"desnível",21.7-3.8,
          "ângulo",math.degrees(math.atan((21.7-3.8)/(30.6-4.5))))


if __name__=="__main__":
    generate()
