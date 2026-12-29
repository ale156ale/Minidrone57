"""Entrega sem substituir arquivos divergentes e backup com restauração testada."""
import datetime
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tarfile
import tempfile

ROOT = Path(__file__).resolve().parents[1]
SHARE = Path("~/Minidrone57-Windows")


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def files(root, git=True):
    return sorted(p for p in root.rglob("*") if p.is_file()
                  and not p.name.endswith(".lock")
                  and "__pycache__" not in p.parts
                  and (git or ".git" not in p.relative_to(root).parts))


def copy_checked(src, dst):
    dst.parent.mkdir(parents=True, exist_ok=True)
    if dst.exists():
        if sha(src) != sha(dst):
            raise RuntimeError(f"Preservado arquivo divergente: {dst}")
    else:
        # Exclusivo: nunca substitui um arquivo criado por outro processo.
        with src.open("rb") as r, dst.open("xb") as w:
            shutil.copyfileobj(r, w)
    assert sha(src) == sha(dst), dst


if __name__ == "__main__":
    if sys.argv[1:] == ["prepare"]:
        lines = [f"{sha(p)}  {p.relative_to(ROOT).as_posix()}\n"
                 for p in files(ROOT, git=False) if p.name != "SHA256SUMS.txt"]
        (ROOT/"SHA256SUMS.txt").write_text("".join(lines), encoding="utf-8")
        print("Manifesto:", len(lines), "arquivos")
        raise SystemExit()
    if sys.argv[1:] != ["release"]:
        raise SystemExit("Use prepare antes do commit; release depois.")
    assert os.path.ismount(SHARE), "Compartilhamento não montado"
    mounts = Path("/proc/mounts").read_text().splitlines()
    mount = next(line for line in mounts if line.split()[1] == str(SHARE))
    assert mount.split()[2] == "vboxsf" and "rw" in mount.split()[3].split(",")
    assert not subprocess.check_output(
        ["git", "status", "--porcelain"], cwd=ROOT, text=True).strip(), "Git sujo"
    commit = subprocess.check_output(
        ["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()
    dest = SHARE/"CAD/Calibration"
    source_files = files(ROOT)
    for src in source_files:
        copy_checked(src, dest/src.relative_to(ROOT))
    copy_checked(ROOT/"MD57-CAD-002_resultado.md", SHARE/"MD57-CAD-002_resultado.md")
    stamp = datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    backupdir = SHARE/"Disaster-Recovery"
    backupdir.mkdir(exist_ok=True)
    archive = backupdir/f"MD57-CAD-002_{stamp}.tar.gz"
    with tarfile.open(archive, "x:gz") as tar:
        for src in source_files:
            tar.add(src, arcname="Calibration/"+src.relative_to(ROOT).as_posix(),
                    recursive=False)
    digest = sha(archive)
    archive.with_name(archive.name+".sha256").write_text(
        f"{digest}  {archive.name}\n", encoding="utf-8")
    archive.with_name(archive.name+".files.sha256").write_text(
        "".join(f"{sha(p)}  Calibration/{p.relative_to(ROOT).as_posix()}\n"
                for p in source_files), encoding="utf-8")
    restored = Path(tempfile.mkdtemp(prefix="MD57-CAD-002_restore_", dir="/tmp/opencode"))
    with tarfile.open(archive, "r:gz") as tar:
        tar.extractall(restored, filter="data")
    for src in source_files:
        assert sha(src) == sha(restored/"Calibration"/src.relative_to(ROOT)), src
    rtk = Path.home()/".local/bin/rtk"
    fsck = subprocess.run([str(rtk), "git", "fsck", "--full"],
                          cwd=restored/"Calibration", text=True, capture_output=True)
    if fsck.returncode:
        raise RuntimeError(fsck.stdout+fsck.stderr)
    restored_head = subprocess.check_output(
        ["git", "rev-parse", "HEAD"], cwd=restored/"Calibration", text=True).strip()
    assert restored_head == commit and sha(archive) == digest
    evidence = {
        "commit": commit, "repository": str(dest),
        "mount": mount, "delivered_files_including_git": len(source_files),
        "delivery_hashes_match": True, "backup": str(archive),
        "backup_sha256": digest, "restore_directory": str(restored),
        "restore_all_hashes_match": True, "restored_git_commit": restored_head,
        "git_fsck_exit_code": fsck.returncode,
        "git_fsck_output": fsck.stdout+fsck.stderr,
        "report": str(SHARE/"MD57-CAD-002_resultado.md"),
    }
    proof = SHARE/"MD57-CAD-002_entrega.json"
    with proof.open("x", encoding="utf-8") as f:
        json.dump(evidence, f, indent=2, ensure_ascii=False)
    print(json.dumps(evidence, indent=2, ensure_ascii=False))
