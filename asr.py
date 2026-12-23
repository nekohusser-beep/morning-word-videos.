import json
from faster_whisper import WhisperModel
m=WhisperModel("medium.en",compute_type="int8")
segs,_=m.transcribe("a.wav",language="en",vad_filter=False)
o=[{"t0":round(s.start,2),"t1":round(s.end,2),"text":s.text.strip()} for s in segs]
json.dump(o,open("out/segments.json","w"),indent=0,ensure_ascii=False); print(len(o))
