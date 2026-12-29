#!/usr/bin/env python3
"""Reproducible summaries and conservative plots for decoded Betaflight CSVs."""
import csv, glob, os
import numpy as np
from scipy.signal import welch, find_peaks
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSV_DIR, PLOT_DIR, META_DIR = (os.path.join(ROOT, x) for x in ("Decodificados", "Graficos", "Metadados"))
os.makedirs(PLOT_DIR, exist_ok=True)
os.makedirs(META_DIR, exist_ok=True)

def load(path):
    with open(path, newline="") as f:
        r = csv.DictReader(f, skipinitialspace=True)
        rows = list(r)
    cols = rows[0].keys()
    d = {}
    for c in cols:
        try: d[c] = np.array([float(x[c]) for x in rows])
        except (ValueError, KeyError): pass
    return rows, d

def col(d, prefix):
    return next((v for k,v in d.items() if k.startswith(prefix)), None)

def savefig(name):
    plt.tight_layout()
    plt.savefig(os.path.join(PLOT_DIR, name), dpi=180)
    plt.close()

inventory, spectra, events = [], [], []
for path in sorted(glob.glob(os.path.join(CSV_DIR, "*.csv"))):
    rows, d = load(path)
    idx = int(path[-6:-4])
    t = col(d, "time")
    if t is None or len(t)<4: continue
    sec = (t-t[0])/1e6
    dt = np.diff(t)/1e6
    fs = 1/np.median(dt)
    thr = col(d, "rcCommand[3]")
    throttle = thr if thr is not None else np.zeros(len(t))
    gyro = [col(d, f"gyroADC[{i}]") for i in range(3)]
    motors = [col(d, f"motor[{i}]") for i in range(4)]
    # Numeric output signals are those provided by the official decoder; do not infer physical units.
    armed = np.array([("IDLE" not in r.get("failsafePhase (flags)","")) for r in rows])
    inventory.append([idx, os.path.basename(path), len(t), sec[-1], fs,
                      np.mean(dt > 0.002)*100, np.min(t), np.max(t)])
    # Complete timeseries overview + throttle/gyro and PID/motors.
    fig, ax = plt.subplots(4,1,figsize=(13,9),sharex=True)
    ax[0].plot(sec, throttle, lw=.45); ax[0].set_ylabel("RC throttle")
    for i, name in enumerate(("Roll","Pitch","Yaw")):
        if gyro[i] is not None: ax[i+1].plot(sec, gyro[i], lw=.45, label="gyroADC raw"); ax[i+1].legend()
        ax[i+1].set_ylabel(name+" raw")
    ax[-1].set_xlabel("Tempo desde início do registro (s)")
    fig.suptitle(f"Registro {idx:02d} — visão temporal"); savefig(f"registro-{idx:02d}-temporal.png")
    for i, name in enumerate(("Roll","Pitch","Yaw")):
        if gyro[i] is None: continue
        f, p = welch(gyro[i]-np.mean(gyro[i]), fs=fs, nperseg=min(2048,len(t)))
        valid = (f>1)&(f<=fs/2)
        peaks, _ = find_peaks(p[valid])
        vf=f[valid]; vp=p[valid]
        peakf = vf[peaks[np.argmax(vp[peaks])]] if len(peaks) else float("nan")
        rms=float(np.sqrt(np.mean((gyro[i]-np.mean(gyro[i]))**2)))
        spectra.append([idx,name,fs,rms,peakf, float(np.max(vp)) if len(vp) else float("nan")])
        plt.figure(figsize=(9,4)); plt.semilogy(f[valid],p[valid]); plt.xlim(0,fs/2)
        plt.xlabel("Frequência (Hz)"); plt.ylabel("PSD (raw²/Hz)")
        plt.title(f"Registro {idx:02d} — {name}, Welch, fs={fs:.2f} Hz")
        savefig(f"registro-{idx:02d}-espectro-{name.lower()}.png")
        # Frequency/time plot; scipy STFT through spectrogram function.
        from scipy.signal import spectrogram
        ff, tt, S = spectrogram(gyro[i], fs=fs, nperseg=min(256,len(t)), noverlap=min(192,max(0,min(256,len(t))-1)))
        plt.figure(figsize=(10,4)); plt.pcolormesh(tt,ff,10*np.log10(S+1e-12), shading="auto")
        plt.ylim(0,fs/2); plt.xlabel("Tempo (s)"); plt.ylabel("Hz")
        plt.title(f"Registro {idx:02d} — espectrograma {name}")
        savefig(f"registro-{idx:02d}-stft-{name.lower()}.png")
        # Throttle bands represent RC command only, not applied motor thrust.
        for lo,hi,label in ((0,300,"baixo"),(300,700,"intermediario"),(700,1100,"alto"),(1100,2000,"muito-alto")):
            m=(throttle>=lo)&(throttle<hi)
            if np.sum(m)>4:
                events.append([idx,label,int(np.sum(m)),float(np.mean(throttle[m])),name,float(np.sqrt(np.mean((gyro[i][m]-np.mean(gyro[i][m]))**2)))])
    for i, prefix in enumerate(("axisP[","axisI[","axisD[","axisF[")):
        plt.figure(figsize=(12,3))
        for a,name in enumerate(("Roll","Pitch","Yaw")):
            v=col(d,f"{prefix}{a}]")
            if v is not None: plt.plot(sec,v,lw=.4,label=name)
        plt.legend(); plt.xlabel("Tempo (s)"); plt.ylabel("Valor Blackbox (raw)")
        plt.title(f"Registro {idx:02d} — termo {prefix[4:-1]}")
        savefig(f"registro-{idx:02d}-{prefix[4:-1]}.png")
    plt.figure(figsize=(12,3))
    for i,v in enumerate(motors):
        if v is not None: plt.plot(sec,v,lw=.4,label=f"Motor {i+1}")
    plt.legend(); plt.xlabel("Tempo (s)"); plt.ylabel("Comando do mixer (raw)")
    plt.title(f"Registro {idx:02d} — motores"); savefig(f"registro-{idx:02d}-motores.png")

def write_csv(name, header, data):
    with open(os.path.join(META_DIR,name),"w",newline="") as f:
        w=csv.writer(f); w.writerow(header); w.writerows(data)
write_csv("MD57-BB-001-Inventario-Registros.csv",
          ["registro","arquivo","amostras","duracao_s","fs_mediana_Hz","intervalos_maiores_2ms_pct","timestamp_inicio_us","timestamp_fim_us"],inventory)
write_csv("MD57-BB-001-Analise-Espectral.csv",
          ["registro","eixo","fs_Hz","gyro_rms_raw","frequencia_pico_welch_Hz","PSD_pico_raw2_Hz"],spectra)
write_csv("MD57-BB-001-Eventos-Oscilacao.csv",
          ["registro","faixa_rc_throttle","amostras","rc_throttle_medio","eixo","gyro_rms_raw"],events)
