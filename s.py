import re,pandas as pd
from huggingface_hub import snapshot_download
p=snapshot_download('Corran/pexelvideos',repo_type='dataset',revision='refs/convert/parquet')
import glob
fs=[f for f in glob.glob(p+'/**/*',recursive=True) if f.endswith('.parquet')] or [f for f in glob.glob(p+'/**/*',recursive=True) if f.endswith(('.parquet','.csv','.json','.jsonl'))]
print(fs)
D=[]
for f in fs:
    if f.endswith('.parquet'): D.append(pd.read_parquet(f))
    elif f.endswith('.csv'): D.append(pd.read_csv(f))
    elif f.endswith('.jsonl'): D.append(pd.read_json(f,lines=True))
d=pd.concat(D);print(len(d),d.columns.tolist())
T=(d['title'].fillna('')+' | '+d['description'].fillna('')).str.lower()
Q=['grave','cemetery','tombstone','headstone','funeral','mourning','grief','griev','widow','old photo','photograph of','photo album','looking at a photo','memories','empty chair','condolence','sympathy','crying','tears','wiping tears','consol','comfort','reconcil','apolog','forgiv','hugging each other','embrac','sisters hugging','brothers hugging','father and son hug','mother and daughter hug','weeds','uprooting','pulling out','roots','letter','writing a letter','burning paper','releas','dove','balloon','rose on','flowers on','candle','lantern','sunrise','empty bed','rocking chair','holding hands with elderly','elderly hands','hospital bed','widower','alone at night','sleepless','pillow','window rain','rain on window','east west','horizon']
rows=[]
for q in Q:
    m=d[T.str.contains(q,regex=False)]
    for _,r in m.head(60).iterrows():
        id=re.search(r'-(\d+)/?$',str(r['loc']));
        rows.append((q,id.group(1) if id else '',str(r['title'])[:100],str(r['description'])[:120].replace('\t',' ').replace('\n',' ')))
pd.DataFrame(rows).to_csv('res.tsv',sep='\t',index=False,header=False)
print(len(rows))
