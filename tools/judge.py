import glob,os,json,torch,numpy as np,subprocess,librosa
import torch.nn as nn
from transformers import Wav2Vec2Processor
from transformers.models.wav2vec2.modeling_wav2vec2 import Wav2Vec2Model,Wav2Vec2PreTrainedModel
class H(nn.Module):
    def __init__(s,c,n): super().__init__(); s.dense=nn.Linear(c.hidden_size,c.hidden_size); s.dropout=nn.Dropout(c.final_dropout); s.out_proj=nn.Linear(c.hidden_size,n)
    def forward(s,x): return s.out_proj(s.dropout(torch.tanh(s.dense(s.dropout(x)))))
class A(Wav2Vec2PreTrainedModel):
    def __init__(s,c): super().__init__(c); s.wav2vec2=Wav2Vec2Model(c); s.age=H(c,1); s.gender=H(c,3); s.post_init()
    def forward(s,x): h=s.wav2vec2(x)[0].mean(1); return s.age(h),torch.softmax(s.gender(h),1)
class E(Wav2Vec2PreTrainedModel):
    def __init__(s,c): super().__init__(c); s.wav2vec2=Wav2Vec2Model(c); s.classifier=H(c,c.num_labels); s.post_init()
    def forward(s,x): return s.classifier(s.wav2vec2(x)[0].mean(1))
a=A.from_pretrained('audeering/wav2vec2-large-robust-24-ft-age-gender').eval(); e=E.from_pretrained('audeering/wav2vec2-large-robust-12-ft-emotion-msp-dim').eval()
from faster_whisper import WhisperModel
wh=WhisperModel('medium.en',device='cpu',compute_type='int8'); O={}
for f in sorted(glob.glob('ref/*.mp3')):
    x,_=librosa.load(f,sr=16000); y=torch.from_numpy((x-x.mean())/(x.std()+1e-7))[None].float()
    with torch.no_grad(): g,s=a(y); d=e(y)[0].tolist()
    t=' '.join(z.text for z in wh.transcribe(f)[0]).strip()
    O[os.path.basename(f)[:-4]]=dict(age=round(float(g)*100),fem=round(float(s[0,0]),2),aro=round(d[0],2),dom=round(d[1],2),val=round(d[2],2),t=t); print(f,O[os.path.basename(f)[:-4]],flush=True)
os.makedirs('out',exist_ok=True); json.dump(O,open('out/judge.json','w'))
