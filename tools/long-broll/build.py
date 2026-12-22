#!/usr/bin/env python3
"""Long prayer video with matched b-roll (16:9, 1920x1080), built from:
  timeline.json  (tts.py: lines with ON SCREEN text and sentence times)
  voice.wav      (tts.py)
  shots.json     ({"clips": {name: url}, "lines": [[clip, clip@0.4, ...], ...], "hook": {...}})
Steps: align script words to the voice (faster-whisper word times) -> ASS (bold top-center headline + captions,
Scripture in its own style) -> one Ken Burns segment per shot -> concat -> burn text + voice -> -14 LUFS / -1 dBTP.
Usage: [SIZE=1080x1920] build.py WORKDIR   (WORKDIR holds timeline.json, voice.wav, shots.json; outputs land there)
"""
import json, os, re, subprocess, sys, difflib, math, urllib.request

W, H = (int(x) for x in os.environ.get("SIZE", "1920x1080").split("x")); FPS = 30
VERT = H > W  # 9:16 Short: same build, text sized and placed for the Shorts screen
D = sys.argv[1]
T = json.load(open(f"{D}/timeline.json"))
S = json.load(open(f"{D}/shots.json"))
VOICE = f"{D}/voice.wav"
def sh(cmd, **k):
    print("+", cmd if isinstance(cmd, str) else " ".join(cmd), flush=True)
    return subprocess.run(cmd, shell=isinstance(cmd, str), check=True, **k)
def dur(p):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p], text=True))
TOTAL = dur(VOICE)

# ---------- 1. word times ----------
def norm(w): return re.sub(r"[^a-z0-9']", "", w.lower().replace("’", "'"))
words = []  # script words with line/sentence/quote info
inq = False
for li, l in enumerate(T):
    for si, s in enumerate(l["sents"]):
        for tok in s["text"].split():
            q_open = tok.startswith('"')
            if q_open: inq = True
            words.append({"w": tok, "n": norm(tok), "li": li, "si": si, "q": inq, "s0": s["t0"], "s1": s["t1"]})
            if tok.rstrip('.,;:?!').endswith('"') or tok.endswith('"'):
                inq = False
wj = f"{D}/whisper_words.json"
if not os.path.exists(wj):
    from faster_whisper import WhisperModel
    m = WhisperModel(os.environ.get("ALIGN_MODEL", "small.en"), compute_type="int8")
    segs, _ = m.transcribe(VOICE, word_timestamps=True, language="en", beam_size=5)
    ww = [{"w": x.word.strip(), "t0": x.start, "t1": x.end} for s in segs for x in s.words]
    json.dump(ww, open(wj, "w"))
ww = json.load(open(wj))
sm = difflib.SequenceMatcher(None, [w["n"] for w in words], [norm(x["w"]) for x in ww], autojunk=False)
for a, b, n in sm.get_matching_blocks():
    for k in range(n):
        x = ww[b + k]; w = words[a + k]
        if w["s0"] - 0.4 <= x["t0"] <= w["s1"] + 0.4:
            w["t0"], w["t1"] = x["t0"], x["t1"]
# fill gaps: spread unmatched words inside their sentence by character length
i = 0
while i < len(words):
    if "t0" in words[i]: i += 1; continue
    j = i
    while j < len(words) and "t0" not in words[j] and words[j]["si"] == words[i]["si"] and words[j]["li"] == words[i]["li"]: j += 1
    w0 = words[i]
    lo = words[i - 1]["t1"] if i > 0 and words[i - 1]["li"] == w0["li"] and words[i - 1]["si"] == w0["si"] else w0["s0"]
    hi = words[j]["t0"] if j < len(words) and words[j]["li"] == w0["li"] and words[j]["si"] == w0["si"] else w0["s1"]
    tot = sum(len(w["w"]) for w in words[i:j]) or 1; t = lo
    for w in words[i:j]:
        d = (hi - lo) * len(w["w"]) / tot; w["t0"], w["t1"] = t, t + d; t += d
    i = j
matched = sum(1 for a, b, n in sm.get_matching_blocks() for _ in range(n))
print(f"aligned {matched}/{len(words)} script words to whisper", flush=True)
json.dump(words, open(f"{D}/words.json", "w"))

# ---------- 2. ASS text ----------
def ts(t):
    t = max(0, t); h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f"{h}:{m:02d}:{s:05.2f}"
