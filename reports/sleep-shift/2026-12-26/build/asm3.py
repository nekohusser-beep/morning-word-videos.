"""Natural-pace assembler with several chunks per line (Dec 26 2026, from direct-voice/assemble_natural.py). No time-stretch.
asm3.py WORKDIR LINES.json TAKES_DIR [override.json]; LINES = [{i,sec,screen,text,ids:[chunk ids]}]"""
import json,sys,re,os,difflib,numpy as np,soundfile as sf,librosa
W,LN,TD=sys.argv[1:4]; OV=json.load(open(sys.argv[4])) if len(sys.argv)>4 and os.path.exists(sys.argv[4]) else {}
CH={c['id']:c for c in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'ny_chunks.json')))}
sr=24000; IN,GL,GS,GC=.30,float(os.environ.get("GL",.32)),float(os.environ.get("GS",.50)),float(os.environ.get("GC",.22))
N=lambda t:[x for x in (re.sub(r"[^a-z0-9']","",y) for y in t.lower().replace("’","'").replace("labour","labor").replace("-"," ").split()) if x]
def tight(a,Wd):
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
    for p in np.where(np.diff(keep.astype(int))==-1)[0]:
        x=int(cum[p+1]*sr); out[max(0,x-f):x]*=np.linspace(1,0,min(f,x)); out[x:x+f]*=np.linspace(0,1,len(out[x:x+f]))
    g=lambda t:float(cum[min(len(a),max(0,int(t*sr)))])
    return out,[dict(w=w['w'],t0=g(w['t0']),t1=g(w['t1'])) for w in Wd]
def load(id,t):
    m=json.load(open(f'{TD}/{id}_t{t}.json')); a,_=sf.read(f'{TD}/{id}_t{t}.wav',dtype='float32'); w=m['words']
    e1=min(len(a),int((w[-1]['t1']+.3)*sr)); ix=np.where(np.abs(a[:e1])>.006)[0]; s=max(0,ix[0]-1200); e=min(e1,ix[-1]+1600)
    a,w=tight(a[s:e].copy(),[dict(w=x['w'],t0=x['t0']-s/sr,t1=x['t1']-s/sr) for x in w]); return a,w,m
def score(cid,t):
    a,w,m=load(cid,t); R=N(CH[cid]['text']); H=N(' '.join(x['w'] for x in w)); r=difflib.SequenceMatcher(None,R,H,autojunk=False).ratio()
    f,v,_=librosa.pyin(librosa.resample(a,orig_sr=sr,target_sr=16000),fmin=60,fmax=350,sr=16000,frame_length=1024,hop_length=320)
    p=f[~np.isnan(f)]; mos=m.get('mos',4.2)
    if len(p)<10: return dict(t=t,ok=False,r=0,mos=mos,s=99)
    sp=float(12*np.log2(np.percentile(p,90)/np.percentile(p,10))); wps=len(R)/(len(a)/sr)
    s=.8*abs(wps-3.1)+abs(np.median(p)-97)/40-min(sp,9)/12+(0 if r>=.985 else 5)+(0 if mos>=4.0 else 4)+max(0,4.3-mos)
    return dict(t=t,ok=r>=.985 and mos>=4.0,r=round(r,3),mos=round(mos,2),wps=round(wps,2),spread=round(sp,1),hz=round(float(np.median(p))),s=round(s,3))
L=json.load(open(LN)); out=[]; t=0.; TL=[]; tot=0; low=[]
for i,l in enumerate(L):
    if i: g=GS if L[i-1]['sec']!=l['sec'] else GL; out.append(np.zeros(int(g*sr),np.float32)); t+=int(g*sr)/sr
    A=[];WW=[];lt=0.
    for ci,cid in enumerate(l['ids']):
        C=sorted((score(cid,k) for k in range(8) if os.path.exists(f"{TD}/{cid}_t{k}.json")),key=lambda c:c['s'])
        b=next((c for c in C if c['t']==OV[cid]),C[0]) if cid in OV else C[0]
        if not b['ok']: low.append((cid,b))
        print(cid,b,'| others',[(c['t'],c['r'],c['mos']) for c in C[1:4]],flush=True)
        a,w,_=load(cid,b['t']); a=a*(.09/np.sqrt(np.mean(a[np.abs(a)>.01]**2))); f=int(.01*sr); a[:f]*=np.linspace(0,1,f); a[-4*f:]*=np.linspace(1,0,4*f)
        if ci: A.append(np.zeros(int(GC*sr),np.float32)); lt+=int(GC*sr)/sr
        WW+=[dict(w=x['w'],t0=x['t0']+lt,t1=x['t1']+lt) for x in w]; A.append(a); lt+=len(a)/sr
    a=np.concatenate(A); w=WW
    S=[]
    for part in re.split(r'(".*?")',l['text']):
        if not part.strip(): continue
        if part.strip()[0]=='"' and part.count('"')==2: S.append(dict(text=part.strip(),quote=True))
        else: S+=[dict(text=x.strip(),quote=part.count('"')==1) for x in re.findall(r'[^.?!]+[.?!"]*',part) if x.strip()]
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
print('TOTAL %.1f s, %d words, %.0f words a minute'%(t,tot,60*tot/t)); print('LOW',low)
