import os,json,requests,datetime as dt,base64,hashlib
from cryptography.fernet import Fernet
v=json.loads(Fernet(base64.urlsafe_b64encode(hashlib.sha256(('etsy-push|'+os.environ['VAULT_KEY'].strip()).encode()).digest())).decrypt(open('tools/etsy-push/vault.enc','rb').read()))
h={"x-api-key":v["keystring"]+":"+v["shared_secret"]}
ids=[4556174597,4557038899,4555871971,4485247232,4555708315,4636761518,4484833135]
out=[]
for i in ids:
    r=requests.get(f"https://openapi.etsy.com/v3/application/listings/{i}",headers=h,timeout=30)
    d=r.json() if r.headers.get('content-type','').startswith('application/json') else {}
    keep={k:d.get(k) for k in ('listing_id','title','state','quantity','ending_timestamp','last_modified_timestamp','state_timestamp','creation_timestamp','is_digital','has_variations','error')}
    for k in ('ending_timestamp','last_modified_timestamp','state_timestamp','creation_timestamp'):
        if keep.get(k): keep[k]=dt.datetime.utcfromtimestamp(keep[k]).isoformat()
    keep['http']=r.status_code; out.append(keep); print(json.dumps(keep))
    if r.status_code==200 and d.get('has_variations'):
        r2=requests.get(f"https://openapi.etsy.com/v3/application/listings/{i}/inventory",headers=h,timeout=30); print(' inventory',r2.status_code,r2.text[:300])
os.makedirs('o',exist_ok=True);json.dump(out,open('o/r.json','w'),indent=1)
