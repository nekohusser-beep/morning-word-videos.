import glob,os,torch,soundfile as sf,subprocess
from chatterbox.vc import ChatterboxVC
m=ChatterboxVC.from_pretrained('cpu'); os.makedirs('out',exist_ok=True)
for s in sorted(glob.glob('ref/src_*.wav')):
    for t in sorted(glob.glob('ref/tgt_*.wav')):
        n=os.path.basename(s)[4:-4]+'__'+os.path.basename(t)[4:-4]; torch.manual_seed(7); w=m.generate(s,target_voice_path=t); sf.write(f'out/{n}.wav',w.squeeze().numpy(),m.sr); print(n,flush=True)
