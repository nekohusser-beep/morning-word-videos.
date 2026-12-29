import os,json,time,numpy as np,torch,soundfile as sf
from qwen_tts import Qwen3TTSModel
who=os.environ['WHO']; ins=os.environ['INSTRUCT']; L=[r for r in json.load(open('tools/lines.json')) if r['v']==who]
m=Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign",device_map="cpu",dtype=torch.float32); os.makedirs('out',exist_ok=True)
# all lines of one person in one read, so it stays one person; pauses are cut later
txt=' ... '.join(r['text'] for r in L) if who in 'CA' else L[0]['text']
for seed in range(3 if who in 'CA' else 5):
    torch.manual_seed(100+seed); t0=time.time(); w,sr=m.generate_voice_design(text=txt,language="English",instruct=ins)
    sf.write(f"out/q_{who}_{seed}.wav",np.asarray(w[0],np.float32).reshape(-1),int(sr)); print(who,seed,len(w[0])/sr,time.time()-t0,flush=True)
