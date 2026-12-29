import json,glob,sys,numpy as np,soundfile as sf,scipy.signal as ss
def flat(a,sr):
    f_,t,Z=ss.stft(a,sr,nperseg=1024);P=np.abs(Z)**2+1e-12;b=(f_>300)&(f_<4000);e=P[b].sum(0);v=e>np.percentile(e,60)
    return float(np.mean(np.exp(np.mean(np.log(P[b][:,v]),0))/np.mean(P[b][:,v],0)))
out={}
for cid in sys.argv[1:]:
    r=[]
    for j in sorted(glob.glob(f'takes/{cid}_t*.json')):
        m=json.load(open(j));a,sr=sf.read(j[:-5]+'.wav',dtype='float32');t=int(j[-6])
        r.append((round(flat(a,sr),4),t,round(m['ratio'],3),round(m['mos'],2)))
    print(cid,sorted(r))
