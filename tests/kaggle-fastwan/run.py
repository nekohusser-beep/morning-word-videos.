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
        x,c,m=pipe.prepare_latents(im,1,vae.config.z_dim,H,W,F,torch.float32,torch.device(dv),g,None,None); x,c,m=x.to(d),c.to(d),m.to(d); g=torch.Generator(d).manual_seed(20261217+k)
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
mean=torch.tensor(vae.config.latents_mean).view(1,-1,1,1,1).to(dv); std=torch.tensor(vae.config.latents_std).view(1,-1,1,1,1).to(dv)
sheet=Image.new("RGB",(5*240,len(sc)*int(240*H/W)))
with torch.no_grad():
    for r,(n,_,_) in enumerate(sc):
        t1=time.time()
        try: v=vae.decode(LAT[n].to(dv)*std+mean,return_dict=False)[0]
        except torch.cuda.OutOfMemoryError:
            torch.cuda.empty_cache(); log("tiled decode"); vae.enable_tiling(); v=vae.decode(LAT[n].to(dv)*std+mean,return_dict=False)[0]
        fr=pipe.video_processor.postprocess_video(v.cpu(),output_type="pil")[0]; del v; torch.cuda.empty_cache()
        export_to_video(fr,f"{OUT}/fw_{n}_{W}x{H}.mp4",fps=24,quality=9); TM[n]["decode_s"]=round(time.time()-t1,1)
        for q in range(5): sheet.paste(fr[min(len(fr)-1,q*(len(fr)-1)//4)].resize((240,int(240*H/W))),(q*240,r*int(240*H/W)))
        log(n,TM[n])
sheet.save(f"{OUT}/sheet_{W}x{H}.jpg",quality=88); json.dump(TM,open(f"{OUT}/times_{W}x{H}.json","w")); log("DONE",TM)
