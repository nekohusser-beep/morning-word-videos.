import os,torch,soundfile as sf
from chatterbox.tts import ChatterboxTTS
m=ChatterboxTTS.from_pretrained(device='cpu'); os.makedirs('out',exist_ok=True); K=os.environ['K']
L=["This one cooks just like your grandmother.","This one has not missed a day at the gym in six years.","And this one runs her own company.","Sir, we do not carry her here, and nobody else does either."]
G=["I want one who has all of it, and she has to love God.","I want one who has all of it... and she has to love God."]
T=L if K[0] in 'CGT' else G
for ex,cfg in ((.55,.35),(.8,.3)):
  for i,t in enumerate(T):
    for s in range(3 if K[0] in 'CGT' else 5):
        torch.manual_seed(40+s); w=m.generate(t,audio_prompt_path=f'ref/{K}.wav',exaggeration=ex,cfg_weight=cfg,temperature=.75); sf.write(f'out/{K}_e{int(ex*100)}_{i}_{s}.wav',w.squeeze().numpy(),m.sr); print(K,ex,i,s,w.shape[-1]/m.sr,flush=True)
