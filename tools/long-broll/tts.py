#!/usr/bin/env python3
"""Voice every line of lines.json with Kokoro am_michael (the channel's long-video narrator), one sentence per call.
Writes voice.wav (24 kHz mono) + timeline.json (start/end of every sentence and line).
Usage: tts.py lines.json outdir [speed]"""
import json, re, sys, os
import numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
L = json.load(open(sys.argv[1])); out = sys.argv[2]; sp = float(sys.argv[3]) if len(sys.argv) > 3 else 0.92
os.makedirs(out, exist_ok=True)
k = Kokoro(os.environ.get("KOKORO_MODEL", "kokoro-v1.0.onnx"), os.environ.get("KOKORO_VOICES", "voices-v1.0.bin"))
FIX = {"kˈɑːɹɹəθ": "kˈɛɹəθ", "hˈeɪst": "hˈæst", "sˈeɪθ": "sˈɛθ"}  # careth, hast, saith
SR = 24000
def speak(t):
    t = t.replace("LORD", "Lord").replace('"', "")
    ph = k.tokenizer.phonemize(t, "en-us")
    for a, b in FIX.items(): ph = ph.replace(a, b)
    a, sr = k.create(ph, voice="am_michael", speed=sp, lang="en-us", is_phonemes=True)
    assert sr == SR
    # trim leading/trailing near-silence, keep 30 ms
    th = 0.004; idx = np.where(np.abs(a) > th)[0]
    if len(idx): a = a[max(0, idx[0] - 720): idx[-1] + 720]
    return a.astype(np.float32)
def sil(s): return np.zeros(int(SR * s), np.float32)
audio, tl, t, inq = [], [], 0.0, False
for li, l in enumerate(L):
    sents = [x for x in re.split(r'(?<=[.!?])"?\s+(?=["A-Z])', l["text"]) if x.strip()]
    # re-attach closing quotes lost by the split
    fixed = []; rest = l["text"]
    for s in sents:
        j = rest.find(s); seg = s
        nxt = rest[j + len(s): j + len(s) + 1]
        if nxt == '"': seg = s + '"'
        rest = rest[j + len(seg):]; fixed.append(seg.strip())
    prayer = l["screen"] == "PRAY WITH ME" and not l["text"].startswith("Pray with me")
    gap_s = 0.55 if prayer else 0.38
    if li:
        prev = L[li - 1]
        g = 1.15 if prev["sec"] != l["sec"] else 0.75
        if l["text"].startswith("Pray with me") or prev["text"].startswith("Pray with me"): g = 0.9
        audio.append(sil(g)); t += g
    lt0 = t; S = []
    for si, s in enumerate(fixed):
        q0 = inq
        inq = (inq + s.count('"')) % 2 == 1 if s.count('"') % 2 else inq
        a = speak(s)
        S.append({"text": s, "t0": round(t, 3), "t1": round(t + len(a) / SR, 3), "quote": q0 or s.startswith('"')})
        audio.append(a); t += len(a) / SR
        if si < len(fixed) - 1:
            g = 1.6 if s in ("In.", "And out.") else gap_s
            audio.append(sil(g)); t += g
    tl.append({**l, "t0": round(lt0, 3), "t1": round(t, 3), "sents": S})
    print(li, round(lt0, 1), round(t, 1), l["text"][:50], flush=True)
audio.append(sil(2.5))
sf.write(f"{out}/voice.wav", np.concatenate(audio), SR, subtype="PCM_16")
json.dump(tl, open(f"{out}/timeline.json", "w"), indent=1, ensure_ascii=False)
print("total", round(t + 2.5, 2))
