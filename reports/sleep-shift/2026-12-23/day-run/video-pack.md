# Video pack, Wed Dec 23 2026 (day run): 2 long prayers + 4 Shorts

Nothing posted, scheduled or uploaded. Cost $0. No Christmas or holiday content. This is a second pack for Dec 23 (the overnight run built "Too Proud to Say Sorry?" and "Messed Up Today?"; this one does not repeat them).
Prompt frame: "YouTube Script Engine, High Retention" (tools/prompts-chat), for the order of hook, setup, segments, re-engagement and close only. All wording is ours.
Source angles (trend brief 2026-12-22): morning = niche #3 "Call On The Name Above All Names Today" (Grace For Purpose Prayers, 79K views a day; theirs opens on a story about a pastor, ours opens on the moment nothing comes when you pray). Night = night top 3 "When the House Gets Quiet, Remember that God is Still With You" (Let Us Pray; theirs opens on "Imagine a woman", ours opens on the viewer's own quiet house).
Voice: 21 Martyrs narrator speaking the script directly (Chatterbox clone, runs on tmp-s1223d-tts + tmp-s1223d-tts2, every take checked with large-v3-turbo, 99 of 100 chunks scored 0.985+ and the other two are spelling-only: "housetop", "always" for "alway"), rubberband 0.95 (main verse in each long not stretched), CC0 piano bed at -31 LUFS. Every prayer closes "In Jesus' name, Amen." All 32 quotes matched word for word against the KJV text (github.com/thiagobodruk/bible en_kjv.json) before voicing.
Built to tools/long-broll/QC-SOP.md: longs use only 1080p+ clips, Shorts use only 4K clips, longs final crf 17, Shorts rebuilt at crf 15 (first builds were 8.0 to 9.2 Mbps). 269 new Pexels clips tried today, 135 came back at 1080p or better; every strip looked at before use and 20 of them dropped (dark, Islamic writing on a clock, a Christmas tree in a photo-album clip, a Santa hat in a father-son hug, a German Bible, a costume). Where today's new clips ran out, the rest came from clips the Dec 22 pack used (never the Dec 23 overnight pack; two more dropped there: a Muslim prayer gesture and a fade to black), plus two cross shots the channel uses often (crucifix in the morning long, cross1 in the night long; both were also in the Dec 23 overnight morning long, because no new cross video could be found). The two longs share no clip and no clip repeats inside a video.

**Gate before upload:** IQ Vid is DONE on all 6 (keywords 51337764826 morning, 51337778211 night; proven Shorts 51337791337). GLASSER is NOT done: this run has no Glasser, so it went to Lumi with the keywords (Drive LUMI-CLAUDE SHARED, from-claude_TO-LUMI_glasser-dec23-day-pack_2026-12-23.txt, $0.05 cap). Nothing goes up until Glasser has run and Neko says yes.

