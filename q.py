import os,json,requests,base64,hashlib
from cryptography.fernet import Fernet
v=json.loads(Fernet(base64.urlsafe_b64encode(hashlib.sha256(('etsy-push|'+os.environ['VAULT_KEY'].strip()).encode()).digest())).decrypt(open('tools/etsy-push/vault.enc','rb').read()))
h={"x-api-key":v["keystring"]+":"+v["shared_secret"]};A="https://openapi.etsy.com/v3/application"
out={}
for i in [4577261163,4590487698,4504651911,4591806225,4556227186,4638312791]:
    r=requests.get(f"{A}/listings/{i}",headers=h,timeout=30); d=r.json()
    out[i]={"http":r.status_code,**{k:d.get(k) for k in ("state","title","description","url","quantity","is_digital","tags","views")}}
    print(i,r.status_code,d.get("state"),str(d.get("title"))[:80])
os.makedirs('o',exist_ok=True);json.dump(out,open('o/r.json','w'),indent=1)
