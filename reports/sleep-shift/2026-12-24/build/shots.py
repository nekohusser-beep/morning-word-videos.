import json,re
V=json.load(open('vetted.json'))
for ln in open('probe_out/log.txt'):
    p=ln.strip().split('|')
    if p[2] not in('MISSING','DLFAIL') and p[4]: V[p[0]]=p[4]
DROP={'p_tuck_sick_girl','p_door_check_night','p_door_open','p_worried_phone','p_sheep_close','p_couple_pack'}
M=[['p_man_window3','wake1'],['p_crossroads','p_mtn_road5'],['sunrise_tl2','bible_open2','rays2'],['praym_a','pray_man'],['p_road_forest_dr','walk_country','dirt_sunrise'],['bib1','sunrise_tl3','rays3'],['p_hike_morning','walk_sunrise'],['type_phone1','phone1'],['p_box_carry','p_interview2','p_boxes_window'],['bibr1','sun_mtn'],['p_man_up','p_boy_dad_park'],['praym2','pray_man2'],['pray_knees','kneel_bed','praym3'],['man_time','sandtimer1','nw_lookclock'],['nw_bird1'],['desert_drone_walk'],['sandtimer2','praym_d','sunrise_tl4'],['man_paperwork','couple_apart','walk_back1'],['walk_desert','p_father_arms','dad_embrace','boy_run_dad'],['hug_boy_dad','p_hug_people2'],['nx_pray4','rays1'],['p_roadside_stand','walk_fog'],['p_man_window2','window_man1'],['sun_horizon','desert_dawn'],['walk_silh','p_forest_trail'],['nx_prayclose','door_open_man'],['fog_mtn','lake_fog'],['candle3'],['candle4','p_map_hold'],['p_compass1','bible_read1'],['shep_man'],['p_shep_drone','p_sheep_walk'],['cross_b','grave2'],['cross_drone','sunrise_clouds_hills'],['hike1','sea_sun2'],['worship'],['hands_up','pray_bible','sunrise_tl6'],['coffee_am','sun_tl3']]
N=[['p_lock_key','p_boy_sleep'],['moon1'],['star_mtn'],['p_house_isolated'],['nw_window_night','p_mom_son_sleep','moon4'],['moon3'],['star_lake'],['nx_phonebed2'],['p_lock_woman','p_keys_hand'],['porch1','stone_wall'],['door_openclose'],['pray_church'],['wwin1','candle5','nw_treenight'],['nw_boysleep1','tuck1'],['nw_babyarms1'],['nw_babyfinger'],['wsleep1','nw_getsleep'],['p_drive_night2','p_bed_text'],['drive1','drive4'],['door_open2'],['drive3','nx_phonebed3'],['moon5'],['p_sick_brother'],['rain_win1'],['woman_hospbed'],['elder_hands_walk','hosp_wait1','oldman_face'],['nx_shortsofa'],['p_bird_free','eagle2'],['nw_bird2'],['nx_wsleep2','candle6'],['door_wood','p_door_wood'],['p_shep_plaid','livestock','fire5'],['cross_c','grave3'],['p_shep_dogs'],['star4','nw_rise'],['worship2'],['pray_group','candle1','star1'],['bed_sleep'],['moon7']]
ln={t:json.load(open(f'{f}_lines.json')) for t,f in [('m','morning'),('n','night')]}
used=set();out={}
for tag,SP in dict(m=M,n=N).items():
    src=ln[tag];assert len(src)==len(SP),(tag,len(src),len(SP))
    lines=[]
    for l,c in zip(src,SP):
        n=max(1,min(3,round(len(l['text'].split())/(13 if tag=='m' else 15))))
        bad=[x for x in c if x not in V]
        if bad: print('NOT IN LIB',tag,l['i'],bad)
        pick=[x for x in c if x in V and x not in DROP and V[x] not in used][:n]
        for x in pick: used.add(V[x])
        if not pick: print('EMPTY',tag,l['i'])
        lines.append(pick)
    out[tag]=lines
    print(tag,sum(len(x) for x in lines),'shots')
clips={x:V[x] for t in out for l in out[t] for x in l}
json.dump(dict(lines=out,clips=clips),open('shotlines.json','w'),indent=0)
