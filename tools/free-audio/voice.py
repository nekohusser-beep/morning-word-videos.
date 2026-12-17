import asyncio, json, os, edge_tts
L = json.load(open('tools/free-audio/lines.json'))
async def go():
    for ep, ls in L.items():
        os.makedirs(f'out/{ep}', exist_ok=True)
        for i, t in enumerate(ls):
            for k in range(4):
                try: await edge_tts.Communicate(t, 'en-US-AndrewNeural', rate='+2%').save(f'out/{ep}/{i:02d}.mp3'); break
                except Exception as e: print(ep, i, e); await asyncio.sleep(3)
asyncio.run(go())
