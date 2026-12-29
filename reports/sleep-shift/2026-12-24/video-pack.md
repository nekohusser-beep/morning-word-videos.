# Video pack, Thu Dec 24 2026: 2 long prayers + 4 Shorts

Nothing posted, scheduled or uploaded. Cost $0. No Christmas or holiday content (Dec 20 rule).
Prompt frame: "YouTube Script Engine, High Retention" (tools/prompts-chat), for the order of hook, setup, segments, re-engagement and close only. All wording is ours.
Source angles (trend brief 2026-12-23): morning = niche #2 "Psalm 143:8, Ask God to Show You the Way You Should Go Today" (Grace Oasis, 86K views a day). Theirs is a general meditation; ours opens on the choice in front of you this morning and walks five crossroads (the decision, the wait, the wrong road, fear, the fog), ending at John 14:6. Night = "A Psalm 91 Prayer for Protection Over Your Home and Everyone in It" (Daily Jesus Devotional, 26.8K a day). Theirs opens on the parent who locked the door twice; ours keeps that and fixes what is missing: it prays over five named things (the house, the children, the one not home yet, the sickness, your own fear) and ends at the blood on the doorposts and the Good Shepherd.
Voice: 21 Martyrs narrator speaking the script directly (Chatterbox, branch tmp-s1224-tts, 20 parallel jobs, each take checked with Whisper large-v3-turbo), rubberband 0.95 (Psalm 143:8 and Psalm 91:1 not stretched), CC0 piano bed at -31 LUFS. Every prayer closes "In Jesus' name, Amen." All 21 Scripture quotes matched word for word against the KJV text (github.com/thiagobodruk/bible en_kjv.json) before voicing.
Clips: 74 new Pexels clips probed today (tmp-s1224-probeout), 41 came back, 6 dropped after looking (a Christmas tree and Santa hat, a dark doorway, a decorated temple door, two 720p, one 720p-only). Rest from clips our earlier builds already used and checked. Longs only 1080p+, Shorts only 4K. No clip twice in a video; the two longs share no clip.

## Build results (QC-SOP passed)

| Video | Length | Shots | Picture | Words heard (Whisper medium in build / large-v3 on the file) | Draft release (1080p) |
|---|---|---|---|---|---|
| Don't Know Which Way to Go? (morning) | 6:01 | 69, none twice, all 1080p+ | 8.8 Mbps | 970 / 969 of 974 | direction-ps1438-v1 |
| Worried About Your Family Tonight? (night) | 5:38 | 55, none twice, all 1080p+ | 8.1 Mbps | 881 of 887 (v2) / 880 of 887 (v1) | covered-ps91-v2 |
| Short 1a Which way do I go? | 51.7 s | 10, all 4K | ~13 Mbps | 141 / 141 of 142 | shorts1224-dra-v1 |
| Short 1b Took the wrong road? | 46.9 s | 11, all 4K | 13.0 Mbps | 129 / 129 of 130 | shorts1224-drb-v3 |
| Short 2a Worried about them? | 49.8 s | 10, all 4K | 13.1 Mbps | 127 / 128 of 129 | shorts1224-cva-v2 |
| Short 2b Not home yet? | 44.7 s | 10, all 4K | 13.4 Mbps | 112 / 111 of 114 | shorts1224-cvb-v2 |

