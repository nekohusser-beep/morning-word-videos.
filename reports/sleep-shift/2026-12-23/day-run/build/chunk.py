import json,re
def sents(text):
    # split into sentences, tracking quote state
    toks=re.split(r'(?<=[.?!])\s+(?=["A-Z])',text)
    out=[];inq=False
    for s in toks:
        q0=inq
        n=s.count('"')
        isq = q0 or s.startswith('"')
        if n%2==1: inq=not inq
        out.append({'text':s,'quote':bool(isq and (s.startswith('"') or q0))})
    # split very long ones at ; or :
    res=[]
    for s in out:
        if len(s['text'])>190:
            parts=re.split(r'(?<=[;:])\s+',s['text'])
            acc=''
            for p in parts:
                if acc and len(acc)+len(p)>170: res.append({'text':acc,'quote':s['quote']}); acc=p
                else: acc=(acc+' '+p).strip()
            if acc: res.append({'text':acc,'quote':s['quote']})
        else: res.append(s)
    return res
def tts_text(t): return t.replace('"','').replace('LORD','Lord').replace('’',"'")
def build(tag,lines):
    TL=[];CH=[]
    for l in lines:
        ss=sents(l['text']);TL.append(dict(i=l['i'],sec=l['sec'],screen=l['screen'],sents=ss))
        cur=[];ci=0
        def flush():
            nonlocal cur,ci
            if cur: CH.append(dict(id=f"{tag}{l['i']:02d}_{ci:02d}",li=l['i'],si=cur,text=' '.join(tts_text(ss[k]['text']) for k in cur))); ci+=1; cur=[]
        for k,s in enumerate(ss):
            if cur and len(' '.join(ss[j]['text'] for j in cur+[k]))>190: flush()
            cur.append(k)
        flush()
    return TL,CH
X=[ # extras for the Shorts
 "Too scared to even pray this morning?",
 "The full morning prayer, Don't Know What to Pray, is on our channel. Pray it with us.",
 "Feel like everybody left you?",
 "The full night prayer for when the house gets quiet is on our channel. Pray it with us tonight.",
]
if __name__=='__main__':
    allc=[]
    for tag,f in [('m','morning_lines.json'),('n','night_lines.json')]:
        TL,CH=build(tag,json.load(open(f)));json.dump(TL,open(f'{tag}_tl.json','w'),indent=1);allc+=CH;print(tag,len(TL),'lines',len(CH),'chunks',max(len(c['text']) for c in CH))
    xl=[dict(i=k,sec=k,screen='',text=t) for k,t in enumerate(X)]
    TL,CH=build('x',xl);json.dump(TL,open('x_tl.json','w'),indent=1);allc+=CH
    json.dump(allc,open('ny_chunks.json','w'),indent=1);print(len(allc),'chunks')
