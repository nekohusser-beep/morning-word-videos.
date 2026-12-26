import os,sys,json
B=os.path.abspath('m');sys.path[:0]=[B+'/tools/iqvid',B+'/tools/yt-push']
import plus
yt=plus.api();os.makedirs('o',exist_ok=True);out={}
for cid in ['UC6ITJIW6jgrrP5irR7WoHrw','UCGPfHvUQ0tQdmqMztZXbTdw']:
    ch=plus.channels(yt,[cid]).get(cid,{})
    ids=[];tok=None
    for _ in range(6):
        p={"part":"contentDetails","playlistId":"UU"+cid[2:],"maxResults":50}
        if tok:p["pageToken"]=tok
        c,js=yt.get("playlistItems",p)
        if c!=200: print('pl fail',c,str(js)[:200]);break
        ids+=[i["contentDetails"]["videoId"] for i in js.get("items",[])];tok=js.get("nextPageToken")
        if not tok:break
    out[cid]=dict(ch=ch,videos=plus.videos(yt,ids))
json.dump(out,open('o/ch.json','w'),indent=1,ensure_ascii=False,default=str)
