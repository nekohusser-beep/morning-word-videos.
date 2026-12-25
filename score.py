import glob,json,re,difflib,numpy as np,soundfile as sf,parselmouth,torch,librosa,scipy.signal as ss,subprocess,os
from faster_whisper import WhisperModel
pred=torch.hub.load("tarepan/SpeechMOS:v1.2.0","utmos22_strong",trust_repo=True)
wm=WhisperModel("large-v3-turbo",compute_type="int8")
L=json.load(open("lines.json"))
N=lambda t:[x for x in (re.sub(r"[^a-z0-9']","",y) for y in t.lower().replace("-"," ").split()) if x]
def st(f):
    a,sr=sf.read(f,dtype='float32');a=a if a.ndim==1 else a.mean(1)
    a16=librosa.resample(a,orig_sr=sr,target_sr=16000)
    mos=float(pred(torch.from_numpy(a16).unsqueeze(0),16000).item())
    s=parselmouth.Sound(a.astype(np.float64),sr);h=s.to_harmonicity_cc(time_step=.01,minimum_pitch=75).values;h=h[h>-100]
    f_,t,Z=ss.stft(a,sr,nperseg=1024);P=np.abs(Z)**2+1e-12;b=(f_>300)&(f_<4000);e=P[b].sum(0);v=e>np.percentile(e,60)
    flat=float(np.mean(np.exp(np.mean(np.log(P[b][:,v]),0))/np.mean(P[b][:,v],0)))
    S=np.abs(np.fft.rfft(a));fq=np.fft.rfftfreq(len(a),1/sr)
    return dict(mos=round(mos,3),hnr=round(float(h.mean()),2),flat=round(flat,4),hi5k=round(float(S[fq>5000].sum()/S.sum()),3),sr=sr)
os.makedirs('r',exist_ok=True)
# rubberband version of current pipeline
for f in glob.glob('all/cur_*.wav'):
    subprocess.run(['ffmpeg','-v','error','-y','-i',f,'-af','rubberband=tempo=0.95:transients=mixed:formant=preserved:pitchq=quality:window=standard',f.replace('cur_','curRB_')],check=True)
res={}
for f in sorted(glob.glob('all/*.wav')):
    n=os.path.basename(f)[:-4];r=st(f)
    m=re.match(r'(.+)_(\d)_(\d)$',n)
    if m:
        txt=' '.join(x.text for x in wm.transcribe(f,language='en')[0]);r['words']=round(difflib.SequenceMatcher(None,N(L[int(m.group(2))]),N(txt)).ratio(),3)
    res[n]=r;print(n,r,flush=True)
json.dump(res,open('r/scores.json','w'),indent=1)
G={}
for n,r in res.items():
    k=re.sub(r'_\d_\d$','',n);G.setdefault(k,[]).append(r)
with open('r/summary.txt','w') as o:
    for k,v in sorted(G.items(),key=lambda x:-np.mean([r['mos'] for r in x[1]])):
        o.write(f"{k:14s} n={len(v)} MOS={np.mean([r['mos'] for r in v]):.2f} HNR={np.mean([r['hnr'] for r in v]):.2f} flat={np.mean([r['flat'] for r in v]):.4f} hi5k={np.mean([r['hi5k'] for r in v]):.3f} words={np.mean([r.get('words',1) for r in v]):.3f}\n")
print(open('r/summary.txt').read())
