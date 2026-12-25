import sys,os,json,re,difflib,torch,soundfile as sf
from chatterbox.tts import ChatterboxTTS
from faster_whisper import WhisperModel
k,n=int(sys.argv[1]),int(sys.argv[2]);J=json.load(open("ny_chunks.json"))[k::n];os.makedirs("o",exist_ok=True)
m=ChatterboxTTS.from_pretrained(device="cpu");w=WhisperModel("large-v3-turbo",compute_type="int8")
N=lambda t:[x for x in (re.sub(r"[^a-z0-9']","",y) for y in t.lower().replace("’","'").replace("-"," ").split()) if x]
for j in J:
    R=N(j["text"])
    for take in range(8):
        ex,cf=[(.7,.5),(.6,.5),(.8,.45),(.5,.5)][take%4]
        torch.manual_seed(11+take*17)
        a=m.generate(j["text"],audio_prompt_path="ny_ref.wav",exaggeration=ex,cfg_weight=cf,temperature=.8).squeeze(0).numpy()
        f=f"o/{j['id']}_t{take}";sf.write(f+".wav",a,m.sr)
        W=[{"w":x.word.strip(),"t0":x.start,"t1":x.end} for s in w.transcribe(f+".wav",language="en",word_timestamps=True)[0] for x in s.words]
        H=N(" ".join(x["w"] for x in W));r=difflib.SequenceMatcher(None,R,H,autojunk=False).ratio()
        json.dump({"ratio":r,"words":W,"dur":len(a)/m.sr,"ex":ex,"cf":cf},open(f+".json","w"));print(j["id"],take,round(r,3),round(len(a)/m.sr,1)," ".join(H),flush=True)
