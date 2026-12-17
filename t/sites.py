import csv,re,time,sys
from scrapling.fetchers import Fetcher
rows=[]
for u in open('t/u.txt').read().split():
    d=dict(url=u)
    try:
        p=Fetcher.get(u,timeout=20,follow_redirects=True)
        h=str(p.html_content or ''); t=p.get_all_text(strip=True) or ''
        g=p.css('meta[name="generator"]::attr(content)').get() or ''
        ys=[int(y) for y in re.findall(r'(?:©|&copy;|copyright)[^<]{0,40}?(20\d\d)',h,re.I)]
        d.update(status=p.status,final=str(p.url),viewport=int(bool(p.css('meta[name="viewport"]'))),year=max(ys) if ys else '',gen=g[:50],counter=int(bool(re.search(r'hit ?counter|visitor ?counter',h,re.I))),tel=len(p.css('a[href^="tel:"]')),video=int(bool(re.search(r'<video|youtube\.com/embed|vimeo\.com',h))),form=len(p.css('form')),desc=int(bool(p.css('meta[name="description"]'))),title=(p.css('title::text').get() or '')[:90],text=len(t))
    except Exception as e: d['err']=repr(e)[:150]
    rows.append(d); time.sleep(1)
K=['url','status','final','viewport','year','gen','counter','tel','video','form','desc','title','text','err']
w=csv.DictWriter(open('/tmp/s.csv','w'),K); w.writeheader(); w.writerows(rows)
print(len(rows),'read',sum('err' not in r for r in rows),'ok')
