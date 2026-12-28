"""LTX-2.3 22B distilled, two passes to 1088x1920 with sound, on a paid Colab G4 (RTX PRO 6000, 96 GB).
Cell:  !curl -sL <raw>/tests/colab-g4/run_g4.py -o /content/r.py   then   %run /content/r.py
Units burn until the runtime is deleted. A watchdog deletes it after CAP_MIN minutes, finished or not."""
import glob, json, os, shutil, subprocess, sys, threading, time, urllib.request, uuid, zipfile
T0 = time.time(); CAP_MIN = float(os.environ.get("CAP_MIN", 50))
def log(*a): print(f"[{int(time.time()-T0)}s]", *a, flush=True)
def dog():
    time.sleep(CAP_MIN * 60)
    print("WATCHDOG: deleting runtime", flush=True)
    from google.colab import runtime; runtime.unassign()
if not globals().get("_DOG"):
    _DOG = threading.Thread(target=dog, daemon=True); _DOG.start()
def sh(c, ok=False):
    r = subprocess.run(c, shell=True, capture_output=True, text=True)
    if r.returncode and not ok: print(c, r.stdout[-1500:], r.stderr[-2500:]); raise SystemExit("FAILED")
    return (r.stdout + r.stderr).strip()
gpu = sh("nvidia-smi --query-gpu=name,memory.total --format=csv,noheader"); log("GPU", gpu)
VR = int(gpu.split(",")[1].split()[0]) // 1000; os.environ["VR"] = str(VR)
W = "/content/ltx"; O = "/content/out"; os.makedirs(W, exist_ok=True); os.makedirs(O, exist_ok=True); os.chdir(W)
if not os.path.isdir("ComfyUI"):
    sh("git clone -q --depth 1 https://github.com/Comfy-Org/ComfyUI")
    sh("git clone -q --depth 1 https://github.com/city96/ComfyUI-GGUF ComfyUI/custom_nodes/ComfyUI-GGUF")
    sh("pip install -q -r ComfyUI/requirements.txt gguf sentencepiece protobuf hf_transfer")
if not os.path.exists("pb_ok"): sh("pip install -q -U protobuf"); sh("pkill -f [l]isten.127.0.0.1", ok=True); time.sleep(3); open("pb_ok", "w").close()  # sentencepiece needs a newer protobuf than Colab ships
log("installed")
DL = r'''
import os, shutil, sys
from concurrent.futures import ThreadPoolExecutor
from huggingface_hub import hf_hub_download, list_repo_files
M="ComfyUI/models"; R="unsloth/LTX-2.3-GGUF"; G="unsloth/gemma-3-12b-it-qat-GGUF"
fs=list_repo_files(R); gf=[f for f in list_repo_files(G) if f.endswith(".gguf")]
V=int(os.environ["VR"]); q=next(f for k in (("Q5_K_M","Q4_K_M") if V<30 else ())+("Q8_0","UD-Q8","Q6_K","Q5_K_M") for f in fs if f.startswith("distilled/") and k in f and f.endswith(".gguf"))
g=next(f for k in ("Q8_0","UD-Q6","Q6_K","UD-Q4_K_XL") for f in gf if k in f and "mmproj" not in f)
J=[(R,q,"unet"),(R,"text_encoders/ltx-2.3-22b-distilled_embeddings_connectors.safetensors","text_encoders"),
(R,"vae/ltx-2.3-22b-distilled_video_vae.safetensors","vae"),(R,"vae/ltx-2.3-22b-distilled_audio_vae.safetensors","checkpoints"),
(G,g,"text_encoders"),("Lightricks/LTX-2.3","ltx-2.3-spatial-upscaler-x2-1.1.safetensors","latent_upscale_models")]
def get(j):
    r,rel,sub=j; d=f"{M}/{sub}/{os.path.basename(rel)}"
    if not os.path.exists(d):
        p=hf_hub_download(r,rel,local_dir="dl"); os.makedirs(os.path.dirname(d),exist_ok=True); shutil.move(p,d)
    print(d,os.path.getsize(d)//1048576,"MB",flush=True)
with ThreadPoolExecutor(6) as e: list(e.map(get,J))
open("names.txt","w").write(os.path.basename(q)+"\n"+os.path.basename(g))
'''
open("dl.py", "w").write(DL); print(sh(f"{sys.executable} dl.py")); log("models")
UN, GE = open("names.txt").read().split("\n")
B = "http://127.0.0.1:8188"
def up():
    try: urllib.request.urlopen(B + "/system_stats", timeout=3); return True
    except Exception: return False
