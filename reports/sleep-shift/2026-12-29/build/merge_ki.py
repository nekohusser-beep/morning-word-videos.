"""Merge the held Kingdom Impact link jobs (Dec 27 book lines, Dec 28 sampler line) into one job,
re-based on TODAY's live descriptions so nothing changed since (e.g. Dec 28 no-pray-with-you fixes) gets overwritten.
merge_ki.py descs.json -> ki-links-merged-20261229.json + report"""
import json,sys,difflib,re
live={}
D=json.load(open(sys.argv[1]))
for v in (D if isinstance(D,list) else D.get('videos',D.get('items',[]))):
    vid=v.get('video_id') or v.get('id'); live[vid]=v
H=[]
for f in ['tools/yt-push/hold/ki-book-lines-20261227.json','tools/yt-push/hold/ki-sampler-line-20261228.json']:
    for j in json.load(open(f)): H.append((f.split('/')[-1],j))
SAMPLER='https://ko-fi.com/s/134fb6008e'; BOOK=('etsy.com/listing/4590830521','etsy.com/listing/4577261163')
out=[];rep=[]
for src,j in H:
    vid=j['video_id']; new=j['description']; L=live.get(vid)
    if not L: rep.append(dict(video_id=vid,src=src,status='NOT FOUND LIVE (private or removed?)'));continue
    old=L.get('description',''); title=L.get('title','')
    ol=old.split('\n'); nl=new.split('\n')
    added=[l for l in nl if l not in ol and l.strip()]
    removed=[l for l in ol if l not in nl and l.strip()]
    has=SAMPLER in old or any(b in old for b in BOOK)
    if has and not removed:
        rep.append(dict(video_id=vid,title=title,src=src,status='ALREADY HAS A SHOP LINK LIVE, skip'));continue
    # rebuild from live: insert the added lines where the held job put them, keep every live line
    if removed:
        # held snapshot is stale: put the added line(s) after the first paragraph of the LIVE text
        paras=old.split('\n\n'); ins='\n'.join(added)
        rebuilt='\n\n'.join([paras[0],ins]+paras[1:]) if paras and paras[0].strip() else ins+('\n\n'+old if old.strip() else '')
        status=f'STALE SNAPSHOT: {len(removed)} live line(s) the held job would have wiped; rebuilt from live'
    else:
        rebuilt=new; status='OK: live text unchanged, only the link line added'
    bad=re.findall(r'.*(?:pray (?:with|for) you|we will pray|we.ll pray).*',rebuilt,re.I)
    if bad: status+=f' | WARNING pray-with line still in live text: {bad[0][:80]}'
    assert all(l in rebuilt for l in ol if l.strip()), vid
    out.append(dict(video_id=vid,description=rebuilt))
    rep.append(dict(video_id=vid,title=title,src=src,status=status,added=added,removed_by_held=removed[:3]))
json.dump(out,open('tools/yt-push/hold/ki-links-merged-20261229.json','w'),indent=1,ensure_ascii=False)
json.dump(rep,open('reports/sleep-shift/2026-12-29/ki-merge-report.json','w'),indent=1,ensure_ascii=False)
for r in rep: print(r['video_id'],'|',r.get('title','')[:60],'|',r['status'])
print(len(out),'in merged job')
