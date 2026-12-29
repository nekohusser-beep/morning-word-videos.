import json
IJ=" In Jesus' name, Amen."
M=[
(0,"OUT OF CONTROL?","You woke up and it already feels out of control. The bills, the people, the news, your own body."),
(0,"YOU CAN'T FIX IT ALL","You have tried to hold every piece together, and your hands are tired."),
(0,"PSALM 46:10",'"Be still, and know that I am God: I will be exalted among the heathen, I will be exalted in the earth."'),
(0,"HE IS GOD. YOU ARE NOT.","Be still does not mean give up. It means stop trying to be God, and let Him be God."),
(1,"5 THINGS","This morning, here are five things you cannot control, and a prayer to hand each one to Him."),
(1,"STAY WITH ME","Give Him these next few minutes before the day takes them."),
(2,"1: YESTERDAY","The first is yesterday. You keep replaying what you said, what you did, what you should have done."),
(2,"YOU CAN'T REWIND IT","You cannot go back and change one minute of it. But He can redeem every minute of it."),
(2,"ISAIAH 43:18",'"Remember ye not the former things, neither consider the things of old."'),
(2,"PRAY THIS","Lord, I give You yesterday. I cannot change it. Redeem it, and let me walk forward today."+IJ),
(3,"2: OTHER PEOPLE","The second is other people. You cannot make them change, call back, or treat you right."),
(3,"YOUR PART","Your part is how you treat them. Their part belongs to God."),
(3,"ROMANS 12:18",'"If it be possible, as much as lieth in you, live peaceably with all men."'),
(3,"PRAY THIS","Father, I cannot change the people around me. Change me, and deal with them in Your way."+IJ),
(4,"3: TOMORROW","The third is tomorrow. You are already worried about a day that has not even come yet."),
(4,"TODAY IS ENOUGH","Jesus said to carry today, and leave tomorrow with Him."),
(4,"MATTHEW 6:34",'"Take therefore no thought for the morrow: for the morrow shall take thought for the things of itself. Sufficient unto the day is the evil thereof."'),
(4,"PRAY THIS","Lord, I leave tomorrow in Your hands. Give me just enough strength for today."+IJ),
(5,"4: YOUR BODY","The fourth is your body. The test results, the pain, the getting older. Some of it you cannot fix."),
(5,"HE IS YOUR STRENGTH","When your strength gives out, His does not."),
(5,"PSALM 73:26",'"My flesh and my heart faileth: but God is the strength of my heart, and my portion for ever."'),
(5,"PRAY THIS","God, when my body fails me, be the strength of my heart. I trust You with my health."+IJ),
(6,"5: THE OUTCOME","The fifth is the outcome. You can plan it all and work hard, and still not decide how it ends."),
(6,"HE DIRECTS YOUR STEPS","Make the plan, then let Him steer it."),
(6,"PROVERBS 16:9",'"A man\'s heart deviseth his way: but the LORD directeth his steps."'),
(6,"PRAY THIS","Lord, here are my plans. Direct my steps today, even where I cannot see the end."+IJ),
(7,"PEACE, BE STILL","Here is why you can let go. One night the disciples were in a storm, sure they would drown, and Jesus was asleep in the boat."),
(7,"THE WIND OBEYED","He stood up and spoke to the storm, and it stopped."),
(7,"MARK 4:39",'"And he arose, and rebuked the wind, and said unto the sea, Peace, be still. And the wind ceased, and there was a great calm."'),
(7,"HE CHOSE THE CROSS","The One who controls the wind chose the cross for you. He died for your sin and rose again, and nothing about your day is out of His control."),
(7,"TRUST HIM TODAY","If you have never trusted Him, turn from your sin and trust Jesus this morning."),
(8,"PRAY THIS","Now, pray this out loud."),
(8,"I LET GO","Father, I let go of yesterday, other people, tomorrow, my body, and how it all turns out."),
(8,"YOU ARE GOD","I cannot control any of it, and I do not have to. You are God, and I am Yours."),
(8,"BE STILL","Quiet my heart this morning. Let me be still and know that You are God."+IJ),
(8,"PSALM 46:1",'"God is our refuge and strength, a very present help in trouble."'),
(8,"TYPE: GOD IS IN CONTROL","If you are letting go of something this morning, type this in the comments: God is in control. Like, subscribe, and share this with someone who may need it today."),
]
N=[
(0,"FEEL ALONE TONIGHT?","The house is quiet. The phone is quiet. And tonight you feel more alone than you have in a long time."),
(0,"NOBODY SEES IT","You smile through the day, and nobody knows how lonely the nights are."),
(0,"HEBREWS 13:5",'"for he hath said, I will never leave thee, nor forsake thee."'),
(0,"NEVER MEANS NEVER","Never means never. Not tonight, not in this room, not in this feeling."),
(1,"5 LONELY PLACES","So tonight we are going to name five lonely places, and remember that He is in every one of them."),
(1,"BREATHE","Let your shoulders drop. Breathe slow. Stay with me."),
(2,"1: THE QUIET HOUSE","The first is the quiet house. No one to talk to, no one to say good night to."),
(2,"YOU ARE SAFE","You are not alone in that room. He is the One who keeps you safe tonight."),
(2,"PSALM 4:8",'"I will both lay me down in peace, and sleep: for thou, LORD, only makest me dwell in safety."'),
(2,"PRAY THIS","Lord, fill this quiet house with Your peace. Let me lie down and sleep, safe with You."+IJ),
(3,"2: THE CROWD","The second is the crowd. Surrounded by people all day, and still nobody really knows you."),
(3,"HE KNOWS YOU","He knows every thought you never said out loud."),
(3,"PSALM 139:2",'"Thou knowest my downsitting and mine uprising, thou understandest my thought afar off."'),
(3,"PRAY THIS","Father, when nobody understands me, You do. Thank You for knowing me all the way through."+IJ),
(4,"3: YOUR OWN FAMILY","The third is your own family. The ones who should be close, and are not."),
(4,"HE TAKES YOU UP","Even when family walks away, God does not."),
(4,"PSALM 27:10",'"When my father and my mother forsake me, then the LORD will take me up."'),
(4,"PRAY THIS","Lord, take me up tonight. Be the Father who stays, and heal what is broken in my family."+IJ),
(5,"4: YOUR FAITH","The fourth is your faith. Some nights even God feels far away."),
(5,"HE IS NEAR","Feeling far is not the same as being far. He is closest to the broken."),
(5,"PSALM 34:18",'"The LORD is nigh unto them that are of a broken heart; and saveth such as be of a contrite spirit."'),
(5,"PRAY THIS","God, I cannot feel You tonight, but I trust that You are near. Hold my broken heart."+IJ),
(6,"5: THE DARK","The fifth is the dark. Awake at three in the morning, alone with your thoughts."),
(6,"THE DARK ISN'T DARK TO HIM","What feels dark to you is not dark to Him."),
(6,"PSALM 139:12",'"Yea, the darkness hideth not from thee; but the night shineth as the day: the darkness and the light are both alike to thee."'),
(6,"PRAY THIS","Jesus, sit with me in the dark. Quiet my thoughts, and let me rest in You."+IJ),
(7,"HE WAS ALONE FOR YOU","Here is why you are never alone. On the night before the cross, His friends ran away. On the cross, He cried out."),
(7,"MATTHEW 27:46",'"My God, my God, why hast thou forsaken me?"'),
(7,"SO YOU NEVER WILL BE","He was left alone, so you would never have to be. He died for your sin, and three days later He walked out of the grave."),
(7,"TRUST HIM TONIGHT","If you have never trusted Him, turn from your sin and trust Jesus tonight. He will never leave you."),
(8,"PRAY THIS","Now, pray this out loud."),
(8,"I FEEL ALONE","Lord, I feel alone tonight. In this quiet house, in the crowd, in my family, in my faith, and in the dark."),
(8,"YOU ARE HERE","But You are here. You never left me, and You never will."),
(8,"GOOD NIGHT","I lie down now, and I rest, because I am not alone."+IJ),
(8,"MATTHEW 28:20",'"and, lo, I am with you alway, even unto the end of the world."'),
(8,"TYPE: NEVER ALONE","If you feel alone tonight, type two words in the comments: Never alone. Like, subscribe, and share this with someone who may need it today."),
]
X=["Feel like your whole life is out of control?",                          #0 sa hook
   "The full morning prayer to trust God when life is out of control is on our channel.",  #1 morning end
   "Already worried about tomorrow, and today just started?",              #2 sb hook
   "Lord, I am letting go. You are God, and I am Yours. In Jesus' name, Amen.",  #3
   "Feel alone tonight?",                                                  #4 sc hook
   "The full night prayer for when you feel alone is on our channel.",     #5 night end
   "Awake at three in the morning, alone with your thoughts again?",       #6 sd hook
   "Lord, You never left me, and You never will. In Jesus' name, Amen.",   #7
   ]