if not up():
    subprocess.Popen(f"cd ComfyUI && nohup python main.py --listen 127.0.0.1 --port 8188 --disable-auto-launch {'--highvram' if VR > 70 else ''} > ../comfy.log 2>&1 &", shell=True)
    for _ in range(90):
        if up(): break
        time.sleep(2)
log("server", up())
NEG = "cartoon, painting, illustration, video game, cgi, blurry, low quality, warped, flicker, text, watermark, subtitles, logo, extra fingers, extra limbs, morphing, talking"
def graph(name, prompt, L, seed, img=None):
    c = lambda t, **k: {"class_type": t, "inputs": k}
    g = {
    "1": c("UnetLoaderGGUF", unet_name=UN),
    "2": c("DualCLIPLoaderGGUF", clip_name1=GE, clip_name2="ltx-2.3-22b-distilled_embeddings_connectors.safetensors", type="ltxv"),
    "3": c("VAELoader", vae_name="ltx-2.3-22b-distilled_video_vae.safetensors"),
    "4": c("LTXVAudioVAELoader", ckpt_name="ltx-2.3-22b-distilled_audio_vae.safetensors"),
    "5": c("CLIPTextEncode", text=prompt, clip=["2", 0]), "6": c("CLIPTextEncode", text=NEG, clip=["2", 0]),
    "7": c("LTXVConditioning", positive=["5", 0], negative=["6", 0], frame_rate=24.0),
    "8": c("EmptyLTXVLatentVideo", width=960, height=544, length=L, batch_size=1),
    "9": c("LTXVEmptyLatentAudio", frames_number=L, frame_rate=24, batch_size=1, audio_vae=["4", 0]),
    "10": c("LTXVConcatAVLatent", video_latent=["8", 0], audio_latent=["9", 0]),
    "11": c("ManualSigmas", sigmas="1.0, 0.99375, 0.9875, 0.98125, 0.975, 0.909375, 0.725, 0.421875, 0.0"),
    "12": c("KSamplerSelect", sampler_name="euler"),
    "13": c("CFGGuider", model=["1", 0], positive=["7", 0], negative=["7", 1], cfg=1.0),
    "14": c("RandomNoise", noise_seed=seed),
    "15": c("SamplerCustomAdvanced", noise=["14", 0], guider=["13", 0], sampler=["12", 0], sigmas=["11", 0], latent_image=["10", 0]),
    "16": c("LTXVSeparateAVLatent", av_latent=["15", 0]),
    "30": c("LatentUpscaleModelLoader", model_name="ltx-2.3-spatial-upscaler-x2-1.1.safetensors"),
    "31": c("LTXVLatentUpsampler", samples=["16", 0], upscale_model=["30", 0], vae=["3", 0]),
    "32": c("LTXVConcatAVLatent", video_latent=["31", 0], audio_latent=["16", 1]),
    "33": c("ManualSigmas", sigmas="0.85, 0.725, 0.421875, 0.0"),
    "34": c("RandomNoise", noise_seed=seed + 7),
    "35": c("SamplerCustomAdvanced", noise=["34", 0], guider=["13", 0], sampler=["12", 0], sigmas=["33", 0], latent_image=["32", 0]),
    "36": c("LTXVSeparateAVLatent", av_latent=["35", 0]),
    "17": c("VAEDecodeTiled", samples=["36", 0], vae=["3", 0], tile_size=768, overlap=128, temporal_size=128, temporal_overlap=16),
    "18": c("LTXVAudioVAEDecode", samples=["16", 1], audio_vae=["4", 0]),
    "19": c("CreateVideo", images=["17", 0], audio=["18", 0], fps=24.0),
    "20": c("SaveVideo", video=["19", 0], filename_prefix=name, **{"format": "mp4", "format.codec": "h264", "format.codec.encoding": "re-encode", "format.codec.encoding.crf": 12.0})}
    if img:  # start from a still: pin frame 1 at both passes
        g["40"] = c("LoadImage", image=img)
        g["41"] = c("LTXVPreprocess", image=["40", 0], img_compression=int(os.environ.get("IMGC", 18)))
        g["42"] = c("LTXVImgToVideoInplace", vae=["3", 0], image=["41", 0], latent=["8", 0], strength=float(os.environ.get("ISTR", 0.9)), bypass=False)
        g["10"]["inputs"]["video_latent"] = ["42", 0]
        g["43"] = c("LTXVImgToVideoInplace", vae=["3", 0], image=["40", 0], latent=["31", 0], strength=1.0, bypass=False)
        g["32"]["inputs"]["video_latent"] = ["43", 0]
    return g
