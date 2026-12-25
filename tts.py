import sys,os,json,torch,soundfile as sf
from chatterbox.tts import ChatterboxTTS
v,ref,ex,cfg,tp=sys.argv[1],sys.argv[2],float(sys.argv[3]),float(sys.argv[4]),float(sys.argv[5])
m=ChatterboxTTS.from_pretrained(device="cpu");os.makedirs("o",exist_ok=True)
for i,t in enumerate(json.load(open("lines.json"))):
    for k in range(2):
        torch.manual_seed(11+k*17)
        a=m.generate(t,audio_prompt_path=ref,exaggeration=ex,cfg_weight=cfg,temperature=tp).squeeze(0).numpy()
        sf.write(f"o/{v}_{i}_{k}.wav",a,m.sr);print(v,i,k,len(a)/m.sr,flush=True)
