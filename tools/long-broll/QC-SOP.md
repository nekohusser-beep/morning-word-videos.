# Video QC SOP: nothing reaches Neko until it passes every line (Neko, Dec 22 2026)

Neko, Dec 22 2026: "Voice sounds robotic... the videos look like crap very pixelated in some areas... make sure they are all right before you bring them to me, don't bring me slop anymore."
What went wrong that day: the phone copies were squeezed to 7 MB (70 kbps video, 28 kbps audio), 16 of the b-roll clips were only 720p, every Short was cropped out of 1080p landscape clips (a 608 px slice blown up to 1080), the final encode ran about 4 Mbps, and the voice was slowed with atempo.

## 1. Sources (before the build)
- Long videos: every clip at least 1920x1080, read from the probe log (the real size, not the file name). 720p clips get swapped.
- Shorts: every clip 4K (3840x2160 or bigger) so the vertical crop is at least 1215 px wide, or a real vertical clip at least 1080 wide. A 1080p landscape clip never goes in a Short.
- Look at every probe strip. No dark-for-seconds shots in the first 15 s of a Short.

## 2. Voice
- Chatterbox takes: the chosen take must score 0.985+ with large-v3-turbo.
- Slow it with rubberband (formant preserved), never atempo, and never slower than 0.95. Pace comes from the pauses, not the stretch.
- A Short opens on the pain line, never "The first place..." / "The second fear...".

## 3. Encode (tools/long-broll/build.py defaults)
- Segments crf 12; final crf 17, max 16M, preset slow, tune film, audio AAC 256k 48 kHz.
- After the build, measure: 1080p long at least 7 Mbps, Short at least 9 Mbps. Lower means re-encode.

## 4. Look and listen at full size
- Frames every 10 s of the 1080p master at 1:1 (not the contact sheet): no blocks, no banding in the dark shots, no blurry upscales.
- Whisper medium on the master at least 99% of script words (spelling-only misses are OK); any real miss gets re-voiced.

## 5. What Neko gets
- Never a squeezed preview. Shorts go to him as the full 1080p file. Longs go as 1080p, or as 720p at 3 Mbps or more with 160 kbps audio when 1080p is too big to send.
- The note says what was checked, in one line.