def run(name, prompt, L, seed, img=None):
    t = time.time()
    rq = urllib.request.Request(B + "/prompt", data=json.dumps({"prompt": graph(name, prompt, L, seed, img), "client_id": str(uuid.uuid4())}).encode(), headers={"Content-Type": "application/json"})
    try: pid = json.load(urllib.request.urlopen(rq))["prompt_id"]
    except urllib.error.HTTPError as e: print("HTTP", e.code, e.read().decode()[:3000]); return False
    while True:
        h = json.load(urllib.request.urlopen(f"{B}/history/{pid}"))
        if pid in h: break
        time.sleep(1)
    st = h[pid]["status"]
    if st["status_str"] != "success": print(json.dumps(st)[-2500:]); return False
    src = sorted(glob.glob(f"ComfyUI/output/{name}_*.mp4"))[-1]; d = f"{O}/{name}.mp4"
    shutil.copy(src, d); log("CLIP", name, round(time.time() - t, 1), "s", os.path.getsize(d) // 1024, "KB"); return True
raw = os.environ["SCENES_URL"]; txt = urllib.request.urlopen(raw).read().decode()
S = [l.split("|", 2) for l in txt.splitlines() if l.strip()]
tot = 0
for take in range(int(os.environ.get("TAKES", 2))):
    for i, (n, L, p) in enumerate(S):
        n, _, pic = n.partition("@")
        if os.path.exists(f"{O}/{n}_t{take+1}.mp4"): tot += 1; continue
        os.environ["ISTR"], os.environ["IMGC"] = ("0.75", "33") if p.startswith("ACT ") else ("0.88", "22"); p = p.replace("ACT ", "", 1)  # name@picture.jpg = image to video, pictures live in IMG_BASE
        if pic and not os.path.exists(f"ComfyUI/input/{pic}"): urllib.request.urlretrieve(os.environ["IMG_BASE"] + pic, f"ComfyUI/input/{pic}")
        if (time.time() - T0) / 60 > CAP_MIN - 12: log("time guard, no more clips"); break
        ok = run(f"{n}{os.environ.get('TAG', '')}_t{take+1}", p, int(L), 20261226 + i * 31 + take * 1009, pic or None); tot += ok
        if not ok and tot == 0: log("first clip failed, stopping"); break
    if tot == 0: break
log("CLIPS", tot, "peak", sh("nvidia-smi --query-gpu=memory.used --format=csv,noheader"))
for f in sorted(glob.glob(O + "/*_t?.mp4")):
    sh(f'ffmpeg -y -loglevel error -i {f} -vf "fps=1,scale=240:-2,tile=6x1" -frames:v 1 {f[:-4]}.jpg', ok=True)
log("ALL DONE")
