"""Qwen3-TTS VoiceDesign (Apache 2.0): voices made from a text description. No real person cloned.
usage: qwen_design.py jobs.json shard n   -> out/<id>.flac  (jobs: [{id, instruct, text}])"""
import json, os, sys, time, traceback
import numpy as np, torch, soundfile as sf
jobs = json.load(open(sys.argv[1])); k, n = int(sys.argv[2]), int(sys.argv[3])
mine = [j for i, j in enumerate(jobs) if i % n == k]
if not mine: sys.exit(0)
from qwen_tts import Qwen3TTSModel
MID = "Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign"; model = None
for kw in ({"device_map": "cpu", "dtype": torch.float32}, {"device_map": "cpu", "torch_dtype": torch.float32}, {}):
    try:
        model = Qwen3TTSModel.from_pretrained(MID, **kw); break
    except Exception: traceback.print_exc()
assert model is not None
os.makedirs("out", exist_ok=True)
for j in mine:
    t0 = time.time()
    wavs, sr = model.generate_voice_design(text=j["text"], language="English", instruct=j["instruct"])
    w = np.asarray(wavs[0], dtype=np.float32).reshape(-1)
    sf.write(f"out/{j['id']}.flac", w, int(sr)); print(j["id"], round(len(w) / sr, 1), "s audio in", round(time.time() - t0), "s", flush=True)
