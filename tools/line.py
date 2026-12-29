import os,numpy as np,torch,soundfile as sf
from qwen_tts import Qwen3TTSModel
RT="What if something is listening that cannot take a joke? She was only kidding, but the little dark thing behind her couch does not understand jokes. Now, death and life are in the power of the tongue: and they that love it shall eat the fruit thereof. So your words are seeds, brother. Plant good ones today."
m=Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-Base",device_map="cpu",dtype=torch.float32); os.makedirs('out',exist_ok=True)
P=m.create_voice_clone_prompt(ref_audio='ref/N1.wav',ref_text=RT)
for s in range(8):
    torch.manual_seed(900+s); w,sr=m.generate_voice_clone(text="The dark thing writes that down.",language="English",voice_clone_prompt=P); sf.write(f"out/L_{s}.wav",np.asarray(w[0],np.float32).reshape(-1),int(sr)); print(s,len(w[0])/sr,flush=True)
