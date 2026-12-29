import datetime
import json
import os
from pathlib import Path
import resource
import shlex
import signal
import subprocess
import sys
import time

S = Path(__file__).resolve().parents[1]
piece = sys.argv[1]
assert piece in ("Motores", "FC")
exe = "~/bin/creality-print"
out = S/piece
cmd = [exe, "--cli", "--slice", "0",
       "--load-settings", f"{S}/Perfis/Machine.json;{S}/Perfis/Minidrone57.json",
       "--load-filaments", f"{S}/Perfis/Minidrone57_ABS_filamento.json",
       "--need-gcode-file", "--need-business-report", "--outputdir", str(out),
       "--debug", "4", "--logfile", str(S/f"Logs/{piece}_debug.log"),
       "--datadir", str(S/"Logs/cli-datadir"),
       str(S/f"Entrada/MD57_Calibracao_{piece}.stl")]
(S/"Logs/cli-datadir").mkdir(exist_ok=True)
(S/f"Logs/{piece}_comando.sh").write_text("#!/bin/sh\n"+shlex.join(cmd)+"\n")
start = time.monotonic()
started = datetime.datetime.now().astimezone().isoformat()
timedout = False
with (S/f"Logs/{piece}_console.log").open("wb") as log:
    proc = subprocess.Popen(cmd, cwd=S, stdout=log, stderr=subprocess.STDOUT,
                            start_new_session=True)
    try:
        code = proc.wait(timeout=900)
    except subprocess.TimeoutExpired:
        timedout = True
        os.killpg(proc.pid, signal.SIGTERM)
        try:
            proc.wait(timeout=15)
        except subprocess.TimeoutExpired:
            os.killpg(proc.pid, signal.SIGKILL)
            proc.wait()
        code = 124
usage = resource.getrusage(resource.RUSAGE_CHILDREN)
record = {"command": cmd, "command_shell": shlex.join(cmd),
          "started": started, "exit_code": code, "timeout": timedout,
          "timeout_seconds": 900, "duration_seconds": time.monotonic()-start,
          "user_cpu_seconds": usage.ru_utime, "system_cpu_seconds": usage.ru_stime,
          "max_rss_kib": usage.ru_maxrss, "major_page_faults": usage.ru_majflt,
          "voluntary_context_switches": usage.ru_nvcsw,
          "output_files": [{"path": str(p.relative_to(S)), "bytes": p.stat().st_size}
                           for p in sorted(out.rglob("*")) if p.is_file()]}
(S/f"Logs/{piece}_execucao.json").write_text(json.dumps(record, indent=2))
print(json.dumps(record, indent=2))
print("Últimas linhas da saída:")
print("\n".join((S/f"Logs/{piece}_console.log").read_text(errors="replace").splitlines()[-30:]))
sys.exit(0 if code == 0 else 1)
