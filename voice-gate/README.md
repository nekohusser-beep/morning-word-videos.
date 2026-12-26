# Voice gate (Neko, Dec 25 2026: "Do not bring me back another video... that has that robotic sound or that real airy sound in it.")

The robotic / airy sound was measurable. Tested Dec 25 on the same narrator lines (voice lab run 51830027163, branch tmp-s1225-vlabout):

| Audio | UTMOS (naturalness, 1-5) | Spectral flatness |
|---|---|---|
| Chatterbox take, natural speed | 4.32 | 0.047 |
| Same take, cleaner reference + default settings (ex .5, cfg .5, temp .8) | 4.34 | 0.039 |
| Same take slowed with rubberband 0.95 (what every build since Dec 14 did) | 3.44 | 0.060 |
| Shipped Dec 25 voice tracks | 3.22-3.27 | 0.057-0.058 |
| Dec 25 morning voice rebuilt with no stretch | 4.38 (worst 10 s 4.14) | 0.050 |

Every stretched clip scored under 3.7. Every natural-speed clip scored 4.14 or more. Cause: the time-stretch (atempo .92 before Dec 22, rubberband .95 after). The old clone reference also carried extra hiss above 5 kHz ("airy"); martyrs_ref_clean.wav is that reference run through Resemble Enhance.

Rules
1. No time-stretch, ever. assemble.py is retired; assemble_natural.py builds at natural speed.
2. Clone from tools/long-broll/direct-voice/martyrs_ref_clean.wav (copy it in as ny_ref.wav).
3. tools/voice-gate/gate.py must PASS on voice.wav: every 10 s window of speech 3.8+, mean 4.0+, flatness 0.054 or less. long-broll.yml runs it before the build and stops the build on FAIL, so a robotic voice cannot become a video.
4. tts_direct.py writes "mos" on every take; never pick a take under 4.0.
5. EVERY FINISHED VIDEO IS GATED BEFORE IT GOES OUT, by every worker and every route (Neko Dec 25 2026: "The voice naturalizer should be ran on all videos as part of the quality check pass that to all the workers"). Longs, Shorts, verse cards, Kingdom Impact promos, Big Skip, Naomi, anything with a voice. Same numbers, run on the finished file's audio by tools/voice-gate/check.py:
   - yt-upload (yt_push.py upload_one): gates the joined file before the upload starts. FAIL = not uploaded, job moves to tools/yt-push/hold/<profile>/ with the reason.
   - feeder.py: gates every card in queue/ready before it goes to ANY channel (YouTube, TikTok, Instagram, Facebook, Threads by Buffer). FAIL = card moves to queue/held/.
   - youtube-upload.yml (old direct uploader): the step stops before upload on FAIL.
   - long-broll.yml: gates voice.wav before the build.
   - Anyone else (Lumi, Starhead, Dispatch, Steven Spielbot, Hermes, a laptop chat, a scheduled task) who uploads, schedules, posts or shows Neko a video by any other route (Studio in a browser, Buffer by hand, desk-poster, Metricool, a Drive file) runs check.py on that exact file first and only moves on with a PASS. No PASS = it does not go out and it does not go to Neko.
   Every result is kept in tools/voice-gate/ledger.json by the file's sha256 (the record that it was checked).

Run it by hand: pip install torch torchaudio librosa praat-parselmouth scipy soundfile; python3 tools/voice-gate/gate.py out.json file.wav [more files, mp4 works too]. A final mix with the piano bed scores lower than the bare voice; gate the voice.wav, and compare finished videos only against an unstretched mix.
