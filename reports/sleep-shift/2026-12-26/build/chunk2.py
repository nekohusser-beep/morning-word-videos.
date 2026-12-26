import json,re
def sents(text):
    out=[]
    for part in re.split(r'(".*?")',text):
        if not part.strip(): continue
        if part.lstrip()[0]=='"' and part.rstrip()[-1]=='"' and part.count('"')==2:
            # split long quotes at ; or : or .
            q=part.strip()
            if len(q)>185:
                ps=re.split(r'(?<=[;:.?])\s+',q);acc=''
                for p in ps:
                    if acc and len(acc)+len(p)>175: out.append(dict(text=acc,quote=True));acc=p
                    else: acc=(acc+' '+p).strip()
                if acc: out.append(dict(text=acc,quote=True))
            else: out.append(dict(text=q,quote=True))
        else:
            isq=part.count('"')==1
            out+=[dict(text=x.strip(),quote=isq) for x in re.findall(r'[^.?!]+[.?!]*',part) if x.strip()]
    return out
tts=lambda t:t.replace('"','').replace('LORD','Lord').replace('’',"'").strip()
def build(tag,lines):
    CH=[];LN=[]
    for l in lines:
        ss=sents(l['text']);cur=[];ids=[]
        def flush():
            if cur:
                cid=f"{tag}{l['i']:02d}_{len(ids):02d}";CH.append(dict(id=cid,li=l['i'],text=' '.join(tts(ss[k]['text']) for k in cur)));ids.append(cid);cur.clear()
        for k,s in enumerate(ss):
            if cur and len(' '.join(ss[j]['text'] for j in cur+[k]))>185: flush()
            cur.append(k)
        flush()
        if len(ids)>1 and len(CH[-1]['text'])<40:
            last=CH.pop();ids.pop();CH[-1]['text']+=' '+last['text']
        LN.append(dict(i=l['i'],sec=l['sec'],screen=l['screen'],text=l['text'],ids=ids))
    return CH,LN
allc=[];LNS={}
ny=json.load(open('ny_timeline.json'))
for l in ny:
    l['text']=l['text'].replace('from the table next Christmas','from the table this time next year')
src={'m':json.load(open('m_lines.json')),'n':json.load(open('n_lines.json')),'y':[dict(i=l['i'],sec=l['sec'],screen=l['screen'],text=l['text']) for l in ny]}
X=json.load(open('extras.json'));src['x']=[dict(i=k,sec=k,screen='',text=t) for k,t in enumerate(X)]
for tag,L in src.items():
    CH,LN=build(tag,L);allc+=CH;LNS[tag]=LN;print(tag,len(LN),'lines',len(CH),'chunks',max(len(c['text']) for c in CH))
json.dump(allc,open('ny_chunks.json','w'),indent=1,ensure_ascii=False);json.dump(LNS,open('lines_all.json','w'),indent=1,ensure_ascii=False)
print(len(allc),sum(len(c['text']) for c in allc))