def esc(s): return s.replace("{", "(").replace("}", ")")
HEAD_FONT, CAP_FONT, VERSE_FONT = "Montserrat ExtraBold", "Montserrat SemiBold", "Cormorant Garamond SemiBold"
ass = [
    "[Script Info]", "ScriptType: v4.00+", f"PlayResX: {W}", f"PlayResY: {H}", "WrapStyle: 0", "ScaledBorderAndShadow: yes", "",
    "[V4+ Styles]",
    "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
    *([f"Style: Head,{HEAD_FONT},96,&H00FFFFFF,&H00FFFFFF,&H00101010,&H96000000,0,0,0,0,100,100,2,0,1,7,3,8,70,70,300,1",
       f"Style: Cap,{CAP_FONT},70,&H00FFFFFF,&H00FFFFFF,&H00000000,&H90000000,0,0,0,0,100,100,0,0,1,6,2,2,80,80,560,1",
       f"Style: Verse,{VERSE_FONT},80,&H00A8E6FF,&H00A8E6FF,&H00000000,&H90000000,0,-1,0,0,100,100,0,0,1,6,2,2,80,80,560,1"] if VERT else
      [f"Style: Head,{HEAD_FONT},100,&H00FFFFFF,&H00FFFFFF,&H00101010,&H96000000,0,0,0,0,100,100,2,0,1,6,3,8,80,80,64,1",
       f"Style: Cap,{CAP_FONT},72,&H00FFFFFF,&H00FFFFFF,&H00000000,&H90000000,0,0,0,0,100,100,0,0,1,5,2,2,120,120,80,1",
       f"Style: Verse,{VERSE_FONT},86,&H00A8E6FF,&H00A8E6FF,&H00000000,&H90000000,0,-1,0,0,100,100,0,0,1,5,2,2,120,120,80,1"]),
    "", "[Events]", "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text",
]
# headline beats: every line shows its ON SCREEN text from its first word; the hook line gets extra beats (every 1-1.5 s)
heads = []
for li, l in enumerate(T):
    lw = [w for w in words if w["li"] == li]
    heads.append([lw[0]["t0"] if li else 0.0, l["screen"]])
for beat in S.get("hook_heads", []):  # [[after_word_index_in_line0, text], ...]
    lw = [w for w in words if w["li"] == 0]
    heads.append([lw[beat[0]]["t0"], beat[1]])
heads.sort()
dedup = []
for t, x in heads:
    if dedup and dedup[-1][1] == x: continue
    dedup.append([t, x])
for k, (t, x) in enumerate(dedup):
    end = dedup[k + 1][0] if k + 1 < len(dedup) else TOTAL
    fade = r"{\fad(120,120)}" if t > 3 else ""
    ass.append(f"Dialogue: 1,{ts(t)},{ts(end)},Head,,0,0,0,,{fade}{esc(x)}")
# captions: chunks of <= 7 words / 40 chars, broken after punctuation; verse words in the Verse style
chunks, runs, cur = [], [], []
for k, w in enumerate(words):  # runs = same sentence and same quote state
    if cur and (w["si"] != cur[-1]["si"] or w["li"] != cur[-1]["li"] or w["q"] != cur[-1]["q"]):
        runs.append(cur); cur = []
    cur.append(w)
runs.append(cur)
for r in runs:  # split each run into even chunks of <= ~40 chars, preferring a break after punctuation
    L = len(" ".join(w["w"] for w in r)); k = max(1, math.ceil(L / 40)); target = L / k
    c, acc = [], 0
    for j, w in enumerate(r):
        c.append(w); acc += len(w["w"]) + 1
        left = len(r) - j - 1
        if left and len(chunks) >= 0 and (acc >= target * 0.98 or (acc >= target * 0.6 and re.search(r"[,;:]$", w["w"]))) and left >= 2:
            chunks.append(c); c, acc = [], 0
    if c: chunks.append(c)
first_sent = [w for w in words if w["li"] == 0 and w["si"] == 0]
for k, c in enumerate(chunks):
    t0 = c[0]["t0"]; t1 = c[-1]["t1"] + 0.25
    if k + 1 < len(chunks): t1 = min(t1, chunks[k + 1][0]["t0"])
    style = "Verse" if all(w["q"] for w in c) else "Cap"
    if c[0] in first_sent:  # word-by-word build in the first seconds: a visual change on every word
        for j, w in enumerate(c):
            e = c[j + 1]["t0"] if j + 1 < len(c) else t1
            shown = " ".join(x["w"] for x in c[:j + 1])
            ass.append(f"Dialogue: 0,{ts(w['t0'])},{ts(e)},{style},,0,0,0,,{{\\fscx104\\fscy104}}{esc(shown)}")
        continue
    ass.append(f"Dialogue: 0,{ts(t0)},{ts(t1)},{style},,0,0,0,,{esc(' '.join(w['w'] for w in c))}")
