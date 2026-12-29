# Video pack, Fri Dec 25 2026: 2 long prayers + 4 Shorts

Nothing posted, scheduled or uploaded. Cost $0. No Christmas or holiday content (Dec 20 rule): today's topics are forgiveness and grief, no holiday words, no trees or lights in any shot.
Prompt frame: "YouTube Script Engine, High Retention" (tools/prompts-chat), for the order of hook, setup, segments, re-engagement and close only. All wording is ours.
Source angles (trend brief 2026-12-24, the newest one; today's had not landed by 8 AM): morning = niche #2 "Pray for a Heart That Is Quick to Forgive" (Grace Oasis, 73.6K views a day). Theirs opens on "before we pray, listen to God's word" and stays general. Ours opens on the viewer's own pain ("the first thing on your mind was what they did to you") and prays over five named people who are hard to forgive: the one who never said sorry, your own family, the one you trusted, the one who keeps doing it, and yourself, then goes to the cross. Night = the grief lane IQ Vid found wide open ("night prayer for comfort" 29.9K views a day landing on the top 10, 0% of titles use it). The top grief Shorts ("A Prayer When You Lose a Loved One" 337K) are plain prayers; ours keeps that and adds what they skip: the quiet house, the words you never said, the why, the long nights, and the hope of seeing them again (1 Thessalonians 4:13-14, John 11:25-26).
Voice: 21 Martyrs narrator speaking the script directly (Chatterbox, branch tmp-s1225-tts, 20 parallel jobs, each take checked with Whisper large-v3-turbo), rubberband 0.95 (Ephesians 4:32 and Psalm 147:3 not stretched), CC0 piano bed from tmp-ny-work3 at -31 LUFS. Every prayer closes "In Jesus' name, Amen." All 18 Scripture quotes matched word for word against the KJV text (github.com/thiagobodruk/bible en_kjv.json) before voicing.
One line re-voiced before building: in the family line every take came back "are supposed to" instead of "were supposed to", so the line now reads "The ones who should have protected you are the ones who hurt you." (new takes score 1.0, branch tmp-s1225x-tts).
Clips: 59 new Pexels clips probed today (found through the free Pexels title index on a GitHub runner, branch tmp-s1225-pexsearch), 43 came back, 14 dropped after looking at every strip (a Christmas tree behind a hug, real names on two headstones, a van parked in the shot, neon lighting, a call-center desk, 720p files, a mostly black fire shot, a littered stream). Rest from clips our earlier builds used and checked. Longs only 1080p+, Shorts only 4K. No clip twice in a video; the two longs share no clip.

## VOICE FIX (Dec 25 2026 afternoon, Neko: no robotic or airy voice)
The first build of this pack (v1/v2 releases) used the old recipe: voice slowed to 0.95 and cloned from the hissy reference. It measured 3.2 to 3.3 on the voice gate, so it was thrown out and never sent as final. REBUILT at natural speed from the cleaned reference, all 88 lines re-voiced:

| Video | Length | Voice gate (bare voice) | Finished mix | Words heard, medium / large-v3 | Pace | Release |
|---|---|---|---|---|---|---|
| Can't Forgive Them? (morning) | 5:01 | PASS 4.44 (worst 10 s 4.33) | 4.20 | 99.2% / 99.2% | 183 wpm, 18% air | forgive-ep432-v2 |
| Missing Someone Tonight? (night) | 4:24 | PASS 4.44 (worst 4.26) | 4.18 | 99.5% / 97.1% (large-v3 skipped one sentence medium heard) | 186 wpm, 19% | missing-ps1473-v2 |
| Short 1a | 37 s | PASS 4.43 | 4.20 | 100% (large-v3) | 181 wpm | shorts1225-fga-v5 |
| Short 1b | 44 s | PASS 4.43 | 4.14 | 100% | 190 wpm | shorts1225-fgb-v3 |
| Short 2a | 43 s | PASS 4.44 | 4.19 | 100% | 182 wpm | shorts1225-msa-v3 |
| Short 2b | 48 s | PASS 4.45 | 4.21 | 100% | 188 wpm | shorts1225-msb-v3 |

Old recipe, same scripts: 3.0 to 3.2 finished mix. Chapters below are the new times.

## First build (thrown out: old stretched voice)

| Video | Length | Shots | Picture | Words heard (Whisper medium in build) | Draft release (1080p) |
|---|---|---|---|---|---|
| Can't Forgive Them? (morning) | 6:01 | 71, none twice, all 1080p+ | 8.1 Mbps | 913 of 921 | forgive-ep432-v1 |
| Missing Someone Tonight? (night) | 5:14 | 66, none twice, all 1080p+ | 8.6 Mbps | 814 of 819 | missing-ps1473-v1 |
| Short 1a Can't forgive them? | 43.5 s | 9, all 4K | 10.2 Mbps | 105 of 107 | shorts1225-fga-v2 |
| Short 1b Can't forgive yourself? | 50.9 s | 10, all 4K | 11.7 Mbps | 135 of 136 | shorts1225-fgb-v2 |
| Short 2a Missing someone tonight? | 48.0 s | 9, all 4K | 13.3 Mbps | 125 of 126 | shorts1225-msa-v2 |
| Short 2b Will I see them again? | 54.1 s | 9, all 4K | 11.0 Mbps | 147 of 147 | shorts1225-msb-v1 |

What the misses are: spellings the KJV keeps that the checker writes the modern way ("favour", "hath", "yea", "every one", "Jesus'"), plus two places medium misheard over the piano: "Can't" in Short 1a's first line (the voicing check with large-v3-turbo hears "Can't" on both takes) and the end of 1 John 1:9 in the morning long (the take scores 1.0 and runs the full 7.6 s in the timeline). Large-v3 check on all 6 files: all 4 Shorts 100% (Short 1a's first word heard as "Can't"), morning long 919 of 921 ("cleanse us from all unrighteousness" heard; "But as" at the start of Genesis 50:20 soft under the piano), night long 813 of 819 (spellings plus "tonight" and "miss" soft once each); large-v3 also wrote a few phrases into the piano-only pauses that nobody says, a known Whisper habit on music (branch tmp-s1225-asrout). Loudness -14 LUFS on every file. Contact sheets looked at, frames from both 1080p masters checked at full size: no blocks, no banding.
Fixes made after looking: Shorts 1a, 1b and 2a came out under 9 Mbps at crf 17, so all three were rebuilt at crf 15 (skip -v1). Short 1b's opener showed half a face and a second shot showed only legs and tissues, both swapped. Short 2a lost a church shot that cropped to empty pews and a portrait shot that cropped to a doorknob, and its dark closing moon was swapped for stars.
Neko gets the Shorts as full 1080p files and the longs as 720p at 3.6 Mbps with 160 kbps sound (the 1080p files are 338 to 366 MB and sit on the draft releases). Thumbnails: forgive-thumbnail.jpg (CAN'T FORGIVE THEM?), missing-thumbnail.jpg (MISSING SOMEONE?), both from frames inside the long, no captions in them.
Work branches: tmp-s1225-tts (+x re-voice), tmp-s1225-pexsearch(out), tmp-s1225-probe(out), tmp-s1225-work-m, -n, -s1 to -s4, tmp-s1225-crf, tmp-s1225-asr(out). Build files in build/.

---

## LONG 1 (morning): Can't Forgive Them? (Ephesians 4:32)

IQ Vid (run 51787740975): "prayer for a heart that forgives" low 38, 39K views a day land on the top 10 and 0% of titles use it. "morning prayer for forgiveness" medium 41, 40.8K a day but 50% of titles already use it. "how to forgive family members who hurt you" low 34, 0% of titles (description + tags). "ephesians 4:32" low 29, tiny, verse goes last.

Title:
```
Can't Forgive Them? Morning Prayer for a Heart That Forgives | Ephesians 4:32
```
Description:
```
Can't forgive them? You woke up this morning and the first thing on your mind was what they did to you. This morning prayer for a heart that forgives prays over five people who are hard to forgive: the one who never said sorry, your own family, the one you trusted, the one who keeps doing it, and the hardest one, yourself. Then it goes to the cross, where Jesus forgave before anybody said sorry.

"And be ye kind one to another, tenderhearted, forgiving one another, even as God for Christ's sake hath forgiven you." Ephesians 4:32

Type one word in the comments: Release.

0:00 Can't forgive them?
0:22 5 people who are hard to forgive
0:50 1. The one who never said sorry
1:27 2. Your own family
2:07 3. The one you trusted
2:48 4. The one who keeps doing it
3:28 5. Yourself
4:05 Why you can forgive
4:37 Pray with me

Scripture: King James Version. Narration: AI-generated voice.
#morningprayer #forgiveness #ephesians432
```
Tags (15):
```
prayer for a heart that forgives, morning prayer for forgiveness, prayer to forgive someone who hurt you, how to forgive family members who hurt you, prayer to let go of bitterness, prayer to forgive yourself, morning prayer asking for forgiveness, prayer for a forgiving heart, ephesians 4:32, luke 23:34, colossians 3:13, matthew 18:22, morning prayer, christian morning prayer, morning prayer kjv
```
Pinned comment:
```
Type one word: Release. Whatever name came to mind this morning, give it to Him. Lord, give every one of us a heart that forgives today. In Jesus' name, Amen.
```
Thumbnail: forgive-thumbnail.jpg (CAN'T FORGIVE THEM?), a frame from inside the long.

## LONG 2 (night): Missing Someone Tonight? (Psalm 147:3)

IQ Vid (run 51787743348): "night prayer for comfort" medium 44, 29.9K views a day land on the top 10 and 0% of titles use it. "prayer when you miss someone" low 39, 4.7K a day, 10% of titles. "night prayer for grief" low 36, 2.1K a day. "psalm 147:3" low 26, tiny, verse goes last.

Title:
```
Missing Someone Tonight? Night Prayer for Comfort When You Miss a Loved One | Psalm 147:3
```
Description:
```
Missing someone tonight? It is quiet, and you miss them so much it hurts to breathe. This night prayer for comfort is for when you miss a loved one. It prays over five things grief does to you at night: the quiet house, the words you never got to say, the question why, the long nights, and the question under all of them, will I see them again. Then it goes to the One who wept at His friend's grave and walked out of His own.

"He healeth the broken in heart, and bindeth up their wounds." Psalm 147:3

Type one word in the comments: Comfort.

0:00 Missing someone tonight?
0:20 5 prayers for grief
0:45 1. The quiet house
1:17 2. The words you never said
1:44 3. Why, God?
2:26 4. The long nights
2:55 5. Will I see them again?
3:21 Why there is hope
4:01 Pray with me

Scripture: King James Version. Narration: AI-generated voice.
#nightprayer #grief #psalm147
```
Tags (15):
```
night prayer for comfort, prayer when you miss someone, prayer when you miss someone who died, night prayer for grief, prayer for grief and comfort, prayer for someone who lost a loved one, prayer for a broken heart, night prayer for broken heart, psalm 147:3, psalm 34:18, john 11:35, 1 thessalonians 4:13, night prayer before sleep, christian night prayer, night prayer kjv
```
Pinned comment:
```
Type "Comfort" and the name of the one you miss. Lord, hold every broken heart here tonight. In Jesus' name, Amen.
```
Thumbnail: missing-thumbnail.jpg (MISSING SOMEONE?), a frame from inside the long.

---

## The 4 Shorts

IQ Vid proven Shorts (run 51787745710): the big ones in these lanes say plainly what the prayer is for ("A Prayer When You Lose a loved One | Comfort in Loss" 337K, "Prayers For Grief And Sorrow After Losing A Loved One" 162K, "A Prayer for Forgiveness" 528K, "A Short Prayer to Forgive Yourself" 12.9K). So each Short leads with the pain and names the prayer. Keyword run for the Short titles: run 51792430632 says "will i see my loved ones in heaven" is medium 45 with 20.8K views a day landing on the top 10 and only 10% of titles using it, so Short 2b leads with it; "prayer to forgive yourself" 3.3K a day, "a prayer when you lose a loved one" low 38.

### Short 1a (points to Long 1)
```
Can't Forgive Them? A Prayer to Forgive Someone Who Hurt You | Luke 23:34
```
```
Can't forgive them? Nobody at the cross said sorry, and Jesus forgave anyway. The full morning prayer is on our channel: "Can't Forgive Them? Morning Prayer for a Heart That Forgives | Ephesians 4:32".

"Then said Jesus, Father, forgive them; for they know not what they do." Luke 23:34
#shorts #prayer #forgiveness
```
```
prayer to forgive someone who hurt you, a prayer to forgive others, can't forgive them, forgiveness prayer, prayer for a heart that forgives, luke 23:34, father forgive them, morning prayer, christian shorts, kjv
```
### Short 1b (points to Long 1)
```
Can't Forgive Yourself? A Short Prayer to Forgive Yourself | Psalm 103:12
```
```
You forgave everybody else, but you will not forgive yourself. If God removed it as far as the east is from the west, you do not have to keep digging it back up. The full morning prayer is on our channel: "Can't Forgive Them? Morning Prayer for a Heart That Forgives | Ephesians 4:32".

"As far as the east is from the west, so far hath he removed our transgressions from us." Psalm 103:12
#shorts #prayer #forgiveyourself
```
```
prayer to forgive yourself, a short prayer to forgive yourself, can't forgive yourself, how to forgive yourself christian, psalm 103:12, 1 john 1:9, forgiveness prayer, morning prayer, christian shorts, kjv
```
### Short 2a (points to Long 2)
```
Missing Someone Tonight? A Prayer When You Lose a Loved One | Psalm 147:3
```
```
Their chair. Their number still in your phone. Jesus wept at His friend's grave, so He knows. The full night prayer is on our channel: "Missing Someone Tonight? Night Prayer for Comfort When You Miss a Loved One | Psalm 147:3".

"He healeth the broken in heart, and bindeth up their wounds." Psalm 147:3
#shorts #prayer #grief
```
```
a prayer when you lose a loved one, prayer when you miss someone, prayer for grief, missing someone tonight, prayer for grief and comfort, psalm 147:3, jesus wept, night prayer, christian shorts, kjv
```
### Short 2b (points to Long 2)
```
Will I See My Loved Ones in Heaven? A Prayer for Grief and Hope | 1 Thessalonians 4:13
```
```
Will I ever see them again? You still grieve, but not like someone with no hope. The full night prayer is on our channel: "Missing Someone Tonight? Night Prayer for Comfort When You Miss a Loved One | Psalm 147:3".

"And God shall wipe away all tears from their eyes; and there shall be no more death, neither sorrow, nor crying, neither shall there be any more pain: for the former things are passed away." Revelation 21:4
#shorts #prayer #heaven
```
```
will i see my loved ones in heaven, prayer for grief and hope, prayer for grief and loss, missing someone in heaven, 1 thessalonians 4:13, revelation 21:4, grief prayer, night prayer, christian shorts, kjv
```

## Posting checklist (all 6, nothing done, waits on Glasser + your yes)

| | Long 1 | Long 2 | Shorts 1a, 1b | Shorts 2a, 2b |
|---|---|---|---|---|
| Title, description, tags (8+) | above | above | above | above |
| Thumbnail | forgive-thumbnail.jpg | missing-thumbnail.jpg | first frame | first frame |
| Category | 22 People & Blogs | 22 | 22 | 22 |
| Video language | English | English | English | English |
| Altered or synthetic content | Yes (AI voice) | Yes | Yes | Yes |
| Made for kids | No | No | No | No |
| Playlist | Morning Prayers \| Start Your Day with God (KJV) | Bible Verses for Sleep (where the Dec 23 night long sits) | none | none |
| Pinned comment | above | above | "Type Release, and send this to someone who is carrying it." | "Type Comfort, and send this to someone who is missing someone tonight." |
| Related video | none | Long 1 | Long 1 | Long 2 |
| Description link to its long | n/a | n/a | goes in once Long 1 is live | goes in once Long 2 is live |

GLASSER: not connected in this cloud run. HANDED TO LUMI (note in LUMI-CLAUDE SHARED, $0.05 cap) with the same keywords as the Dec 24 ask.
