#!/usr/bin/env python3
"""Free stills + depth maps on a runner ($0). usage: art_depth.py <prompts.json> <outdir>
prompts.json: {"style": str, "w": 864, "h": 1536, "seeds": [11, 22], "minutes": 30, "shots": {name: prompt}}
Seed by seed (every shot gets its first still before any second one). Each still: HF ZeroGPU FLUX.1-schnell Space (anonymous = 3 runs
per runner; set secret HF_TOKEN for more), then Pollinations flux (anonymous tier is about one image every 45 s: 402 = wait and retry).
A Depth-Anything-V2 depth PNG is written next to each still (for parallax moves). Writes <name>_<seed>.jpg, <name>_<seed>_d.png, gen.log.
Found Dec 14 2026: HF_TOKEN secret is empty in this repo; Pollinations 402s unless paced."""
import json, os, sys, time, urllib.parse, urllib.request
from PIL import Image
cfg = json.load(open(sys.argv[1])); out = sys.argv[2]; os.makedirs(out, exist_ok=True)
W, H = int(cfg.get("w", 864)), int(cfg.get("h", 1536)); style = cfg.get("style", "")
T_END = time.time() + 60 * float(cfg.get("minutes", 30))
tok = os.environ.get("HF_TOKEN") or None
log = open(f"{out}/gen.log", "a")
def say(*a):
    s = time.strftime("%H:%M:%S ") + " ".join(str(x) for x in a); print(s, flush=True); log.write(s + "\n"); log.flush()
pipe = None
try:
    from transformers import pipeline
    pipe = pipeline("depth-estimation", model="depth-anything/Depth-Anything-V2-Small-hf"); say("depth model ready")
except Exception as e:
    say("DEPTH MODEL FAIL", repr(e)[:300])
def depth(f):
    if pipe is None: return
    try:
        im = Image.open(f).convert("RGB"); d = pipe(im)["depth"].resize((im.width // 2, im.height // 2)); d.save(f[:-4] + "_d.png")
    except Exception as e: say("DEPTH FAIL", f, repr(e)[:200])
_cl = {}; dead = set()
def space_img(space, prompt, seed):
    from gradio_client import Client
    if space not in _cl:
        try: _cl[space] = Client(space, token=tok)
        except TypeError: _cl[space] = Client(space, hf_token=tok)
    job = _cl[space].submit(prompt=prompt, seed=seed, randomize_seed=False, width=W, height=H, num_inference_steps=4, api_name="/infer")
    res = job.result(timeout=120)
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
SPACE = "black-forest-labs/FLUX.1-schnell"
for seed in cfg.get("seeds", [11, 22]):
    for name, p in cfg["shots"].items():
        dst = f"{out}/{name}_{seed}.jpg"; got = None; prompt = p + " " + style
        if os.path.exists(dst) or time.time() > T_END: continue
        if SPACE not in dead:
            try:
                src = space_img(SPACE, prompt, int(seed))
                if src: Image.open(src).convert("RGB").save(dst, quality=93); got = "space"
            except Exception as e:
                say("space fail", name, seed, repr(e)[:160]); dead.add(SPACE)
        tries = 0
        while not got and tries < 9 and time.time() < T_END:
            tries += 1
            try:
                tmp = dst + ".tmp"; polli(prompt, seed, tmp); Image.open(tmp).convert("RGB").save(dst, quality=93); os.remove(tmp); got = f"pollinations try {tries}"
            except Exception as e:
                time.sleep(22)
        if got: depth(dst)
        say(name, seed, got or "NONE")
say("done")
