"""Lotes realmente executados no SolidCraft MCP; parâmetros em mm."""
from pathlib import Path
import json
import math

S = Path(__file__).resolve().parents[1]


def step(command, **params):
    return {"command": command, "params": params}


P = {
    "wheelbase": "95 mm", "motor_r": "wheelbase/2", "a": "motor_r/sqrt(2)",
    "prop_d": "57 mm", "ring_id": "61 mm", "ring_od": "63.4 mm", "ring_h": "5 mm",
    "prop_plane": "24 mm", "prop_axial_half": "0.7 mm", "ring_z": "prop_plane-ring_h/2",
    "motor_base": "3 mm", "motor_length": "17 mm", "motor_outer": "9.5 mm",
    "motor_bore": "7.1 mm", "motor_mount_h": "6 mm", "foot_wire_bore": "5.5 mm",
    "wire_exit": "3 mm", "wire_z": "1 mm", "wire_h": "3.5 mm",
    "tip_z": "3.5 mm", "drop": "17 mm", "root_z": "tip_z+drop",
    "fc_size": "34 mm", "fc_opening": "20 mm", "fc_t": "1.6 mm",
    "fc_pitch": "25.5 mm", "fc_hole": "3 mm", "fc_boss_d": "6.5 mm",
    "fc_boss_h": "3.5 mm", "root_u": "fc_size/sqrt(2)",
    "span": "motor_r-root_u", "slope": "atan(drop/span)",
    "arm_w": "5 mm", "arm_t": "2.4 mm", "root_w": "8 mm",
    "root_inset": "3 mm", "root_overlap": "0.8 mm", "taper_end": "30 mm",
    "tie_d": "2.4 mm", "tie_v": "5 mm", "tie_ring_r": "(ring_id+ring_od)/4",
    "tie_u": "motor_r-sqrt(tie_ring_r^2-tie_v^2)",
    "tie_z": "ring_z+0.2 mm",
}


def rect_sketch(name, u, z, width, height):
    return [
        step("sketch.create", name=name, plane={
            "origin": [f"({u})/sqrt(2)", f"({u})/sqrt(2)", z],
            "x_dir": [-1/math.sqrt(2), 1/math.sqrt(2), 0], "y_dir": [0,0,1]}),
        step("sketch.rectangle.two_point", p0=[f"-({width})/2", f"-({height})/2"],
             p1=[f"({width})/2", f"({height})/2"]),
        step("sketch.solve"),
        step("sketch.finish"),
    ]


