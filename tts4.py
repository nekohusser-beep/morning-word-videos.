import sys,os,json,re,difflib,torch,soundfile as sf,librosa,numpy as np
from chatterbox.tts import ChatterboxTTS
from faster_whisper import WhisperModel
from transformers import Wav2Vec2Processor,Wav2Vec2ForCTC
k,n=int(sys.argv[1]),int(sys.argv[2]);J=json.load(open("ny_chunks.json"))[k::n];os.makedirs("o",exist_ok=True)
m=ChatterboxTTS.from_pretrained(device="cpu");w=WhisperModel("large-v3-turbo",compute_type="int8")
U=torch.hub.load("tarepan/SpeechMOS:v1.2.0","utmos22_strong",trust_repo=True,skip_validation=True)
PM="facebook/wav2vec2-lv-60-espeak-cv-ft";PP=Wav2Vec2Processor.from_pretrained(PM);PN=Wav2Vec2ForCTC.from_pretrained(PM).eval()
def phones(a16):
    x=PP(a16,sampling_rate=16000,return_tensors="pt").input_values
    with torch.no_grad(): return re.sub(r"[\sːˈˌ]","",PP.batch_decode(PN(x).logits.argmax(-1))[0])
N=lambda t:[{"red":"read","reed":"read"}.get(x,x) for x in (re.sub(r"[^a-z0-9']","",y) for y in t.lower().replace("’","'").replace("-"," ").split()) if x]
for j in J:
    R=N(j["text"]);good=0;V=[0]*len(j["slots"])
    for take in range(9):
        T=list(j["toks"])
        for v,s in zip(V,j["slots"]): T[s[0]]=s[1][v%len(s[1])]
        say="".join(T);ex,cf=[(.6,.5),(.5,.5),(.7,.5)][take%3];torch.manual_seed(11+take*17)
        a=m.generate(say,audio_prompt_path="ny_ref.wav",exaggeration=ex,cfg_weight=cf,temperature=.8).squeeze(0).numpy()
        f=f"o/{j['id']}_t{take}";sf.write(f+".wav",a,m.sr);a16=librosa.resample(a,orig_sr=m.sr,target_sr=16000)
        X=[{"w":x.word.strip(),"t0":x.start,"t1":x.end} for s in w.transcribe(f+".wav",language="en",word_timestamps=True)[0] for x in s.words]
        H=N(" ".join(x["w"] for x in X));r=difflib.SequenceMatcher(None,R,H,autojunk=False).ratio()
        with torch.no_grad(): q=float(U(torch.from_numpy(a16).unsqueeze(0),16000).item())
        ph=phones(a16);pos=0;bad=[]
        for i,s in enumerate(j["slots"]):          # sounds must be heard, in order
            z=re.compile(s[2]).search(ph,pos)
            if z: pos=z.end()
            else: bad.append(s[3]);V[i]+=1
        json.dump({"ratio":r,"mos":q,"words":X,"dur":len(a)/m.sr,"ex":ex,"cf":cf,"say":say,"phones":ph,"bad":bad},open(f+".json","w"),ensure_ascii=False)
        print(j["id"],take,round(r,3),round(q,2),"BAD "+",".join(bad) if bad else "SOUNDS OK",ph,flush=True)
        if r>=.93 and q>=4.0 and not bad: good+=1
        if good>=2 or (good>=1 and take>=3): break
