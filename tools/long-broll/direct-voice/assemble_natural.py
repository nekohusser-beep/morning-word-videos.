"""Natural-pace assembler (Dec 25 2026). No time-stretch. Dead air inside a take is cut to .30 s, gaps are .32 (line) / .5 (section).
asm2.py WORKDIR LINES.json TAKES_DIR [override.json]  -> WORKDIR/voice.wav + timeline.json, and prints the pace report."""
import json,sys,re,os,difflib,numpy as np,soundfile as sf,librosa
W,LN,TD=sys.argv[1:4]; OV=json.load(open(sys.argv[4])) if len(sys.argv)>4 else {}
sr=24000; IN,GL,GS=.30,.32,.50
N=lambda t:[x for x in (re.sub(r"[^a-z0-9']","",y) for y in t.lower().replace("’","'").replace("labour","labor").replace("-"," ").split()) if x]
def tight(a,W):
    h=240; e=np.sqrt(np.convolve(a**2,np.ones(480)/480,'same'))[::h]; th=.045*np.percentile(e,95); q=e<th
    keep=np.ones(len(a),bool); i=0
    while i<len(q):
        if q[i]:
            j=i
            while j<len(q) and q[j]: j+=1
            d=(j-i)*h/sr
            if d>IN and i>0 and j<len(q): c=int((d-IN)*sr); m=(i+j)//2*h; keep[max(0,m-c//2):m-c//2+c]=False
            i=j
        else: i+=1
    cum=np.concatenate([[0],np.cumsum(keep)])/sr
    out=a[keep]; f=int(.004*sr)
    for p in np.where(np.diff(keep.astype(int))==-1)[0]:   # soft joins
        x=int(cum[p+1]*sr); out[max(0,x-f):x]*=np.linspace(1,0,min(f,x)); out[x:x+f]*=np.linspace(0,1,len(out[x:x+f]))
    g=lambda t:float(cum[min(len(a),max(0,int(t*sr)))])
    return out,[dict(w=w['w'],t0=g(w['t0']),t1=g(w['t1'])) for w in W]
def load(id,t):
    m=json.load(open(f'{TD}/{id}_t{t}.json')); a,_=sf.read(f'{TD}/{id}_t{t}.wav',dtype='float32'); w=m['words']
    e1=min(len(a),int((w[-1]['t1']+.3)*sr)); ix=np.where(np.abs(a[:e1])>.006)[0]; s=max(0,ix[0]-1200); e=min(e1,ix[-1]+1600)
    a,w=tight(a[s:e].copy(),[dict(w=x['w'],t0=x['t0']-s/sr,t1=x['t1']-s/sr) for x in w]); return a,w,m
def score(l,t):
    a,w,m=load(l['id'],t); R=N(l['text']); H=N(' '.join(x['w'] for x in w)); r=difflib.SequenceMatcher(None,R,H,autojunk=False).ratio()
    f,v,_=librosa.pyin(librosa.resample(a,orig_sr=sr,target_sr=16000),fmin=60,fmax=350,sr=16000,frame_length=1024,hop_length=320)
    p=f[~np.isnan(f)]
    if len(p)<10: return dict(t=t,ok=False,r=0,wps=0,spread=0,hz=0,cfg=0,s=99)
    sp=float(12*np.log2(np.percentile(p,90)/np.percentile(p,10))); wps=len(R)/(len(a)/sr)
    rate=.8*abs(wps-3.1); return dict(t=t,ok=r>=.985,r=round(r,3),wps=round(wps,2),spread=round(sp,1),hz=round(float(np.median(p))),cfg=(m.get('ex'),m.get('cf')),s=round(rate+abs(np.median(p)-97)/40-min(sp,9)/12+(0 if r>=.985 else 5),3))
L=json.load(open(LN)); out=[]; t=0.; TL=[]; tot=0
for i,l in enumerate(L):
    l['id']=f"n{l['i']:02d}_00"; C=sorted((score(l,k) for k in range(8) if os.path.exists(f"{TD}/{l['id']}_t{k}.json")),key=lambda c:c['s'])
    b=next((c for c in C if c['t']==OV[l['id']]),C[0]) if l['id'] in OV else C[0]
    print(l['id'],b,'| others',[(c['t'],c['r'],c['wps'],c['spread'],c['hz']) for c in C[1:4]])
    if i: g=GS if L[i-1]['sec']!=l['sec'] else GL; out.append(np.zeros(int(g*sr),np.float32)); t+=int(g*sr)/sr
    a,w,_=load(l['id'],b['t']); a=a*(.09/np.sqrt(np.mean(a[np.abs(a)>.01]**2))); f=int(.01*sr); a[:f]*=np.linspace(0,1,f); a[-4*f:]*=np.linspace(1,0,4*f)
    # sentences: split outside quotes, a quote is its own piece
    S=[]
    for part in re.split(r'(".*?")',l['text']):
        if not part.strip(): continue
        if part[0]=='"': S.append(dict(text=part,quote=True))
        else: S+=[dict(text=x.strip(),quote=False) for x in re.findall(r'[^.?!]+[.?!]*',part) if x.strip()]
    RW=[(x,k) for k,s in enumerate(S) for x in N(s['text'])]; HW=[(N(x['w'])[0],x) for x in w if N(x['w'])]; own={}
    for x,y,n in difflib.SequenceMatcher(None,[q for q,_ in RW],[q for q,_ in HW],autojunk=False).get_matching_blocks():
        for z in range(n): own.setdefault(RW[x+z][1],[]).append(HW[y+z][1])
    pe=t
    for k,s in enumerate(S):
        z=own.get(k) or [w[-1]]; s['t0']=round(max(pe,t+z[0]['t0']) if k else t,3); s['t1']=round(min(t+len(a)/sr,t+z[-1]['t1']+.05),3); pe=s['t1']
    S[-1]['t1']=round(t+len(a)/sr,3); out.append(a); t+=len(a)/sr; tot+=len(N(l['text']))
    TL.append(dict(i=l['i'],sec=l['sec'],screen=l['screen'],sents=S,text=l['text'],t0=S[0]['t0'],t1=S[-1]['t1']))
out.append(np.zeros(int(1.2*sr),np.float32)); v=np.concatenate(out); v*=min(1,.95/np.abs(v).max()); os.makedirs(W,exist_ok=True)
sf.write(W+'/voice.wav',v,sr,subtype='PCM_16'); json.dump(TL,open(W+'/timeline.json','w'),indent=1,ensure_ascii=False)
print('TOTAL %.1f s, %d words, %.0f words a minute'%(t,tot,60*tot/t))
