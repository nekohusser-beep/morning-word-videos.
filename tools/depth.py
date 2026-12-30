import glob,os,numpy as np,torch
from PIL import Image
from transformers import pipeline
os.makedirs('out',exist_ok=True); p=pipeline('depth-estimation',model='depth-anything/Depth-Anything-V2-Base-hf',device='cpu')
for f in sorted(glob.glob('ref/*_f.jpg')):
    im=Image.open(f).convert('RGB'); d=p(im)['predicted_depth'].squeeze()[None,None].float(); d=torch.nn.functional.interpolate(d,size=im.size[::-1],mode='bicubic')[0,0].numpy()
    a,b=np.percentile(d,[.5,99.5]); Image.fromarray((((d-a)/(b-a)).clip(0,1)*65535).astype(np.uint16)).save('out/'+os.path.basename(f).replace('_f.jpg','_d.png')); print(f,flush=True)
