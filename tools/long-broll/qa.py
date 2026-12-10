#!/usr/bin/env python3
"""Final-file checks: Whisper transcript of the finished audio vs the script, line by line; contact sheet; streams; loudness.
Usage: qa.py WORKDIR final.mp4 [model]"""
import json, re, subprocess, sys, difflib
D, F = sys.argv[1], sys.argv[2]; M = sys.argv[3] if len(sys.argv) > 3 else "medium.en"
T = json.load(open(f"{D}/timeline.json"))
out = []
def norm(w): return re.sub(r"[^a-z0-9']", "", w.lower().replace("’", "'"))
NUM = {"1": "one", "2": "two", "3": "three", "4": "four", "5": "five"}
from faster_whisper import WhisperModel
m = WhisperModel(M, compute_type="int8")
segs, _ = m.transcribe(F, word_timestamps=True, language="en", beam_size=5, condition_on_previous_text=False)
hw = [{"w": x.word.strip(), "t": x.start} for s in segs for x in s.words]
open(f"{D}/qa_transcript.txt", "w").write(" ".join(x["w"] for x in hw))
hyp = [NUM.get(norm(x["w"]), norm(x["w"])) for x in hw]; hyp_i = [i for i, x in enumerate(hyp) if x]
hyp = [hyp[i] for i in hyp_i]
ref, owner = [], []
for li, l in enumerate(T):
    for w in l["text"].split():
        n = norm(w)
        if n: ref.append(n); owner.append(li)
sm = difflib.SequenceMatcher(None, ref, hyp, autojunk=False)
bad = {}
for op, a0, a1, b0, b1 in sm.get_opcodes():
    if op == "equal": continue
    li = owner[a0] if a0 < len(owner) else owner[-1]
    bad.setdefault(li, []).append(f"{op}: script '{' '.join(ref[a0:a1])}' / heard '{' '.join(hyp[b0:b1])}'")
ok = sum(n for _, _, n in sm.get_matching_blocks())
out.append(f"WHISPER {M}: {ok}/{len(ref)} script words matched in order ({100*ok/len(ref):.1f}%)")
for li, l in enumerate(T):
    out.append(f"L{li:02d} {'OK ' if li not in bad else 'DIFF'} {l['text'][:70]}")
    for b in bad.get(li, []): out.append("      " + b)
# streams + loudness
pr = subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "stream=index,codec_type,codec_name,width,height,r_frame_rate,sample_rate,channels,duration:format=duration,size,bit_rate", "-of", "default=nw=1", F], text=True)
out.append("FFPROBE\n" + pr)
e = subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", "-i", F, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
out.append("LOUDNESS\n" + e[e.rindex("Summary:"):])
open(f"{D}/qa.txt", "w").write("\n".join(out) + "\n")
print("\n".join(out))
