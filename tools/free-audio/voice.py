import asyncio, json, os, edge_tts
L = json.load(open('tools/free-audio/lines.json'))
V = {'andrew-young':('en-US-AndrewNeural','+28Hz'),'brian-young':('en-US-BrianNeural','+28Hz'),'roger':('en-US-RogerNeural','+25Hz'),'ana':('en-US-AnaNeural','-15Hz')}
async def go():
    for k,(v,p) in V.items():
        os.makedirs(f'out/{k}', exist_ok=True)
        for i, t in enumerate(L):
            t=t.replace('LORD','Lord')
            for _ in range(4):
                try: await edge_tts.Communicate(t, v, rate='+2%', pitch=p).save(f'out/{k}/{i:02d}.mp3'); break
                except Exception as e: print(k, i, e); await asyncio.sleep(3)
asyncio.run(go())
