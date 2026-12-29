"""Prepare manifesto antes do commit; entregue somente com árvore Git limpa."""
from pathlib import Path
import datetime
import hashlib
import json
import shutil
import subprocess
import sys
import tarfile
import tempfile

S=Path(__file__).resolve().parents[1]
SHARE=Path("~/Minidrone57-Windows")
DEST=SHARE/"Chassis V2/CAD/V2D"/S.name
RTK="~/.local/bin/rtk"


def sha(path):
    h=hashlib.sha256()
    with path.open("rb") as f:
        for data in iter(lambda:f.read(1024*1024),b""):
            h.update(data)
    return h.hexdigest()


def files(git=False):
    return sorted(p for p in S.rglob("*") if p.is_file()
                  and "__pycache__" not in p.parts and not p.name.endswith(".lock")
                  and (git or ".git" not in p.relative_to(S).parts))


def copy(src,dest):
    dest.parent.mkdir(parents=True,exist_ok=True)
    # Escrita exclusiva para não substituir arquivos existentes.
    with src.open("rb") as r,dest.open("xb") as w:
        shutil.copyfileobj(r,w)
    assert sha(src)==sha(dest),dest


if __name__=="__main__":
    if sys.argv[1:]==["prepare"]:
        allfiles=[p for p in files() if p!=S/"Manifestos/SHA256SUMS.txt"]
        (S/"Manifestos/SHA256SUMS.txt").write_text("".join(
            f"{sha(p)}  {p.relative_to(S).as_posix()}\n" for p in allfiles))
        print("Manifesto",len(allfiles),"arquivos;",
              sum(p.stat().st_size for p in allfiles),"bytes")
        raise SystemExit()
    assert sys.argv[1:]==["release"]
    assert SHARE.is_mount(),"Compartilhamento não montado"
    status=subprocess.check_output([RTK,"git","status","--porcelain"],cwd=S,text=True)
    # RTK pode resumir a saída vazia de status; conferir também a forma não filtrada.
    assert not subprocess.check_output(["git","status","--porcelain"],cwd=S,text=True).strip()
    commit=subprocess.check_output(["git","rev-parse","HEAD"],cwd=S,text=True).strip()
    items=files(git=True)
    DEST.mkdir(parents=True,exist_ok=False)
    for src in items:
        copy(src,DEST/src.relative_to(S))
    quick=[
        S/"Native/MD57_V2D_T60_M72.sc",
        S/"STEP/MD57_V2D_T60_M72.step",
        S/"STL/MD57_V2D_T60_M72.stl",
        S/"Drawings/MD57_V2D_T60_M72.pdf",
        S/"Renders/MD57_V2D_T60_M72_vistas.png",
        S/"Reports/MD57-CAD-003_resultado.md",
    ]
    aliases=[]
    for src in quick:
        target=SHARE/"Chassis V2"/src.name
        copy(src,target)
        aliases.append({"path":str(target),"sha256":sha(target)})
    recovery=SHARE/"Disaster-Recovery"
    recovery.mkdir(exist_ok=True)
    archive=recovery/f"MD57-CAD-003_V2D_{S.name}.tar.gz"
    with tarfile.open(archive,"x:gz") as tar:
        for src in items:
            tar.add(src,arcname=S.name+"/"+src.relative_to(S).as_posix(),recursive=False)
    archive_sha=sha(archive)
    archive.with_name(archive.name+".sha256").write_text(f"{archive_sha}  {archive.name}\n")
    restore=Path(tempfile.mkdtemp(prefix="MD57-V2D_restore_",dir="/tmp/opencode"))
    with tarfile.open(archive,"r:gz") as tar:
        tar.extractall(restore,filter="data")
    for src in items:
        assert sha(src)==sha(restore/S.name/src.relative_to(S))
    fsck=subprocess.run([RTK,"git","fsck","--full"],cwd=restore/S.name,
                        capture_output=True,text=True)
    assert fsck.returncode==0,fsck.stdout+fsck.stderr
    assert commit==subprocess.check_output(
        ["git","rev-parse","HEAD"],cwd=restore/S.name,text=True).strip()
    assert sha(archive)==archive_sha
    evidence={"classification":"PROJETO PRELIMINAR — inspeção humana apenas",
              "primary_native":str(SHARE/"Chassis V2/MD57_V2D_T60_M72.sc"),
              "delivered_session":str(DEST),"files_checked_including_Git":len(items),
              "all_delivery_hashes_match":True,"quick_access_files":aliases,
              "commit":commit,"backup":str(archive),"backup_sha256":archive_sha,
              "restore_directory":str(restore),"restore_all_hashes_match":True,
              "git_fsck_exit":fsck.returncode,"printer_upload":False,"printing_started":False}
    proof=SHARE/"Chassis V2"/f"MD57-CAD-003_entrega_{S.name}.json"
    with proof.open("x",encoding="utf-8") as f:
        json.dump(evidence,f,indent=2,ensure_ascii=False)
    print(json.dumps(evidence,indent=2,ensure_ascii=False))
