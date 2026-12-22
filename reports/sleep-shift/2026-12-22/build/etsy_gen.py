import json
D=[ # tee_id, hoodie_id, phrase, tee title, hoodie title, shared tags (11), tee-only 2, hoodie-only 2
("4645103850","4645111861","God's Plan Is Worth The Wait",
 "God's Plan Is Worth The Wait Shirt, Christian T-Shirt with Back Print, Faith Shirt for Waiting Seasons, New Year Christian Gift",
 "God's Plan Is Worth The Wait Hoodie, Christian Hoodie with Back Print, Faith Sweatshirt for Waiting Seasons, New Year Christian Gift",
 ["gods plan shirt","worth the wait","waiting on god","christian gift","faith apparel","encouraging gift","new year faith","jesus apparel","bible quote shirt","christian women","christian men"]),
("4645112757","4645102154","In The Waiting God Is Working",
 "In The Waiting God Is Working Shirt, Hourglass Christian T-Shirt Back Print, Faith Encouragement Tee, Christian Gift for Her or Him",
 "In The Waiting God Is Working Hoodie, Hourglass Christian Hoodie Back Print, Faith Encouragement Pullover, Christian Gift for Her",
 ["in the waiting","god is working","hourglass shirt","waiting on god","christian gift","faith encouragement","new year faith","christian women","jesus apparel","religious gift","faith apparel"]),
("4645103342","4645101876","God Is Still Writing Your Story",
 "God Is Still Writing Your Story Shirt, Stop Stealing The Pen Christian T-Shirt, New Year Faith Tee, Back Print Christian Gift",
 "God Is Still Writing Your Story Hoodie, Stop Stealing The Pen Christian Hoodie, New Year Faith Sweatshirt, Back Print Christian Gift",
 ["writing your story","stop stealing pen","new year faith","new beginnings","christian quote","faith apparel","christian gift","jesus apparel","trust god shirt","christian women","religious gift"]),
("4645102940","4645101400","Trust God's Plans Jeremiah 29:11",
 "Jeremiah 29:11 Shirt, Trust God's Plans Christian T-Shirt, Minimalist Bible Verse Tee with Back Print, New Year Christian Gift",
 "Jeremiah 29:11 Hoodie, Trust God's Plans Christian Hoodie, Minimalist Bible Verse Sweatshirt with Back Print, New Year Christian Gift",
 ["jeremiah 29 11","trust gods plan","bible verse apparel","new year faith","scripture apparel","minimalist faith","christian gift","faith apparel","graduation gift","jesus apparel","religious gift"]),
("4645112257","4645110653","Rooted in Christ Colossians 2:7",
 "Rooted in Christ Shirt, Colossians 2:7 Cross Roots Christian T-Shirt, Bible Verse Back Print Tee, Faith Gift for Women and Men",
 "Rooted in Christ Hoodie, Colossians 2:7 Cross Roots Christian Hoodie, Bible Verse Back Print Pullover, Faith Gift for Women and Men",
 ["rooted in christ","colossians 2 7","cross roots","bible verse apparel","new year faith","christian gift","faith apparel","scripture apparel","baptism gift","jesus apparel","religious gift"]),
("4645103132","4645110827","Pray On It Over It Through It",
 "Pray On It Over It Through It Shirt, 1 Thessalonians 5:17 Prayer T-Shirt, Christian Back Print Tee, Prayer Warrior Gift",
 "Pray On It Over It Through It Hoodie, 1 Thessalonians 5:17 Prayer Hoodie, Christian Back Print Pullover, Prayer Warrior Gift",
 ["pray on it","pray over it","prayer warrior","prayer shirt","1 thess 5 17","christian gift","faith apparel","new year faith","church apparel","jesus apparel","religious gift"]),
("4645103464","4645111267","Iron Sharpens Iron Proverbs 27:17",
 "Iron Sharpens Iron Shirt, Proverbs 27:17 Christian Gym T-Shirt, Crossed Swords Back Print, Mens Faith Workout Tee",
 "Iron Sharpens Iron Hoodie, Proverbs 27:17 Christian Gym Hoodie, Crossed Swords Back Print, Mens Faith Workout Pullover",
 ["iron sharpens iron","proverbs 27 17","christian gym","faith workout","mens bible study","christian men gift","gym motivation","crossed swords","accountability","jesus apparel","faith apparel"]),
("4645103066","4645110759","Jesus The Ultimate Deadlifter",
 "Jesus The Ultimate Deadlifter Shirt, Funny Christian Gym T-Shirt, Barbell Back Print Workout Tee, Faith Gift for Lifters",
 "Jesus The Ultimate Deadlifter Hoodie, Funny Christian Gym Hoodie, Barbell Back Print Workout Pullover, Faith Gift for Lifters",
 ["jesus deadlifter","christian gym","funny christian","gym motivation","workout apparel","weightlifting gift","faith workout","christian men gift","barbell shirt","jesus apparel","powerlifting gift"]),
("4645102656","4645102656H","Way Maker Promise Keeper Isaiah 42:16",
 "Way Maker Shirt, Promise Keeper Isaiah 42:16 Christian T-Shirt, Worship Back Print Tee, Faith Gift for Women and Men",
 None,
 ["way maker","promise keeper","isaiah 42 16","worship apparel","worship team gift","christian gift","faith apparel","new year faith","bible verse apparel","jesus apparel","religious gift"]),
("4645103608","4645111535","Cast Your Cares 1 Peter 5:7 Fishing",
 "Cast Your Cares Shirt, 1 Peter 5:7 Christian Fishing T-Shirt, Outdoors Faith Back Print Tee, Fisherman Gift for Dad or Him",
 "Cast Your Cares Hoodie, 1 Peter 5:7 Christian Fishing Hoodie, Outdoors Faith Back Print Pullover, Fisherman Gift for Dad or Him",
 ["cast your cares","1 peter 5 7","fishing shirt","christian fishing","fisherman gift","outdoors faith","gift for dad","christian men gift","bible verse apparel","jesus apparel","faith apparel"]),
]
TEE=["christian t shirt","bible verse tee"]; HOO=["christian hoodie","jesus hoodie"]
jobs=[];rows=[]
for tee,hoo,ph,tt,ht,tags in D:
    for lid,title,extra in ((tee,tt,TEE),(hoo,ht,HOO)):
        if title is None or lid.endswith('H'): continue
        tg=tags+extra
        assert len(tg)==13,(ph,len(tg)); assert len(set(tg))==13,ph
        bad=[t for t in tg if len(t)>20]; assert not bad,(ph,bad)
        assert len(title)<=140,(len(title),title)
        jobs.append({"cmd":"patch","listing_id":int(lid),"fields":{"title":title,"tags":",".join(tg)}})
        rows.append((lid,ph,title,tg))
json.dump(jobs,open('job.json','w'),indent=1)
json.dump(rows,open('rows.json','w'),indent=1)
print(len(jobs)); [print(len(r[2]),r[2]) for r in rows]
