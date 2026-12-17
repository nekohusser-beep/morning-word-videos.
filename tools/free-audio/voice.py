import asyncio, json, os, edge_tts
L = json.load(open('tools/free-audio/lines.json'))
async def go():
    for v in ('en-US-AndrewNeural', 'en-US-ChristopherNeural'):
        os.makedirs(f'out/{v}', exist_ok=True)
        for i, t in enumerate(L):
            for k in range(4):
                try: await edge_tts.Communicate(t, v, rate='+4%').save(f'out/{v}/{i:02d}.mp3'); break
                except Exception as e: print(v, i, e); await asyncio.sleep(3)
asyncio.run(go())
