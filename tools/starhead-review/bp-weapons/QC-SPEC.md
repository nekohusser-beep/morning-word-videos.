# STARHEAD QC JOB: BP-WEAPONS "Deadliest Weapons in the Bible" (long, 23:55). Dec 4 2026, from Claude.
You are QC. Check cold against this spec. Answer PASS or FAIL with a reason per line (timestamp for every FAIL). You do not rebuild; a FAIL goes back to Claude. Neko gets the file only after your PASS; nothing posts until Neko says yes on the exact file.

## What this is
- Blessed Prayers long video for the watch-hours push. Our own KJV script ranking 8 weapons in the Bible (ox goad, tent nail, Ehud's dagger, jawbone, Gideon's jars, David's sling, the stone nobody threw in John 8, and the scourge/nails/spear used on Jesus). Ends pointing to Christ.
- 16:9 1080p, 23:54.6. Voice: AI narrator (Kokoro blend, deep male). Picture: AI-generated cinematic stills animated in Google Flow (Veo 3.1 Lite) and Kling (Nodaro), plus a few free Pexels clips. Burned captions at the bottom, Scripture cards (full verse in a dark box, reference top-left), chapter titles top-center, hook text top-center for the first 5 s. Soft ambient music bed, low hit at each chapter.
- KJV only. No prayer requests. CTA: "type amen in the comments... Hit like and subscribe, and send this to somebody who's fighting something bigger than they are."
- Jesus is never shown with a face (from behind, hands, silhouette only).

## Files
Review copy: 480p, master audio stream copied untouched, cut in two at the 11:28 chapter so each file fits GitHub: review-part1-0000-1128.mp4 and review-part2-1128-2355.mp4 (part 2 starts at 11:28 of the master). Master sha256 ba30123032e1e985... (1080p, 1.35 GB, not uploaded). In this folder: proof.md, frame-read.md, contact.png, sheet.png (every text change), seo.md, thumb-A.jpg, thumb-B.jpg, script.txt, QC-SPEC.md.

## Machine checks already run (read proof.md / frame-read.md)
- proof.py on the master: FILE, LOUDNESS (-14.1 LUFS, true peak under -1 dBTP), BLACK FRAMES, SILENT GAPS, BANNED PHRASES, WORDS PER LINE all PASS. Checks 8-10 FAIL on the strict machine compare; every remaining difference is listed and explained at the bottom of proof.md. Your ears decide those.
- frame_read.py: all 40 Scripture verses read off the pixels; 39 PASS word for word, 1 LOOK (Judges 15:18 at 10:30, OCR read "LORD" as "LOoRD"; the frame shows LORD; please confirm by eye). Every verse holds 4 to 20 s.
- Heard vs written (parakeet): 37 places to listen, all digits ("600" for "six hundred"), KJV spellings (honour/parlour), names, or speech-to-text homophones ("routes"/routs, "riding"/writing, "marked"/mocked, "wind"/win, "sip" at 22:03 = "Son. A whip"). "Philistine" is said FIL-is-tine (phonemes fˈɪlᵻstˌaɪn) and the recogniser writes it "Philine": please listen at 9:14, 17:25, 17:34, 17:38. Fixed before you got it: the last words "something bigger than they are" were being squashed by the end-of-file loudness filter; re-mixed, the isolated tail now transcribes in full.
- proof.py strict checks 8-10 flag OCR spacing (RapidOCR runs words together) and digits; frame-read.md has the per-verse word-for-word result. Treat those as the machine's limits, not a pass; your ears and eyes decide.

## What PASS looks like
1. Voice speaks the script word for word; no clipped, doubled or garbled word at joins. Listen for: Shamgar, Anath, Jael (Jay-el), Sisera, Ehud, Eglon, Gera, Lehi, Midianites, Beth-shittah, Zererath, Abel-meholah, Tabbath, Goliath, Philistine.
2. Captions match the voice, readable on a phone, never cut off.
3. Every Scripture card identical to the KJV, whole verse on screen, held long enough to read, reference matches.
4. No text, letters, logos or watermarks inside any picture. No modern objects in Bible scenes (the only modern shot is the closing pickup-truck man, on purpose). No gore or blood.
5. Jesus' face never visible (18:16-23:16: John 8 and the passion). Flag any frame where it is.
6. Each shot fits the line it sits under. Flag AI glitches: extra limbs, warped hands or faces, morphing, a shot that suddenly turns into a different scene, faces changing mid-shot, shots repeated back to back.
7. First 3 s: first word on frame 1 ("A thousand men dead..."), hook text "1,000 MEN / ONE WEAPON / A DONKEY'S JAWBONE / IN THE BIBLE" changing every ~1.3 s, picture cuts every ~1.3 s.
8. Teaching faithful to the text. Things to weigh: "In those days, putting up the tent was usually the women's job" (historical claim), Ehud's right-thigh explanation ("the usual explanation"), Goliath numbers (over nine feet, 100+ lb coat, ~15 lb spearhead), "about 700 years before" Isaiah, the scourge description ("Roman writers describe..."), "Three days later, the grave was empty."
9. Ending: no prayer request; amen CTA; video ends clean at 23:54.6 with no cut-off word.
10. Music never covers the voice; no level jump at verses or chapter hits.

## Sign-offs (PASS or FAIL each)
A. Picture (whole video).  B. Audio (voice, pronunciation, music level, ending).  C. Captions + Scripture cards + chapter titles.  D. First 3 seconds.  E. Thumbnails A and B (which would you run).  F. seo.md: titles true to the video, description KJV quote exact, chapter timestamps land on each chapter (0:00, 0:56, 3:03, 5:51, 8:44, 11:28, 14:17, 18:16, 20:38, 23:16).

## Answer format
One line per item A-F plus a whole-job PASS/FAIL. For each FAIL: timestamp, what you saw or heard, the fix. Put "BP-WEAPONS" at the top of your answer (this chat is shared with other jobs).

## Full script as spoken (Scripture in [[ ]])
A thousand men dead, and the weapon was the jawbone of a donkey.
That's in the Bible. So is a tent nail driven through a general's head while he slept, a dagger the king's guards never found, and an army that won a war holding clay jars and torches.
I went through the King James Bible and pulled out eight of the strangest and deadliest weapons in it. We'll go from the oddest one to the deadliest, and I'll tell you up front, number eight was used on Jesus.
Watch what keeps happening as we go. The weapon is almost always something you'd laugh at, and the fight is almost always too big for the person holding it. God wins it anyway.
So if you're up against something right now that's bigger than anything you've got in your hands, stay with me to the end. This one is for you.
Number one is the shortest story on the list. The Bible gives this man one sentence and moves on.
[[And after him was Shamgar the son of Anath, which slew of the Philistines six hundred men with an ox goad: and he also delivered Israel.]]
Six hundred men. With an ox goad.
An ox goad was a farm tool. A long wooden pole, sometimes as long as eight feet, with a sharp metal point on one end. A farmer used it to poke a stubborn ox and keep it pulling the plow. Some had a flat iron blade on the other end for scraping mud off the plowshare.
That's what Shamgar had. Not a sword. And there's a reason for that. The Philistines kept Israel unarmed on purpose. A few generations later, in First Samuel, the Bible spells it out.
[[Now there was no smith found throughout all the land of Israel: for the Philistines said, Lest the Hebrews make them swords or spears:]]
No blacksmiths, so no swords. When Saul went to war against them, only Saul and his son Jonathan had one. Everybody else showed up with whatever they used at home.
So Shamgar was almost certainly a farmer, standing in a field with the tool he used every single day, and six hundred Philistines went down. The verse doesn't say how long it took. It doesn't say anybody helped him. It says he delivered Israel.
As a weapon, I'd give the ox goad maybe a three out of ten. It's long, it's clumsy, and it's made of wood.
But that's exactly why it's first. God didn't hand Shamgar something new. He used what was already in the man's hand. Whatever is in yours right now, a trade, a kitchen, a pickup truck, one small thing you happen to be good at, don't write it off. God has a long history of picking up the plain tool.
Number two starts with nine hundred chariots of iron.
[[And the children of Israel cried unto the LORD: for he had nine hundred chariots of iron; and twenty years he mightily oppressed the children of Israel.]]
The man with the chariots was Sisera, the captain of King Jabin's army. In those days, an iron chariot was the tank of the battlefield. Israel had nothing like it.
God spoke through a prophetess named Deborah and told a man named Barak to go fight. Barak said he would only go if Deborah came with him. She agreed, and then she told him something that must have stung.
[[And she said, I will surely go with thee: notwithstanding the journey that thou takest shall not be for thine honour; for the LORD shall sell Sisera into the hand of a woman. And Deborah arose, and went with Barak to Kedesh.]]
A woman. Not Barak. Hold on to that.
The battle happens. God routs Sisera's army, chariots and all, and Sisera jumps down and runs for his life on foot. He ends up at the tent of a woman named Jael. Her husband's clan was at peace with Sisera's king, so he figures he's safe.
Jael walks out to meet him and says, turn in, my lord, fear not. She covers him with a blanket. He asks for water, and she gives him milk. Then he tells her to stand in the door, and if anybody asks whether a man is inside, she should say no.
He falls asleep.
[[Then Jael Heber's wife took a nail of the tent, and took an hammer in her hand, and went softly unto him, and smote the nail into his temples, and fastened it into the ground: for he was fast asleep and weary. So he died.]]
People skip a detail here. In that world, putting up the tent was usually the women's job. Jael had probably driven more tent pegs into hard ground than any soldier in Sisera's army had swung swords. She wasn't grabbing a strange weapon. She was using a tool she knew by feel.
Then Barak comes running up, chasing Sisera. Jael walks out and says, come, I'll show you the man you're looking for. Deborah's word came true exactly the way she said it.
As a weapon, a tent nail and a hammer is maybe a four. But nine hundred iron chariots lost to it. God doesn't need the bigger army. He needs one person who will do the thing in front of them.
Number three is the first real weapon on the list, and it's a spy story.
[[So the children of Israel served Eglon the king of Moab eighteen years.]]
Eighteen years under a foreign king named Eglon, paying him tribute every year. Then Israel cried out, and God raised up a man named Ehud.
[[But when the children of Israel cried unto the LORD, the LORD raised them up a deliverer, Ehud the son of Gera, a Benjamite, a man lefthanded: and by him the children of Israel sent a present unto Eglon the king of Moab.]]
[[But Ehud made him a dagger which had two edges, of a cubit length; and he did gird it under his raiment upon his right thigh.]]
A cubit is about a foot and a half. So this is a short, double edged blade. And notice where he wore it. On his right thigh, under his clothes.
Ehud was left handed. Most men are right handed, so they wear a blade on the left side and pull it across the body. If you're a guard checking a visitor for weapons, the left side is where you look. The usual explanation is that anyone checking Ehud checked the wrong leg.
There's even a little joke buried in this. Ehud was from the tribe of Benjamin, and the name Benjamin means son of the right hand. The left handed man from the right hand tribe.
He brings the tribute, leaves, then turns around at the stone quarries and comes back alone. He tells the king he has a secret errand. Eglon sends everyone out of the room.
[[And Ehud came unto him; and he was sitting in a summer parlour, which he had for himself alone. And Ehud said, I have a message from God unto thee. And he arose out of his seat.]]
[[And Ehud put forth his left hand, and took the dagger from his right thigh, and thrust it into his belly:]]
Ehud locks the doors behind him and slips out. The king's servants come back, find the doors locked, and figure the king wants privacy. So they wait. The Bible says they waited until they were ashamed. Then somebody finally got a key.
By then Ehud was long gone, blowing a trumpet in the hill country and calling Israel to fight. Moab was beaten that day, and the land had rest for eighty years.
I'd give the dagger a seven out of ten. It's small and easy to hide, and in the right hand it kills. And the thing that made Ehud different, the thing most people would have called a weakness, is the very thing God used.
Number four is the one everybody knows, and most people tell it wrong.
Samson had been fighting the Philistines on his own, and the men of Judah got scared. Three thousand of them came down to the rock where he was staying and told him they were going to tie him up and hand him over. Samson made them swear they wouldn't kill him themselves. Then he let them do it. Two brand new ropes.
They march him to a place called Lehi. The Philistines see him coming tied up, and they start shouting.
[[And when he came unto Lehi, the Philistines shouted against him: and the Spirit of the LORD came mightily upon him, and the cords that were upon his arms became as flax that was burnt with fire, and his bands loosed from off his hands.]]
[[And he found a new jawbone of an ass, and put forth his hand, and took it, and slew a thousand men therewith.]]
Look at that word. A new jawbone. Not a dry, bleached bone that had been lying in the desert for years. A fresh one. Heavy, solid, with the teeth still set in it. A dried out skull is brittle and breaks apart. A fresh jaw is closer to a club with a row of stones down one edge.
Then Samson made up a little song about it on the spot.
[[And Samson said, With the jawbone of an ass, heaps upon heaps, with the jaw of an ass have I slain a thousand men.]]
What most people leave out comes next. Right after the biggest win of his life, Samson almost dies of thirst.
[[And he was sore athirst, and called on the LORD, and said, Thou hast given this great deliverance into the hand of thy servant: and now shall I die for thirst, and fall into the hand of the uncircumcised?]]
The strongest man in the Bible, a thousand men down, and a few minutes later he's on his knees asking God for a drink of water. And God answers. The Bible says God split open a hollow place, and water came out, and Samson's spirit came back.
In Samson's hands, the jawbone is an eight out of ten. In mine, it's a zero. And that's the point the verse already made before he ever picked it up. The Spirit of the Lord came mightily upon him. The ropes burned off like flax, and then he reached for the bone. Samson knew where the strength came from. That's why he cried out to God when he was thirsty.
Number five isn't a weapon at all. It's a clay jar, a torch, and a trumpet.
The Midianites had invaded Israel, and the Bible describes the size of their army like this.
[[And the Midianites and the Amalekites and all the children of the east lay along in the valley like grasshoppers for multitude; and their camels were without number, as the sand by the sea side for multitude.]]
Gideon gathered thirty two thousand men. That's a lot, but nowhere near enough. And then God says something nobody expects.
[[And the LORD said unto Gideon, The people that are with thee are too many for me to give the Midianites into their hands, lest Israel vaunt themselves against me, saying, Mine own hand hath saved me.]]
Too many. God tells Gideon to send home everyone who's afraid, and twenty two thousand men walk away. Ten thousand are left. God says still too many. After one more test at the water, Gideon is down to three hundred.
Three hundred men against an army you can't count. And then Gideon hands out the gear.
[[And he divided the three hundred men into three companies, and he put a trumpet in every man's hand, with empty pitchers, and lamps within the pitchers.]]
No swords handed out. A trumpet, an empty jar, and a lamp hidden inside the jar.
They split into three groups and surround the camp in the middle of the night, right after the guard changes. On the signal, they smash the jars. Three hundred lights flash out of the dark all at once.
[[And the three companies blew the trumpets, and brake the pitchers, and held the lamps in their left hands, and the trumpets in their right hands to blow withal: and they cried, The sword of the LORD, and of Gideon.]]
And then nobody in Gideon's army swings a sword.
[[And the three hundred blew the trumpets, and the LORD set every man's sword against his fellow, even throughout all the host: and the host fled to Beth-shittah in Zererath, and to the border of Abel-meholah, unto Tabbath.]]
The Midianites wake up to trumpets on every side, torches everywhere, and they panic and turn on each other in the dark. The army that looked unbeatable beat itself.
As a weapon, a clay jar is a zero. As a plan, it's a ten. God cut that army down on purpose, so that when the win came, nobody could stand up and say, I did that.
Number six is the most dangerous weapon on this list that a regular person could actually use. And it's not a toy.
When people hear sling, they think of a kid's slingshot with a rubber band. A shepherd's sling was two long cords and a little leather pouch. You put a stone in the pouch, swing it, and let one cord go. Ancient armies kept whole units of slingers. The Bible even tells us about a group of them.
[[Among all this people there were seven hundred chosen men lefthanded; every one could sling stones at an hair breadth, and not miss.]]
So when a shepherd boy walks out with a sling, he isn't walking out empty handed. But look at what he's walking out to face.
[[And there went out a champion out of the camp of the Philistines, named Goliath, of Gath, whose height was six cubits and a span.]]
[[And he had an helmet of brass upon his head, and he was armed with a coat of mail; and the weight of the coat was five thousand shekels of brass.]]
[[And he had greaves of brass upon his legs, and a target of brass between his shoulders.]]
[[And the staff of his spear was like a weaver's beam; and his spear's head weighed six hundred shekels of iron: and one bearing a shield went before him.]]
Six cubits and a span is over nine feet tall. Five thousand shekels of brass for the coat alone is well over a hundred pounds of armor, and the head of his spear was about fifteen pounds of iron. For forty days, morning and evening, Goliath walked out and dared anybody in Israel to fight him. Nobody did.
David only showed up because his father sent him to bring food to his brothers. Bread, parched grain, and ten cheeses for their captain. He hears Goliath, and he can't believe nobody is answering him.
King Saul puts his own armor on David. Helmet, coat of mail, sword. David tries to walk and says, I can't go with these, I haven't proved them. And he takes it all off.
[[And he took his staff in his hand, and chose him five smooth stones out of the brook, and put them in a shepherd's bag which he had, even in a scrip; and his sling was in his hand: and he drew near to the Philistine.]]
Then he says one of the boldest things in the whole Bible.
[[Then said David to the Philistine, Thou comest to me with a sword, and with a spear, and with a shield: but I come to thee in the name of the LORD of hosts, the God of the armies of Israel, whom thou hast defied.]]
[[And all this assembly shall know that the LORD saveth not with sword and spear: for the battle is the LORD's, and he will give you into our hands.]]
[[And David put his hand in his bag, and took thence a stone, and slang it, and smote the Philistine in his forehead, that the stone sunk into his forehead; and he fell upon his face to the earth.]]
[[So David prevailed over the Philistine with a sling and with a stone, and smote the Philistine, and slew him; but there was no sword in the hand of David.]]
No sword in the hand of David. The Bible makes a point of saying it. And then he runs over, pulls Goliath's own sword out of its sheath, and finishes the fight with the giant's weapon.
The sling gets a nine out of ten from me. Fast, accurate, and it can kill a man from a distance. But David didn't win because he had the better weapon. He won because the battle was the Lord's, and he said so before the first stone ever left the pouch.
Number seven is different. Every weapon so far killed somebody. This one never got used.
One morning in the temple, a crowd of scribes and Pharisees drags a woman in front of Jesus.
[[And the scribes and Pharisees brought unto him a woman taken in adultery; and when they had set her in the midst,]]
[[They say unto him, Master, this woman was taken in adultery, in the very act.]]
[[Now Moses in the law commanded us, that such should be stoned: but what sayest thou?]]
Under the law of Moses, the stone was a legal weapon. Every man standing in that circle could pick one up, and some of them probably already had one in their hand. They weren't really after her. They were trying to trap Him.
Jesus bends down and writes on the ground with His finger, like He doesn't even hear them. They keep pushing. So He stands up.
[[So when they continued asking him, he lifted up himself, and said unto them, He that is without sin among you, let him first cast a stone at her.]]
Then He bends down and goes back to writing.
And one by one, starting with the oldest, they drop their stones and walk out. Until it's just Jesus and the woman.
[[When Jesus had lifted up himself, and saw none but the woman, he said unto her, Woman, where are those thine accusers? hath no man condemned thee?]]
[[She said, No man, Lord. And Jesus said unto her, Neither do I condemn thee: go, and sin no more.]]
Think about who was left standing there. The only person in that whole crowd who was actually without sin, the only one who had the right to throw, was Jesus. And He didn't throw.
He didn't pretend what she did was fine either. Go, and sin no more. But no condemnation. No stone.
I'm not giving this one a number. The deadliest weapon in that temple was a rock in an angry hand, and the one man who could have used it set it down. Keep that in mind, because the very next thing on this list is what it cost Him to do that.
Number eight is the deadliest weapon in the Bible. And it was used on the only man who never did anything to deserve it.
[[Then Pilate therefore took Jesus, and scourged him.]]
That's all John says about it. But anyone in the first century knew what it meant. Roman writers describe the scourge as a whip with several leather straps, with pieces of bone or metal tied into them. It wasn't built for battle. It was built to tear. Some men didn't survive the scourging and never made it to a cross.
Then the soldiers made a crown out of thorns and pushed it down on His head. They put a purple robe on Him and mocked Him. And then they nailed Him to a cross.
We know about the nails because of Thomas. When the other disciples told him Jesus was alive, Thomas said he wouldn't believe it until he saw the print of the nails in His hands.
Jesus said, It is finished. He bowed His head and gave up the ghost. And to make sure He was dead, one more weapon.
[[But one of the soldiers with a spear pierced his side, and forthwith came there out blood and water.]]
Every other weapon on this list was used by God's people against an enemy. This one was used against God's own Son. A whip, a crown of thorns, nails, and a spear, all on one innocent man.
And about seven hundred years before any of it happened, the prophet Isaiah wrote down why.
[[But he was wounded for our transgressions, he was bruised for our iniquities: the chastisement of our peace was upon him; and with his stripes we are healed.]]
With his stripes. The marks from that whip. The weapon that was supposed to destroy Him became the way we're healed.
[[But God commendeth his love toward us, in that, while we were yet sinners, Christ died for us.]]
So go back through the list with me for a second. Shamgar had a farm pole. Jael had a tent nail. Ehud had a hidden blade. Samson had a bone. Gideon had a jar. David had a rock. The woman in the temple had nothing at all, and Jesus stood between her and the stones.
And at the cross, Jesus had nails through His hands. By every measure the world uses, He lost. Three days later the grave was empty.
[[(For the weapons of our warfare are not carnal, but mighty through God to the pulling down of strong holds;)]]
Whatever you're up against right now, the outcome was never going to depend on what you're holding. It depends on who is holding you.
If you need that today, bring it to Jesus. He already went through the deadliest weapon in the Bible for you.
If this one helped you, type Amen in the comments so I know you made it to the end. Hit like and subscribe. And send this to somebody who's fighting something bigger than they are.
