# The Divide Trap (Blessed Prayers Short, Dec 14 2026, 0 credits)
From a Threads post Neko sent (@issacwharper, farmer / dry well / eighty rats). Our own script, same concept.
v1 (well-tunnel animation, Kokoro am_onyx) was rejected by Neko: voice "half asleep", video "the weakest thing". v3 is the file sent for his review:
The Divide Trap v3 - Blessed Prayers Short.mp4, 43.4 s, 1080x1920, sha256 c8891fd1b865190e208ba901f7785381ed189500188f5364a0d30462fb415b04. proof.py 10 of 10 (proof/proof.md). NOT posted. Needs his yes on the file, then IQ Vid.

## How it was built (the free route, reusable for any hook Short)
1. Script: script.txt. Humanize gate PASS (tools/humanize/gate.py in kingdom-brain). Verses inside [[ ]].
2. Voice: Warrior King (tools/war-short/ref-warrior-king.wav, the voice Neko picked for The War You Can't See). table-read.yml with tr_lines.json, 3 takes a line.
   build/prep_takes.py trims and levels the takes; short-kit.yml (what=tx) gives Whisper word times; build/pick.py keeps the slowest take that is word-for-word exact,
   slows it 5 percent (atempo 0.95, inside the VIDEO-RULES limit) and writes align.json. Pace 3.35 words a talking second (War short: 3.41).
3. Pictures: 15 stills made in the Gemini app (Nano Banana, Neko's Pro plan, Chrome Browser 1), one prompt a picture, 9:16, "oil painting in the style of the old masters".
   Pulling a Gemini picture out with no download: draw it full size in a fixed overlay, zoom-screenshot four 1080x636 tiles (step 428), build/stitch.py joins them (seam check).
   A fetch to ntfy from the Gemini tab is blocked by the page (Failed to fetch). Gemini refuses or errors on fight pictures with people: ask for back-to-back or arguing instead, or open a new chat.
4. Depth: short-kit.yml (what=depth) writes a Depth-Anything-V2 map per still. build/para.py turns still + depth into a moving 2.5D shot (parallax, dolly, tilt).
5. Picture + type: build/build_dt.py (Hell 3 Days kit: word-by-word slams timed to the voice, embers, fire title card, hits). `python3 build_dt.py prev <t>...` for stills, `full <part> <parts>` to render in parallel.
6. Sound: build/audio_dt.py (drone, strings, heartbeat, hits, riser, major pad, bells; voice ducking). Two-pass loudnorm to -14 LUFS.
7. Checks: Whisper on the finished mix (short-kit tx on final/w16/heard.wav) = 120 of 120 words; proof.py 10 of 10. The recognizer writes 80 for "eighty": norm_heard needs '80':'eighty' (build/norm_heard_local.py).

## Free still routes tried on a runner (short-kit.yml what=art, tools/free-gen/art_depth.py)
- HF ZeroGPU FLUX.1-schnell Space: 3 pictures per runner with no token, then "exceeded your ZeroGPU runs limit". The repo secret HF_TOKEN is empty.
- Pollinations flux: answers 402 Payment Required unless paced (about one picture every 45 to 50 s), 576x1024 only. Weaker than Gemini. Backup only.