open(f"{D}/text.ass", "w").write("\n".join(ass) + "\n")
# SRT (plain captions)
def st(t):
    ms = int(round(t * 1000)); return f"{ms//3600000:02d}:{ms//60000%60:02d}:{ms//1000%60:02d},{ms%1000:03d}"
with open(f"{D}/captions.srt", "w") as f:
    for k, c in enumerate(chunks):
        t1 = c[-1]["t1"] + 0.25
        if k + 1 < len(chunks): t1 = min(t1, chunks[k + 1][0]["t0"])
        f.write(f"{k+1}\n{st(c[0]['t0'])} --> {st(t1)}\n{' '.join(w['w'] for w in c)}\n\n")

# ---------- 3. shots ----------
lines_spec = S["lines"]; assert len(lines_spec) == len(T), (len(lines_spec), len(T))
shots = []
for li, l in enumerate(T):
    a = 0.0 if li == 0 else T[li]["t0"]
    b = T[li + 1]["t0"] if li + 1 < len(T) else TOTAL
    spec = lines_spec[li]
    if li == 0 and S.get("hook_cuts"):  # explicit word-index cut points for the hook
        lw = [w for w in words if w["li"] == 0]
        cuts = [0.0] + [lw[k]["t0"] for k in S["hook_cuts"]] + [b]
    else:
        n = len(spec)
        bounds = [s["t0"] for s in l["sents"][1:]]
        cuts = [a]
        for k in range(1, n):
            ideal = a + (b - a) * k / n
            cand = [x for x in bounds if abs(x - ideal) < 1.8 and x - cuts[-1] > 2.5 and b - x > 2.5]
            cuts.append(min(cand, key=lambda x: abs(x - ideal)) if cand else ideal)
        cuts.append(b)
    for k, name in enumerate(spec):
        shots.append({"li": li, "clip": name, "t0": cuts[k], "t1": cuts[k + 1]})
# snap to frames
for s in shots:
    s["f0"] = round(s["t0"] * FPS); s["f1"] = round(s["t1"] * FPS)
shots[-1]["f1"] = math.ceil(TOTAL * FPS)
if os.environ.get("DRYRUN"):
    json.dump(shots, open(f"{D}/shots_plan.json", "w"), indent=1); sys.exit(0)
os.makedirs(f"{D}/clips", exist_ok=True); os.makedirs(f"{D}/seg", exist_ok=True)
CL = S["clips"]; uses = {}; meta = {}
for s in shots:
    name, _, at = s["clip"].partition("@")
    p = f"{D}/clips/{name}.mp4"
    if not os.path.exists(p):
        req = urllib.request.Request(CL[name], headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=120) as r, open(p, "wb") as f: f.write(r.read())
    if name not in meta: meta[name] = dur(p)
    u = uses.get(name, 0); uses[name] = u + 1
    s["name"] = name; s["at"] = float(at) if at else [0.08, 0.45, 0.72, 0.25, 0.6][u % 5]
