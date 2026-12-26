# Video pack, Sat Dec 26 2026: 2 long prayers + 4 Shorts

Nothing posted, scheduled or uploaded. Cost $0. No Christmas or holiday content.
Voice: 21 Martyrs narrator speaking the script directly at natural speed (Chatterbox, cloned from martyrs_ref_clean.wav, no time-stretch), every take checked by Whisper large-v3-turbo and UTMOS, assembled with the new asm3.py (several takes per line, no stretch). Every video passed the voice gate (long-broll.yml stops the build on a FAIL). CC0 piano bed from tmp-ny-work3. Every prayer closes "In Jesus' name, Amen." All 16 Scripture quotes matched word for word against the KJV text file (github.com/thiagobodruk/bible).
Prompt frame: "YouTube Script Engine, High Retention" (tools/prompts-chat), used for the order only (hook, promise, 5 segments, why, prayer, one-word comment). Wording is ours.
Source angles (trend brief 2026-12-25, newest; today's 5:41 AM brief had not landed): Isaiah 26:3 is the most used verse among this week's movers (5 times), and "God, Quiet My Racing Mind" sits in the anxiety lane. Current-event HOOK: the post-Christmas nor'easter / bomb cyclone in the Northeast, so the night prayer opens on wind at the windows and prays for people on the roads and the ones working through the storm. Theirs stay general ("Watch What Happens When You Say This Night Prayer"); ours names five storms by name and goes to Jesus asleep in the boat.
Clips: 30 new Pexels storm clips found through the free Pexels title index on a runner (branch tmp-s1226-pexsearch), 30 probed (tmp-s1226-probe2), 18 kept after looking at every strip; the rest from clips our earlier builds already checked. Longs 1080p+ sources only, Shorts 4K sources only (UHD files checked on tmp-s1226-uhdq). No clip twice inside any video.
Fixes made after looking at every shot: night long lost a flat grey typhoon shot, a smiling woman at a door (wrong for "the door that closed too hard"), and two near-black night shots; Short 2b lost a near-black city shot and a blurry hand; Short 1b lost a woman holding a phone up on a beach. Short 1a's first voice failed the gate on airiness (flatness 0.0542 vs 0.054 limit), so I re-picked 4 takes (0.0521) and rebuilt; it passed.

Finished-file voice gate (tools/voice-gate/check.py on the final file with the piano, the same check yt-upload runs) on a runner, plus Whisper large-v3 on every finished file:

| Video | Length | Voice gate, bare voice (in build) | Voice gate, finished file | Words heard, large-v3 | Draft release |
|---|---|---|---|---|---|
| Mind Racing Already? (morning long) | 4:14 | PASS 4.41 (worst 4.09) | PASS 4.22 (worst 3.91) | 769 of 775 (KJV spellings) | peace-is263-v3 |
| Storm Raging Tonight? (night long) | 4:06 | PASS 4.43 (worst 4.32) | PASS 4.16 (worst 3.89) | 755 of 755 | storm-ps10729-v2 |
| Short 1a Mind racing the second you wake up? | 38 s | PASS (flat 0.051) | PASS 4.09 (worst 3.81) | 120 of 120 | shorts1226-pca-v2 |
| Short 1b Scared of what might happen today? | 36 s | PASS 4.29 | PASS 4.11 (worst 3.80) | 107 of 107 | shorts1226-pcb-v2 |
| Short 2a Storm outside your window tonight? | 39 s | PASS 4.45 | PASS 4.20 (worst 3.82) | 112 of 112 | shorts1226-psc-v3 |
| Short 2b Feel like you are sinking tonight? | 41 s | PASS 4.39 | PASS 4.09 (worst 3.91) | 121 of 121 | shorts1226-psd-v3 |
| Rebuilt New Year long (task 3) | 8:20 | PASS 4.42 (worst 4.27) | PASS 4.19 (worst 3.88) | 1,604 of 1,629 (numbers written as digits) | newyear-deut318-v4 |

Found and fixed on the way: the piano bed (tmp-ny-work3 bed.mp3) gets louder and busier from 30 to 50 seconds. On the finished files that stretch pulled the 30-40 s window under 3.8 on the morning long and two Shorts, even though the bare voice scored 4.4 there. Rebuilt those three with the bed's quiet parts only (bed_cut.mp3 in build/, a 37 s loop of 0-28 s and 49-60 s): all PASS. Use build/bed_cut.mp3 for future builds. Phone copies keep the finished file's own sound (re-encoding the sound to save space failed the gate on every copy), so the longs are too big for the Drive connector's 7 MB limit; the longs come as 720p files in this chat and full 1080p on the draft releases.

---|---|---|---|---|
| Mind Racing Already? (morning long) | 4:14 | PASS 4.41 (worst 10 s 4.09), flat 0.045 | 769 of 775 (rest are KJV spellings: "every thing", "exalteth", "Jesus'") | peace-is263-v1 |
| Storm Raging Tonight? (night long) | see below | see below | see below | storm-ps10729-v2 |
| Short 1a Mind racing the second you wake up? | 39 s | PASS 4.44 (worst 4.42), flat 0.052 | 120 of 120 | shorts1226-pca-v1 |
| Short 1b Scared of what might happen today? | 36 s | PASS 4.29 (worst 4.07) | 107 of 107 | shorts1226-pcb-v2 |
| Short 2a Storm outside your window tonight? | 39 s | PASS 4.45 (worst 4.40) | 111 of 112 ("Jesus'") | shorts1226-psc-v2 |
| Short 2b Feel like you are sinking tonight? | 41 s | PASS 4.39 (worst 4.34) | 121 of 121 | shorts1226-psd-v3 |

---

## LONG 1 (morning): Mind Racing Already? (Isaiah 26:3)

IQ Vid (run 51950081316): "perfect peace prayer" medium 42, 17.1K views a day land on the top 10, only 20% of titles use it. "morning prayer for peace of mind" medium 45, 13.3K a day, 30% of titles. "prayer for racing thoughts" low 33, 10% of titles (description + tags). "morning prayer for anxiety" 70% of titles use it, so it goes in tags, not the title. "isaiah 26:3" low 31, tiny, verse goes last.

Title:
```
Woke Up Worried? Morning Prayer for Perfect Peace | Isaiah 26:3
```
Description:
```
Woke up worried? Your eyes opened this morning and your mind was already running: the bills, the people you love, the what ifs. This morning prayer for perfect peace takes the five thoughts that race the hardest and stays your mind on Him, one at a time: the money, the people you can't fix, the what ifs, the replay of yesterday, and the voice that says "I can't do this." Then it goes to the cross, where your peace was paid for.

"Thou wilt keep him in perfect peace, whose mind is stayed on thee: because he trusteth in thee." Isaiah 26:3

Type one word in the comments: Peace.

0:00 Mind already racing?
0:24 5 thoughts that race the hardest
0:36 1. The money
1:05 2. The people you love
1:30 3. The what ifs
1:58 4. The replay
2:30 5. I can't do this
2:56 Where peace comes from
3:36 Pray with me

Scripture in this prayer: Isaiah 26:3, Philippians 4:6, 1 Peter 5:7, Matthew 6:34, 2 Corinthians 10:5, Psalm 94:19, Isaiah 53:5, John 14:27.

Narration: AI-generated voice.
#morningprayer #peaceofmind #isaiah263
```
Tags (15):
```
perfect peace prayer, morning prayer for peace of mind, morning prayer for anxiety, prayer for racing thoughts, prayer for a racing mind, morning prayer for worry, morning prayer for overthinking and anxiety, prayer for peace of mind, isaiah 26:3, philippians 4:6, matthew 6:34, john 14:27, christian morning prayer, morning prayer kjv, morning prayer
```
Pinned comment:
```
Type one word: Peace. Whatever was racing through your mind when you woke up, give it to Him right now. Lord, keep every mind here stayed on You today. In Jesus' name, Amen.
```
Thumbnail: peace-thumbnail.jpg (WOKE UP WORRIED?), a frame from a clip inside the long, no captions.

## LONG 2 (night): Storm Raging Tonight? (Psalm 107:29)

IQ Vid (run 51950081316): "night prayer for peace in the storm" medium 40, 16.3K views a day land on the top 10, 40% of titles. "prayer when life feels like a storm" medium 43, 14.4K a day, only 20% of titles. "prayer for protection during a storm" low 31, 14.6K a day, 0% of titles (Short 2a takes it). "psalm 107:29" very low 13, verse goes last.

Title:
```
Storm Raging Tonight? Night Prayer for Peace in the Storm | Psalm 107:29
```
Description:
```
Storm raging tonight? Maybe it is the wind and snow outside your window after this week's nor'easter. Maybe it is your marriage, your body, your money, or your mind. This night prayer for peace in the storm names five storms and hands each one to the One who can speak to the wind: the storm outside, the storm at home, the storm in your body, the storm in your money, and the storm in your mind. Then it goes to the boat, where Jesus was asleep because He was not afraid.

"He maketh the storm a calm, so that the waves thereof are still." Psalm 107:29

Type one word in the comments: Calm.

0:00 Storm tonight?
0:23 5 storms
0:33 1. The storm outside
0:58 2. The storm at home
1:29 3. The storm in your body
2:01 4. The storm in your money
2:33 5. The storm in your mind
3:00 He was asleep in the boat
3:33 Pray with me

Scripture in this prayer: Psalm 107:29, Psalm 46:1, Mark 4:39, Isaiah 43:2, Matthew 14:30, Psalm 61:2, John 16:33, Psalm 3:5.

Narration: AI-generated voice.
#nightprayer #prayerforpeace #psalm107
```
Tags (15):
```
night prayer for peace in the storm, prayer when life feels like a storm, prayer for protection during a storm, night prayer for peace, prayer for the storm to stop, prayer to calm the storm, night prayer for protection, night prayer before sleep, peace be still, psalm 107:29, mark 4:39, isaiah 43:2, matthew 14:30, christian night prayer, night prayer kjv
```
Pinned comment:
```
Type one word: Calm. Then tell us which storm you are in tonight, and we will pray with you. Lord, speak peace over every home here tonight. In Jesus' name, Amen.
```
Thumbnail: storm-thumbnail.jpg (STORM TONIGHT?), a frame from a clip inside the long, no captions.

---

## The 4 Shorts

IQ Vid proven Shorts (run 51950867941): the big ones say plainly what the prayer is for ("Prayer For Peace Of Mind | Christian Prayers For Peaceful Mind and Heart" 868K, "Prayer For Worry | Powerful Prayers Against Worry, Stress, Fear" 277K, "Jesus Help Me | A Prayer For Help In Times of Trouble" 2.4M, "PRAYER AGAINST BAD WEATHER" 69K). So each Short leads with the pain and names the prayer. Keyword run for the Short titles: run 51950869720 ("prayer for protection during a storm" 13.2K a day and no title uses it; "lord save me prayer" 12.3K a day, 10% of titles).

### Short 1a (points to Long 1), 39 s
```
Worried the Second You Wake Up? A Prayer for Peace of Mind | Isaiah 26:3
```
```
Mind racing the second you wake up? Not a little peace. Perfect peace, for the mind that stays on Him. The full morning prayer is on our channel: "Woke Up Worried? Morning Prayer for Perfect Peace | Isaiah 26:3".

"Thou wilt keep him in perfect peace, whose mind is stayed on thee: because he trusteth in thee." Isaiah 26:3
#shorts #prayer #peaceofmind
```
```
a prayer for peace of mind, prayer for peace of mind, perfect peace prayer, morning prayer for anxiety, prayer for racing thoughts, mind racing, isaiah 26:3, morning prayer, christian shorts, kjv
```
### Short 1b (points to Long 1), 36 s
```
Scared of What Might Happen? A Prayer for Worry and Anxiety | Matthew 6:34
```
```
Scared of what might happen today? Most of what you are carrying this morning has not even happened. The full morning prayer is on our channel: "Woke Up Worried? Morning Prayer for Perfect Peace | Isaiah 26:3".

"Take therefore no thought for the morrow: for the morrow shall take thought for the things of itself. Sufficient unto the day is the evil thereof." Matthew 6:34
#shorts #prayer #worry
```
```
prayer for worry and anxiety, prayer for worry and fear, prayer for anxiety worry and fear, what if anxiety, prayer for tomorrow, matthew 6:34, morning prayer for worry, morning prayer, christian shorts, kjv
```
### Short 2a (points to Long 2), 39 s
```
Storm Outside Tonight? A Prayer for Protection During a Storm | Psalm 46:1
```
```
Storm outside your window tonight? He sees your street, your roof, and everyone under it. A prayer for the people on the roads and the ones working through this storm. The full night prayer is on our channel: "Storm Raging Tonight? Night Prayer for Peace in the Storm | Psalm 107:29".

"God is our refuge and strength, a very present help in trouble." Psalm 46:1
#shorts #prayer #storm
```
```
prayer for protection during a storm, prayer during storm, prayer for protection from storm, prayer against bad weather, storm prayer, psalm 46:1, psalm 107:29, night prayer, christian shorts, kjv
```
### Short 2b (points to Long 2), 41 s
```
Feel Like You're Sinking? Lord, Save Me Prayer | Matthew 14:30
```
```
Feel like you are sinking tonight? Peter cried "Lord, save me," and Jesus caught him right away. Not later. Right away. The full night prayer is on our channel: "Storm Raging Tonight? Night Prayer for Peace in the Storm | Psalm 107:29".

"But when he saw the wind boisterous, he was afraid; and beginning to sink, he cried, saying, Lord, save me." Matthew 14:30
#shorts #prayer #lordsaveme
```
```
lord save me prayer, jesus save me prayer, prayer when life feels like a storm, feel like sinking, prayer for money worries, matthew 14:30, peter walking on water, night prayer, christian shorts, kjv
```

## Duplicate check (Dec 26, after Neko asked)
- The first morning title "Mind Racing Already? ... | Isaiah 26:3" was almost the same as a card Short already public since Dec 12 (HXPV-l07w0Y "Mind Racing Already? Morning Prayer for Anxiety | Isaiah 26:3 KJV") and close to T_eEAYGeG08 "Mind Racing? Night Prayer Before Sleep" (Dec 19). Renamed: the long is now "Woke Up Worried? Morning Prayer for Perfect Peace | Isaiah 26:3", Short 1a is "Worried the Second You Wake Up? ...", new thumbnail WOKE UP WORRIED?. The videos themselves are new (new script, new voice, new edit).
- No other title on the channel, in the upload jobs or in the card queue matches these 6 titles. Same verse used before in a card: Psalm 107:29 (GrRpuycCvDI, Dec 9 card), Psalm 46:1 (Qq6Jrnbq34M, Nov 25 card), Mark 4:39 inside the night long (tZ09rsWqgjc, Oct 28). Different format and title, not duplicates.
- Close cousins in the unposted packs: the Dec 21 Short "No Words Left to Pray? Peter Only Said This | Matthew 14:30" uses the same Peter moment as Short 2b. Different angle (no words to pray vs money sinking); keep them at least a week apart when scheduling.
- New Year long: replaces n1TMXpHQ7Eg (private, retired), not a second copy. The held Dec 27 card "Afraid of What's Next? Morning Prayer for Fear | Deuteronomy 31:8" uses the same verse; 4 days apart.

## Posting checklist (all 6, nothing done, waits on Glasser + your yes)

| | Long 1 | Long 2 | Shorts 1a, 1b | Shorts 2a, 2b |
|---|---|---|---|---|
| Title, description, tags (8+) | above | above | above | above |
| Thumbnail | peace-thumbnail.jpg | storm-thumbnail.jpg | first frame | first frame |
| Category | 22 People & Blogs | 22 | 22 | 22 |
| Video language | English | English | English | English |
| Altered or synthetic content | Yes (AI voice) | Yes | Yes | Yes |
| Made for kids | No | No | No | No |
| Playlist | Morning Prayers \| Start Your Day with God (KJV) | Bible Verses for Sleep (where the night longs sit) | none | none |
| Pinned comment | above | above | "Type Peace, and send this to someone whose mind is racing today." | "Type Calm, and send this to someone in a storm tonight." |
| Related video | none | Long 1 | Long 1 | Long 2 |
| Description link to its long | n/a | n/a | goes in once Long 1 is live | goes in once Long 2 is live |
| Voice gate check.py on the final file | at upload (yt-upload runs it) | same | same | same |

GLASSER: not connected in this cloud run. Handed to Lumi with the same keywords (note in LUMI-CLAUDE SHARED, $0.05 cap).
Work branches: tmp-s1226-tts(+out), tmp-s1226-pexsearch(+out), tmp-s1226-probe1, tmp-s1226-probe2, tmp-s1226-uhdq(+out), tmp-s1226-frames(+out), tmp-s1226-work-m, -n, -sa, -sb, -sc, -sd, -y. Build files in build/.
