from huggingface_hub import HfApi
from gradio_client import Client
import json
A=HfApi()
for q in ("minimax-h3","minimax h3 turbo"):
    for s in A.list_spaces(search=q,sort="likes",limit=12,expand=["runtime","likes"]):
        r=s.runtime; print(q,"|",s.id,"|",getattr(r,"stage",None),"|",getattr(r,"hardware",None),"|",s.likes)
for i in ("MiniMaxAI/MiniMax-H3-Turbo-Lora",):
    try:
        c=Client(i,verbose=False); d=c.view_api(return_format="dict")
        for n,e in d["named_endpoints"].items():
            print("\n##",i,n)
            for p in e["parameters"]: print("  ",p.get("parameter_name"),"|",p.get("label"),"|",p.get("parameter_default"),"|",str(p.get("python_type"))[:160])
            print("   ->",[ (x.get("label"),x.get("component")) for x in e["returns"]])
    except Exception as x: print(i,"ERR",repr(x)[:400])
