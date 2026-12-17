import re,time,shutil,os
from gradio_client import Client,handle_file
app="MiniMaxAI/MiniMax-H3-Turbo-Lora"
c=Client(app,verbose=False)
from huggingface_hub import hf_hub_download
s=open(hf_hub_download(app,"app.py",repo_type="space")).read()
labs=re.findall(r'"(\d+x\d+ · 9:16[^"]*)"',s); print(labs)
cv=labs[0]
P={l.split("@")[1][:2]:l.split("|",1)[1].strip() for l in open("t/sc.txt") if l.strip()}
for n in ("D4","D7","D1"):
    t=time.time()
    try:
        v,r,q=c.predict(P[n]+" Nobody speaks, no words, no voices talking, no music.",handle_file(f"t/{n}.png"),None,cv,5,6,42,False,"",api_name="/output_video")
        v=v.get("video") if isinstance(v,dict) else v
        shutil.copy(v,f"out/h3_{n}.mp4"); print(n,"OK",round(time.time()-t),"s",os.path.getsize(v),r,flush=True)
    except Exception as x:
        print(n,"ERR",round(time.time()-t),"s",str(x)[:500],flush=True)