# ANS-10 Short (Kingdom Impact): forgive a parent who never said sorry
A=[
(0,"STILL WAITING ON SORRY?","There's a name in your head right now. A parent who hurt you, and never once said sorry."),
(0,"AT THE DOOR","And you are still standing at the door, waiting for an apology that may never come."),
(1,"YOU CAN'T COLLECT IT","Here is the hard truth. A parent cannot pay back a childhood. You cannot collect this debt."),
(2,"THE SERVANT","Jesus told about a servant who owed a debt he could never pay. And his master let it go."),
(2,"MATTHEW 18:27",'"Then the lord of that servant was moved with compassion, and loosed him, and forgave him the debt."'),
(3,"NOT THE SAME AS ACCESS","Forgiving them is not the same as giving them access. It is letting go of the debt, so it stops holding you."),
(4,"PRAY THIS","Lord, I release what they never paid. Heal what they never said sorry for."+IJ),
(5,"THE DEBT YOU'RE STILL COLLECTING","The book is The Debt You're Still Collecting, from Kingdom Impact Shop. The link is in the description."),
]
for tag,L in [('m',M),('n',N),('a',A)]:
    json.dump([dict(i=i,sec=s,screen=sc,text=t) for i,(s,sc,t) in enumerate(L)],open(f'{tag}_lines.json','w'),indent=1,ensure_ascii=False)
    w=sum(len(t.split()) for _,_,t in L);print(tag,len(L),'lines',w,'words',max(len(t) for *_,t in L),'max chars')
json.dump(X,open('extras.json','w'))
