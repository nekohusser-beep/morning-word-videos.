"""Rebuild the *_tl.json files a chunked pack needs from its old work-branch timelines (Dec 25 2026 voice fix).
prep_pack_tl.py DIR   (DIR has ny_chunks.json and old_m_timeline.json / old_n_timeline.json)
Long lines come from the old timeline (same order as chunk li); x lines are the extra chunks, one sentence each."""
import json,sys,os
D=sys.argv[1];J=json.load(open(D+'/ny_chunks.json'))
for t in 'mn':
    f=f'{D}/old_{t}_timeline.json'
    if not os.path.exists(f): continue
    T=json.load(open(f));out=[dict(i=i,sec=l['sec'],screen=l['screen'],sents=[dict(text=s['text'],quote=s.get('quote',False)) for s in l['sents']]) for i,l in enumerate(T)]
    for j in J:
        if j['id'][0]==t: assert j['li']<len(out) and max(j['si'])<len(out[j['li']]['sents']),(j['id'],'does not fit the old timeline')
    json.dump(out,open(f'{D}/{t}_tl.json','w'),indent=1);print(t,len(out),'lines')
X=sorted([j for j in J if j['id'][0]=='x'],key=lambda j:j['li']);n=max([j['li'] for j in X],default=-1)+1
xt=[dict(i=i,sec=i,screen='',sents=[]) for i in range(n)]
for j in X: xt[j['li']]['sents']=[dict(text=j['text'],quote=False)];j['si']=[0]
json.dump(xt,open(f'{D}/x_tl.json','w'),indent=1);json.dump(J,open(D+'/ny_chunks.json','w'),indent=1);print('x',n,'lines')
