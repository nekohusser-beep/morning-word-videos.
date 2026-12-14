#!/usr/bin/env python3
"""Free stills + depth maps on a runner ($0). usage: art_depth.py <prompts.json> <outdir>
prompts.json: {"style": str, "w": 864, "h": 1536, "seeds": [11, 22], "shots": {name: prompt}}
Each shot/seed: HF ZeroGPU FLUX.1-schnell Space first (HF_TOKEN), then Pollinations flux. Then one Depth-Anything-V2 depth PNG per still
(for parallax moves). Writes <name>_<seed>.jpg, <name>_<seed>_d.png and gen.log."""
import json, os, sys, time, urllib.parse, urllib.request, glob
from PIL import Image
cfg = json.load(open(sys.argv[1])); out = sys.argv[2]; os.makedirs(out, exist_ok=True)
W, H = int(cfg.get("w", 864)), int(cfg.get("h", 1536)); style = cfg.get("style", "")
tok = os.environ.get("HF_TOKEN") or None
log = open(f"{out}/gen.log", "a")
def say(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True); log.write(s + "\n"); log.flush()
_cl = {}; dead = set()
def space_img(space, prompt, seed):
    from gradio_client import Client
    if space not in _cl:
        try: _cl[space] = Client(space, token=tok)
        except TypeError: _cl[space] = Client(space, hf_token=tok)
        try: say(_cl[space].view_api(return_format="str", print_info=False)[:900])
        except Exception as e: say("view_api", repr(e)[:200])
    job = _cl[space].submit(prompt=prompt, seed=seed, randomize_seed=False, width=W, height=H, num_inference_steps=4, api_name="/infer")
    res = job.result(timeout=240)
    def first(r):
        if isinstance(r, (list, tuple)):
            for x in r:
                p = first(x)
                if p: return p
        if isinstance(r, dict):
            for k in ("path", "image", "value"):
                if k in r: return first(r[k])
        if isinstance(r, str) and os.path.exists(r): return r
        return None
    return first(res)
def polli(prompt, seed, path):
    q = f"width={W}&height={H}&nologo=true&private=true&seed={seed}&model=flux"
    url = "https://image.pollinations.ai/prompt/" + urllib.parse.quote(prompt) + "?" + q
    r = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}), timeout=180)
    b = r.read(); ct = r.headers.get("content-type", "")
    if not (ct.startswith("image") and len(b) > 20000): raise RuntimeError(f"bad {ct} {b[:120]!r}")
    open(path, "wb").write(b); return path
SPACES = ["black-forest-labs/FLUX.1-schnell"]
for name, p in cfg["shots"].items():
    prompt = p + " " + style
    for seed in cfg.get("seeds", [11, 22]):
        dst = f"{out}/{name}_{seed}.jpg"; got = None
        for sp in SPACES:
            if sp in dead: continue
            for attempt in range(2):
                try:
                    src = space_img(sp, prompt, int(seed))
                    if src:
                        Image.open(src).convert("RGB").save(dst, quality=93); got = sp; break
                except Exception as e:
                    msg = repr(e)[:300]; say("FAIL", sp, name, seed, attempt, msg)
                    if "quota" in msg.lower() or "exceeded" in msg.lower(): dead.add(sp); break
                    time.sleep(6)
            if got: break
        if not got:
            for attempt in range(3):
                try:
                    tmp = dst + ".tmp"; polli(prompt, seed, tmp); Image.open(tmp).convert("RGB").save(dst, quality=93); os.remove(tmp); got = "pollinations"; break
                except Exception as e:
                    say("FAIL pollinations", name, seed, attempt, repr(e)[:200]); time.sleep(10)
        say(name, seed, got or "NONE")
# depth maps
try:
    import torch
    from transformers import pipeline
    pipe = pipeline("depth-estimation", model="depth-anything/Depth-Anything-V2-Small-hf")
    for f in sorted(glob.glob(f"{out}/*.jpg")):
        im = Image.open(f).convert("RGB"); d = pipe(im)["depth"].resize((im.width // 2, im.height // 2))
        d.save(f[:-4] + "_d.png"); say("depth", os.path.basename(f))
except Exception as e:
    say("DEPTH FAIL", repr(e)[:400])
