import asyncio,json,os,edge_tts
L=json.load(open('tools/lines.json')); os.makedirs('out',exist_ok=True)
V={'N':[('andrewM','en-US-AndrewMultilingualNeural','+6%'),('andrew','en-US-AndrewNeural','+6%'),('brianM','en-US-BrianMultilingualNeural','+6%')],
'W':[('avaM','en-US-AvaMultilingualNeural','+8%'),('emmaM','en-US-EmmaMultilingualNeural','+8%')],
'M':[('roger','en-US-RogerNeural','-4%'),('brianM','en-US-BrianMultilingualNeural','-4%')],
'T':[('jenny','en-US-JennyNeural','-6%'),('michelle','en-US-MichelleNeural','-6%')],
'G':[('michelle','en-US-MichelleNeural','-14%')],
'C':[('sonia','en-GB-SoniaNeural','+4%'),('emmaM','en-US-EmmaMultilingualNeural','+4%')],
'B':[('brianM','en-US-BrianMultilingualNeural','+0%'),('eric','en-US-EricNeural','+0%')],
'A':[('christopher','en-US-ChristopherNeural','-6%'),('ryan','en-GB-RyanNeural','-6%')]}
async def one(t,v,rate,f):
    for k in range(5):
        try:
            c=edge_tts.Communicate(t,v,rate=rate,boundary='WordBoundary'); W=[]
            with open(f+'.mp3','wb') as o:
                async for x in c.stream():
                    if x['type']=='audio': o.write(x['data'])
                    elif x['type']=='WordBoundary': W.append((x['text'],x['offset']/1e7,(x['offset']+x['duration'])/1e7))
            json.dump(W,open(f+'.json','w')); return
        except Exception as e: print(f,repr(e)); await asyncio.sleep(3)
async def go():
    for r in L:
        for tag,v,rate in V[r['v']]: await one(r['text'],v,rate,f"out/{r['i']:02d}_{r['v']}_{tag}")
asyncio.run(go())
