import os,time,numpy as np,torch,soundfile as sf
from qwen_tts import Qwen3TTSModel
who=os.environ['WHO']; ins=os.environ['INSTRUCT']
T="What if something is listening that cannot take a joke? She was only kidding, but the little dark thing behind her couch does not understand jokes. Now, death and life are in the power of the tongue: and they that love it shall eat the fruit thereof. So your words are seeds, brother. Plant good ones today."
m=Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign",device_map="cpu",dtype=torch.float32); os.makedirs('out',exist_ok=True)
for seed in range(4):
    torch.manual_seed(200+seed); t0=time.time(); w,sr=m.generate_voice_design(text=T,language="English",instruct=ins)
    sf.write(f"out/{who}_{seed}.wav",np.asarray(w[0],np.float32).reshape(-1),int(sr)); print(who,seed,len(w[0])/sr,time.time()-t0,flush=True)
