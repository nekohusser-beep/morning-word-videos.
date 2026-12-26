import json,re,difflib,subprocess,os,torch,soundfile as sf,numpy as np,librosa
from chatterbox.tts import ChatterboxTTS
from faster_whisper import WhisperModel
L=json.load(open('lines.json'));m=ChatterboxTTS.from_pretrained(device='cpu');w=WhisperModel('large-v3-turbo',compute_type='int8')
U=torch.hub.load('tarepan/SpeechMOS:v1.2.0','utmos22_strong',trust_repo=True,skip_validation=True)
MOS=lambda a,sr:float(U(torch.from_numpy(librosa.resample(a,orig_sr=sr,target_sr=16000)).unsqueeze(0),16000).item())
SP_={'saviour':'savior','eightysix':'eighty six'}
N=lambda t:[x for x in (re.sub(r"[^a-z0-9']","",y) for y in t.lower().replace('-',' ').replace('saviour','savior').split()) if x]
sr=m.sr;os.makedirs('o',exist_ok=True);log=[]
for i,l in enumerate(L):
    best=None
    for take in range(6):
        torch.manual_seed(7+take*13)
        a=m.generate(l['text'],audio_prompt_path='ref.wav',exaggeration=.5,cfg_weight=.5,temperature=.8).squeeze(0).numpy()
        sf.write('o/t.wav',a,sr)
        W=[dict(w=x.word.strip(),t0=x.start,t1=x.end) for s in w.transcribe('o/t.wav',language='en',word_timestamps=True)[0] for x in s.words]
        r=difflib.SequenceMatcher(None,N(l['text']),N(' '.join(x['w'] for x in W)),autojunk=False).ratio();q=MOS(a,sr)
        print(i,take,round(r,3),round(q,2),' '.join(x['w'] for x in W),flush=True);log.append([i,take,r,q])
        k=(r>=.985,q>=4.3,-len(a)/sr if q>=4.3 else q)
        if best is None or k>best[0]: best=(k,a,W)
        if take>=3 and r>=.985 and q>=4.3: break
    (ok,_,_),a,W=best;q=MOS(a,sr)
    if q<4.0 or not ok: raise SystemExit(f'line {i} best take r_ok={ok} mos={q:.2f}: not good enough')
    i0=np.where(np.abs(a)>.006)[0];s0=max(0,i0[0]-600);e=min(len(a),int((W[-1]['t1']+.25)*sr))
    a=a[s0:e];W=[dict(x,t0=x['t0']-s0/sr,t1=x['t1']-s0/sr) for x in W]
    a=a*(.09/np.sqrt(np.mean(a[np.abs(a)>.01]**2)));l['a']=a;l['W']=W;l['mos']=q
G=[.30,.22,.22];t=0.05;out=[np.zeros(int(.05*sr),np.float32)]
for i,l in enumerate(L):
    l['n0']=t;out.append(l['a'].astype(np.float32));t+=len(l['a'])/sr;l['n1']=t
    if i<3: out.append(np.zeros(int(G[i]*sr),np.float32));t+=G[i]
out.append(np.zeros(int(.6*sr),np.float32));t+=.6;T=t
v=np.concatenate(out);v*=min(1,.95/np.abs(v).max());sf.write('voice.wav',v,sr,subtype='PCM_16')
# video: each old segment re-timed to its new length
segs=[]
for i,l in enumerate(L):
    n0=0 if i==0 else l['n0']-(G[i-1]/2 if i else 0)
    n1=T if i==3 else L[i+1]['n0']-G[i]/2
    segs.append((l['old'][0],l['old'][1],n0,n1))
fc=[];
for k,(a0,a1,n0,n1) in enumerate(segs):
    f=(n1-n0)/(a1-a0);fc.append(f"[0:v]trim={a0}:{a1},setpts=(PTS-STARTPTS)*{f:.5f},fps=30[s{k}]")
fc.append(''.join(f'[s{k}]' for k in range(4))+'concat=n=4:v=1:a=0[cat]')
# cover the old burned captions (bottom band) with a blurred copy of the picture band, as the original style
fc.append("[cat]split[c1][c2];[c2]crop=1080:510:0:576,scale=1080:834,boxblur=40:2,eq=brightness=-0.18[bb];[c1][bb]overlay=0:1086[cv]")
# captions from the new voice, 3-6 words a card
def script_words(l):
    # display words from the SCRIPT (KJV spelling and capitals), times from the take's Whisper words
    flat=[]
    for x in l['W']:
        for t in N(x['w']): flat.append((t,x['t0'],x['t1']))
    out=[];p=0
    for sw in l['text'].split():
        toks=N(sw)
        if not toks: continue
        seg=flat[p:p+len(toks)]
        if len(seg)<len(toks): seg=flat[-1:]*len(toks)
        out.append(dict(w=sw,t0=seg[0][1],t1=seg[-1][2]));p+=len(toks)
    return out
def cards(l):
    W=script_words(l);C=[];cur=[]
    for x in W:
        cur.append(x)
        if len(cur)>=4 or (x['w'][-1] in ',.?' and len(cur)>=2): C.append(cur);cur=[]
    if cur: C.append(cur)
    return [(l['n0']+c[0]['t0'],l['n0']+c[-1]['t1'],' '.join(y['w'] for y in c)) for c in C]
def ts(s): return '%d:%02d:%05.2f'%(s//3600,(s%3600)//60,s%60)
ev=[];allc=[c for l in L for c in cards(l)]
for j,(a0,a1,tx) in enumerate(allc):
    e=allc[j+1][0] if j+1<len(allc) else a1+.4
    ev.append(f'Dialogue: 0,{ts(a0)},{ts(min(e,T))},Cap,,0,0,0,,{tx}')
open('cap.ass','w').write("""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,Oswald,92,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,1,0,0,0,100,100,0,0,1,5,2,8,70,70,1230,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""+'\n'.join(ev)+'\n')
fc.append("[cv]ass=cap.ass:fontsdir=fonts,format=yuv420p[v]")
subprocess.run(['ffmpeg','-v','error','-y','-i','bed.mp3','-t',str(T+1),'-af','loudnorm=I=-31:TP=-6,afade=t=out:st=%.2f:d=1.2'%(T-1.2),'-ar','48000','-ac','2','bed.wav'],check=True)
subprocess.run(['ffmpeg','-v','error','-y','-i','voice.wav','-af','loudnorm=I=-15:TP=-1.5','-ar','48000','-ac','2','vn.wav'],check=True)
subprocess.run(['ffmpeg','-v','error','-y','-i','vn.wav','-i','bed.wav','-filter_complex','[0][1]amix=inputs=2:duration=first:normalize=0','mix.wav'],check=True)
subprocess.run(['ffmpeg','-v','error','-y','-i','src.mp4','-i','mix.wav','-filter_complex',';'.join(fc),'-map','[v]','-map','1:a','-c:v','libx264','-preset','slow','-crf','17','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart','short-2-one-sentence-v2.mp4'],check=True)
json.dump(dict(dur=T,lines=[dict(text=l['text'],mos=l['mos'],n0=l['n0'],n1=l['n1']) for l in L],takes=log),open('build.json','w'),indent=1)
words=sum(len(N(l['text'])) for l in L);print('dur %.1f s, %.0f wpm'%(T,60*words/T))
