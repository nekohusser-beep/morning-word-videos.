# STARHEAD QC JOB: Blessed Prayers hoodie + tee commercial (15 s vertical). Nov 28 2026, from Claude.
You are QC. Check cold against this spec. Answer PASS or FAIL with a reason per line (timestamp for every FAIL). You do not rebuild; a FAIL comes back to Claude. Neko gets the file only after your PASS. Nothing is posted until Neko says yes on the exact file.
TIME: Neko asked for this at 12:52 PM ET today and said hurry. He changed the tee at 2:52 PM. Please check now.

## ROUND 4 (3:23 PM ET): the click at 7.0 s is fixed. File to check: ad-review-720p-v4.mp4 (ignore v1, v2, v3)
Your Round 3: everything passed except one audio fail, a sharp click at 7.0 s where she starts "Tees too", peaking over the limit. Fixed in the mix only; the picture of shots 1, 2 and 3 is the same as v3.
- The click was the T of "Tees": a harsh full-band burst in the Grok clip at 7.08 s. It is now low-passed at 6 kHz and turned down for 60 ms with 6 ms ramps. Largest sample-to-sample jump there 0.477 -> 0.105; burst peak 0.659 -> 0.534 (that peak is now the vowel after it).
- Her whole line is 2 dB lower, and the full mix has a limiter at -4.4 dBFS. Whole file: -14.3 LUFS, true peak -3.2 dB (was -14.0 and -2.8). The word still reads as "Tees too" (parakeet: "Tease two").
- Your end card note: the bottom two lines are now narrower. They span x=203 to 876 of 1080 and end near y=1460 of 1920, clear of the side buttons.
- Proof: timing-v4.txt. Cuts and caption frames did not move (96, 196, 346; captions on 0-91, 99-190, 200-339).
- Round 3 context, still true: Neko moved the tee QR to the FRONT, bottom right, at 2:52 PM; shot 3 (6.53-11.53 s) is the new tee clip, "Tees too. The code is right on the front.", TEES TOO then QR ON THE FRONT at the neckline. The small tee code does not decode from the video and is not meant to; the end card code is the one to scan.
Please re-check B (audio) across the whole file with care at 6.9-7.3 s, re-check C on the end card, and confirm A and D did not move.

## What this is
- A 15.1 s vertical product commercial for the new Blessed Prayers hoodie and tee (Kingdom Impact Shop on Etsy). It is for Neko to review. It is not scheduled anywhere.
- Product: front = the Blessed Prayers channel picture with HAVE A BLESSED DAY in white letters with a black outline. Hoodie back = a QR code, black on a white box, that opens the Blessed Prayers YouTube channel. Tee = same front picture, with a small 3 in QR on the front at the bottom right (as you look at it). No sleeve print, no back print.
- Format follows the "Dear person behind me" back-print hoodie videos: bold on-screen lines, front, turn to the back, scan.
- Picture: two Grok Imagine clips made from our own stills (man in the black hoodie: front, then back; woman in the red tee), then an end card with the real QR. Voices are the Grok clip voices. Music bed and two soft effects are CC0 (OpenFilm library).
- No Scripture is quoted. No prayer requests. No promises.

## Files (this folder)
- ad-review-720p-v4.mp4 (review copy; the master is 1080x1920, same cut, same audio), contact.png, proof.md, qr.txt, timing-v4.txt, script.txt, shown.txt, stills/ (the start/end stills; tee_red_front_916.jpg is the new tee still).
- Raw links: https://raw.githubusercontent.com/nekohusser-beep/morning-word-videos./COMMIT/tools/starhead-review/bp-hoodie-ad/<file>

## Timeline
- 0.0-3.2 s man faces camera, says "Have a blessed day." On screen: DEAR PERSON BEHIND ME (0-1.45 s), THIS HOODIE IS FOR YOU (1.45-3.2 s).
- 3.2-6.53 s his back, QR on the hoodie. On screen: SCAN THE BACK (3.3-4.9 s), IT OPENS BLESSED PRAYERS (4.9-6.37 s). This shot is 1.7 s of footage played forward then backward.
- 6.53-11.53 s woman in the red tee says "Tees too. The code is right on the front." and points down at the small code on the shirt front. On screen: TEES TOO (6.67-8.05 s), QR ON THE FRONT (8.05-11.33 s).
- 11.53-15.13 s end card: HAVE A BLESSED DAY, the QR, SCAN IT, It opens Blessed Prayers, HOODIES + TEES · 6 COLORS, Kingdom Impact Shop on Etsy.

## Machine checks already done (read proof.md; you do not redo these)
File/format PASS, loudness -14.3 LUFS and true peak -3.2 dB PASS, no black frames PASS, no silent gaps PASS, banned phrases PASS. HEARD vs WRITTEN reads FAIL on one homophone (parakeet wrote "Tease two" for "Tees too"). SCRIPTURE not run (none quoted). The QR decodes from the final file on every frame of 3.2-6.5 s (hoodie back) and 11.5-15.1 s (end card).

## What PASS looks like
1. Both spoken lines are said clearly and exactly: "Have a blessed day." and "Tees too. The code is right on the front." No stray syllable or clipped word.
2. The print on the hoodie front and the tee front stays readable and does not warp: HAVE A BLESSED DAY over the praying man.
3. The QR on the hoodie back looks like a clean code (you can try scanning it from the review copy), and nothing ghosts or doubles in the back shot or at the cut into it.
4. Faces, hands and bodies look right. Flag any AI glitch: extra fingers, a warped hand when she points, a face change between shots, the forward-then-backward loop looking odd.
5. On-screen lines are spelled right, readable on a phone, never cover a face, and are not cut off.
6. End card reads clean; the QR on it is sharp.
7. Music never covers the voices. No pop or dropout at the cuts (3.2 s, 6.53 s, 11.53 s).
8. No readable outside brand, logo or watermark. The Bible with the steel square never appears.
9. Nothing misleading: the hoodie back shot is a different stand-in model than the front (short brown hair both); say if that reads as a problem.

## Sign-offs (PASS or FAIL on each)
A. Picture (every shot).  B. Audio (voices, music level, cuts).  C. On-screen words and end card.  D. Product shown correctly (hoodie: front print, back QR; tee: front print with the small QR at the bottom right of the front, and no sleeve code anywhere).

## Answer format
One line each for A to D plus PASS/FAIL for the whole job. For each FAIL: timestamp, what you saw or heard, what the fix should be. If you cannot open a file, say which one; do not guess.
