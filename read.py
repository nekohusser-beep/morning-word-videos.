import sys,os,json
sys.path.insert(0,"tools/yt-push"); import yt_push as Y
tok=Y.get_token(False); yt=Y.YT(key=os.environ.get("YOUTUBE_API_KEY","").strip(),token=tok)
st,js=yt.get("videos",{"part":"snippet,contentDetails","id":"sySDddc8YMw"})
it=js["items"][0]; json.dump({"title":it["snippet"]["title"],"description":it["snippet"]["description"],"duration":it["contentDetails"]["duration"]},open("out/live.json","w"),ensure_ascii=False,indent=1)
print("live read", st, it["contentDetails"]["duration"])
st,js=yt.get("captions",{"part":"snippet","videoId":"sySDddc8YMw"}); print("captions.list",st,json.dumps(js)[:800])
if st==200:
  json.dump(js,open("out/captions_list.json","w"),indent=1)
  for c in js.get("items",[]):
    import urllib.request
    req=urllib.request.Request(Y.API+"/captions/"+c["id"]+"?tfmt=srt",headers=yt._h())
    try:
      d=urllib.request.urlopen(req).read(); open("out/cap_%s_%s.srt"%(c["snippet"]["language"],c["snippet"]["trackKind"]),"wb").write(d); print("downloaded",c["id"],len(d))
    except Exception as e: print("download fail",c["id"],e)
