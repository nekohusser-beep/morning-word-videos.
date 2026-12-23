import json,re,urllib.request,os
os.makedirs("out",exist_ok=True)
def get(u,data=None,h={}):
    r=urllib.request.Request(u,data=data,headers={"User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/131 Safari/537.36","Accept-Language":"en-US",**h})
    return urllib.request.urlopen(r,timeout=120).read().decode("utf-8","replace")
# 1 firecrawl keyless
try:
    body=json.dumps({"url":"https://www.youtube.com/watch?v=sySDddc8YMw","formats":["markdown"]}).encode()
    raw=get("https://api.firecrawl.dev/v2/scrape",data=body,h={"Content-Type":"application/json"})
    open("out/firecrawl.json","w").write(raw); print("firecrawl ok",len(raw))
except Exception as e: print("firecrawl fail",e)
# 2 watch page caption tracks
try:
    html=get("https://www.youtube.com/watch?v=sySDddc8YMw&hl=en&gl=US")
    m=re.search(r'"captionTracks":(\[.*?\])',html); print("tracks", bool(m))
    if m:
        tr=json.loads(m.group(1)); open("out/tracks.json","w").write(json.dumps(tr,indent=1))
        for t in tr:
            u=t["baseUrl"]+"&fmt=json3"; d=get(u); open("out/tt_%s.json"%t.get("vssId","x").replace(".",""),"w").write(d); print("tt",t.get("vssId"),len(d))
except Exception as e: print("watch fail",e)
