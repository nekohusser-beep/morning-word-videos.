# crop the still sheet, soften readable labels, save 1088x1920 pictures. argv: sheet outdir
import cv2,sys,os,numpy as np
s=cv2.imread(sys.argv[1]);o=sys.argv[2];os.makedirs(o,exist_ok=True)
n='s08a s08b s04a s04b s11a s11b s10a s10b s09a s09b s07a s07b s06a s06b s05a s05b s03a s03b s02a s02b s01a s01b ma mb'.split()
P=dict(s01='s01b',s02='s02b',s03='s03b',s04='s04a',s05='s05a',s06='s06a',s07='s07a',s08='s08a',s09='s09b',s10='s10b',s11='s11b')
B={'s02':[(66,434,72,18),(175,460,125,30),(180,436,60,22),(85,445,60,420)],'s06':[(0,490,42,110)],'s07':[(20,455,100,35),(30,680,90,25)]}
for k,v in P.items():
    i=n.index(v);a=s[i//6*1376:i//6*1376+1376,i%6*768:i%6*768+768].copy()
    for x,y,w,h in B.get(k,[]):
        m=np.zeros(a.shape[:2],np.float32);m[y:y+h,x:x+w]=1;m=cv2.GaussianBlur(m,(0,0),4)[...,None]
        a=(a*(1-m)+cv2.GaussianBlur(a,(0,0),8)*m).astype(np.uint8)
    a=cv2.resize(a,(1088,1949),interpolation=cv2.INTER_LANCZOS4)[14:1934]
    a=cv2.addWeighted(a,1.35,cv2.GaussianBlur(a,(0,0),1.6),-.35,0)
    cv2.imwrite(f'{o}/{k}.jpg',a,[1,96])
