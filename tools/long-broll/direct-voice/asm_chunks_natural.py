"""Natural-speed assembler for chunked scripts (Dec 25 2026 voice fix). NO time-stretch.
asm_chunks_natural.py DIR TAG [shorts.json]
DIR holds ny_chunks.json, {m,n,x}_tl.json, tts_out/<id>_t<k>.wav/.json (json has ratio, mos, words).
Picks per chunk the take with the right words (ratio .985+) and the best UTMOS (mos), refuses any take under MOS 4.0,
cuts dead air inside a take to .30 s, joins chunks with .30 s, lines .34 s, sections .55 s, prayer chunks .38 s.
Writes DIR/w_TAG/voice.wav + timeline.json."""
import json,sys,re,difflib,os,numpy as np,soundfile as sf
S=sys.argv[1];tag=sys.argv[2];D=S+'/tts_out';sr=24000
IN,GC,GL,GS,GP=[float(os.environ.get(k,v)) for k,v in (('ASM_IN',.30),('ASM_GC',.30),('ASM_GL',.34),('ASM_GS',.55),('ASM_GP',.38))]
ALLJ={j['id']:j for j in json.load(open(S+'/ny_chunks.json'))}
N=lambda t:[x for x in (re.sub(r"[^a-z0-9']","",y) for y in t.lower().replace("’","'").replace("-"," ").split()) if x]
OV=json.load(open(S+'/override.json')) if os.path.exists(S+'/override.json') else {}
def pick(j):
    C=[]
    for t in range(8):
        f=f"{D}/{j['id']}_t{t}"
        if os.path.exists(f+'.json'): m=json.load(open(f+'.json'));C.append((m['ratio']>=.985,m.get('mos',0),round(m['ratio'],3),t,m))
    if j['id'] in OV: C=[c for c in C if c[3]==OV[j['id']]]
    C.sort(key=lambda c:(-c[0],-c[1],-c[2]))
    if os.environ.get('ASM_PICK')=='fast':  # among takes with the right words and MOS 4.2+, the quickest one (pace gate)
        ok=[c for c in C if c[0] and c[1]>=4.2]
        if ok: C=sorted(ok,key=lambda c:c[4]['dur'])+[c for c in C if c not in ok]
    b=C[0]
    if b[1]<4.0: raise SystemExit(f"VOICE GATE: {j['id']} best take MOS {b[1]:.2f} < 4.0, re-voice it")
    if not b[0]: print('LOW WORDS',j['id'],b[2])
    return b[3],b[4]
def tight(a,W):
    h=240;e=np.sqrt(np.convolve(a**2,np.ones(480)/480,'same'))[::h];th=.045*np.percentile(e,95);q=e<th
    keep=np.ones(len(a),bool);i=0
    while i<len(q):
        if q[i]:
            j=i
            while j<len(q) and q[j]: j+=1
            d=(j-i)*h/sr
            if d>IN and i>0 and j<len(q): c=int((d-IN)*sr);m=(i+j)//2*h;keep[max(0,m-c//2):m-c//2+c]=False
            i=j
        else: i+=1
    cum=np.concatenate([[0],np.cumsum(keep)])/sr;out=a[keep];f=int(.004*sr)
    for p in np.where(np.diff(keep.astype(int))==-1)[0]:
        x=int(cum[p+1]*sr);out[max(0,x-f):x]*=np.linspace(1,0,min(f,x));out[x:x+f]*=np.linspace(0,1,len(out[x:x+f]))
    g=lambda t:float(cum[min(len(a),max(0,int(t*sr)))])
    return out,[dict(w=w['w'],t0=g(w['t0']),t1=g(w['t1'])) for w in W]
if len(sys.argv)>3: LN=json.load(open(sys.argv[3]))[tag];GS=float(os.environ.get('ASM_GS',GL));GP=float(os.environ.get('ASM_GP',GC))  # Shorts: every line is its own section, keep it tight
else:
    T=json.load(open(f'{S}/{tag}_tl.json'));LN=[dict(sec=l['sec'],screen=l['screen'],ids=[i for i,j in ALLJ.items() if i[0]==tag and j['li']==l['i']]) for l in T]
TL={t:json.load(open(f'{S}/{t}_tl.json')) for t in 'mnx' if os.path.exists(f'{S}/{t}_tl.json')}
out=[];t=0.0;NT=[];mos=[]
def pad(s):
    global t
    out.append(np.zeros(int(s*sr),np.float32));t+=int(s*sr)/sr
for li,l in enumerate(LN):
    if li: pad(GS if LN[li-1]['sec']!=l['sec'] else GL)
    L={'i':li,'sec':l['sec'],'screen':l['screen'],'sents':[]}
    for ci,cid in enumerate(l['ids']):
        j=ALLJ[cid];src=TL[cid[0]][j['li']]['sents']
        if ci: pad(GP if ('PRAY' in l['screen'] or 'SAY IT' in l['screen']) else GC)
        tk,m=pick(j);mos.append(m.get('mos',0));a,q=sf.read(f"{D}/{cid}_t{tk}.wav",dtype='float32');assert q==sr;W=m['words']
        e1=min(len(a),int((W[-1]['t1']+.3)*sr));i0=np.where(np.abs(a[:e1])>.006)[0];s0=max(0,i0[0]-1200);e=min(e1,i0[-1]+1600)
        a,W=tight(a[s0:e].copy(),[dict(w=x['w'],t0=x['t0']-s0/sr,t1=x['t1']-s0/sr) for x in W])
        r=np.sqrt(np.mean(a[np.abs(a)>.01]**2));a=a*(.09/r);f=int(.01*sr);a[:f]*=np.linspace(0,1,f);a[-4*f:]*=np.linspace(1,0,4*f)
        ss=[{'text':src[k]['text'],'quote':src[k]['quote']} for k in j['si']]
        RW=[(w,x) for x,s in enumerate(ss) for w in N(s['text'])];HW=[(N(w['w'])[0],w) for w in W if N(w['w'])];own={}
        for x,y,n in difflib.SequenceMatcher(None,[w for w,_ in RW],[w for w,_ in HW],autojunk=False).get_matching_blocks():
            for z in range(n): own.setdefault(RW[x+z][1],[]).append(HW[y+z][1])
        pe=t
        for x,s in enumerate(ss):
            w=own.get(x) or [W[-1]];s['t0']=round(max(pe,t+w[0]['t0']) if x else t,3);s['t1']=round(min(t+len(a)/sr,t+w[-1]['t1']+.05),3);pe=s['t1']
        ss[-1]['t1']=round(t+len(a)/sr,3);L['sents']+=ss;out.append(a);t+=len(a)/sr
    L['text']=' '.join(s['text'] for s in L['sents']);L['t0']=L['sents'][0]['t0'];L['t1']=L['sents'][-1]['t1'];NT.append(L)
pad(2.0 if len(sys.argv)<=3 else 1.0);v=np.concatenate(out);v*=min(1,.95/np.abs(v).max())
os.makedirs(f'{S}/w_{tag}',exist_ok=True);sf.write(f'{S}/w_{tag}/voice.wav',v,sr,subtype='PCM_16');json.dump(NT,open(f'{S}/w_{tag}/timeline.json','w'),indent=1,ensure_ascii=False)
nw=sum(len(N(l['text'])) for l in NT);print(tag,'total %.1f s'%(len(v)/sr),len(NT),'lines, %.0f words a minute, take MOS min %.2f mean %.2f'%(60*nw/(len(v)/sr),min(mos),np.mean(mos)))