def create():
    stage1 = [step("file.new", name="MD57_V2D_A")]
    stage1 += [step("parameters.add", name=k, expression=v, **({"unit":"deg"} if k=="slope" else {}))
               for k, v in P.items()]
    stage1 += rect_sketch("Raiz_plana", "root_u-root_inset", "root_z", "root_w", "arm_t")
    stage1 += [step("solid.extrude", sketch="Raiz_plana", distance="root_inset+root_overlap",
                    operation="new", name="Raiz_sobreposicao_FC", body_name="Q1"),
               step("measure"), step("edit.checkpoint")]
    height = "arm_t/cos(slope)"
    stage2 = []
    for name, u, w in [
        ("Braco_Raiz", "root_u", "root_w"),
        ("Braco_Transicao", "taper_end", "arm_w"),
        ("Braco_Trecho", "taper_end-0.5 mm", "arm_w"),
        ("Braco_Ponta", "motor_r", "arm_w"),
    ]:
        stage2 += rect_sketch(name, u, f"tip_z+(motor_r-({u}))*tan(slope)", w, height)
    stage2 += [
        step("solid.loft", sections=[{"sketch":"Braco_Raiz"},{"sketch":"Braco_Transicao"}],
             operation="join", targets=["Q1"], name="Braco_conico_8_para_5"),
        step("solid.loft", sections=[{"sketch":"Braco_Trecho"},{"sketch":"Braco_Ponta"}],
             operation="join", targets=["Q1"], name="Braco_diagonal_unico"),
        step("measure"), step("edit.checkpoint"),
    ]
    stage3 = [
        step("solid.cylinder", diameter="motor_outer", height="motor_base+motor_mount_h",
             base=["a","a",0], operation="join", targets=["Q1"], name="Alojamento_e_pe"),
        step("solid.cylinder", diameter="foot_wire_bore", height="motor_base",
             base=["a","a",0], operation="cut", targets=["Q1"], name="Passagem_inferior_aberta"),
        step("solid.cylinder", diameter="motor_bore", height="motor_mount_h",
             base=["a","a","motor_base"], operation="cut", targets=["Q1"], name="Alojamento_7p1_com_batente"),
        step("sketch.create", name="Janela_fios", plane={
            "origin":["a","a","wire_z"],
            "x_dir":[-1/math.sqrt(2),1/math.sqrt(2),0],"y_dir":[0,0,1]}),
        step("sketch.rectangle.two_point", p0=["-wire_exit/2","wire_z-wire_z"],
             p1=["wire_exit/2","wire_h"]),
        step("sketch.solve"), step("sketch.finish"),
        step("solid.extrude", sketch="Janela_fios", distance="motor_outer/2+1 mm",
             operation="cut", targets=["Q1"], name="Saida_fios_3mm_aberta"),
        step("measure"), step("edit.checkpoint"),
    ]
    stage4 = [
        step("solid.cylinder", diameter="ring_od", height="ring_h", base=["a","a","ring_z"],
             operation="new", name="Anel_exterior", body_name="AnelQ1"),
        step("solid.cylinder", diameter="ring_id", height="ring_h", base=["a","a","ring_z"],
             operation="cut", targets=["AnelQ1"], name="Anel_ID61"),
    ]
    for index, sign in enumerate((1,-1), 1):
        # Origem no braço; v transversal à diagonal. Eixo e comprimento vinculados.
        x0=f"(root_u-1 mm-({sign}*2 mm))/sqrt(2)"
        y0=f"(root_u-1 mm+({sign}*2 mm))/sqrt(2)"
        dx=f"(tie_u-(root_u-1 mm)-({sign}*(tie_v-2 mm)))/sqrt(2)"
        dy=f"(tie_u-(root_u-1 mm)+({sign}*(tie_v-2 mm)))/sqrt(2)"
        dz="tie_z-root_z"
        L=f"sqrt(({dx})^2+({dy})^2+({dz})^2)"
        stage4 += [step("solid.cylinder", diameter="tie_d", height=L,
            base=[x0,y0,"root_z"], axis=[f"({dx})/({L})",f"({dy})/({L})",f"({dz})/({L})"],
            operation="join", targets=["Q1","AnelQ1"] if index==1 else ["Q1"],
            name=f"Ligacao_curta_anel_{index}")]
    stage4 += [step("measure"),step("edit.checkpoint"),
               step("file.save",path=str(S/"Checkpoints/Q1_A.sc"))]
    stage5 = [
        step("solid.pattern.circular", bodies=["Q1"], axis="Z", count=4, name="TrueX_4_quadrantes"),
        step("solid.box", length="fc_size",width="fc_size",height="fc_t",
             center=[0,0,"root_z"], operation="join",
             name="Plataforma_central_unica", body_name="Chassi"),
        step("body.rename",body="Q1",name="Chassi"),
        step("solid.box", length="fc_opening",width="fc_opening",height="fc_t+0.2 mm",
             center=[0,0,"root_z"],operation="cut",targets=["Chassi"],
             name="Abertura_FC_20x20"),
    ]
    for i,(sx,sy) in enumerate(((1,1),(-1,1),(-1,-1),(1,-1)),1):
        stage5 += [
            step("solid.cylinder", diameter="fc_boss_d",height="fc_boss_h",
                 base=[f"{sx}*fc_pitch/2",f"{sy}*fc_pitch/2","root_z-fc_t/2-fc_boss_h"],
                 operation="join",targets=["Chassi"],name=f"Apoio_FC_inferior_{i}"),
            step("solid.cylinder",diameter="fc_hole",height="fc_boss_h+fc_t+0.2 mm",
                 base=[f"{sx}*fc_pitch/2",f"{sy}*fc_pitch/2","root_z-fc_t/2-fc_boss_h"],
                 operation="cut",targets=["Chassi"],name=f"Furo_FC_{i}"),
        ]
    stage5 += [step("material.create",name="ABS_MD57",density_g_cm3=1.04,color="#edab38"),
               step("material.assign",bodies=["Chassi"],material="ABS_MD57"),
               step("measure"),step("edit.checkpoint")]
    for i, stage in enumerate((stage1,stage2,stage3,stage4,stage5),1):
        (S/f"Logs/etapa_{i}.json").write_text(json.dumps(stage,indent=2))
    # Volume analítico após raiz + dois lofts, descontando sobreposição.
    root=34/math.sqrt(2); m=17/(47.5-root); h=2.4*math.sqrt(1+m*m)
    N=10000; du=.8/N
    overlap=sum((8-3*((j+.5)*du)/(30-root)) *
                max(0,min(1.2,h/2-m*(j+.5)*du)+1.2)*du for j in range(N))
    volume=3.8*8*2.4+h*((30-root)*6.5+(47.5-30)*5)-overlap
    print("Etapa1 volume",3.8*8*2.4,"Etapa2 volume",volume)
    print("Ângulo",math.degrees(math.atan(m)),"comprimento referência",math.hypot(47.5-root,17))
    (S/"Reports/parametros_iniciais.json").write_text(json.dumps({
        "parameters":P,"status":"NOMINAIS ou HIPOTESES; nenhum resultado físico fornecido",
        "Z":{"ground":0,"motor_base":3,"motor_top_assumed":20,
             "arm_tip_mid":3.5,"arm_root_mid":20.5,"FC_platform":[19.7,21.3],
             "FC_mount_under":16.2,"prop_envelope_assumed":[23.3,24.7],"ring":[21.5,26.5]},
        "expected_root_volume":72.96,"expected_arm_volume":volume,
        "FC_mounting":"inferior; necessária revisão com FC e bateria reais",
    },indent=2))


if __name__ == "__main__":
    create()
