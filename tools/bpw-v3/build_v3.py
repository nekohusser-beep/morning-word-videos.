"""Build BP-Weapons v3 from v2 + plan.json + new Flow clips. $0 to run (ffmpeg only).

python3 build_v3.py --base BP-Weapons-v2-480p.mp4 --words transcript.json --clips clips/ --out BP-Weapons-v3.mp4

What it does, in order:
 1. Video track rebuilt piece by piece on the v2 timeline: 'replace' windows get clips/<ID>.mp4 (missing clip = a labelled
    placeholder so a draft still renders), 'move' windows get v2 footage from another time, 'regrade' warms a window.
    Every changed window has its old burned caption covered and the caption re-drawn from the ASR words.
 2. Audio stays the v2 narration (the timeline is anchored to it, so visuals cannot drift ahead of the voice).
 3. Stutters: doubled words in the ASR ('king king', 'locked locks', 'against against') are cut out of audio AND video.
 4. Music tail fade, loudness to -14 LUFS / -1 dBTP.
 5. Writes clipmap.csv (rule 22.1: every window -> source -> the sentence it sits under) and stutters.txt.
'resync' ops are listed in clipmap.csv as TODO and left as v2 until their sentence times are filled in from the ASR.
"""
import argparse, json, os, subprocess, re, csv, shutil

W, H, FPS = 854, 480, 30
FONT = "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"
BAND_Y, BAND_H = 336, 140          # v2 burned captions: verse boxes reach up to ~y340 (480p)


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        raise SystemExit("FAILED: " + " ".join(cmd) + "\n" + r.stderr[-1500:])
    return r.stdout


def words_in(words, a, b):
    return [w for w in words if w["start"] >= a - 0.05 and w["end"] <= b + 0.05]


def caption_chunks(ws, n=5):
    out = []
    for i in range(0, len(ws), n):
        c = ws[i:i + n]
        out.append((c[0]["start"], c[-1]["end"] + 0.15, " ".join(w["text"] for w in c)))
    return out


def esc(t):
    return t.replace("\\", "\\\\").replace(":", "\\:").replace("'", "’").replace("%", "\\%").replace(",", "\\,")


def caption_filter(chunks, t0, cover):
    f = []
    if cover:  # blur over the old burned caption band of re-used v2 footage
        f.append(f"split[a][b];[b]crop={W}:{BAND_H}:0:{BAND_Y},boxblur=18:2[bl];[a][bl]overlay=0:{BAND_Y}")
    for s, e, txt in chunks:
        f.append(f"drawtext=fontfile={FONT}:text='{esc(txt)}':fontsize=17:fontcolor=white:box=1:boxcolor=black@0.62:"
                 f"boxborderw=7:x=(w-text_w)/2:y=h-52:enable='between(t,{s - t0:.2f},{e - t0:.2f})'")
    return ",".join(f) if f else "null"


