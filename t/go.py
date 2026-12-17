import json,time,os,shutil
from gradio_client import Client,handle_file
S=json.load(open('t/shots.json')); os.makedirs('out',exist_ok=True); R=[]
c=Client('Lightricks/LTX-2-3',verbose=False)
info=c.view_api(return_format='dict',print_info=False)['named_endpoints']
json.dump(info,open('out/api.json','w'),indent=1)
for s in S:
    t=time.time(); r={'id':s['id']}
    try:
        res=c.predict(handle_file('t/'+s['img']),s['p'],s['d'],False,s.get('seed',42),False,1536,864,api_name='/generate_video')
        v=res[0] if isinstance(res,(list,tuple)) else res
        if isinstance(v,dict): v=v.get('video') or v.get('path')
        shutil.copy(v,f"out/{s['id']}.mp4"); r['ok']=True
    except Exception as e: r['err']=str(e)[:400]
    r['s']=round(time.time()-t,1); R.append(r); print(r,flush=True); json.dump(R,open('out/r.json','w'),indent=1)
    if 'quota' in r.get('err','').lower(): break
