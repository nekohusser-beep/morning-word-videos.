"""Assemble narrator takes -> voice.wav + timeline.json. asm.py TAG ATEMPO GAP_SENT GAP_LINE GAP_SEC GAP_PRAY [spec.json for shorts]"""
import json,sys,re,difflib,os,subprocess,numpy as np,soundfile as sf
S=os.path.dirname(os.path.abspath(__file__));D=S+'/tts_out'
tag=sys.argv[1];Z,gs,gl,gsec,gp=map(float,sys.argv[2:7])
ALLJ={j['id']:j for j in json.load(open(S+'/ny_chunks.json'))}
N=lambda t:[x for x in (re.sub(r"[^a-z0-9']","",y) for y in t.lower().replace("’","'").replace("-"," ").split()) if x]
def pick(j):
    C=[]
    for t in range(4):
        f=f"{D}/{j['id']}_t{t}"
        if os.path.exists(f+'.json'): m=json.load(open(f+'.json'));C.append((round(m['ratio'],3),t,m))
    n=len(N(j['text']));C.sort(key=lambda c:(-c[0],abs(n/c[2]['dur']-2.75)))
    ov=json.load(open(S+'/override.json')) if os.path.exists(S+'/override.json') else {}
    if j['id'] in ov: C=[c for c in C if c[1]==ov[j['id']]]
    if C[0][0]<.985:
        H=N(' '.join(w['w'] for w in C[0][2]['words']));R=N(j['text'])
        print('LOW',j['id'],[c[:2] for c in C],[(' '.join(R[a:b]),'>',' '.join(H[c:d])) for o,a,b,c,d in difflib.SequenceMatcher(None,R,H,autojunk=False).get_opcodes() if o!='equal'])
    return C[0]
sr=24000
ZO=json.load(open(S+'/zover.json')) if os.path.exists(S+'/zover.json') else {}
def slow(a,z=None):
    z=z or Z
    r=subprocess.run(['ffmpeg','-nostdin','-v','error','-f','f32le','-ar','24000','-ac','1','-i','-','-af',f'rubberband=tempo={z}:transients=mixed:formant=preserved:pitchq=quality:window=standard','-f','f32le','-'],input=a.tobytes(),capture_output=True,check=True).stdout
    return np.frombuffer(r,np.float32).copy()
# lines: list of dict(sec,screen,chunks=[ids],text sentences from source)
if len(sys.argv)>7: LN=json.load(open(sys.argv[7]))[tag]
else:
    T=json.load(open(f'{S}/{tag}_tl.json'));LN=[dict(sec=l['sec'],screen=l['screen'],ids=[i for i,j in ALLJ.items() if i[0]==tag and j['li']==l['i']]) for l in T]
TL={t:json.load(open(f'{S}/{t}_tl.json')) for t in 'mnx'}
out=[];t=0.0;NT=[]
def pad(s):
    global t
    out.append(np.zeros(int(s*sr),np.float32));t+=int(s*sr)/sr
for li,l in enumerate(LN):
    if li: pad(gsec if LN[li-1]['sec']!=l['sec'] else gl)
    L={'i':li,'sec':l['sec'],'screen':l['screen'],'sents':[]}
    for ci,cid in enumerate(l['ids']):
        j=ALLJ[cid];src=TL[cid[0]][j['li']]['sents']
        if ci: pad(gp if 'PRAY' in l['screen'] or 'SAY IT' in l['screen'] else gs)
        _,tk,m=pick(j);a,q=sf.read(f"{D}/{cid}_t{tk}.wav",dtype='float32');W=m['words']
        e1=min(len(a),int((W[-1]['t1']+.35)*sr));i0=np.where(np.abs(a[:e1])>.006)[0];s0=max(0,i0[0]-480);e=min(e1,i0[-1]+1900)
        zz=ZO.get(cid,Z);a=slow(a[s0:e],zz);off=s0/sr;r=np.sqrt(np.mean(a[np.abs(a)>.01]**2));a*=.09/r;f=int(.012*sr);a[:f]*=np.linspace(0,1,f);a[-5*f:]*=np.linspace(1,0,5*f)
        ss=[{'text':src[k]['text'],'quote':src[k]['quote']} for k in j['si']]
        RW=[(w,x) for x,s in enumerate(ss) for w in N(s['text'])];HW=[(N(w['w'])[0],w) for w in W if N(w['w'])];own={}
        for x,y,n in difflib.SequenceMatcher(None,[w for w,_ in RW],[w for w,_ in HW],autojunk=False).get_matching_blocks():
            for z in range(n): own.setdefault(RW[x+z][1],[]).append(HW[y+z][1])
        pe=t
        for x,s in enumerate(ss):
            w=own.get(x) or [W[-1]];s['t0']=round(max(pe,t+(w[0]['t0']-off)/zz) if x else t,3);s['t1']=round(min(t+len(a)/sr,t+(w[-1]['t1']-off)/zz+.05),3);pe=s['t1']
        ss[-1]['t1']=round(t+len(a)/sr,3);L['sents']+=ss;out.append(a);t+=len(a)/sr
    L['text']=' '.join(s['text'] for s in L['sents']);L['t0']=L['sents'][0]['t0'];L['t1']=L['sents'][-1]['t1'];NT.append(L)
pad(2.5 if len(sys.argv)<=7 and tag in 'mn' else 1.0);v=np.concatenate(out);v*=min(1,.95/np.abs(v).max())
os.makedirs(f'{S}/w_{tag}',exist_ok=True);sf.write(f'{S}/w_{tag}/voice.wav',v,sr,subtype='PCM_16');json.dump(NT,open(f'{S}/w_{tag}/timeline.json','w'),indent=1,ensure_ascii=False)
print(tag,'total %.1f s'%(len(v)/sr),len(NT),'lines')
