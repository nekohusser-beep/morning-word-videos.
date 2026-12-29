# FastWan 2.2 TI2V 5B (Apache-2.0) image-to-video, 3-step, free Kaggle T4. $0. usage: python run.py  (env: W H F SCENES SHA GPU)
import os,time,subprocess,sys,json,urllib.request as u,gc
os.environ.setdefault("PYTORCH_CUDA_ALLOC_CONF","expandable_segments:True")
T0=time.time(); log=lambda *a:print(f"[{time.time()-T0:.0f}s]",*a,flush=True)
subprocess.run([sys.executable,"-m","pip","install","-q","-U","diffusers","ftfy","imageio-ffmpeg"])
import torch
from PIL import Image
from transformers import AutoTokenizer,UMT5EncoderModel
from diffusers import AutoencoderKLWan,WanTransformer3DModel,WanImageToVideoPipeline,UniPCMultistepScheduler
from diffusers.utils import export_to_video
R="FastVideo/FastWan2.2-TI2V-5B-FullAttn-Diffusers"
SHA=os.environ.get("SHA","main"); B=f"https://raw.githubusercontent.com/nekohusser-beep/morning-word-videos./{SHA}/tests/kaggle-ltx"
W,H,F=(int(os.environ.get(k,d)) for k,d in(("W",480),("H",832),("F",97)))
OUT="/kaggle/working/fw"; os.makedirs(OUT,exist_ok=True)
want=os.environ.get("PICK","d,f,a").split(",")
sc=[]
for l in u.urlopen(f"{B}/{os.environ.get('SCENES','scenes_debt.txt')}").read().decode().splitlines():
    if "|" in l:
        n,p=l.split("|",1); n,i=n.split("@")
        if n in want: u.urlretrieve(f"{B}/img/{i}",f"/tmp/{i}"); sc.append((n,f"/tmp/{i}",p))
d,dv="cuda:0","cuda:1"  # model on card 1, picture decoder on card 2
log("text encoder"); tok=AutoTokenizer.from_pretrained(R,subfolder="tokenizer")
te=UMT5EncoderModel.from_pretrained(R,subfolder="text_encoder",torch_dtype=torch.bfloat16,device_map={"":0})
E={}
with torch.no_grad():
    for n,_,p in sc:
        t=tok([p],padding="max_length",max_length=512,truncation=True,return_tensors="pt"); L=int(t.attention_mask.sum())
        e=te(t.input_ids.to(d),t.attention_mask.to(d)).last_hidden_state; e[:,L:]=0; E[n]=e.float().cpu()
