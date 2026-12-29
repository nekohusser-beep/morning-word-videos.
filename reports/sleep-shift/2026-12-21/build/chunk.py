import json,re,sys
S=sys.argv[1]
def sents(t): return [x.strip() for x in re.split(r'(?<=[.?!])\s+(?=["A-Z])|(?<=[.?!]")\s+(?=["A-Z])',t) if x.strip()]
SPLIT=('The fourth reason is the mirror.','Now, pray with me.')
def say(t): return re.sub(r'\bLORD\'s','Lord\'s',t.replace('"','')).replace('LORD','Lord').replace('Saviour','Savior').replace('thirty-one','thirty one')
allc=[]
for p,f in dict(m='morning-script-feel-unloved',n='night-script-too-tired-to-pray',a='kofi-short-a-first-ten',b='kofi-short-b-quit-by-january',x='extra').items():
    L=json.load(open(f'{S}/{f}.json'));T=[];C=[]
    for l in L:
        ss=sents(l['text']); inq=False; out=[]
        T.append({**l,'t0':0,'t1':0,'sents':[{'text':s,'t0':0,'t1':0,'quote':s.startswith('"')} for s in ss]})
        cur=[]
        def flush():
            global cur
        groups=[];cur=[]
        for k,s in enumerate(ss):
            if cur and (sum(len(ss[i]) for i in cur)+len(s)>200 or ss[cur[-1]] in SPLIT): groups.append(cur);cur=[]
            cur.append(k)
        groups.append(cur)
        for g,si in enumerate(groups): C.append({'id':f"{p}{l['i']:02d}_{g:02d}",'li':l['i'],'si':si,'text':say(' '.join(ss[k] for k in si))})
    json.dump(T,open(f'{S}/{p}_tl.json','w'),indent=1);json.dump(C,open(f'{S}/{p}_chunks.json','w'),indent=1);allc+=C
    print(p,len(C),max(len(c['text']) for c in C),sum(len(c['text'].split()) for c in C))
json.dump(allc,open(f'{S}/ny_chunks.json','w'),indent=1);print(len(allc))
