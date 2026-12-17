import os,subprocess,shutil,time,json
from gradio_client import Client,handle_file
os.makedirs('out',exist_ok=True)
tok=os.environ.get('HF_TOKEN') or None
def cl():
    for k in ('token','hf_token'):
        try: return Client('Lightricks/LTX-2-3',**({k:tok} if tok else {}))
        except TypeError: pass
c=cl()
json.dump(c.view_api(return_format='dict'),open('out/api.json','w'),indent=1,default=str)
P=["Cinematic film shot, early morning, ancient near east. One priest with a long beard, wearing a long white linen robe and a white cloth head covering, stands on dry ground in front of a giant ancient city wall of rough stone blocks. He lifts a curved ram's horn shofar to his mouth and blows it. His robe moves in the wind, dust drifts in warm light. Nobody else in the frame. Slow camera push toward the wall. Deep sound of a ram's horn.",
"The same continuous shot. The priest keeps blowing the ram's horn. Behind him long cracks race up the giant stone wall, stones shake loose, and the whole wall breaks apart and falls down flat in a huge roll of dust. The camera holds steady. Loud rumble of falling stone.",
"The same continuous shot. The dust slowly clears in golden sunlight and shows only low heaps of broken stone where the wall stood. The priest lowers the ram's horn and bows his head. Quiet wind."]
img=None;log=[]
for i,p in enumerate(P):
    ok=False
    for d in (5.0,3.0):
        for a in range(2):
            t=time.time()
            try:
                r=c.predict(handle_file(img) if img else None,p,d,False,42+a,False,1536,1024,api_name='/generate_video')
                v=r[0] if isinstance(r,(list,tuple)) else r
                if isinstance(v,dict): v=v.get('video') or v.get('path')
                f=f'out/c{i+1}.mp4'; shutil.copy(v,f); ok=True
                log.append(dict(clip=i+1,dur=d,wait=round(time.time()-t,1),ok=1)); print(log[-1],flush=True); break
            except Exception as e:
                log.append(dict(clip=i+1,dur=d,wait=round(time.time()-t,1),err=str(e)[:400])); print(log[-1],flush=True); time.sleep(20)
        if ok: break
    if not ok: break
    img=f'out/last{i+1}.png'
    subprocess.run(['ffmpeg','-v','error','-y','-sseof','-0.1','-i',f,'-update','1',img],check=True)
json.dump(log,open('out/log.json','w'),indent=1)
