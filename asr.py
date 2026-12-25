import sys,re,json,difflib,glob,os
from faster_whisper import WhisperModel
m=WhisperModel('large-v3',compute_type='int8')
N=lambda t:[x for x in (re.sub(r"[^a-z0-9']","",y) for y in t.lower().replace("’","'").replace("-"," ").split()) if x]
out={}
for w in sorted(glob.glob('a/*.wav')):
    r=os.path.basename(w)[:-4];srt=open(f'a/{r}.srt').read()
    S=' '.join(l for l in srt.splitlines() if l.strip() and not l.strip().isdigit() and '-->' not in l)
    H=' '.join(x.text for x in m.transcribe(w,language='en',beam_size=5)[0])
    R_,H_=N(S),N(H);sm=difflib.SequenceMatcher(None,R_,H_,autojunk=False);k=sum(b.size for b in sm.get_matching_blocks())
    miss=[' '.join(R_[a:b]) for o,a,b,c,d in sm.get_opcodes() if o in('delete','replace')]
    out[r]=dict(match=f'{k}/{len(R_)}',pct=round(100*k/len(R_),1),missed=miss);print(r,out[r],flush=True)
json.dump(out,open('asr.json','w'),indent=1)
