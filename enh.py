import sys,glob,os,torch,torchaudio
from resemble_enhance.enhancer.inference import denoise, enhance
src,dst,mode=sys.argv[1],sys.argv[2],sys.argv[3];os.makedirs(dst,exist_ok=True)
for f in sorted(glob.glob(src)):
    w,sr=torchaudio.load(f);w=w.mean(0)
    if mode=='dn': o,nsr=denoise(w,sr,'cpu')
    else: o,nsr=enhance(w,sr,'cpu',nfe=64,solver='midpoint',lambd=0.9 if mode=='enh' else 0.5,tau=0.5)
    n=os.path.basename(f).replace('.wav','')
    torchaudio.save(f"{dst}/{n}.wav" if mode=='ref' else f"{dst}/{n}.wav",o.unsqueeze(0).cpu(),nsr);print(f,nsr,flush=True)
