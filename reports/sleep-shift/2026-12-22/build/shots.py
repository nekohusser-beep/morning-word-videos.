import json,os,sys
S='/tmp/claude-0/b'
clips=json.load(open('/tmp/claude-0/lib/all.json'))
for ln in open('/tmp/claude-0/lib/new.log'):
    q=ln.strip().split('|')
    if len(q)>=5 and q[2]!='MISSING': clips[q[0]]=q[4]
M=[["wake5@0.2","phone_cry@0.2"],["nx_sitwin1@0.2","mirror_look@0.2"],["nw_rubface@0.3","bed_man_think@0.2"],["sunrise_tl2@0.2","nx_windowopen@0.3"],
["pray_bible@0.1","sunrise_clouds_hills@0.2","rays1@0.2"],["sunrise_tl5@0.2"],["walk_sunrise@0.2","field1@0.2","coffee_am@0.2","bible_open2@0.2"],
["jail_row@0.2","nw_write1@0.2","jail_sleep@0.2"],["type_phone1@0.2","phone1@0.2","coffee_light@0.1"],["nx_phonethrow@0.6","mirror_tears@0.2","man_text3@0.2"],
["net_boat2@0.1","mist_lake@0.2","sea_sun2@0.2"],["boat_lake@0.2","net3@0.2"],["cave_out1@0.2","walk_desert@0.2"],["kneel_bed@0.2"],
["praym_d@0.2","praym2@0.2","hands_up@0.2","sunrise_tl3@0.2"],["hosp_wait1@0.2","calc1@0.2","man_paperwork@0.2"],["seed1@0.2","field2@0.2"],
["farmer@0.2","wheat3@0.2"],["pray_church@0.2","worship@0.2","nw_babyarms1@0.3"],["praym_b@0.2","bibr1@0.2","run1@0.2","sun_horizon@0.2"],
["couple_hands1@0.2","office_empty@0.2","calc2@0.2"],["run2@0.2","run5@0.1","walk_back1@0.2","run4@0.2"],["desert_road2@0.2","walk_fog@0.2","walk_country@0.2"],
["kneel_pray2@0.2","sunrise_tl4@0.2","coffee_hold@0.2"],["type_phone3@0.2","mug_faceless@0.2"],["ruins_clouds@0.2","rain_win1@0.2"],
["pot3@0.1","pot6@0.2"],["pot1@0.5","nw_hand2@0.4"],["clouds_gold@0.2","rays2@0.2","walk_silh@0.2"],["knees_side@0.2","worship2@0.2","rays3@0.2"],
["tired_office@0.2","nx_tiredoffice2@0.2"],["eagle2@0.2","sun_mtn@0.2","riv1@0.2"],["sunrise_tl6@0.2","coffee_am2@0.2","sun_tl3@0.2"],
["desert_dune_man@0.2","bread4@0.2"],["bibr4@0.2","bibr5@0.2","porch1@0.2","sea2@0.2"],["cross1@0.1","crucifix@0.2"],
["cross_drone@0.2","cl_tl2@0.1"],["grave2@0.2","bibr7@0.2"],["riv3@0.2","lake_fog@0.2"],["door_open_man@0.3","drive1@0.2","fam_hug@0.2"],["text_wom@0.2","water1@0.2"]]
N=[["man_time@0.03","darkroom@0.2"],["bedm1@0.2","bedm2@0.2"],["nw_window_night@0.6","rlamp@0.2"],["bedm4@0.2","moon1@0.2"],["nx_lockdoor@0.35","door_lock_woman@0.2"],
["moon2@0.2","star1@0.2","candle3@0.2","rain_win2@0.2"],["desert_d1@0.2","nw_desertwalk@0.2","fire2@0.2","star3@0.1"],["nx_phonebed3@0.1","man_text_bed@0.2"],
["bedm3@0.3","bed_e@0.2"],["candle4@0.2","bib1@0.2"],["moon3@0.2","sandtimer1@0.2","star4@0.2"],["nx_phonebed2@0.2","nx_phoneoff@0.6"],["praym_a@0.2"],
["candle5@0.2","moon4@0.2","star_lake@0.2","cdl1@0.2"],["elder_window@0.2","signal_wom@0.2","alone_window@0.2"],["nw_boysleep1@0.2"],["tuck1@0.2","moon5@0.2"],
["dad_embrace@0.2","hug_boy_dad@0.3"],["pray_group@0.2","candle6@0.2","nw_dadcarry1@0.2","star_mtn@0.2"],["countmoney@0.2","cash3@0.2"],
["paperwork_cpl@0.2","rain_win3@0.2","cdl2@0.2"],["cdl4@0.2","moon6@0.2"],["nw_getsleep@0.4"],["fire4@0.2","star6@0.2","fire5@0.2"],
["nx_darksea2@0.2","nx_darksea4@0.2"],["patient_anx@0.2","doc4@0.2"],["woman_hospbed@0.2","hosp_hall1@0.2","doc5@0.2"],["stream5@0.2"],
["cdl3@0.1","oldman_frame@0.2","snow_night@0.2"],["nx_crywin1@0.2","rain_win4@0.2"],["nw_treenight@0.2","moon7@0.2"],["candle1@0.2"],
["grave3@0.2","sea_tl@0.2"],["shep_man@0.2","sheep_rest@0.2","shep_flock@0.2"],["cl_sunset@0.2","water4@0.2"],["moon_leaf@0.2","moon_tree2@0.2"],
["cross_b@0.2","cave_out2@0.3"],["bibr3@0.2"],["hug_mother@0.2"],["nx_wsleep2@0.3","sitbed@0.2"],["bed_sleep@0.2"],["moon8@0.2"]]
if __name__=='__main__':
    seen={}
    for tag,L in dict(m=M,n=N).items():
        u=[x.split('@')[0] for l in L for x in l]
        miss=[x for x in u if x not in clips]; print(tag,len(L),'lines',len(u),'shots','MISSING',miss)
        urls=[clips.get(x) for x in u]; print('  repeats',[x for x in u if urls.count(clips.get(x))>1])
        seen[tag]=set(urls)
        T=json.load(open(f'{S}/{tag}_tl.json')); assert len(T)==len(L),(len(T),len(L))
        if not miss:
            os.makedirs(f'{S}/w_{tag}',exist_ok=True); json.dump({"hook_cuts":[],"clips":{k:clips[k] for k in sorted(set(u))},"lines":L},open(f'{S}/w_{tag}/shots.json','w'),indent=1)
    print('shared',[k for k,v in clips.items() if v in seen['m']&seen['n']])