What the misses are: spellings the KJV keeps that the checker writes the modern way ("lovingkindness", "labour", "flieth", "for evermore", "whithersoever", "Jesus'"). One real soft word ("checked" heard as "check" in the night long's house line) was re-voiced (new take scores 1.0) and the night long rebuilt as covered-ps91-v2; medium still writes "check" over the piano. Loudness -14.1 LUFS on both longs. Contact sheets looked at, frames from both 1080p masters checked at full size: no blocks, no banding.
Fixes made after looking: Short 1b's second line opened on "The third crossroad" and had a dark shot at 6 s, so a new line was voiced ("You made the choice, and it went bad...") and the shot swapped; its father-son hug had a Christmas tree behind it and a wine bottle in another shot, both swapped (skip drb-v1, -v2). Short 2a's empty-sky shot and Short 2b's dark opener swapped (skip cva-v1, cvb-v1).
Neko got the Shorts as full 1080p files and the longs as 720p at 3.6 Mbps with 160 kbps sound (the 1080p files are 340 to 400 MB and sit on the draft releases). Thumbnails: which-way-thumbnail.jpg (WHICH WAY DO I GO?), worried-about-them-thumbnail.jpg (WORRIED ABOUT THEM?), both from frames inside the long.
Work branches: tmp-s1224-tts (+x, +y re-voice), tmp-s1224-probe(out), tmp-s1224-work-m, -n, -s1 to -s4, tmp-s1224-crf, tmp-s1224-asr(out). Build files in build/.

---

## LONG 1 (morning): Don't Know Which Way to Go? (Psalm 143:8)

IQ Vid (run 51592849304): "morning prayer for god's guidance" medium 45, 27K views a day land on the top 10, only 10% of titles use it. "morning prayer for guidance and direction" 13.2K a day. "don't know which way to go" is mostly song searches, so it is only the hook, not the keyword. "psalm 143:8" low 23 (46K a day but tiny videos), verse goes last. "prayer when you have to make a decision" low 35, 0% of titles: description + tags.

Title:
```
Don't Know Which Way to Go? Morning Prayer for God's Guidance and Direction | Psalm 143:8
```
Description:
```
Don't know which way to go? You woke up this morning with a choice in front of you, and nobody can tell you which road is right. This morning prayer for God's guidance and direction prays over five crossroads: the decision you cannot make, the wait when nothing is moving, the wrong road you already took, the fear that says stay put, and the fog when you cannot see past today. Then it goes to the One who did not just show us the way. He is the way.

"Cause me to hear thy lovingkindness in the morning; for in thee do I trust: cause me to know the way wherein I should walk; for I lift up my soul unto thee." Psalm 143:8

Type one word in the comments: Lead.

0:00 Which way do I go?
0:31 5 crossroads
1:12 1. The decision you can't make
2:01 2. When nothing is moving
2:38 3. The wrong road
3:32 4. When fear says stay
4:09 5. When you can't see ahead
4:44 The road home
5:32 Pray with me

Scripture: King James Version. Narration: AI-generated voice.
#morningprayer #prayerforguidance #psalm143
```
Tags (15):
```
morning prayer for god's guidance, morning prayer for guidance and direction, morning prayer for direction, prayer for direction and guidance, prayer when you have to make a decision, prayer to make a decision, don't know which way to go, lord show me the way, psalm 143:8, proverbs 3:5-6, james 1:5, john 14:6, morning prayer, christian morning prayer, morning prayer kjv
```
Pinned comment:
```
Type one word: Lead. Whatever choice is in front of you today, ask Him first. Lord, lead every one of us today. In Jesus' name, Amen.
```

## LONG 2 (night): Worried About Your Family Tonight? (Psalm 91)

IQ Vid (run 51592852437): "prayer for family safety" medium 41, 19.9K views a day and 0% of titles use it. "night prayer for protection over my family" 19.5K a day, 10% of titles. "psalm 91 prayer for protection over my family" 29.5K a day, 0% of titles. "prayer for protection over my home" 18.2K a day. So the title leads with the worry, then "night prayer for protection over my home and family", Psalm 91 last.

Title:
```
Worried About Your Family Tonight? Night Prayer for Protection Over My Home and Family | Psalm 91
```
Description:
```
Worried about your family tonight? You locked the door, you checked on everybody, and you are still lying awake. This night prayer for protection over your home and family puts five things under the shadow of the Almighty: the house itself, the children, the one who is not home yet, the sickness, and the fear in your own chest. Then it goes to the night God told His people to put the blood of the lamb on the doorposts, and to the Good Shepherd who gave His life for the sheep.

"He that dwelleth in the secret place of the most High shall abide under the shadow of the Almighty." Psalm 91:1

Type one word in the comments: Covered.

0:00 Worried about them?
0:26 5 prayers for your home
0:58 1. The house
1:34 2. The children
2:09 3. The one not home yet
2:53 4. The sickness
3:27 5. The fear in you
4:09 Why you are covered
5:04 Pray with me

Scripture: King James Version. Narration: AI-generated voice.
#nightprayer #psalm91 #prayerforprotection
```
Tags (15):
```
night prayer for protection over my family, psalm 91 prayer for protection over my family, prayer for protection over my home, prayer for family safety, night prayer for protection, bedtime prayer for family protection, psalm 91 night prayer, prayer for protection over my house and family, psalm 91, psalm 121:8, proverbs 3:24, exodus 12:13, night prayer before sleep, christian night prayer, night prayer kjv
```
Pinned comment:
```
Type "Covered" and the name of someone you are praying over tonight. Lord, watch over every home here while we sleep. In Jesus' name, Amen.
```

---

## The 4 Shorts

IQ Vid proven Shorts (run 51592855796): the big Shorts in these lanes say plainly what the prayer is for ("Prayer For Divine Direction | Powerful Prayer For God's Guidance In Life" 621K, "Prayer For Family Protection" 5.8M, "Prodigal Son's Prayer" 229K). So each Short leads with the pain and names the prayer.

### Short 1a (points to Long 1)
```
Don't Know Which Way to Go? Prayer for Divine Direction | Psalm 143:8
```
```
Don't know which way to go this morning? Ask Him first. The full morning prayer is on our channel: "Don't Know Which Way to Go? Morning Prayer for God's Guidance and Direction | Psalm 143:8".

"Cause me to hear thy lovingkindness in the morning; for in thee do I trust: cause me to know the way wherein I should walk; for I lift up my soul unto thee." Psalm 143:8
#shorts #prayer #prayerforguidance
```
```
prayer for divine direction, prayer for direction and guidance, don't know which way to go, morning prayer for guidance, psalm 143:8, prayer to make a decision, lord show me the way, morning prayer, christian shorts, kjv
```
### Short 1b (points to Long 1)
```
Took the Wrong Road? A Prodigal Son's Prayer | Luke 15:20
```
```
Took the wrong road and think it is too late to turn around? The son walked. The Father ran. The full morning prayer is on our channel: "Don't Know Which Way to Go? Morning Prayer for God's Guidance and Direction | Psalm 143:8".

"And he arose, and came to his father. But when he was yet a great way off, his father saw him, and had compassion, and ran, and fell on his neck, and kissed him." Luke 15:20
#shorts #prayer #prodigalson
```
```
prodigal son prayer, prodigal son's prayer, took the wrong road, prayer to come back to god, luke 15:20, it's not too late, prayer for direction, morning prayer, christian shorts, kjv
```
### Short 2a (points to Long 2)
```
Worried About Your Family Tonight? Prayer for Family Protection | Psalm 91
```
```
You locked the door. You checked on everybody. You are still worried. Put them under His wings tonight. The full night prayer is on our channel: "Worried About Your Family Tonight? Night Prayer for Protection Over My Home and Family | Psalm 91".

"He shall cover thee with his feathers, and under his wings shalt thou trust: his truth shall be thy shield and buckler. Thou shalt not be afraid for the terror by night; nor for the arrow that flieth by day;" Psalm 91:4-5
#shorts #nightprayer #psalm91
```
```
prayer for family protection, psalm 91 prayer, psalm 91 prayer for protection, night prayer for protection, prayer for family safety, under his wings, psalm 91:4, bedtime prayer, christian shorts, kjv
```
### Short 2b (points to Long 2)
```
Someone You Love Not Home Yet? Prayer for Their Safety | Psalm 121:8
```
```
The late shift. The long drive. The text you are waiting on. He watches their going out and their coming in. The full night prayer is on our channel: "Worried About Your Family Tonight? Night Prayer for Protection Over My Home and Family | Psalm 91".

"The LORD shall preserve thy going out and thy coming in from this time forth, and even for evermore." Psalm 121:8
#shorts #nightprayer #psalm121
```
```
prayer for safety, prayer for safe travel, prayer for loved ones safety, psalm 121:8, psalm 121, he that keepeth israel, prayer for family safety, night prayer, christian shorts, kjv
```
Pinned comment, Shorts 1a and 1b:
```
Type one word: Lead. The full morning prayer is on our channel. Lord, show us the way today. In Jesus' name, Amen.
```
Pinned comment, Shorts 2a and 2b:
```
Type "Covered" for someone you love tonight. The full night prayer is on our channel. In Jesus' name, Amen.
```

## Posting checklist (all 6)
- Longs: title, description with chapters, 15 tags, thumbnail (below), category 22 People & Blogs, language English, synthetic-voice (altered or synthetic content) flag ON, not made for kids, playlist: morning long 'Morning Prayers | Start Your Day with God (KJV)'; night long 'Bible Verses for Sleep | KJV Scripture to Fall Asleep To' (the night playlist the Studio finish has used), pinned comment above. Related video / chain: add morning long -> night long to tools/sleep-scriptures/nightly/chain.json once both are live; night long -> a sleep reading that holds Psalm 91 (the Psalms 79-104 reading, 9omyQM3ULPU, holds Psalm 91).
- Shorts: title, description (put the long's link in once it is live), 10 tags, category 22, language English, synthetic-voice flag ON, not made for kids, Related video = its long, pinned comment above. The long goes up first, then one Short a day.
- Gate: IQ Vid DONE on all 6 (runs above). GLASSER not run in this cloud run: handed to Lumi (Drive LUMI-CLAUDE SHARED, from-claude_TO-LUMI_glasser-dec24-pack_2026-12-24.txt, $0.05 cap). Nothing goes up until Glasser has run and Neko says yes.
- Keep the night long a few days away from 'Afraid Tonight?' (Psalm 4:8) and 'Can't Sleep?' (1 Peter 5:7).
