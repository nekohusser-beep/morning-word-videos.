"""Shot lists for the Dec 21 2026 pack. No clip twice inside a video, and the two longs share none (checked by URL).
Usage: shots.py  (reads lib/all.json + pr1/pr2 probe logs, writes w_*/shots.json)"""
import json,os,glob
S=os.path.dirname(os.path.abspath(__file__))
clips={n:u for n,u,_ in json.load(open(S+'/lib/all.json'))}
for f in ('pr1','pr2','pr3'):
    p=f'{S}/{f}/strips/log.txt'
    if os.path.exists(p):
        for ln in open(p):
            q=ln.strip().split('|')
            if len(q)>=5 and q[2]!='MISSING': clips[q[0]]=q[4]
M=[
 ["wake5@0.2","phone_cry@0.2"],["nx_phonethrow@0.6"],["door_openclose@0.2"],["nx_sitwin1@0.2","mirror_look@0.2"],
 ["cross_b@0.2","sunrise_tl2@0.2"],["riv1@0.2","fog_mtn@0.2","storm1@0.2","sea_sun2@0.2"],
 ["nx_windowopen@0.3","coffee_light@0.1","window_man1@0.2"],["jail_row@0.2","waves_crash@0.2","ruins_clouds@0.2"],["type_phone1@0.2","phone1@0.2"],
 ["nw_packbox@0.3","couple_apart@0.2","man_leaves_woman@0.2"],["crucifix@0.2","walk_desert@0.2"],["hands_up@0.2"],["mirror_tears@0.2","rays1@0.2"],
 ["pray_bible@0.1"],["kneel_bed@0.2","nx_curtain2@0.4","rain_win1@0.2","sun_horizon@0.2"],
 ["nw_rubface@0.3","bed_man_think@0.2","window_man2@0.2"],["bible_read4@0.2","sunrise_clouds_hills@0.2"],["walk_back1@0.2","clouds_gold@0.2"],
 ["water1@0.2","praym2@0.2","river_rocks@0.2","door_open_man@0.3"],
 ["hosp_wait1@0.2","clock1@0.2"],["nw_babyarms1@0.3","nw_babyfinger@0.3","tuck1@0.2"],["nw_hand2@0.4"],["cave_out1@0.2","hands_up2","cave_out2@0.2"],
 ["bible_open2@0.2","field2@0.2","sunrise_tl4@0.2","porch1@0.2"],["coffee_hold@0.2","walk_country@0.2"],
 ["nw_mirrorw@0.2","mirror_cry@0.2","nx_shortsofa@0.3"],["nw_sparrow1@0.2","nw_bird1@0.3","bird_fly@0.2"],["nw_bird3@0.05","field1@0.2"],
 ["nw_mirrorw2","dirt_sunrise@0.2","bible_read1@0.2"],
 ["nx_cook3@0.2","nw_dish1@0.2","drive1@0.2"],["wheat3@0.2","work_stress@0.2","sun_mtn@0.2"],["mug_faceless@0.2","water2@0.2","fam_hug@0.2","coffee_am@0.2"],
 ["cross1@0.1","sunrise_tl3@0.2"],["cross_drone@0.2","rays2@0.2"],["grave2@0.2","sunrise_tl5@0.2"],["knees_side@0.2","worship2@0.2","bibr1@0.2","rays3@0.2"],
 ["nx_lockdoor@0.35"],["walk_silh@0.2","hug_mother@0.2","sunrise_tl6@0.2","ppl_hug@0.2","nx_hug1@0.4"],["lake_fog@0.2"],["text_wom@0.2"],["sun_tl3@0.2"],
]
N=[
 ["nw_lookclock@0.03"],["nx_phonebed3@0.1"],["sitbed@0.2"],["rlamp@0.2","moon1@0.2"],["star1@0.2","candle1@0.2","moon2@0.2"],
 ["nw_window_night@0.6","nx_pray4@0.2","candle3@0.2"],["nw_desertwalk@0.2","desert_d1@0.2","nw_treenight@0.2"],["fire2@0.2","bread2@0.2","water4@0.2"],["nx_phonebed2@0.2","nx_phoneoff@0.6"],
 ["nx_whse4@0.5","factory_night@0.2","nx_whse3@0.2"],["nx_wsleep2@0.2","star3@0.2"],["candle4@0.2"],["bed_a@0.2","sea_tl@0.2","moon3@0.2"],
 ["bible_church@0.2","bed_man2@0.2"],["pots_photo@0.2","dad_hold@0.2","star4@0.2"],["nw_boysleep1@0.2","dad_embrace@0.2"],["candle5@0.2","moon4@0.2"],
 ["alone_window@0.2","rain_win2@0.2"],["moon5@0.2"],["nx_darksea4@0.2","nw_rise@0.1"],["nw_rise2","hg_hand@0.2"],["nx_darksea2@0.2","nx_prayclose@0.2"],["star_lake@0.2"],
 ["oldman_face@0.2","photo_name"],["pray_group@0.2","candle6@0.2"],["elder_window@0.2"],["woman_hospbed@0.2","porch_night","bed_sleep@0.2"],
 ["clock4@0.2"],["fire4@0.2","hike1@0.2"],["moon6@0.2","bed_b@0.2"],
 ["pray_church@0.2","stone_wall@0.2","cdl1@0.2"],["star_mtn@0.2"],["cdl4@0.2","kneel_pray2@0.2","crosses_n","star6@0.2"],
 ["cdl2@0.2"],["moon7@0.2","rain_win3@0.2","bed_c@0.2","fire5@0.2"],["moon8@0.2"],["snowdrive_n"],["bib1@0.2","waves1@0.2"],["snow_night@0.2"],
]
alt={"hands_up2":"bibr3@0.2","nw_mirrorw2":"elder_hands_walk@0.2","nw_rise2":"boy_hug_dad@0.2","photo_name":"elder_frame@0.2","porch_night":"hosp_hall1@0.2","crosses_n":"cl_move@0.2","snowdrive_n":"cl_sunset@0.2"}
fix=lambda L:[[alt.get(x,x) for x in l] for l in L]
A=[["coffee_am2@0.2","nx_cook1@0.2"],["phone4@0.2","type_phone4@0.2"],["sunrise_tl2@0.4","pray_bible@0.3"],["bible_open2@0.4","nw_write1@0.2"],["praym2@0.4","coffee_light@0.4"],["nw_write5@0.2","sun_horizon@0.4"]]
B=[["cal_wall@0.2","cal_mark@0.2"],["bed_man_think@0.4","nw_rubface@0.5"],["window_man1@0.4"],["sunrise_clouds_hills@0.4","rays1@0.4"],["sun_mtn@0.4"],["bibr1@0.4","nw_write1@0.5","coffee_hold@0.4"],["kneel_bed@0.4"],["sunrise_tl5@0.4"]]
H=lambda L,ix:[L[i] for i in ix]
if __name__=='__main__':
    seen={}
    for tag,L in dict(m=fix(M),n=fix(N),a=A,b=B).items():
        u=[x.split('@')[0] for l in L for x in l]
        miss=[x for x in u if x not in clips]; print(tag,len(L),'lines',len(u),'shots','MISSING' if miss else '',miss)
        urls=[clips.get(x) for x in u]; d=[x for x in u if urls.count(clips.get(x))>1]; print('  repeats',d)
        if tag in 'mn': seen[tag]=set(urls)
        T=json.load(open(f'{S}/{tag}_tl.json')); assert len(T)==len(L),(len(T),len(L))
        if not miss:
            os.makedirs(f'{S}/w_{tag}',exist_ok=True); json.dump({"hook_cuts":[],"clips":{k:clips[k] for k in sorted(set(u))},"lines":L},open(f'{S}/w_{tag}/shots.json','w'),indent=1)
    print('shared by both longs',[k for k,v in clips.items() if v in seen['m']&seen['n']])
