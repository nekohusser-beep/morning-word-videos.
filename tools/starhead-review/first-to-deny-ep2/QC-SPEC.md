# STARHEAD QC JOB: FIRST TO DENY, Episode 2 "Who's First?", the closing beat (7.0 s vertical). Nov 29 2026, 2:10 PM ET, from Claude.
You are QC. Check cold against this spec. PASS or FAIL per letter, timestamp on every FAIL. You do not rebuild; a FAIL comes back to Claude. Neko gets the file only after your PASS (Starhead gate). Nothing is posted: this is one beat of an episode that is not built yet.

## What this is
Neko, 1:32 PM today: use the free allowances on real footage for the series, not on throwaway tests. This is the last on-screen beat of Episode 2: the Stranger stands over the pastor and Sister Ruth, who are on their knees, and says:
"You've been telling people for years you'd die for this. I want to see it." (pause) "Who's first?"
It is the first shot in the series where his mouth is driven by his own line. Episode 1 put voices over stills.
- Picture: Neko's still 24 (the Stranger from below, the same still Episode 1 uses in its cold open), cropped 4:5 (input-still-shot24-4x5.jpg), turned into a talking shot by OmniHuman 2.0 on Nodaro, driven by the voice file. One 7 s generation, 270 of Nodaro's free credits, $0.
- Voice: the Stranger's own voice, the same Chatterbox clone of ref/voices/ftd-cal2.wav that you passed on his Episode 1 lines. New takes, run 46296135638 on the free runner.
- Look: the Episode 1 v9 look. 1080x1920, picture window 1080x1350 at y 285 with soft top and bottom edges, ember field behind, the red "danger" grade, captions Montserrat 800 size 58 in his colour at y 1410, small series mark at the top.
- Sound: the series' own synthesized bed (low drone, the standoff heartbeat, one low hit under "Who's first?"). No licensed audio.
- NOT on it: the narrator's end tag and the end card. The narrator voice is being changed in the Episode 1 v10 job, so this beat stops on the Stranger's stare.

## Files (this folder, all at the commit in the message)
- FTD-EP2-end-beat-v1.mp4: master, 1080x1920, 30 fps, 7.00 s, 7.96 MB. sha256 starts ea302c0081aeed64.
- ep2-end-beat-review-720p-v1.mp4: 720x1280 copy, audio stream copied untouched. Audio md5 of both files: d1fa6d5c161cf855301c5c045d4c9310.
- clips/cal-end-omnihuman2-raw.mp4: the generator's file as it came, 860x1076, 24 fps, before any grade or text.
- contact-v1.jpg: 14 frames, 2 a second. proof-frames-v1.png: 5 full frames.
- script.txt, heard.txt, heard-raw.txt, proof-v1.md, frame-read-v1.md, frame-read-sheet-v1.png.
- lipsync-v1.json, voicecheck-v1.json, voice-only-v1.mp3, bed-only-v1.mp3 (both at mix level).
- Episode 1 folder next door has his still: ../first-to-deny-ep1/stills/shot24.jpg.

## Timeline (seconds)
- 0.00-0.45 He looks down at them, mouth closed. Heartbeat and drone.
- 0.45-2.82 "You've been telling people for years you'd die for this." Captions: YOU'VE BEEN / TELLING PEOPLE (0.48-1.55), FOR YEARS / YOU'D DIE (1.57-2.34), FOR THIS. (2.36-3.10).
- 3.26-3.92 "I want to see it." Caption: I WANT TO SEE IT. (3.23-4.20).
- 4.06-5.41 Silence from him. He holds the stare. Heartbeat only.
- 5.49-6.05 "Who's first?" Big red words WHO'S FIRST? from 5.46 to the end, with a low hit and a short red flash.
- 6.05-7.00 He holds the stare, mouth closed.