Scripts: morning-script-name-of-jesus.md, night-script-alone-tonight.md. Thumbnails: dont-know-what-to-pray-thumbnail.jpg (DON'T KNOW WHAT TO PRAY?), alone-tonight-thumbnail.jpg (ALONE TONIGHT?), both from frames of clips inside the long.

| Video | Length | Shots | Picture | Words heard (Whisper medium in build / large-v3-turbo on the file) | Draft release (1080p) |
|---|---|---|---|---|---|
| Lord, I Don't Know What to Pray (morning) | 6:54 | 82, none twice, all 1080p+ | 8.6 Mbps | 1,066 / 1,069 of 1,069 | namejesus-fp29-v1 |
| Alone Tonight? (night) | 6:04 | 62, none twice, all 1080p+ | 8.4 Mbps | 913 / 898 of 918 | alone-hb135-v1 |
| Short 1a Don't know what to pray? | 50.9 s | 12, all 4K | 11.5 Mbps | 131 / 134 of 134 | shorts1223d-nja-v2 |
| Short 1b Too scared to pray? | 44.0 s | 11, all 4K | 12.6 Mbps | 114 / 114 of 114 | shorts1223d-njb-v2 |
| Short 2a Alone tonight? | 38.8 s | 10, all 4K | 12.7 Mbps | 105 / 105 of 105 | shorts1223d-ala-v2 |
| Short 2b Feel like everybody left you? | 34.8 s | 8, all 4K | 12.2 Mbps | 93 / 93 of 93 | shorts1223d-alb-v2 |

What the misses are: spellings the KJV keeps or the checker writes differently ("Jesus'" vs "Jesus's", "housetop", "always" for "alway", "seteth"). Medium hears an extra "Lord" in a pause in the morning long and "prayed" for "pray it" in Short 1a; large-v3-turbo hears both clean, and the takes themselves score 1.0. In the night long large-v3-turbo skips the two short verse lines Psalm 68:6 and 147:3 over the piano; medium hears both, so the words are there. Loudness -14.0 to -14.1 LUFS on all six. Contact sheets looked at, and frames from the 1080p masters checked at full size (1:1 crops): no blocks or banding.
Fixes made after looking: Short 1a and 1b had dark shots in their first 15 seconds (a silhouette at 3 s, a dim face at 0 s, a dark canyon at 12 s), Short 2b had a dark window at 12 s: all swapped for lit shots, and all four Shorts were rebuilt at crf 15 (skip shorts1223d-*-v1).
Both longs are under 8 minutes, so neither can carry a mid-roll ad. Neko gets the Shorts as the full 1080p files and the longs as 720p at 3.5 Mbps with 160 kbps sound (the 1080p files are 280 to 440 MB); the 1080p masters are on the draft releases.
Work branches: tmp-s1223d-work-m, -n, -s1 to -s4 (voice, timeline, shots, piano bed). Build files in build/.

---

## LONG 1 (morning): Lord, I Don't Know What to Pray | Call on the Name of Jesus This Morning (Philippians 2:9-10)

IQ Vid (run 51337764826): "lord i don't know what to pray" low 37, 156.3K views a day land on the top 10 and 0% of titles use it, so it leads. "call on the name of jesus this morning" medium 50, 127.8K a day, 30% of titles. "don't know what to pray" medium 41, 8.9K a day. "philippians 2:9-10" only 26 a day, so the verse goes last. Most "call on the name of Jesus" results are worship songs, so the title says plainly it is a morning prayer.

Title:
```
Lord, I Don't Know What to Pray | Call on the Name of Jesus This Morning | Philippians 2:9-10
```
Description:
```
Lord, I don't know what to pray. You sat down this morning, opened your mouth, and nothing came. You do not need a speech. You need a name. This morning prayer walks through five moments when words run out (when you are scared, when you have failed, when it hurts too much to talk, when you need help today, and when you can't see what is ahead), each with someone in the Bible who had only a few words, and God heard every one. Then it goes to the cross and the empty tomb, the reason that name is above every name.

"Wherefore God also hath highly exalted him, and given him a name which is above every name: That at the name of Jesus every knee should bow, of things in heaven, and things in earth, and things under the earth." Philippians 2:9-10

Type one word in the comments: Jesus.

0:00 No words this morning?
0:32 5 moments words run out
1:19 1. When you are scared
2:09 2. When you have failed
2:53 3. When it hurts too much
4:00 4. When you need help today
4:56 5. When you can't see ahead
5:38 Why that name?
6:36 Call on Him today

Scripture: King James Version. Narration: AI-generated voice.
#morningprayer #nameofjesus #philippians2
```
Tags (15):
```
lord i don't know what to pray, don't know what to pray, call on the name of jesus, call on the name of jesus this morning, morning prayer in the name of jesus, prayer when you don't know what to pray, how to pray when you don't know what to say, philippians 2:9-10, the name of jesus, romans 8:26, lord save me, hebrews 4:16, morning prayer, christian morning prayer, morning prayer kjv
```
Pinned comment:
```
Type one word: Jesus. When the words run out today, just say His name. Lord, hear every one of us this morning. In Jesus' name, Amen.
```
Posting checklist: title, description with chapters, 15 tags, thumbnail dont-know-what-to-pray-thumbnail.jpg, category 22, language English, synthetic-voice flag ON, not made for kids, playlist 'Morning Prayers | Start Your Day with God (KJV)', pinned comment above, Related video = the night long "Alone Tonight?" (add the pair to tools/sleep-scriptures/nightly/chain.json when both are live).

---

## LONG 2 (night): Alone Tonight? Night Prayer When You Feel Alone (Hebrews 13:5)

IQ Vid (run 51337778211): "night prayer when you feel alone" medium 43, 12.5K views a day and 0% of titles use it, so it leads after the pain hook. "bedtime prayer when lonely" low 37, 15.5K a day, 0% of titles: description and tags. "prayer for being alone" low 33-35, 0% of titles. "hebrews 13:5" 122 a day, so the verse goes last. No holiday words anywhere.

Title:
```
Alone Tonight? Night Prayer When You Feel Alone | Hebrews 13:5
```
Description:
```
Alone tonight? The house is quiet, nobody is asking how your day went, and the silence gets loud when you lie down. This night prayer when you feel alone names five kinds of alone (the empty side of the bed, when nobody calls, the people who left, the dark room, and alone in a crowd), puts what God said next to each one, and prays over it. It ends at the cross, where Jesus was forsaken so you never would be, and a bedtime prayer you can fall asleep to.

"I will never leave thee, nor forsake thee." Hebrews 13:5

Type one word in the comments: Never.

0:00 Alone tonight?
0:23 5 kinds of alone
1:03 1. The empty side of the bed
1:41 2. Nobody calls
2:25 3. The ones who left
3:13 4. The dark room
3:59 5. Alone in a crowd
4:36 He was forsaken
5:28 You are not alone

Scripture: King James Version. Narration: AI-generated voice.
#nightprayer #bedtimeprayer #hebrews135
```
Tags (15):
```
night prayer when you feel alone, alone tonight prayer, bedtime prayer when lonely, prayer for loneliness, prayer for being alone, prayers for feeling alone, prayer for lonely heart, hebrews 13:5, i will never leave thee nor forsake thee, psalm 27:10, psalm 139, night prayer before sleep, bedtime prayer, christian night prayer, night prayer kjv
```
Pinned comment:
```
Type "Never" if you are alone tonight. He said He will never leave you. Lord, sit with everyone here tonight and give them rest. In Jesus' name, Amen.
```
Posting checklist: title, description with chapters, 15 tags, thumbnail alone-tonight-thumbnail.jpg, category 22, language English, synthetic-voice flag ON, not made for kids, playlist 'Bible Verses for Sleep | KJV Scripture to Fall Asleep To' (the night playlist the Dec 22 Studio finish used for the Can't Sleep long), pinned comment above, Related video = a sleep reading that holds Psalm 139 or Psalm 27 (the nightly Studio finish picks it from chain.json). Keep it a few days away from "Messed Up Today?" and "Afraid Tonight?" (both night longs from this week).

---

## The 4 Shorts

IQ Vid proven Shorts (run 51337791337): "don't know what to pray" Shorts are crowded but small (most under 1K views; "Don't Know What to Pray? Just Say Jesus." 730). The big ones in this lane are short prayers that say plainly they are a prayer ("Jesus Help Me | A Prayer For Help In Times of Trouble" 2.4M, "Powerful Prayer For Hopeless Situations" 36.9K). So the Shorts lead with the pain and say it is a prayer.

### Short 1a (points to Long 1)
```
Don't Know What to Pray? Just Say His Name | Philippians 2:9-10
```
```
You sat down to pray and nothing came. You do not need a speech. You need a name. The full morning prayer is on our channel: "Lord, I Don't Know What to Pray | Call on the Name of Jesus This Morning | Philippians 2:9-10".

"Wherefore God also hath highly exalted him, and given him a name which is above every name: That at the name of Jesus every knee should bow, of things in heaven, and things in earth, and things under the earth." Philippians 2:9-10
#shorts #prayer #nameofjesus
```
```
don't know what to pray, lord i don't know what to pray, just say jesus, the name of jesus, philippians 2:9-10, call on the name of jesus, morning prayer, prayer when you don't know what to pray, christian shorts, kjv
```
### Short 1b (points to Long 1)
```
Too Scared to Pray? The Three-Word Prayer | Matthew 14:30
```
```
Too scared to even pray this morning? Peter had three words when he started to sink, and Jesus caught him. The full morning prayer is on our channel: "Lord, I Don't Know What to Pray | Call on the Name of Jesus This Morning | Philippians 2:9-10".

"But when he saw the wind boisterous, he was afraid; and beginning to sink, he cried, saying, Lord, save me." Matthew 14:30
#shorts #prayer #lordsaveme
```
```
lord save me, lord save me prayer, too scared to pray, prayer when you are scared, matthew 14:30, peter walking on water, jesus help me prayer, morning prayer, christian shorts, kjv
```
### Short 2a (points to Long 2)
```
Alone Tonight? Pray This Before You Sleep | Hebrews 13:5
```
```
The house is quiet tonight. Too quiet. But God said something about this room: He will never leave you. The full night prayer is on our channel: "Alone Tonight? Night Prayer When You Feel Alone | Hebrews 13:5".

"I will never leave thee, nor forsake thee." Hebrews 13:5
#shorts #nightprayer #bedtimeprayer
```
```
alone tonight prayer, night prayer when you feel alone, bedtime prayer when lonely, hebrews 13:5, i will never leave thee nor forsake thee, prayer for loneliness, prayer before bed, night prayer before sleep, christian shorts, kjv
```
### Short 2b (points to Long 2)
```
Feel Like Everybody Left You? Bedtime Prayer | Psalm 27:10
```
```
Feel like everybody left you? When people let you go, God picks you up. The full night prayer is on our channel: "Alone Tonight? Night Prayer When You Feel Alone | Hebrews 13:5".

"When my father and my mother forsake me, then the LORD will take me up." Psalm 27:10
#shorts #nightprayer #psalm2710
```
```
feel like everybody left me, psalm 27:10, when my father and my mother forsake me, prayer for rejection, prayer for loneliness and rejection, bedtime prayer, night prayer, john 14:18, christian shorts, kjv
```
Pinned comment, Shorts 1a and 1b:
```
Type one word: Jesus. The full morning prayer is on our channel. Lord, hear us even when we have no words. In Jesus' name, Amen.
```
Pinned comment, Shorts 2a and 2b:
```
Type "Never" if you feel alone tonight. The full night prayer is on our channel. In Jesus' name, Amen.
```
Each Short: title, description, 10 tags, category 22, language English, synthetic-voice flag ON, not made for kids, Related video = its long once the long is live (put the long's link in the description then). The long goes up first, then one Short a day.
