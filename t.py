import json,os
from youtube_transcript_api import YouTubeTranscriptApi
os.makedirs('o',exist_ok=True)
ids='RI1HjAmu9l4 FlFRVL2tXzE h3Fs26zc560 nj04rx0CoAI 6jXXQctXIoE 2rV97krpDSw LdMCA6kAxeQ MWQcvVMA6Bk'.split()
api=YouTubeTranscriptApi()
for i in ids:
    try:
        t=api.fetch(i,languages=['en']);txt=' '.join(s.text for s in t)
    except Exception as e: txt='ERR '+str(e)[:300]
    open(f'o/{i}.txt','w').write(txt);print(i,len(txt),txt[:80])
