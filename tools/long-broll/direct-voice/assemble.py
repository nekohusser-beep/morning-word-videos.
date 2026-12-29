raise SystemExit('RETIRED Dec 25 2026: this stretched the voice (atempo .92) and made it robotic. Use assemble_natural.py; tools/voice-gate/gate.py must PASS.')
import json,sys,re,difflib,os,numpy as np,soundfile as sf
S=sys.argv[1];D=S+'/tts';T=json.load(open(S+'/w/timeline2.json'));J=json.load(open(S+'/chunks.json'))
N=lambda t:[x for x in (re.sub(r"[^a-z0-9']","",y) for y in t.lower().replace("’","'").replace("-"," ").split()) if x]
NUM={'120':'x','a':'a'}
best={}
for j in J:
    C=[]
    for t in range(4):
        f=f"{D}/{j['id']}_t{t}"
        if not os.path.exists(f+'.json'): continue
        m=json.load(open(f+'.json'));C.append((round(m['ratio'],3),t,m))
    # best words; among ties take the one whose pace is closest to 2.75 words/s
    n=len(N(j['text']));C.sort(key=lambda c:(-c[0],abs(n/c[2]['dur']-2.75)));best[j['id']]=C[0]
    if C[0][0]<.985:
        H=N(' '.join(w['w'] for w in C[0][2]['words']));R=N(j['text'])
        print('LOW',j['id'],C[0][0],[(o,' '.join(R[a:b]),'>',' '.join(H[c:d])) for o,a,b,c,d in difflib.SequenceMatcher(None,R,H,autojunk=False).get_opcodes() if o!='equal'])
sr=24000;Z=.92
import subprocess
def slow(a):
    r=subprocess.run(['ffmpeg','-nostdin','-v','error','-f','f32le','-ar','24000','-ac','1','-i','-','-af',f'atempo={Z}','-f','f32le','-'],input=a.tobytes(),capture_output=True,check=True).stdout
    return np.frombuffer(r,np.float32).copy()
out=[];t=0.0;NT=[]
pad=lambda s:(out.append(np.zeros(int(s*sr),np.float32)))
by={}
for j in J: by.setdefault(j['li'],[]).append(j)
for li,l in enumerate(T):
    if li:
        p=T[li-1];g=1.15 if p['sec']!=l['sec'] else .75
        pad(g);t+=int(g*sr)/sr
    L={**l,'sents':[dict(s) for s in l['sents']]}
    for ci,j in enumerate(by[li]):
        if ci:
            g=.6 if l['screen']=='PRAY WITH ME' else .45;pad(g);t+=int(g*sr)/sr
        _,tk,m=best[j['id']];a,q=sf.read(f"{D}/{j['id']}_t{tk}.wav",dtype='float32');assert q==sr
        W=m['words'];e1=min(len(a),int((W[-1]['t1']+.35)*sr));i0=np.where(np.abs(a[:e1])>.006)[0]
        s0=max(0,i0[0]-480);e=min(e1,i0[-1]+1900);a=slow(a[s0:e]);off=s0/sr
        r=np.sqrt(np.mean(a[np.abs(a)>.01]**2));a*=.09/r;f=int(.012*sr);a[:f]*=np.linspace(0,1,f);a[-5*f:]*=np.linspace(1,0,5*f)
        # sentence times from word alignment
        RW=[(w,k) for k in j['si'] for w in N(l['sents'][k]['text'])];HW=[(N(w['w'])[0],w) for w in W if N(w['w'])]
        own={}
        for x,y,n in difflib.SequenceMatcher(None,[w for w,_ in RW],[w for w,_ in HW],autojunk=False).get_matching_blocks():
            for z in range(n): own.setdefault(RW[x+z][1],[]).append(HW[y+z][1])
        pe=t
        for q_,k in enumerate(j['si']):
            ws=own[k];L['sents'][k]['t0']=round(max(pe,t+(ws[0]['t0']-off)/Z) if q_ else t,3);L['sents'][k]['t1']=round(min(t+len(a)/sr,t+(ws[-1]['t1']-off)/Z+.05),3);pe=L['sents'][k]['t1']
        L['sents'][j['si'][-1]]['t1']=round(t+len(a)/sr,3)
        out.append(a);t+=len(a)/sr
    L['t0']=L['sents'][0]['t0'];L['t1']=L['sents'][-1]['t1'];NT.append(L)
pad(2.5);v=np.concatenate(out);print('total',len(v)/sr,'peak',np.abs(v).max())
v*=min(1,.95/np.abs(v).max());sf.write(S+'/w/voice3.wav',v,sr,subtype='PCM_16');json.dump(NT,open(S+'/w/timeline3.json','w'),indent=1,ensure_ascii=False)
print([(x['i'],round(x['t0']-T[x['i']]['t0'],1)) for x in NT][::6])
