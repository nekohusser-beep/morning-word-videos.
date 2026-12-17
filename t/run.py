from huggingface_hub import hf_hub_download
import re
s=open(hf_hub_download("MiniMaxAI/MiniMax-H3-Turbo-Lora","app.py",repo_type="space")).read()
open("out/app.py","w").write(s); print(len(s))
