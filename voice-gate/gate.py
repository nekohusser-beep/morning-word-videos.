"""Voice gate: catches the robotic / airy narrator sound before anything is built or shown to Neko.
Usage: python3 gate.py OUT.json FILE [FILE ...]   (wav, mp3, mp4; video files are read for their audio)
Per file: UTMOS22 naturalness (SpeechMOS) on 10 s windows of speech, plus HNR and spectral flatness.
FAIL if any window < WIN_MIN or the mean < MEAN_MIN or flatness > FLAT_MAX (see README for the numbers behind them).
Exit code 1 when any file fails, so a workflow step that runs it stops the build."""
import sys,json,os,subprocess,tempfile,numpy as np,soundfile as sf,torch,librosa,parselmouth,scipy.signal as ss
WIN_MIN=float(os.environ.get('GATE_WIN_MIN',3.8));MEAN_MIN=float(os.environ.get('GATE_MEAN_MIN',4.0));FLAT_MAX=float(os.environ.get('GATE_FLAT_MAX',0.054))
import shutil
FFMPEG=shutil.which('ffmpeg')
if not FFMPEG:
    import imageio_ffmpeg;FFMPEG=imageio_ffmpeg.get_ffmpeg_exe()
pred=torch.hub.load("tarepan/SpeechMOS:v1.2.0","utmos22_strong",trust_repo=True,skip_validation=True)
def load(f):
    if not f.endswith('.wav'):
        t=tempfile.mktemp(suffix='.wav');subprocess.run([FFMPEG,'-nostdin','-v','error','-y','-i',f,'-ac','1','-ar','24000',t],check=True);f=t
    a,sr=sf.read(f,dtype='float32');return (a if a.ndim==1 else a.mean(1)),sr
def mos(a16): return float(pred(torch.from_numpy(a16.astype(np.float32)).unsqueeze(0),16000).item())
def check(f):
    a,sr=load(f);a16=librosa.resample(a,orig_sr=sr,target_sr=16000)
    W,H=160000,80000;fr=320;rms=np.array([np.sqrt(np.mean(a16[i:i+fr]**2)) for i in range(0,len(a16)-fr,fr)]);thr=np.percentile(rms,90)*0.1
    wins=[]
    for s in range(0,max(1,len(a16)-W//2),H):
        seg=a16[s:s+W]
        if len(seg)<16000*3: continue
        r=rms[s//fr:(s+len(seg))//fr]
        if (r>thr).mean()<0.45: continue
        wins.append((round(s/16000,1),round(mos(seg),3)))
    if not wins: wins=[(0.0,round(mos(a16),3))]
    snd=parselmouth.Sound(a.astype(np.float64),sr);h=snd.to_harmonicity_cc(time_step=.01,minimum_pitch=75).values;h=h[h>-100]
    f_,t,Z=ss.stft(a,sr,nperseg=1024);P=np.abs(Z)**2+1e-12;b=(f_>300)&(f_<4000);e=P[b].sum(0);v=e>np.percentile(e,60)
    flat=float(np.mean(np.exp(np.mean(np.log(P[b][:,v]),0))/np.mean(P[b][:,v],0)))
    ms=[m for _,m in wins];res=dict(file=f,mos_mean=round(float(np.mean(ms)),3),mos_min=min(ms),worst_at_s=min(wins,key=lambda w:w[1])[0],hnr=round(float(h.mean()),2),flat=round(flat,4),windows=wins)
    why=[]
    if res['mos_min']<WIN_MIN: why.append(f"window {res['worst_at_s']}s scores {res['mos_min']} (< {WIN_MIN})")
    if res['mos_mean']<MEAN_MIN: why.append(f"mean {res['mos_mean']} (< {MEAN_MIN})")
    if flat>FLAT_MAX: why.append(f"flatness {res['flat']} (> {FLAT_MAX}, airy/robotic)")
    res['pass']=not why;res['why']=why;return res
if __name__=='__main__':
    out=sys.argv[1];R=[check(f) for f in sys.argv[2:]]
    json.dump(R,open(out,'w'),indent=1)
    for r in R: print(('PASS' if r['pass'] else 'FAIL'),os.path.basename(r['file']),'mean',r['mos_mean'],'min',r['mos_min'],'hnr',r['hnr'],'flat',r['flat'],'; '.join(r['why']))
    sys.exit(0 if all(r['pass'] for r in R) else 1)
