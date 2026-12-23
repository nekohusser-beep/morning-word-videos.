import os,json,requests,datetime as dt,base64,hashlib
from cryptography.fernet import Fernet
v=json.loads(Fernet(base64.urlsafe_b64encode(hashlib.sha256(('etsy-push|'+os.environ['VAULT_KEY'].strip()).encode()).digest())).decrypt(open('tools/etsy-push/vault.enc','rb').read()))
h={"x-api-key":v["keystring"]+":"+v["shared_secret"]};A="https://openapi.etsy.com/v3/application"
T=lambda x: dt.datetime.utcfromtimestamp(x).isoformat() if x else None
sid=requests.get(f"{A}/listings/4636761518",headers=h,timeout=30).json()["shop_id"]
shop=requests.get(f"{A}/shops/{sid}",headers=h,timeout=30).json()
out={"shop":{k:shop.get(k) for k in ("shop_name","listing_active_count","digital_listing_count","transaction_sold_count","num_favorers","is_vacation","url")},"active":[]}
off=0
while True:
    rr=requests.get(f"{A}/shops/{sid}/listings/active",params={"limit":100,"offset":off},headers=h,timeout=60); r=rr.json(); print(rr.status_code,str(r)[:300])
    for d in r.get("results",[]):
        out["active"].append({"id":d["listing_id"],"title":d["title"][:90],"orig_created":T(d.get("original_creation_timestamp")),"state_ts":T(d.get("state_timestamp")),"ends":T(d.get("ending_timestamp")),"views":d.get("views"),"favs":d.get("num_favorers"),"auto_renew":d.get("should_auto_renew"),"qty":d.get("quantity"),"type":d.get("listing_type")})
    off+=100
    if off>=r.get("count",0): break
os.makedirs('o',exist_ok=True);json.dump(out,open('o/r.json','w'),indent=1);print(out["shop"],len(out["active"]))
