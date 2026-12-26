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
Q=['storm', 'stormy', 'thunder', 'lightning', 'strong wind', 'windy', 'blizzard', 'snowstorm', 'snow storm', 'heavy rain', 'rain storm', 'rainstorm', 'hurricane', 'waves crashing', 'rough sea', 'boat in', 'fishing boat', 'sailboat', 'power outage', 'blackout', 'flashlight', 'candle', 'storm cloud', 'dark clouds', 'tornado', 'flood', 'window rain', 'rain on window', 'calm sea', 'calm lake', 'still water', 'sunrise', 'racing', 'anxious', 'anxiety', 'worried', 'overthink', 'stress', 'insomnia', 'sleepless', 'awake in bed', 'waking up', 'alarm clock', 'morning coffee', 'bills', 'calculator', 'money', 'phone call', 'headache', 'sinking', 'drowning', 'reaching hand', 'helping hand', 'pulling up', 'lighthouse', 'rock', 'cliff', 'sleeping peacefully', 'tucked', 'praying']
rows=[]
for q in Q:
    m=d[T.str.contains(q,regex=False)]
    for _,r in m.head(80).iterrows():
        id=re.search(r'-(\d+)/?$',str(r['loc']));
        rows.append((q,id.group(1) if id else '',str(r['title'])[:100],str(r['description'])[:120].replace('\t',' ').replace('\n',' ')))
pd.DataFrame(rows).to_csv('res.tsv',sep='\t',index=False,header=False)
print(len(rows))
