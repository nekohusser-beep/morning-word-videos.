"""VoxCPM2 (Apache 2.0): voices made from a short description in parentheses before the text. No real person cloned.
usage: voxcpm_design.py jobs.json shard n   -> out/<id>.flac  (jobs: [{id, instruct, text, seed?}])"""
import json, os, sys, time, traceback
import numpy as np, torch, soundfile as sf
jobs = json.load(open(sys.argv[1])); k, n = int(sys.argv[2]), int(sys.argv[3])
mine = [j for i, j in enumerate(jobs) if i % n == k]
if not mine: sys.exit(0)
from voxcpm import VoxCPM
model = None
for mid in ("openbmb/VoxCPM2", "openbmb/VoxCPM2-2B"):
    try:
        model = VoxCPM.from_pretrained(mid); print("loaded", mid, flush=True); break
    except Exception: traceback.print_exc()
assert model is not None, "model did not load"
sr = getattr(getattr(model, "tts_model", model), "sample_rate", 48000)
os.makedirs("out", exist_ok=True)
for j in mine:
    t0 = time.time(); w = None
    torch.manual_seed(int(j.get("seed", 0))); np.random.seed(int(j.get("seed", 0)))
    for kw in ({"cfg_value": 2.0, "inference_timesteps": 10}, {}):
        try:
            w = model.generate(text=f"({j['instruct']}){j['text']}", **kw); break
        except Exception: traceback.print_exc()
    if w is None: print("FAILED", j["id"], flush=True); continue
    w = np.asarray(w, dtype=np.float32).reshape(-1)
    sf.write(f"out/{j['id']}.flac", w, int(sr)); print(j["id"], round(len(w) / sr, 1), "s audio in", round(time.time() - t0), "s", flush=True)