def piece(i, kind, src, s_in, dur, chunks, t0, tmp, regrade=False, label=""):
    out = f"{tmp}/p{i:04d}.mp4"
    base = f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={FPS},setsar=1"
    if regrade:
        base += ",eq=saturation=0.85,colorbalance=rs=0.08:gs=0.03:bs=-0.08"
    if kind == "placeholder":
        vf = f"drawtext=fontfile={FONT}:text='{esc(label)}':fontsize=28:fontcolor=white:x=(w-text_w)/2:y=(h-text_h)/2-40"
        cap = caption_filter(chunks, t0, False)
        run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", f"color=c=0x2a2116:s={W}x{H}:r={FPS}:d={dur:.3f}",
             "-vf", vf + "," + cap, "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", out])
        return out
    cover = kind == "v2"
    cap = caption_filter(chunks, t0, cover) if (chunks or cover) else "null"
    loop = ["-stream_loop", "-1"] if kind == "clip" else []
    run(["ffmpeg", "-v", "error", "-y", *loop, "-ss", f"{s_in:.3f}", "-i", src, "-t", f"{dur:.3f}", "-vf", base + "," + cap,
         "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", out])
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", required=True)
    ap.add_argument("--words", required=True, help="transcribe.yml JSON (word times on the v2 audio)")
    ap.add_argument("--clips", default="clips")
    ap.add_argument("--plan", default=os.path.join(os.path.dirname(__file__), "plan.json"))
    ap.add_argument("--out", default="BP-Weapons-v3.mp4")
    ap.add_argument("--tmp", default="v3tmp")
    a = ap.parse_args()

    plan = json.load(open(a.plan))
    tj = json.load(open(a.words))
    words = next(iter(tj.values()))["words"] if "words" not in tj else tj["words"]
    total = float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", a.base]).strip())
    shutil.rmtree(a.tmp, ignore_errors=True); os.makedirs(a.tmp)

    ops = sorted([o for o in plan["ops"] if o["op"] in ("replace", "move", "regrade")], key=lambda o: o["start"])
    todo = [o for o in plan["ops"] if o["op"] == "resync"]
    # timeline of windows (later ops win where windows overlap: trim earlier)
    wins, cur = [], 0.0
    for o in ops:
        s, e = max(o["start"], cur), min(o["end"], total)
        if e - s < 0.2:
            continue
        if s > cur:
            wins.append(("v2", cur, s, None))
        wins.append((o["op"], s, e, o)); cur = e
    if cur < total:
        wins.append(("v2", cur, total, None))

    pieces, rows = [], []
    for i, (k, s, e, o) in enumerate(wins):
        dur = e - s
        sent = " ".join(w["text"] for w in words_in(words, s, e))
        if k == "v2":
            pieces.append(piece(i, "raw", a.base, s, dur, [], s, a.tmp)); rows.append([f"{s:.2f}", f"{e:.2f}", "v2", f"{s:.2f}", sent]); continue
        chunks = caption_chunks(words_in(words, s, e))
        if k == "regrade":
            pieces.append(piece(i, "v2", a.base, s, dur, chunks, s, a.tmp, regrade=True)); rows.append([f"{s:.2f}", f"{e:.2f}", "v2 regraded", f"{s:.2f}", sent]); continue
        if k == "move":
            src = o.get("alt_src") or o["src"]
            # stretch/loop the source window to fill: play it at the speed needed (0.6x-1.0x) else hold the clean part
            pieces.append(piece(i, "v2", a.base, src[0], dur, chunks, s, a.tmp)); rows.append([f"{s:.2f}", f"{e:.2f}", f"v2 from {src[0]:.1f}", f"{src[0]:.2f}", sent]); continue
        clip = os.path.join(a.clips, o["clip"] + ".mp4")
        if os.path.exists(clip):
            pieces.append(piece(i, "clip", clip, o.get("clip_in", 0.0), dur, chunks, s, a.tmp)); rows.append([f"{s:.2f}", f"{e:.2f}", o["clip"], f"{o.get('clip_in', 0.0):.2f}", sent])
        else:
            pieces.append(piece(i, "placeholder", None, 0, dur, chunks, s, a.tmp, label=f"{o['clip']} NEEDED")); rows.append([f"{s:.2f}", f"{e:.2f}", o["clip"] + " MISSING", "", sent])

    with open(f"{a.tmp}/list.txt", "w") as f:
        f.writelines(f"file '{os.path.abspath(p)}'\n" for p in pieces)
    vid = f"{a.tmp}/video.mp4"
    run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{a.tmp}/list.txt", "-c", "copy", vid])

    # stutters: a word repeated right after itself (or its stem: locked/locks), cut audio + video
    norm = lambda t: re.sub(r"[^a-z]", "", t.lower())
    cuts = []
    for p, q in zip(words, words[1:]):
        x, y = norm(p["text"]), norm(q["text"])
        if x and y and len(x) > 2 and (x == y or (x[:4] == y[:4] and len(x) >= 4 and abs(len(x) - len(y)) <= 2)) and q["start"] - p["end"] < 0.6:
            cuts.append((p["start"], q["start"], p["text"] + " " + q["text"]))
    open("stutters.txt", "w").write("\n".join(f"{s:.2f}-{e:.2f}  {t}" for s, e, t in cuts) or "none")
    keep, cur = [], 0.0
    for s, e, _ in cuts:
        keep.append((cur, s)); cur = e
    keep.append((cur, total))
    sel = "+".join(f"between(t,{s:.3f},{e:.3f})" for s, e in keep)
    fade = next((o for o in plan["ops"] if o["op"] == "fade_music"), None)
    af = f"aselect='{sel}',asetpts=N/SR/TB"
    if fade:
        af += f",afade=t=out:st={fade['start'] - sum(e - s for s, e, _ in cuts):.2f}:d={fade['end'] - fade['start']:.2f}"
    af += ",loudnorm=I=-14:TP=-1.5:LRA=11"
    run(["ffmpeg", "-v", "error", "-y", "-i", vid, "-i", a.base, "-map", "0:v", "-map", "1:a",
         "-vf", f"select='{sel}',setpts=N/FRAME_RATE/TB", "-af", af, "-c:v", "libx264", "-preset", "veryfast", "-crf", "21",
         "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-movflags", "+faststart", a.out])

    with open("clipmap.csv", "w", newline="") as f:
        w = csv.writer(f); w.writerow(["v2_start", "v2_end", "source", "source_in", "sentence under it"]); w.writerows(rows)
        for o in todo:
            w.writerow([o["start"], o["end"], "TODO resync", "", o["why"]])
    missing = sum(1 for r in rows if r[2].endswith("MISSING"))
    print(f"built {a.out}: {len(wins)} windows, {len(cuts)} stutter cuts, {missing} clips missing (placeholders), {len(todo)} resync TODO")


if __name__ == "__main__":
    main()
