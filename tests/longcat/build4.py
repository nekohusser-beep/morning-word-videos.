# Rebuild "Where'd You Get That?" with Nodaro LongCat lip-sync clips; keeps original audio, phone shot, end card, tag and captions (keyed from the original).
import cv2, numpy as np, subprocess, sys, os
M="/tmp/it/in/ad2.mp4"; D=sys.argv[1]; OUT=sys.argv[2]
FPS=30; W,H=1080,1920
segs=[(0,3.3,'b1',0.0),(3.3,7.8,'c1',0.0),(7.8,10.9,'b2',0.0),(10.9,13.5667,None,0),(13.5667,16.2667,'b3',0.0),(16.2667,17.9667,'c2',0.0),(17.9667,20.1667,'b4',0.0),(20.1667,23.1667,None,0)]
LOGO={'b':(255,860,850,1380),'c':(255,850,925,1330)}
ref={'b':cv2.imread(D+'/ref_b.png'),'c':cv2.imread(D+'/ref_c.png')}
def frames(p):
    cap=cv2.VideoCapture(p); fs=[]
    while True:
        ok,f=cap.read()
        if not ok: break
        fs.append(f)
    return fs, cap.get(cv2.CAP_PROP_FPS) or 24
import glob
clips={}
for k in ['b1','b2','b3','b4','c1','c2']:
    clips[k]=frames(f"{D}/lc_{k}.mp4")
orig,_=frames(M)
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',M,'-map','0:v','-map','1:a','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-c:a','copy','-shortest',OUT],stdin=subprocess.PIPE)
k3=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(13,13))
for i,o in enumerate(orig):
    t=i/FPS; s=[x for x in segs if x[0]<=t<x[1]+1e-6]; s=s[0] if s else segs[-1]
    if s[2] is None: p.stdin.write(o.tobytes()); continue
    fs,cf=clips[s[2]]; j=min(int((t-s[0]+s[3])*cf),len(fs)-1)
    g=cv2.resize(fs[j],(W,H),interpolation=cv2.INTER_LANCZOS4)
    r=ref[s[2][0]]
    # put the real shirt print back: track the chest shift, paste the logo from the clean still
    x0,y0,x1,y1=LOGO[s[2][0]]
    a=cv2.cvtColor(r[y0-150:y1+150,x0-150:x1+150],cv2.COLOR_BGR2GRAY).astype(np.float32)
    b=cv2.cvtColor(g[y0-150:y1+150,x0-150:x1+150],cv2.COLOR_BGR2GRAY).astype(np.float32)
    (dx,dy),_=cv2.phaseCorrelate(a,b); dx=float(np.clip(dx,-60,60)); dy=float(np.clip(dy,-60,60))
    M=np.float32([[1,0,dx],[0,1,dy]]); sh=cv2.warpAffine(r,M,(W,H))
    lm=np.zeros((H,W),np.uint8); cv2.ellipse(lm,(int((x0+x1)/2+dx),int((y0+y1)/2+dy)),(int((x1-x0)/2),int((y1-y0)/2)),0,0,360,255,-1)
    lm=cv2.GaussianBlur(lm,(61,61),0).astype(np.float32)[...,None]/255
    g=(sh*lm+g*(1-lm)).astype(np.uint8)
    capbox=np.zeros(o.shape[:2],bool); capbox[630:830,150:930]=True
    if s[2][0]=='c':
        d=cv2.absdiff(o,r).max(axis=2)>60
        dk=cv2.dilate((o.max(axis=2)<70).astype(np.uint8),np.ones((27,27),np.uint8)).astype(bool)
        white=(o.min(axis=2)>232)&capbox&dk&(d|True)
    else:
        white=(o.min(axis=2)>238)&(cv2.absdiff(o,r).max(axis=2)>50)
    wm=white.astype(np.uint8)*255
    wm=cv2.morphologyEx(wm,cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
    near=cv2.dilate(wm,k3)
    dark=(o.max(axis=2)<80).astype(np.uint8)*255
    m=cv2.bitwise_or(wm,cv2.bitwise_and(near,dark))
    m[1400:]=0  # captions never this low
    m[62:118,24:322]=255  # AFTER CHURCH tag
    mf=cv2.GaussianBlur(m,(3,3),0).astype(np.float32)[...,None]/255
    out=(o*mf+g*(1-mf)).astype(np.uint8)
    p.stdin.write(out.tobytes())
p.stdin.close(); p.wait(); print("ok",OUT)