del te; gc.collect(); torch.cuda.empty_cache(); log("text done")
vae=AutoencoderKLWan.from_pretrained(R,subfolder="vae",torch_dtype=torch.float32).to(dv)
tr=WanTransformer3DModel.from_pretrained(R,subfolder="transformer",torch_dtype=torch.float16).to(d)
pipe=WanImageToVideoPipeline(tokenizer=None,text_encoder=None,vae=vae,scheduler=UniPCMultistepScheduler(),image_processor=None,image_encoder=None,transformer=tr,transformer_2=None,boundary_ratio=None,expand_timesteps=True)
log("models on GPU",torch.cuda.memory_allocated()//2**20,"MB")
LAT={};TM={}
with torch.no_grad():
    for k,(n,i,p) in enumerate(sc):
        t1=time.time(); g=torch.Generator(dv).manual_seed(20261217+k)
        im=pipe.video_processor.preprocess(Image.open(i).convert("RGB"),height=H,width=W).to(dv,torch.float32)
        x,c,m=pipe.prepare_latents(im,1,vae.config.z_dim,H,W,F,torch.float32,torch.device(dv),g,None,None); x,c,m=x.to(d),c.to(d),m.to(d); g=torch.Generator(d).manual_seed(771000+k)
        pe=E[n].to(d,torch.float16); S=[1000,757,522]
        for j,t in enumerate(S):
            s=t/1000; inp=(1-m)*c+m*x
            ts=(m[0][0][:,::2,::2]*t).flatten().unsqueeze(0)
            v=tr(hidden_states=inp.to(torch.float16),timestep=ts,encoder_hidden_states=pe,return_dict=False)[0].float()
            x0=inp-s*v
            if j+1<len(S): s2=S[j+1]/1000; x=(1-s2)*x0+s2*torch.randn(x.shape,generator=g,device=d)
            else: x=x0
            log(n,"step",j+1,"nan" if torch.isnan(x).any() else "ok")
        LAT[n]=((1-m)*c+m*x).cpu(); TM[n]={"denoise_s":round(time.time()-t1,1)}
tr.to("cpu") if os.environ.get("KEEP") else None
pipe.transformer=None; del tr; gc.collect(); torch.cuda.empty_cache()
torch.save({k:v.half() for k,v in LAT.items()},f"/tmp/lat_{W}x{H}.pt")
# tiny decoder (TAEHV taew2_2, MIT) = seconds; the full decoder took 270 s a clip on a T4. FULL=1 also decodes the first clip with the full one (fp16) to compare
subprocess.run("test -d /tmp/taehv || git clone -q --depth 1 https://github.com/madebyollin/taehv /tmp/taehv",shell=True); sys.path.insert(0,"/tmp/taehv")
from taehv import TAEHV
tae=TAEHV("/tmp/taehv/taew2_2.pth").to(d,torch.float16).eval()
import numpy as np
sh=int(240*H/W); rows=[]
import cv2
def grade(fr):  # 3-step model drifts to heavy contrast after frame 1: pull every frame back to the still's own color (LAB mean/spread)
    L=lambda f:cv2.cvtColor(f,cv2.COLOR_RGB2LAB).astype(np.float32)
    m0,s0=cv2.meanStdDev(L(fr[0])); m1,s1=cv2.meanStdDev(L(fr[min(8,len(fr)-1)])); k=np.clip(s0/np.maximum(s1,1e-3),.6,1.3).T; o=[fr[0]]
    for i,f in enumerate(fr[1:],1): o.append(cv2.cvtColor(np.clip((L(f)-m1.T)*k+m0.T,0,255).astype(np.uint8),cv2.COLOR_LAB2RGB))
    return np.stack(o)
def save(n,fr,tag):
    fr=grade(fr) if os.environ.get("GRADE","1")=="1" else fr
    export_to_video([f/255. for f in fr],f"{OUT}/fw_{n}_{W}x{H}{tag}.mp4",fps=24,quality=9)
    r=Image.new("RGB",(1200,sh))
    for q in range(5): r.paste(Image.fromarray(fr[q*(len(fr)-1)//4]).resize((240,sh)),(q*240,0))
    rows.append(r)
with torch.no_grad():
    for n,_,_ in sc:
        t1=time.time(); v=tae.decode_video(LAT[n].to(d,torch.float16).transpose(1,2),parallel=False,show_progress_bar=False)[0]
        save(n,(v.clamp(0,1).float().cpu().permute(0,2,3,1).numpy()*255).round().astype(np.uint8),""); TM[n]["decode_s"]=round(time.time()-t1,1); log(n,TM[n],len(v))
    if os.environ.get("FULL"):
        n=sc[-1][0]; t1=time.time(); vae=vae.half(); mean=torch.tensor(vae.config.latents_mean).view(1,-1,1,1,1).to(dv); std=torch.tensor(vae.config.latents_std).view(1,-1,1,1,1).to(dv)
        v=vae.decode((LAT[n].to(dv)*std+mean).half(),return_dict=False)[0][0]
        save(n,((v.float().clamp(-1,1)+1)*127.5).round().byte().permute(1,2,3,0).cpu().numpy(),"_full"); log("full decoder fp16",n,round(time.time()-t1,1))
sheet=Image.new("RGB",(1200,sh*len(rows)))
for k,r in enumerate(rows): sheet.paste(r,(0,k*sh))
sheet.save(f"{OUT}/sheet_{W}x{H}.jpg",quality=88); json.dump(TM,open(f"{OUT}/times_{W}x{H}.json","w")); log("DONE",TM)
