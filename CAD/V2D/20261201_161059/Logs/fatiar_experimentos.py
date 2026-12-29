"""Executa os experimentos isoladamente, sem rede, GUI, --no-check ou envio."""
from pathlib import Path
import json
import math
import os
import resource
import signal
import struct
import subprocess
import sys
import time

S = Path(__file__).resolve().parents[1]


def invert(var):
    source = S/f"STL/MD57_V2D_{var}.stl"
    data = bytearray(source.read_bytes())
    n, = struct.unpack_from("<I", data, 80)
    for i in range(n):
        offset = 84+50*i
        r = list(struct.unpack_from("<12fH", data, offset))
        r[1], r[2] = -r[1], -r[2]
        for j in (3, 6, 9):
            r[j+1], r[j+2] = -r[j+1], 26.5-r[j+2]
        struct.pack_into("<12fH", data, offset, *r)
    (S/f"STL/MD57_V2D_{var}_invertido.stl").write_bytes(data)


def run(var, orientation, support):
    out = S/f"Slice/{var}_{orientation}_{support}"
    out.mkdir(exist_ok=False)
    model = S/f"STL/MD57_V2D_{var}{'_invertido' if orientation=='invertido' else ''}.stl"
    process = S/"Slice/Perfis"/("Minidrone57_suportes45.json" if support=="suporte45" else "Minidrone57.json")
    cmd = ["~/bin/creality-print", "--cli", "--slice", "0",
           "--load-settings", f"{S}/Slice/Perfis/Machine.json;{process}",
           "--load-filaments", str(S/"Slice/Perfis/Minidrone57_ABS_filamento.json"),
           "--need-gcode-file", "--need-business-report", "--outputdir", str(out),
           "--debug", "3", "--logfile", str(out/"debug.log"),
           "--datadir", str(out/"cli-datadir"), str(model)]
    (out/"cli-datadir").mkdir()
    started = time.monotonic()
    with (out/"console.log").open("wb") as f:
        p = subprocess.Popen(cmd, cwd=S, stdout=f, stderr=subprocess.STDOUT,
                             start_new_session=True)
        timedout = False
        try:
            code = p.wait(timeout=900)
        except subprocess.TimeoutExpired:
            timedout = True
            os.killpg(p.pid, signal.SIGTERM)
            try:
                p.wait(timeout=15)
            except subprocess.TimeoutExpired:
                os.killpg(p.pid, signal.SIGKILL)
                p.wait()
            code = 124
    usage = resource.getrusage(resource.RUSAGE_CHILDREN)
    result = {"variant":var,"orientation":orientation,"experiment":support,
              "command":cmd,"exit_code":code,"timeout":timedout,
              "timeout_seconds":900,"duration_s":time.monotonic()-started,
              "user_cpu_s":usage.ru_utime,"system_cpu_s":usage.ru_stime,
              "max_rss_kib":usage.ru_maxrss,
              "business_report":(out/"business-report.json").exists()}
    (out/"execucao.json").write_text(json.dumps(result,indent=2))
    print(out.name, "exit",code,"duration",round(result["duration_s"],2),
          "gcode",(out/"plate_1.gcode").exists(),flush=True)


if __name__ == "__main__":
    if len(sys.argv) == 4:
        run(*sys.argv[1:])
    else:
        for var in ("A60_M72","L60_M72","T60_M72"):
            invert(var)
        for var in ("A60_M72","L60_M72","T60_M72"):
            for orient in ("voo","invertido"):
                for support in ("sem_suporte","suporte45"):
                    subprocess.run([sys.executable,__file__,var,orient,support],check=True)