moves = [(0, 1, .5, .5), (1, 0, .5, .5), (0, 1, 0, 1), (1, 0, 1, 0), (.5, .5, 0, 1), (.5, .5, 1, 0)]
segs = []
for k, s in enumerate(shots):
    n = s["f1"] - s["f0"]; need = n / FPS; cd = meta[s["name"]]
    speed = 1.0
    if cd < need + 0.2: speed = max(0.55, (cd - 0.2) / need)  # stretch short clips into slow motion
    src_need = need * speed
    start = min(max(0.0, cd * s["at"]), max(0.0, cd - src_need - 0.1))
    sx, ex, sy, ey = moves[k % len(moves)]
    # slow drift across a 7% larger frame (calm motion, about 1 px per frame)
    ow, oh = int(W * 1.07) // 2 * 2, int(H * 1.07) // 2 * 2
    vf = (f"fps={FPS},scale={ow}:{oh}:force_original_aspect_ratio=increase:flags=lanczos,crop={ow}:{oh},"
          f"crop={W}:{H}:x='({ow}-{W})*({sx}+({ex}-{sx})*n/{max(1,n-1)})':y='({oh}-{H})*({sy}+({ey}-{sy})*n/{max(1,n-1)})'")
    vf += ",eq=brightness=-0.035:saturation=0.92,vignette=PI/5,format=yuv420p"
    if speed != 1.0: vf = f"setpts=PTS/{speed}," + vf
    out = f"{D}/seg/{k:03d}.mp4"
    sh(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f"{start:.3f}", "-i", f"{D}/clips/{s['name']}.mp4", "-an", "-vf", vf,
        "-frames:v", str(n), "-c:v", "libx264", "-preset", "veryfast", "-crf", "12", "-r", str(FPS), out])
    got = int(subprocess.check_output(["ffprobe", "-v", "error", "-count_frames", "-select_streams", "v:0", "-show_entries", "stream=nb_read_frames", "-of", "csv=p=0", out], text=True))
    if got < n:  # clip ran out: hold the last frame
        sh(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", out, "-vf", f"tpad=stop_mode=clone:stop={n-got}", "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", out + ".fix.mp4"])
        os.replace(out + ".fix.mp4", out)
    segs.append(out); s["src_start"] = round(start, 2); s["speed"] = round(speed, 3)
json.dump(shots, open(f"{D}/shots_used.json", "w"), indent=1)
open(f"{D}/concat.txt", "w").write("".join(f"file '{os.path.abspath(p)}'\n" for p in segs))
sh(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{D}/concat.txt", "-c", "copy", f"{D}/bg.mp4"])

# ---------- 4. final: text + voice, loudness ----------
def meas(p):
    e = subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", "-i", p, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
    e = e[e.rindex("Summary:"):]
    return float(re.search(r"I:\s+(-?[\d.]+) LUFS", e).group(1)), float(re.search(r"Peak:\s+(-?[\d.]+) dBFS", e).group(1))
I0, _ = meas(VOICE); g = -14.0 - I0; AUD = f"{D}/voice_master.wav"
for it in range(4):  # gain + true-peak-safe limiter, re-measured until -14 LUFS integrated
    sh(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", VOICE, "-af",
        f"aresample=48000,volume={g:.2f}dB,alimiter=limit=0.82:attack=4:release=60:level=false,aresample=48000",
        "-ac", "2", "-c:a", "pcm_s24le", AUD])
    I, TP = meas(AUD); print(f"loudness pass {it}: gain {g:.2f} -> I {I} TP {TP}", flush=True)
    if abs(I + 14.0) <= 0.15 and TP <= -1.0: break
    g += (-14.0 - I)
BED = f"{D}/bed.mp3"
if os.path.exists(BED):  # optional music bed under the voice (bed.mp3 in WORKDIR), held BED_LUFS below nothing else
    bl = float(os.environ.get("BED_LUFS", "-31")); Ib, _ = meas(BED); gb = bl - Ib; MIX = f"{D}/voice_bed.wav"
    fo = max(0.0, TOTAL - 1.8)
    sh(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", AUD, "-stream_loop", "-1", "-i", BED, "-filter_complex",
        f"[1:a]aresample=48000,volume={gb:.2f}dB,atrim=0:{TOTAL:.3f},afade=t=in:d=0.6,afade=t=out:st={fo:.3f}:d=1.8,aformat=channel_layouts=stereo[b];"
        f"[0:a][b]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.82:attack=4:release=60:level=false[m]",
        "-map", "[m]", "-ac", "2", "-ar", "48000", "-c:a", "pcm_s24le", MIX])
    I, TP = meas(MIX); print(f"with bed ({bl} LUFS): I {I} TP {TP}", flush=True); AUD = MIX
sh(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", f"{D}/bg.mp4", "-i", AUD,
    "-filter_complex", f"[0:v]ass={D}/text.ass:fontsdir={os.path.dirname(os.path.abspath(__file__))}/fonts,format=yuv420p[v]",
    "-map", "[v]", "-map", "1:a", "-c:v", "libx264", "-preset", "slow", "-crf", os.environ.get("FINAL_CRF", "17"), "-maxrate", os.environ.get("FINAL_MAXRATE", "16M"), "-bufsize", "32M", "-tune", "film", "-profile:v", "high", "-pix_fmt", "yuv420p",
    "-c:a", "aac", "-b:a", "256k", "-ar", "48000", "-t", f"{TOTAL:.3f}", "-movflags", "+faststart", f"{D}/final.mp4"])
print("done", len(shots), "shots")
