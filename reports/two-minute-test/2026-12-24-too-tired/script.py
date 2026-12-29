import json
S=[
(0,"TOO TIRED TO PRAY?","If you are too tired to pray tonight, let me pray for you."),
(1,"YOU GAVE IT ALL AWAY","You took care of everybody today. The job. The bills. The people who needed you. And now the house is quiet, and you have nothing left."),
(1,"MATTHEW 11:28","Jesus said, \"Come unto me, all ye that labour and are heavy laden, and I will give you rest.\""),
(1,"COME AS YOU ARE","He said that to worn out people. So come to Him the way you are, in the bed, in the chair, or still sitting in the car outside your house."),
(2,"PRAY WITH ME","Now, pray with me."),
(2,"FATHER, I AM WORN OUT","Father, I am worn out. I have been strong all day for everybody else, and I am coming to You with empty hands."),
(3,"TAKE WHAT I CARRIED","Lord, I give You what I carried today. The bill I do not know how to pay. The phone call I am dreading. The child I cannot fix. The words I wish I had not said."),
(3,"FORGIVE ME","Forgive me for trying to carry it without You. Jesus took my sin to the cross, and He paid for all of it."),
(4,"MATTHEW 11:29-30","You said, \"Take my yoke upon you, and learn of me; for I am meek and lowly in heart: and ye shall find rest unto your souls. For my yoke is easy, and my burden is light.\""),
(4,"TEACH ME TO REST","Teach me that, Lord. I do not know how to put things down. Slow my mind. Settle my heart. Remind me that You are good, and You are near."),
(5,"WATCH OVER MY HOUSE","Watch over this house tonight. Watch over the ones asleep down the hall, and the ones who are far from home. Be with the one working the night shift, and the one sitting up in a hospital chair."),
(6,"PSALM 4:8","And I will say what David said. \"I will both lay me down in peace, and sleep: for thou, LORD, only makest me dwell in safety.\""),
(6,"TOMORROW IS YOURS","Tomorrow belongs to You. Wake me up with strength for it. In Jesus' name, Amen."),
(7,"REST NOW","Now close your eyes. He is staying up tonight."),
]
L=[dict(i=i,sec=s,screen=x,text=t) for i,(s,x,t) in enumerate(S)]
json.dump(L,open('n_lines.json','w'),indent=1,ensure_ascii=False)
print(sum(len(l['text'].split()) for l in L),'words')
