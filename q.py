import os,json,urllib.request,urllib.parse
K=os.environ['YOUTUBE_API_KEY'];os.makedirs('o',exist_ok=True)
def g(ep,**p):
    p['key']=K;return json.load(urllib.request.urlopen('https://www.googleapis.com/youtube/v3/'+ep+'?'+urllib.parse.urlencode(p)))
out={}
for cid in ['UC6ITJIW6jgrrP5irR7WoHrw','UCGPfHvUQ0tQdmqMztZXbTdw']:
    ch=g('channels',part='snippet,statistics,contentDetails',id=cid)['items'][0]
    up=ch['contentDetails']['relatedPlaylists']['uploads'];ids=[];tok=None
    for _ in range(6):
        r=g('playlistItems',part='contentDetails',playlistId=up,maxResults=50,**({'pageToken':tok} if tok else {}))
        ids+=[i['contentDetails']['videoId'] for i in r['items']];tok=r.get('nextPageToken')
        if not tok: break
    vids=[]
    for i in range(0,len(ids),50):
        for v in g('videos',part='snippet,statistics,contentDetails',id=','.join(ids[i:i+50]))['items']:
            vids.append(dict(id=v['id'],t=v['snippet']['title'],d=v['snippet']['publishedAt'][:10],views=int(v['statistics'].get('viewCount',0)),dur=v['contentDetails']['duration'],desc=v['snippet']['description'][:400]))
    out[cid]=dict(name=ch['snippet']['title'],subs=ch['statistics'].get('subscriberCount'),videos=ch['statistics'].get('videoCount'),desc=ch['snippet']['description'][:600],list=vids)
json.dump(out,open('o/ch.json','w'),indent=1,ensure_ascii=False)