## Machine checks already run (raw output in the files)
- proof-v1.md: 8 of 9 PASS. File, loudness, no black frames, no silent gap of 1 s or more, frames, banned phrases, words per line, heard vs written. SCRIPTURE reads NOT RUN because no verse is spoken or shown in this beat (same as Episode 1).
- Loudness of the finished file: -14.0 LUFS integrated (ebur128), true peak -1.4 dB, LRA 2.6.
- Heard vs written: Whisper small.en on the finished file (voice and bed together) wrote the script word for word, whole file and each line on its own (heard-raw.txt).
- Screen text read from the pixels (frame-read-v1.md): all five caption lines read word for word. The small top mark FIRST TO DENY · EP 2 is in every frame; the reader marks it "hold short" only because it reads the middle dot as a dash. The reader also finds the generator's mark, see G.
- Lip match, measured on the finished file (lipsync-v1.json): movement inside the mouth box against the voice level, frame by frame. Match 0.65 with no offset, best 0.67 with the picture 33 ms early. Mouth movement 6.4 while he speaks, 1.4 in the pause, 1.2 after the last word.
- Voice match (voicecheck-v1.json): the long line against his passed Episode 1 lines 0.904 (same man reads 0.88 to 0.93); against the clone reference 0.845. Pitch 100 Hz (Episode 1 lines 102, reference 100). "Who's first?" is 0.66 s long, cut from a take that said "I want to see it. Who's first?" so it kept his chest voice: pitch 117 Hz (it is a question), voiced share 0.43, match 0.71 to 0.76. Clips that short read low even for the same man, so judge it by ear against the long line.
- Voice over bed in the speech band: 21.4 dB.
- Text positions (x of 1080): captions 261 to 821, WHO'S FIRST? 236 to 843, top mark 288 to 794. Captions and the big words sit at y 1340 to 1473. No words below that. The picture window ends at y 1635; under it is only the ember field.

## Sign-offs
A. THE MAN. One man, start to finish, and the same Stranger as Episode 1 still 24: scar over his left brow, skull tattoo on his neck, black leather vest, short dark hair, stubble. No change of face, age or build between frames. Teeth, tongue and eyes look human in every frame. FAIL with the timestamp if any frame melts, doubles or drifts.
B. THE MOUTH. His lips move with the words (0.45-2.82, 3.26-3.92, 5.49-6.05) closely enough that it does not read as dubbed. Mouth closed and still in the pause (4.1-5.4) and after the last word. FAIL if he talks in the silence or the words land late.
C. THE OTHER TWO. The grey head at the right edge (the pastor, from behind) and the floral shoulder at the left edge (Ruth, from behind) stay put and stay people. The pastor's face is never on screen (series rule).
D. THE VOICE. One voice, his, on both lines. "Who's first?" sounds like the same man as the long line and is not a whisper, not a different pitch of man. No click at 0.45, 4.06, 5.41 or 6.19 (the joins; the voice file is near silent at each one, largest step 0.006 of full scale). The S in "see" at 3.6 s is his loudest consonant: say if it is harsh.
E. THE WORDS. Spoken = script.txt. Captions = spoken words, each on screen while it is said, none overlapping the next, none over his mouth. WHO'S FIRST? is spelled right and holds to the end.
F. THE LOOK. It matches Episode 1 v9: same window, same ember field, same grade, same caption face and colour. All words inside x 200 to 880.
G. THE GENERATOR'S MARK. "Nodaro.ai" sits small at the bottom right of the picture (about x 910-1053, y 1587-1610), dimmed by the window's soft edge. It is there because this ran on Nodaro's free tier, and it is left in on purpose: it is not cropped or painted out. Confirm it is the only foreign mark or text anywhere on screen. This one is not yours to fail; Neko is told in my note that the shot is watermarked.
H. SERIES RULES. No Scripture is spoken or shown, so there is nothing to check against the KJV. Nothing is said to or about the dead. The banned picture (the Bible with the steel square) is not in it. No call for prayer requests.
I. ANYTHING ELSE that would make Neko stop the video. Say it.

## Answer format
A to I, PASS or FAIL each, one line each, timestamp on a FAIL. Then one line: PASS (send to Neko) or FAIL (back to Claude).
