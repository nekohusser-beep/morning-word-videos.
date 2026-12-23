import json,re,os
S='/tmp/claude-0/b'
L=json.load(open('/tmp/claude-0/lib.json'));clips=L['clips'];size=L['size']
ok={k for k in clips if size.get(k,'0x0').split('x')[0] not in('1280','1366')}
BAN={'fam_xmas1','fam_xmas2','xtree_lights','xtree_lit','xtree_presents','gift_flat','gift_ribbon','gift_wrap','nativity','table_xmas2','photo_xtree','snowdrive2','table_fam','door_open3','bible_church','nw_rise','cl_tl2','kneel_up','drive2','tuck2','darkroom','star6','nx_curtain2','ltg5','ltg6','ltg3','lboat1','olive2','bib3','snow_night','nw_darkroom','cdl3','moon6','moon2','nw_window_night','drive3'}
ok-=BAN
M=[["mirror_look","nw_rubface"],["couple_argue","cpl_argue1"],["bed_man_think","man_time"],["bible_open2","pray_bible","rays1"],["sunrise_tl2","nx_windowopen"],
["sunrise_tl3","walk_sunrise","coffee_am","bible_read1","field1"],["ruins_clouds","desert_dune_man","walk_desert","cave_out1","stone_wall","kneel_up"],
["type_phone3","phone1","mug_faceless"],["cpl_argue2","cpl_argue3","door_openclose","boss_scold","din1","dish_sink"],
["pray_church","bible_church","ppl_hug","walk_back1","door_open_man","hallway"],["walk_country","drive1"],["kneel_pray2"],
["praym_d","hands_up","nx_hug1","couple_hands1","fam_hug"],["phone2","man_text1","nw_mirrorw","curt2"],["oldman_face","bed_a","elder_window"],
["rain_win1","alone_window"],["bib2","rays2","knees_side","praym3"],["pray_knees","pray_man","worship","sun_horizon","sunrise_clouds_hills"],
["boss_angry","office_empty","din2","table_eat"],["storm4","ltg1"],["rays3","clouds_gold"],["eagle2","sun_mtn"],["praym_b","coffee_hold","porch1","wwin1"],
["walk_silh","desert_road2"],["cash1","countmoney","man_paperwork","calc1"],["cash4","shop_street","chairs_cafe","din3","door_wood","cash3"],
["walk_fog","lake_fog","field2"],["plant_seeds","seed1"],["pray_group","nx_prayclose","kneel_bed","sunrise_tl4"],["mist_lake","desert_dawn","sunrise_tl5"],
["dirt_sunrise","livestock","farmer","wheat3","boy_run_dad","dad_hold"],["hug_boy_dad","dad_embrace"],["water1","stream5","waves1"],
["nx_pray4","bibr1","coffee_light","sunrise_tl5"],["cross1","crucifix"],["nx_thecross","cl_tl2","clouds_gold","ruins_clouds","rays2","shep_man","stone_wall"],["grave2","sun_tl3","rays1"],
["bibr3","bibr4","bibr5","bible_read4","worship2"],["elder_hands_walk","praym3","kneel_bed","worship","kneel_up","nx_windowopen"],["phone4","phone5","drive4","walk_back1","drive5"],["sunrise_tl6","coffee_am2"]]
N=[["bedm1","bed_phone","nw_lookclock"],["bedm2","nx_lockdoor"],["moon1","nw_window_night"],["candle1","bib1","moon2"],["star1","moon3","candle3"],
["moon4","star3","candle4","cdl1","star4"],["fire2","fire4","fire5","fire6","ltg4"],["man_text_bed","nx_phonebed2","phone6"],["mirror_cry","phone_cry","bed_c"],
["bedm3","bed_b","sitbed"],["nx_phonebed3","type_phone4","nx_phoneoff","text_wom"],["praym_a","bible_read1","hg_view"],["candle5","moon5","moon_leaf","candle3"],
["bedm4","nw_wakebed","nw_alarmset"],["nx_darksea2","moon6","nw_window_night"],["star4","star_lake"],["star_lake"],["candle6","cdl4","moon7","rain_win2"],
["nw_write1","nw_write4","nw_write5","paperwork_cpl"],["nw_getsleep","wsleep1","bed_e"],["bed_sleep","nw_boysleep1","tuck1"],["nx_wsleep2","moon8","star_mtn","tuck1"],
["rain_win3","rain_win4","moon_leaf"],["nw_sinkmess","nx_shortsofa","tired_office"],["sea_tl","sea_bigwave","sea_sun2","cl_sunset","water2"],["water4"],
["net_boat2","net3","waves1"],["net4","hg_hand","hg_close","water2"],["wwin4","wwin6","nx_sitwin1"],["elder_frame","oldman_frame","sandtimer1"],["nw_bird1","nw_sparrow1"],
["nw_bird2","nw_bird3"],["nw_babyarms1","nw_babyfinger","dad_cheer","nw_dadcarry3"],["cross_b","ltg8","cl_sunset","sun_mtn"],["ltg7","sunrise_tl2","rays1"],
["cross_drone","grave3","cave_out2"],["hg_turn","hg_view","sandtimer2","clock4","candle3"],["nw_treenight","moon_tree2"],["desert_d1","sea_sun2","water2"],["nw_desertwalk","star4"],["wake5"]]
used=set();out={}
for tag,SP in dict(m=M,n=N).items():
    src=json.load(open(f'{S}/{tag}_src.json'));assert len(src)==len(SP),(tag,len(src),len(SP))
    lines=[]
    for l,c in zip(src,SP):
        n=max(1,min(4,round(len(l['text'].split())/11)))
        pick=[];
        for x in c:
            if x in ok and clips[x] not in used and len(pick)<n: pick.append(x); used.add(clips[x])
        bad=[x for x in c if x not in clips]
        if bad: print('NOT IN LIB',bad)

        if not pick: print('EMPTY',tag,l['i'])
        lines.append(pick)
    out[tag]=lines
    print(tag,sum(len(x) for x in lines),'shots',[ (l['i'],len(x)) for l,x in zip(src,lines) if len(x)< max(1,min(4,round(len(l['text'].split())/11)))])
json.dump(out,open(f'{S}/shotlines.json','w'),indent=0)
urls=[clips[x] for t in out for l in out[t] for x in l];print('dup urls',len(urls)-len(set(urls)))
