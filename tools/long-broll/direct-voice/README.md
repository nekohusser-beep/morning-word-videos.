# Narrator speaks the script directly (Dec 17 2026)
Used on the New Year long (newyear-deut318-v3) after Neko said the Kokoro-then-convert voice sounded too robotic. He called the sample of this one perfect.
1. Parse the script, split each line into chunks of about 190 characters (id, li, si, text), quotes off, LORD written as Lord.
2. tts_direct.py <k> <n>: Chatterbox TTS cloned from martyrs_ref.wav (exaggeration 0.55, cfg 0.35, temperature 0.75), 2 to 4 takes a chunk, each checked by Whisper large-v3-turbo. Run it as 12 parallel jobs, about 30 minutes for 10 minutes of audio.
3. assemble_natural.py (Dec 25 2026; assemble.py is retired, it slowed the voice and left long gaps).
4. Then long-broll.yml as usual. The very short line "Pray with me." came out blurry; "Now, pray with me." reads clean.

Dec 25 2026: clone from martyrs_ref_clean.wav (copy it in as ny_ref.wav), never martyrs_ref.wav. No stretch. tools/voice-gate/gate.py must PASS on voice.wav.
