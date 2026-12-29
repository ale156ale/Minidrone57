#!/usr/bin/env python3
"""BB-002: sampling audit, power segmentation and gap-preserving spectra."""
import csv, glob, os
import numpy as np
from scipy.signal import welch, find_peaks, spectrogram, coherence
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "Decodificados")
PLOTS = os.path.join(ROOT, "Graficos")
SERIES = os.path.join(ROOT, "Series")
META = os.path.join(ROOT, "Metadados")
for p in (PLOTS, SERIES, META): os.makedirs(p, exist_ok=True)
BANDS = [(1,20),(20,60),(60,100),(100,200),(200,280),(280,350),(350,450)]
AXES = ("Roll","Pitch","Yaw")

def load(path):
    with open(path, newline="") as f: rows=list(csv.DictReader(f,skipinitialspace=True))
    d={}
    for k in rows[0]:
        try: d[k]=np.array([float(r[k]) for r in rows])
        except (ValueError,TypeError): pass
    return rows,d
def get(d,k): return d.get(k)
def save(name):
    plt.tight_layout()
    plt.savefig(os.path.join(PLOTS,name),dpi=180)
    plt.close()
def runs(mask):
    x=np.flatnonzero(mask)
    if not len(x): return []
    return [a for a in np.split(x,np.where(np.diff(x)>1)[0]+1) if len(a)]
def write(name,head,rows):
    with open(os.path.join(META,name),"w",newline="") as f:
        w=csv.writer(f);w.writerow(head);w.writerows(rows)

