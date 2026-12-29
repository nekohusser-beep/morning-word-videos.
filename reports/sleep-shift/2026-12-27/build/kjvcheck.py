import json,re,sys
B=json.load(open('/tmp/claude-0/-home-claude-morning-word-videos-/ee397e9b-3446-5804-9173-10485614b990/scratchpad/kjv/en_kjv.json',encoding='utf-8-sig'))
names={b['name'].lower():b for b in B}
def verse(ref):
    ref=re.sub(r'^Psalm ','Psalms ',ref)
    m=re.match(r'(.+?) (\d+):(\d+)',ref.strip()); b=names[m.group(1).lower()]; return re.sub(r'[{}]','',b['chapters'][int(m.group(2))-1][int(m.group(3))-1])
norm=lambda s:re.sub(r'\s+',' ',s.replace('’',"'")).strip()
bad=0
for f in sys.argv[1:]:
    for l in json.load(open(f)):
        for q in re.findall(r'"(.*?)"',l['text']):
            ref=l['screen'].title().replace('2 Corinthians','2 Corinthians')
            try: v=verse(l['screen'].title())
            except Exception as e: print('NOREF',l['screen'],q[:40]); continue
            ok=norm(q) in norm(v) or norm(q).rstrip(':;,')==norm(v).rstrip(':;,.')
            if not ok: bad+=1; print('MISMATCH',l['screen'],'\n Q:',q,'\n V:',v)
            else: print('ok',l['screen'])
print('bad',bad)
