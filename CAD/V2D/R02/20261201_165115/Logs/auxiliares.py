"""Envelopes condicionais para validar montagem; não integram STL de fabricação."""
from pathlib import Path
import json

S=Path(__file__).resolve().parents[1]


def c(command,**params):
    return {"command":command,"params":params}


if __name__=="__main__":
    commands=[
        c("material.create",name="R02_Eletronica_ref",density_g_cm3=1,color="#2eab71",opacity=.45),
        c("material.create",name="R02_Helice_ref",density_g_cm3=1,color="#df4753",opacity=.18),
        c("material.create",name="R02_Hardware_ref",density_g_cm3=1,color="#64748b",opacity=.65),
        c("material.create",name="R02_Envelope_ref",density_g_cm3=1,color="#369de0",opacity=.12),
    ]
    electronics=[]
    propellers=[]
    hardware=[]
    tools=[]
    for body,l,w,h,z,y in [
        ("PCB_29_ref",29,29,"r02_pcb_t","r02_fc_mount_z",0),
        ("Reserva_31_ref",31,31,"r02_pcb_t","r02_fc_mount_z",0),
        ("Comp_inferiores_ref",20,20,"r02_fc_lower_components",
         "r02_fc_mount_z-r02_fc_lower_components",0),
        ("Comp_superiores_ref",20,20,"r02_fc_upper_components",
         "r02_fc_mount_z+r02_pcb_t",0),
        ("USB_ref",8,6,3,"r02_fc_mount_z+r02_pcb_t",-13.5),
        ("Cabo_USB_insercao_ref",10,22,6,"r02_fc_mount_z+r02_pcb_t-1.5 mm",-27.5),
        ("Insercao_placa_ref",31,31,12,"r02_fc_mount_z+r02_pcb_t",0),
    ]:
        commands.append(c("solid.box",length=l,width=w,height=h,
                          corner=[-l/2,y-w/2,z],operation="new",name=body,body_name=body))
        electronics.append(body)
    # Furos da placa nominal para evitar interpretar fixação como interpenetração.
    for i,(sx,sy) in enumerate(((1,1),(-1,1),(-1,-1),(1,-1)),1):
        commands.append(c("solid.cylinder",diameter="fc_hole",height="r02_pcb_t",
            base=[f"{sx}*fc_pitch/2",f"{sy}*fc_pitch/2","r02_fc_mount_z"],
            operation="cut",targets=["PCB_29_ref"],name=f"Furo_PCB_ref_{i}"))
        # Diâmetro do motor nominal informado7; trajetória de inserção7.2 mantém
        # o envelope de alojamento e detecta saliências novas.
        for body,d,h,z in [
            (f"Motor_ref_{i}",7,"motor_length","motor_base"),
            (f"Insercao_motor_ref_{i}","motor_bore",40,"motor_base"),
            (f"Prop_ref_{i}","prop_d","2*prop_axial_half","prop_plane-prop_axial_half"),
        ]:
            commands.append(c("solid.cylinder",diameter=d,height=h,
                base=[f"{sx}*a",f"{sy}*a",z],operation="new",name=body,body_name=body))
            (propellers if body.startswith("Prop") else hardware).append(body)
        # Porca M3: envelope circular de6.4, anularØ3, altura2.4.
        name=f"Porca_FC_ref_{i}"
        commands.extend([
            c("solid.cylinder",diameter=6.4,height="r02_fc_nut_h",
              base=[f"{sx}*fc_pitch/2",f"{sy}*fc_pitch/2",
                    "r02_fc_mount_z-r02_upper_boss_h-r02_fc_nut_h"],
              operation="new",name=name,body_name=name),
            c("solid.cylinder",diameter="fc_hole",height="r02_fc_nut_h",
              base=[f"{sx}*fc_pitch/2",f"{sy}*fc_pitch/2",
                    "r02_fc_mount_z-r02_upper_boss_h-r02_fc_nut_h"],
              operation="cut",targets=[name],name=f"Passagem_porcas_ref_{i}"),
        ])
        hardware.append(name)
        # Parafusos M3 e trajetória da ferramenta (ferramenta começa acima da placa).
        for name,d,h,z in [
            (f"Parafuso_FC_ref_{i}",2.9,
             "r02_upper_boss_h+r02_fc_nut_h+r02_fc_tip_extra+r02_pcb_t",
             "r02_fc_mount_z-r02_upper_boss_h-r02_fc_nut_h-r02_fc_tip_extra"),
            (f"Ferramenta_FC_ref_{i}",5,12,"r02_fc_mount_z+r02_pcb_t"),
        ]:
            commands.append(c("solid.cylinder",diameter=d,height=h,
                base=[f"{sx}*fc_pitch/2",f"{sy}*fc_pitch/2",z],
                operation="new",name=name,body_name=name))
            (tools if name.startswith("Ferramenta") else hardware).append(name)
    # Interfaces dos espaçadores são C4: girar(12.5,6) em90graus.
    coords=[["r02_riser_x","r02_riser_y"],
            ["-r02_riser_y","r02_riser_x"],
            ["-r02_riser_x","-r02_riser_y"],
            ["r02_riser_y","-r02_riser_x"]]
    for i,xy in enumerate(coords,1):
        name=f"Inserto_M2_ref_{i}"
        commands.extend([
            c("solid.cylinder",diameter="r02_insert_od",height="r02_insert_h",
              base=xy+["root_z+fc_t/2"],operation="new",name=name,body_name=name),
            c("solid.cylinder",diameter="r02_riser_id",height="r02_insert_h",
              base=xy+["root_z+fc_t/2"],operation="cut",targets=[name],name=f"Rosca_ref_vazio_{i}"),
        ])
        hardware.append(name)
        for name,d,h,z in [
            (f"Cabeca_M2_ref_{i}",3.8,"r02_fc_hardware_h",
             "root_z-fc_t/2-r02_fc_hardware_h"),
            (f"Parafuso_M2_ref_{i}",1.9,5,"root_z-fc_t/2"),
            (f"Ferramenta_M2_ref_{i}",3,10,"root_z-fc_t/2-r02_fc_hardware_h-10 mm"),
        ]:
            commands.append(c("solid.cylinder",diameter=d,height=h,base=xy+[z],
                              operation="new",name=name,body_name=name))
            (tools if name.startswith("Ferramenta") else hardware).append(name)
    commands.extend([
        c("material.assign",bodies=electronics[:5],material="R02_Eletronica_ref"),
        c("material.assign",bodies=electronics[5:],material="R02_Envelope_ref"),
        c("material.assign",bodies=propellers,material="R02_Helice_ref"),
        c("material.assign",bodies=hardware,material="R02_Hardware_ref"),
        c("material.assign",bodies=tools,material="R02_Envelope_ref"),
    ])
    main=["Chassi","Espacador_FC","Espacador_FC (2)","Espacador_FC (3)","Espacador_FC (4)"]
    commands.append(c("inspect.interference",bodies=main,
                      against=electronics+propellers+hardware+tools,budget_s=180))
    (S/"Logs/06_auxiliares.json").write_text(json.dumps(commands,indent=2))
    (S/"Reports/envelopes_auxiliares.json").write_text(json.dumps({
        "assembly_bodies":main,"electronics":electronics,"propellers":propellers,
        "hardware":hardware,"tools":tools,
        "dimensions_status":"HIPÓTESES, exceto motorØ7.2 aprovado pelo operador; confirmar unidade FC e ferragens",
        "battery":"Sem dimensões reais; envelope não tratado como validado",
        "lower_M2_attachment":"inserto metálico M2 Ø3.2x3, parafuso inserido por baixo",
        "FC_mount_formula":"ring_top + 1 + max(componentes inferiores2, boss2+porca2.4+ponta0.4) =32.3",
    },indent=2,ensure_ascii=False))
    print("Comandos auxiliares:",len(commands),"referências:",len(electronics+propellers+hardware+tools))
