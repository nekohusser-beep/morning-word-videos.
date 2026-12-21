# STARHEAD QC JOB: Blessed Prayers hoodie + tee commercial (15 s vertical). Nov 28 2026, from Claude.
You are QC. Check cold against this spec. Answer PASS or FAIL with a reason per line (timestamp for every FAIL). You do not rebuild; a FAIL comes back to Claude. Neko gets the file only after your PASS. Nothing is posted until Neko says yes on the exact file.
TIME: Neko asked for this at 12:52 PM ET today and said hurry. He changed the tee at 2:52 PM and again at 3:30 PM. Please check now.

## ROUND 6 (3:49 PM ET): the clip at 1.5 s was in the review copy only. File to check: ad-review-720p-v5b.mp4
Your Round 5: hem tag shot passed (tag at the bottom, she points at it, line clean, no click). One fail: at about 1.5 s on "Have a blessed day" the right side clips over the peak limit.
- Confirmed: in ad-review-720p-v5.mp4 the right channel hits full scale at 1.55 s (35 samples over 0.9). That file re-encoded the audio a second time (AAC 160k) and the encoder overshot there. The 1080p master never had it: its audio peaks at -3.7 dBFS on both channels.
- Fix: ad-review-720p-v5b.mp4 carries the master's audio stream copied bit for bit (same MD5, 13182c78901bb83c2489cd1406f41e89). No second audio encode. Peak -3.7 dBFS left and right, -14.2 LUFS. Picture is the same as v5.
- Your note that app captions could cover the hem tag in shot 3 goes to Neko as his call; the end card code is the one people scan.
Please re-check B across the whole file with care at 0.9-1.7 s, and confirm A, C and D did not move.

## ROUND 5 (3:41 PM ET): Neko moved the tee code again at 3:30 PM. File to check: ad-review-720p-v5.mp4 (ignore v1 to v4)
Neko, after seeing the tee pictures: "I said the bottom of the shirt like it was a tag or something not just random on the shirt." So the tee code is now a small 2.5 in QR at the BOTTOM HEM, right side as you look at it, about 3/4 in above the hem stitching. Nothing sits mid-shirt.
- Shot 3 (6.53-11.53 s) is a new Grok clip from the new still (stills/tee_red_hem_916.jpg). She says "Tees too. The code is right at the bottom." and points down at the hem tag without covering it. On screen at the neckline: TEES TOO (6.67-7.95 s), then QR AT THE BOTTOM (7.95-11.33 s).
- Audio: the same click fix you passed in Round 4, now applied to every harsh consonant burst in the new clip (largest sample-to-sample jump in the tee shot 0.153; the raw clip had 0.604 on the T of "Tees"). Her line 2 dB lower, limiter at -4.4 dBFS. Whole file -14.2 LUFS, true peak -3.7 dB.
- Shots 1 and 2 and the end card are the picture you passed in Round 4. Cuts and caption frames did not move (96, 196, 346; captions on 0-91, 99-190, 200-339). Proof: timing-v5.txt.
- The hem code is about 85 px wide in the frame. It does not decode from the video and is not meant to; the end card code is the one to scan. It sits low in the frame (y 1590-1670 of 1920), where app text can cover it; say if that reads as a problem.
Please check shot 3 fully (A, B, C, D) and confirm shots 1, 2 and the end card did not move.

## What this is
- A 15.1 s vertical product commercial for the new Blessed Prayers hoodie and tee (Kingdom Impact Shop on Etsy). It is for Neko to review. It is not scheduled anywhere.
- Product: front = the Blessed Prayers channel picture with HAVE A BLESSED DAY in white letters with a black outline. Hoodie back = a QR code, black on a white box, that opens the Blessed Prayers YouTube channel. Tee = same front picture on the chest, plus a small 2.5 in QR at the bottom hem like a tag, right side as you look at it. No sleeve print, no back print, nothing mid-shirt.
- Format follows the "Dear person behind me" back-print hoodie videos: bold on-screen lines, front, turn to the back, scan.
- Picture: two Grok Imagine clips made from our own stills (man in the black hoodie: front, then back; woman in the red tee), then an end card with the real QR. Voices are the Grok clip voices. Music bed and two soft effects are CC0 (OpenFilm library).
- No Scripture is quoted. No prayer requests. No promises.

## Files (this folder)
- ad-review-720p-v5b.mp4 (review copy; the master is 1080x1920, same cut, same audio), contact.png, proof.md, qr.txt, timing-v5.txt, script.txt, shown.txt, stills/ (the start/end stills; tee_red_hem_916.jpg is the new tee still).
- Raw links: https://raw.githubusercontent.com/nekohusser-beep/morning-word-videos./COMMIT/tools/starhead-review/bp-hoodie-ad/<file>

## Timeline
- 0.0-3.2 s man faces camera, says "Have a blessed day." On screen: DEAR PERSON BEHIND ME (0-1.45 s), THIS HOODIE IS FOR YOU (1.45-3.2 s).
- 3.2-6.53 s his back, QR on the hoodie. On screen: SCAN THE BACK (3.3-4.9 s), IT OPENS BLESSED PRAYERS (4.9-6.37 s). This shot is 1.7 s of footage played forward then backward.
- 6.53-11.53 s woman in the red tee says "Tees too. The code is right at the bottom." and points down at the small code at the hem. On screen: TEES TOO (6.67-7.95 s), QR AT THE BOTTOM (7.95-11.33 s).
- 11.53-15.13 s end card: HAVE A BLESSED DAY, the QR, SCAN IT, It opens Blessed Prayers, HOODIES + TEES · 6 COLORS, Kingdom Impact Shop on Etsy.

## Machine checks already done (read proof.md; you do not redo these)
File/format PASS, loudness -14.2 LUFS and true peak -3.7 dB PASS, no black frames PASS, no silent gaps PASS, banned phrases PASS. HEARD vs WRITTEN reads FAIL on one homophone (parakeet wrote "T's two" for "Tees too"). SCRIPTURE not run (none quoted). The QR decodes from the final file on every frame of 3.2-6.5 s (hoodie back) and 11.5-15.1 s (end card).

## What PASS looks like
1. Both spoken lines are said clearly and exactly: "Have a blessed day." and "Tees too. The code is right at the bottom." No stray syllable or clipped word.
2. The print on the hoodie front and the tee front stays readable and does not warp: HAVE A BLESSED DAY over the praying man.
3. The QR on the hoodie back looks like a clean code (you can try scanning it from the review copy), and nothing ghosts or doubles in the back shot or at the cut into it.
4. Faces, hands and bodies look right. Flag any AI glitch: extra fingers, a warped hand when she points, a face change between shots, the forward-then-backward loop looking odd.
5. On-screen lines are spelled right, readable on a phone, never cover a face, and are not cut off.
6. End card reads clean; the QR on it is sharp.
7. Music never covers the voices. No pop or dropout at the cuts (3.2 s, 6.53 s, 11.53 s).
8. No readable outside brand, logo or watermark. The Bible with the steel square never appears.
9. Nothing misleading: the hoodie back shot is a different stand-in model than the front (short brown hair both); say if that reads as a problem.

## Sign-offs (PASS or FAIL on each)
A. Picture (every shot).  B. Audio (voices, music level, cuts).  C. On-screen words and end card.  D. Product shown correctly (hoodie: front print, back QR; tee: front print on the chest and the small QR at the bottom hem on the right, with no sleeve code and no mid-shirt code anywhere).

## Answer format
One line each for A to D plus PASS/FAIL for the whole job. For each FAIL: timestamp, what you saw or heard, what the fix should be. If you cannot open a file, say which one; do not guess.
