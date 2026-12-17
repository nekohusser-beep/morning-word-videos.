import asyncio,json,inspect
from sellbird.collectors import discover as D
P=D.OpenStreetMap
print([n for n,_ in inspect.getmembers(P) if not n.startswith('__')]); print(inspect.signature(P.__init__))
m=[n for n in('search','fetch','discover','run','query') if hasattr(P,n)];print(m)
for n in m:print(n,inspect.signature(getattr(P,n)))
import httpx
async def go():
    try:p=P({})
    except TypeError:p=P()
    out=[]
    for town,c in(("Kinston, NC","35.2627,-77.5816,12"),("Summerville, SC","33.0185,-80.1756,12")):
        for term in("restaurant","auto repair","hair salon","plumber","landscaping","dentist"):
            q=D.DiscoveryQuery(term=term,location=town,coordinate=c,limit=60)
            try:
                r=p.fetch(httpx.AsyncClient(headers={'User-Agent':'sellbird-trial'}),{},q)
                if inspect.isasyncgen(r):r=[x async for x in r]
                else:
                    r=await r
                r=list(r if not isinstance(r,tuple) else r[0])
                out+=[dict(town=town,term=term,name=b.name,phone=b.phone,website=b.website or b.domain,has_website=b.has_website) for b in r];print(town,term,len(r),sum(1 for b in r if b.has_website is False or not(b.website or b.domain)))
            except Exception as e:print(town,term,'ERR',type(e).__name__,str(e)[:200])
            await asyncio.sleep(3)
    json.dump(out,open('leads.json','w'),indent=0)
asyncio.run(go())
