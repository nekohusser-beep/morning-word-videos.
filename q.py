import json,requests,os
seeds=["how to agree with your spouse","amos 3:3 marriage","can two walk together","how to be on the same page with your spouse","husband and wife not on the same page","how to pray together as a couple","what does the bible say about agreement in marriage","marriage feels like roommates","how to have unity in marriage","when your spouse won't pray with you"]
out={}
for s in seeds:
    try:
        r=requests.get("https://suggestqueries.google.com/complete/search",params={"client":"firefox","q":s},timeout=20); g=r.json()[1]
    except Exception as e: g=str(e)
    try:
        r=requests.get("https://suggestqueries.google.com/complete/search",params={"client":"firefox","ds":"yt","q":s},timeout=20); y=r.json()[1]
    except Exception as e: y=str(e)
    out[s]={"google":g,"youtube":y}; print(s,"|",g,"|",y)
os.makedirs('o',exist_ok=True);json.dump(out,open('o/r.json','w'),indent=1)
