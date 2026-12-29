import numpy as np
from PIL import Image
STOPS_FIRE=[(0,(6,0,0)),(0.35,(120,14,4)),(0.7,(240,96,10)),(1.0,(255,212,110))]
def ramp(src,dst,stops=STOPS_FIRE,lo=0.25,hi=0.95,gamma=1.5):
    a=np.asarray(Image.open(src).convert('L')).astype(np.float32)/255
    a=np.clip((a-lo)/(hi-lo),0,1)**gamma
    xs=[s[0] for s in stops]; out=np.zeros(a.shape+(3,),np.float32)
    for c in range(3): out[...,c]=np.interp(a,xs,[s[1][c] for s in stops])
    Image.fromarray(np.clip(out,0,255).astype(np.uint8)).save(dst,quality=95)