integrity=[]; power_events=[]; psd_rows=[]; diag=[]; event_rows=[]
all05=None
for path in sorted(glob.glob(os.path.join(SRC,"*.csv"))):
    rows,d=load(path); log=int(path[-6:-4])
    t=d["time (us)"]; loop=d["loopIteration"].astype(np.int64)
    dt=np.diff(t)/1000.0; di=np.diff(loop)
    fs=1e6/np.median(np.diff(t))
    # Decoder headers establish P interval 4; each normal sample advances four PID iterations.
    expected=max(1,int(round((t[-1]-t[0])/np.median(np.diff(t))))+1)
    gaps=dt>1.5*np.median(dt)
    step_gaps=di>4
    integrity.append([log,len(t),expected,len(t)/expected,fs,
      *[np.percentile(dt,p) for p in (50,95,99,99.9)],np.max(dt),
      int(np.sum(gaps)),int(np.sum(di>4)),max(0,expected-len(t))])
    rc=d["rcCommand[3]"]; sp=d["setpoint[3]"]
    motors=np.column_stack([d[f"motor[{i}]"] for i in range(4)])
    mm=motors.mean(axis=1); mn=motors.min(axis=1); mx=motors.max(axis=1)
    high_threshold=float(np.percentile(mm[mm>1100],90)) if np.any(mm>1100) else 1500.
    if log==5: all05=(rows,d,t,loop,dt,fs,rc,sp,motors,mm,mn,mx)
    # Derive state from mixer commands and dynamics, never call it thrust/altitude.
    # Smooth mixer commands over 100 ms before classifying phases; raw 1 ms
    # mixer corrections must not create thousands of fictitious transitions.
    smooth_n=max(3,int(round(fs*.1)))
    smooth_mm=np.convolve(mm,np.ones(smooth_n)/smooth_n,mode="same")
    der=np.gradient(smooth_mm,t/1e6)
    state=np.full(len(t),"potencia_intermediaria",object)
    state[smooth_mm<=1020]="motores_parados"
    state[(smooth_mm>1020)&(der>80)]="aumento_potencia"
    state[(smooth_mm>=high_threshold)&(der<=80)]="potencia_elevada_sustentada"
    state[(smooth_mm>1020)&(smooth_mm<high_threshold)&(der<=80)]="potencia_intermediaria"
    state[(smooth_mm>1020)&(der< -80)]="reducao_potencia"
    segments=[]
    changes=np.r_[0,np.flatnonzero(state[1:]!=state[:-1])+1,len(state)]
    for a,b in zip(changes[:-1],changes[1:]):
        segments.append([a,b,state[a]])
    # Absorb phases shorter than 150 ms into a neighboring phase (denoise transitions).
    for k in range(1,len(segments)-1):
        if segments[k][1]-segments[k][0]<int(fs*.15):
            segments[k][2]=segments[k-1][2]
    for a,b,label in segments:
            inds=np.arange(a,b)
            if len(inds)<int(fs*.2): continue
            a,b=inds[0],inds[-1]
            power_events.append([log,label,round((t[a]-t[0])/1e6,4),round((t[b]-t[0])/1e6,4),
               round((t[b]-t[a])/1e6,4),len(inds),float(rc[inds].mean()),float(sp[inds].mean()),
               float(mm[inds].mean()),float(mn[inds].min()),float(mx[inds].max())])
    # Chronology plot with all command channels and mixer average, without implying physical thrust.
    sec=(t-t[0])/1e6
    fig,ax=plt.subplots(3,1,figsize=(14,8),sharex=True)
    ax[0].plot(sec,rc,label="rcCommand[3]");ax[0].plot(sec,sp,label="setpoint[3]");ax[0].legend();ax[0].set_ylabel("comando")
    ax[1].plot(sec,mm,label="média motor");ax[1].plot(sec,mn,label="mínimo");ax[1].plot(sec,mx,label="máximo");ax[1].legend();ax[1].set_ylabel("comando mixer")
    ax[2].plot(sec,d["vbatLatest (V)"]);ax[2].set_ylabel("V (escala FC)");ax[2].set_xlabel("Tempo relativo (s)")
    fig.suptitle(f"Registro {log:02d}: sinais de comando e tensão");save(f"BB002-registro-{log:02d}-temporal.png")

    gyro=[d[f"gyroADC[{i}]"] for i in range(3)]
    # Only analyze contiguous spans; interpolate jitter to uniform sample spacing inside each span.
    meddt=np.median(np.diff(t))
    good=np.r_[True,np.diff(t)<=1.5*meddt]
    spans=[]
    st=0
    for i in range(1,len(t)):
        if not good[i]:
            if i-st>=128: spans.append(np.arange(st,i))
            st=i
    if len(t)-st>=128: spans.append(np.arange(st,len(t)))
    # Short window PSDs assigned using mean mixer command for each window.
    win=max(128,int(round(fs*2))); hop=max(64,win//2)
    for inds in spans:
      for start in range(inds[0],inds[-1]-win+2,hop):
        ix=np.arange(start,start+win)
        tm=(t[ix]-t[ix[0]])/1e6
        tu=np.arange(win)/fs
        mot=mm[ix]; pwr=float(np.mean(mot))
        bandlabel=("parado" if pwr<=1020 else "baixo" if pwr<1350 else "intermediario" if pwr<high_threshold else "elevado")
        for axis,g in zip(AXES,gyro):
          y=np.interp(tu,tm,g[ix])
          f,p=welch(y-np.mean(y),fs=fs,nperseg=min(512,len(y)))
          total=np.trapezoid(p[(f>=1)&(f<=450)],f[(f>=1)&(f<=450)])
          for lo,hi in BANDS:
            m=(f>=lo)&(f<hi)
            energy=float(np.trapezoid(p[m],f[m])) if np.sum(m)>1 else 0.
            peaks,_=find_peaks(p[m]) if np.sum(m)>2 else ([],{})
            ff=f[m];pp=p[m]
            peak=float(ff[peaks[np.argmax(pp[peaks])]]) if len(peaks) else (float(ff[np.argmax(pp)]) if len(pp) else float("nan"))
            psd_rows.append([log,bandlabel,pwr,axis,lo,hi,energy,total,energy/total if total else 0,peak])
    # Full-time spectrogram separately within contiguous spans: gaps remain blank, never interpolated over.
    for axis,g in zip(AXES,gyro):
      fig,ax=plt.subplots(figsize=(14,4))
      for inds in spans:
        tt=(t[inds]-t[0])/1e6
        f,ts,S=spectrogram(g[inds],fs=fs,nperseg=256,noverlap=192)
        ax.pcolormesh(tt[0]+ts,f,10*np.log10(S+1e-12),shading="auto",vmin=-20,vmax=50)
      ax.set_ylim(0,450);ax.set_xlabel("Tempo relativo (s)");ax.set_ylabel("Hz");ax.set_title(f"Registro {log:02d} {axis}: STFT sem preencher lacunas")
      save(f"BB002-registro-{log:02d}-stft-{axis.lower()}.png")

# Top 10 record-05 candidate acceleration windows, ranked by gyro RMS during rising motor-command windows.
rows,d,t,loop,dt,fs,rc,sp,motors,mm,mn,mx=all05
sec=(t-t[0])/1e6; der=np.gradient(mm,sec)
gyro=[d[f"gyroADC[{i}]"] for i in range(3)]
missing=np.full(len(t),np.nan)
setpoints=[d.get(f"setpoint[{i}]",missing) for i in range(3)]
pidp=[d.get(f"axisP[{i}]",missing) for i in range(3)]
pidd=[d.get(f"axisD[{i}]",missing) for i in range(3)]
vbat=d["vbatLatest (V)"]
win=max(64,int(fs*1.0)); hop=max(16,int(fs*.25)); candidates=[]
for a in range(0,len(t)-win,hop):
    ix=np.arange(a,a+win)
    # Avoid startup artifacts: select elevated commanded-power windows in the
    # long log; these are candidates for review, not proof of uncommanded oscillation.
    if sec[ix[0]]<15 or np.mean(mm[ix])<1400 or np.mean(rc[ix])<1350: continue
    rms=[float(np.std(gyro[i][ix])) for i in range(3)]
    pilot=np.sqrt(np.mean(d["rcCommand[0]"][ix]**2+d["rcCommand[1]"][ix]**2))
    candidates.append((float(np.linalg.norm(rms)/(1+pilot/100)),a,ix))
candidates.sort(reverse=True)
selected=[]
for score,a,ix in candidates:
    if all(abs(a-x[1])>win for x in selected): selected.append((score,a,ix))
    if len(selected)==10:break
for j,(score,a,ix) in enumerate(selected,1):
    dur=(t[ix[-1]]-t[ix[0]])/1e6
    rmsg=[float(np.std(gyro[i][ix])) for i in range(3)]
    rmse=[float(np.sqrt(np.mean((setpoints[i][ix]-gyro[i][ix])**2))) for i in range(3)]
    rmsp=[float(np.sqrt(np.mean(pidp[i][ix]**2))) for i in range(3)]
    rmsd=[float(np.sqrt(np.mean(pidd[i][ix]**2))) for i in range(3)]
    motor_range=float(np.mean(np.max(motors[ix],axis=1)-np.min(motors[ix],axis=1)))
    # Window PSD peaks; output is descriptive, not causal.
    peaks=[]
    for g in gyro:
        f,p=welch(g[ix]-np.mean(g[ix]),fs=fs,nperseg=min(512,len(ix)))
        m=(f>=20)&(f<=450); peaks.append(float(f[m][np.argmax(p[m])]))
    coh_motor=[]; corr_p=[]; corr_d=[]; corr_gm=[]; corr_em=[]; pilot_rms=[]
    for i in range(3):
        err=setpoints[i][ix]-gyro[i][ix]
        pilot=d.get(f"rcCommand[{i}]",missing)[ix]
        pilot_rms.append(float(np.sqrt(np.mean(pilot**2))))
        corr_p.append(float(np.corrcoef(err,pidp[i][ix])[0,1]) if np.nanstd(pidp[i][ix])>0 else float("nan"))
        corr_d.append(float(np.corrcoef(err,pidd[i][ix])[0,1]) if np.nanstd(pidd[i][ix])>0 else float("nan"))
        corr_gm.append(float(np.corrcoef(gyro[i][ix],mm[ix])[0,1]))
        corr_em.append(float(np.corrcoef(err,mm[ix])[0,1]))
        fcoh,cv=coherence(gyro[i][ix],mm[ix],fs=fs,nperseg=min(256,len(ix)))
        sel=(fcoh>=20)&(fcoh<=450)
        coh_motor.append(float(np.max(cv[sel])) if np.any(sel) else float("nan"))
    vmin=float(np.min(vbat[ix]))
    event_rows.append([j,sec[ix[0]],sec[ix[-1]],dur,float(np.mean(rc[ix])),float(np.max(rc[ix])),
       float(np.mean(sp[ix]),),float(np.mean(mm[ix])),*rmsg,*rmse,*peaks,*rmsp,*rmsd,
       motor_range,vmin,float(np.mean(np.abs(np.diff(mm[ix])))),*pilot_rms,*corr_p,*corr_d,*corr_gm,*corr_em,*coh_motor])
    with open(os.path.join(SERIES,f"BB002-registro05-evento-{j:02d}.csv"),"w",newline="") as f:
      w=csv.writer(f);w.writerow(["time_s","rcCommandThrottle","setpointThrottle","motor_mean","motor_min","motor_max","gyro_roll","gyro_pitch","gyro_yaw","setpoint_roll","setpoint_pitch","setpoint_yaw","P_roll","P_pitch","P_yaw","D_roll","D_pitch","D_yaw","vbat_V"])
      for k in ix:
        w.writerow([sec[k],rc[k],sp[k],mm[k],mn[k],mx[k],*([g[k] for g in gyro]),*([setpoints[i][k] for i in range(3)]),*([pidp[i][k] for i in range(3)]),*([pidd[i][k] for i in range(3)]),vbat[k]])
    fig,ax=plt.subplots(4,1,figsize=(12,8),sharex=True)
    ax[0].plot(sec[ix],rc[ix],label="rc throttle");ax[0].plot(sec[ix],mm[ix],label="média motores");ax[0].legend()
    for i in range(3): ax[i+1].plot(sec[ix],gyro[i][ix],label=AXES[i]);ax[i+1].legend()
    ax[-1].set_xlabel("Tempo (s)");fig.suptitle(f"BB002 log05 evento {j:02d}, {sec[ix[0]]:.2f}–{sec[ix[-1]]:.2f}s")
    save(f"BB002-registro05-evento-{j:02d}.png")

write("MD57-BB-002-Integridade-Amostragem.csv",
 ["registro","amostras_recuperadas","amostras_esperadas_por_intervalo_timestamp_1_4_loop","fracao_recuperada","fs_timestamp_Hz","dt_P50_ms","dt_P95_ms","dt_P99_ms","dt_P999_ms","dt_max_ms","intervalos_dt_maior_1_5x_mediana","saltos_contador_loop_maior4_sem_lacuna_timestamp","amostras_ausentes_estimadas_pelo_timestamp"],integrity)
write("MD57-BB-002-Eventos-Potencia.csv",
 ["registro","classe_comando","inicio_s","fim_s","duracao_s","n","rcCommand3_medio","setpoint3_medio","motor_medio","motor_minimo","motor_maximo"],power_events)
write("MD57-BB-002-Espectro-por-Potencia.csv",
 ["registro","faixa_comando_motor","motor_medio","eixo","banda_Hz_inicio","banda_Hz_fim","energia_PSD_raw2","energia_total_1_450Hz","fracao_energia","pico_local_Hz"],psd_rows)
write("MD57-BB-002-Diagnostico-Oscilacoes.csv",
 ["evento","inicio_s","fim_s","duracao_s","rcCommand_medio","rcCommand_max","setpoint_throttle_medio","motor_medio","gyroRMS_roll","gyroRMS_pitch","gyroRMS_yaw","erroRMS_roll","erroRMS_pitch","erroRMS_yaw","pico_roll_20_450Hz","pico_pitch_20_450Hz","pico_yaw_20_450Hz","P_RMS_roll","P_RMS_pitch","P_RMS_yaw","D_RMS_roll","D_RMS_pitch","D_RMS_yaw","amplitude_media_motores","tensao_min_V","delta_motor_abs_medio","RC_RMS_roll","RC_RMS_pitch","RC_RMS_yaw","corr_erro_P_roll","corr_erro_P_pitch","corr_erro_P_yaw","corr_erro_D_roll","corr_erro_D_pitch","corr_erro_D_yaw","corr_gyro_motor_roll","corr_gyro_motor_pitch","corr_gyro_motor_yaw","corr_erro_motor_roll","corr_erro_motor_pitch","corr_erro_motor_yaw","coerencia_gyro_motor_roll_max","coerencia_gyro_motor_pitch_max","coerencia_gyro_motor_yaw_max"],event_rows)

# Peak frequency versus mean mixer command; local peak in the two diagnostic bands.
fig,ax=plt.subplots(1,3,figsize=(15,4),sharey=True)
for a,axis in zip(ax,AXES):
    for lo,hi in ((60,100),(280,350)):
        sel=[r for r in psd_rows if r[0]==5 and r[3]==axis and r[4]==lo and r[5]==hi]
        if sel:
            a.scatter([r[2] for r in sel],[r[9] for r in sel],s=9,alpha=.35,label=f"{lo}–{hi} Hz")
    a.set_title(axis);a.set_xlabel("Comando médio dos motores (raw)");a.grid(True,alpha=.2);a.legend()
ax[0].set_ylabel("Pico local (Hz)")
fig.suptitle("Registro 05: frequência de pico versus comando mixer")
save("BB002-registro05-frequencia-versus-potencia.png")

fig,ax=plt.subplots(1,3,figsize=(15,4),sharey=True)
for a,axis in zip(ax,AXES):
    for lo,hi in ((60,100),(280,350)):
        sel=[r for r in psd_rows if r[0]==5 and r[3]==axis and r[4]==lo and r[5]==hi]
        if sel: a.scatter([r[2] for r in sel],[r[8] for r in sel],s=9,alpha=.35,label=f"{lo}–{hi} Hz")
    a.set_title(axis);a.set_xlabel("Comando médio dos motores (raw)");a.grid(True,alpha=.2);a.legend()
ax[0].set_ylabel("Fração da energia PSD 1–450 Hz")
fig.suptitle("Registro 05: energia por banda versus comando mixer")
save("BB002-registro05-energia-versus-potencia.png")
