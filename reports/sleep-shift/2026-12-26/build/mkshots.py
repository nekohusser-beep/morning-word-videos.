import json,re,sys
L=json.load(open(sys.path[0]+'/../library.json'));name2={}
for i,v in L.items():
    for n in v['names']: name2[n]=i
def url(n,uhd=False):
    us=L[name2[n]]['urls']
    if uhd:
        u=[x for x in us if 'uhd_' in x]
        if not u: return None
        return sorted(u)[0]
    h=[x for x in us if re.search(r'(1920|2048|2560)_',x)] or [x for x in us if 'uhd_' in x]
    return sorted(h)[0] if h else None
def make(lines,uhd=False):
    clips={};used=set();out=[]
    for k,l in enumerate(lines):
        row=[]
        for n in l:
            b=n.split('@')[0]
            if b not in name2: raise SystemExit(f'missing {k} {b}')
            if name2[b] in used: raise SystemExit(f'dup {k} {b}')
            u=url(b,uhd)
            if not u: raise SystemExit(f'nores {k} {b}')
            used.add(name2[b]);clips[b]=u;row.append(n)
        out.append(row)
    return {"hook_cuts":[],"clips":clips,"lines":out}
