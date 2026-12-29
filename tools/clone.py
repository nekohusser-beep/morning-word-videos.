import os,json,time,inspect,numpy as np,torch,soundfile as sf
from qwen_tts import Qwen3TTSModel
who=os.environ['WHO']; take=int(os.environ['TAKE']); L=[r for r in json.load(open('tools/lines.json')) if r['v']=='N']; os.makedirs('out',exist_ok=True)
RT="What if something is listening that cannot take a joke? She was only kidding, but the little dark thing behind her couch does not understand jokes. Now, death and life are in the power of the tongue: and they that love it shall eat the fruit thereof. So your words are seeds, brother. Plant good ones today."
m=Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-Base",device_map="cpu",dtype=torch.float32)
print(inspect.signature(m.generate_voice_clone),flush=True)
P=m.create_voice_clone_prompt(ref_audio=f'ref/{who}.wav',ref_text=RT)
for r in L:
    torch.manual_seed(500+take*100+r['i']); t0=time.time(); w,sr=m.generate_voice_clone(text=r['text'],language="English",voice_clone_prompt=P)
    x=np.asarray(w[0],np.float32).reshape(-1); sf.write(f"out/{who}_t{take}_{r['i']:02d}.wav",x,int(sr)); print(who,take,r['i'],len(x)/sr,round(time.time()-t0),flush=True)
