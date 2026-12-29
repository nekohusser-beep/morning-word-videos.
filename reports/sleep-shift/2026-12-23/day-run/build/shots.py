import json,re
L=json.load(open('/tmp/d/lib.json'));P=json.load(open('/tmp/d/pool22.json'))
BAN22={'d22_darkroom','d22_star6','d22_snow_night','d22_moon2','d22_moon6','d22_nw_window_night','d22_cdl3'}
for k,v in P.items():
    if k not in BAN22: L[k]=v
clips={k:v['url'] for k,v in L.items()}
M=[['m_bench', 'm_bed_sit2'], ['m_anxious', 'm_bed_sit1'], ['m_rays1', 'm_sun_bright'], ['m_bible_read', 'm_book_open', 'm_rays7', 'm_mtn_sunrise'], ['w_church_pray', 'w_kneel'], ['m_sea_clouds', 'm_coffee_top', 'm_write_nb', 'm_tea_window'], ['m_bible_turn', 'm_roman_cols', 'm_bible_go'], ['m_lake_sunrise', 'd22_coffee_am2'], ['m_write_paper', 'm_coffee_work'], ['m_phone_shock', 'w_phone_stress', 'm_hosp_area', 'd22_calc1'], ['m_wave_rock1', 'm_wave_rock3', 'm_wave_rock4', 'waves1'], ['ltg4', 'd22_nx_darksea4'], ['d22_nw_hand2', 'm_sea_mtn_sr'], ['d22_mug_faceless', 'm_coffee_suit'], ['m_kneel_cross', 'm_mtn_clouds', 'm_rays8'], ['m_phone_black', 'm_cry7', 'd22_man_text3'], ['m_roman_cols', 'd22_hosp_hall1', 'm_mtn_clouds2', 'w_church_cry3'], ['m_beach_walk1', 'd22_field1'], ['w_church_cry2', 'm_rays9', 'd22_riv1'], ['m_hosp_cry', 'm_couple_table', 'm_cry6'], ['m_cry2', 'm_cry5', 'd22_nx_crywin1', 'w_bed_tear'], ['d22_patient_anx', 'm_fog_land', 'd22_alone_window'], ['m_fog_sunrise', 'm_rays7'], ['w_kneel', 'd22_hug_mother', 'm_mtn_drone'], ['m_sidewalk', 'm_street_walk2'], ['m_blind4', 'm_crosswalk', 'm_blind3'], ['m_blind1'], ['m_blind3', 'd22_fam_hug'], ['m_bible_research', 'm_coffee_suit'], ['m_tea_window', 'm_coffee_man', 'm_sun_bright'], ['m_fog_rural', 'm_drive_desert', 'd22_desert_road2'], ['m_lighthouse_sr', 'm_lighthouse_arc'], ['m_lighthouse_fog', 'm_lighthouse_shore'], ['m_mtn_person', 'm_mtn_rocks'], ['m_drive1', 'm_drive2', 'm_sun_bright'], ['m_cross_sunset', 'd22_shep_flock'], ['x_crucifix', 'd22_field2', 'm_sunrise_v'], ['m_sr_tl2', 'd22_riv3'], ['m_bible_hold', 'm_beach_silh'], ['m_beach_walk2', 'd22_run1'], ['m_beach_walk5', 'd22_sheep_rest'], ['m_drive3', 'm_drive4', 'm_crosswalk', 'd22_run4'], ['m_sr_tl4', 'd22_run5']]
N=[['n_hallway'], ['n_dining_alone'], ['n_bed_lie2'], ['n_candle_light'], ['n_stars9'], ['n_window_silh', 'n_win_sad', 'n_photo_child'], ['nw_sparrow1'], ['n_pigeon_roof', 'nw_bird3'], ['n_phone_bed3', 'n_candles'], ['n_wbed_emot', 'n_elder_frame_cry', 'n_photo_child'], ['din1'], ['n_elder_sad'], ['n_clock5'], ['n_chair_sad', 'n_photos_vint', 'd22_rain_win2'], ['n_phone_bed1', 'n_phone_bed5', 'd22_text_wom'], ['d22_jail_row', 'd22_jail_sleep'], ['d22_nx_lockdoor'], ['n_win_beside', 'd22_bed_e', 'n_clock1'], ['din4', 'd22_door_lock_woman'], ['d22_nw_dadcarry1'], ['m_father_hold'], ['d22_nx_sitwin1'], ['n_rain_slide', 'd22_elder_window'], ['drive5'], ['n_city_ny', 'n_london_night'], ['n_stars3', 'd22_fire4'], ['curt2'], ['m_bed_sit1', 'd22_bed_e'], ['n_party2', 'n_man_alone'], ['n_alley_walk', 'n_walk_street', 'nw_hosp_hall'], ['m_bed_sit2'], ['w_anxious', 'm_cry6'], ['x_cross1', 'm_sea_mtn_sr'], ['d22_sunrise_tl5', 'm_lighthouse_arc'], ['m_lighthouse_shore'], ['d22_signal_wom', 'd22_riv3', 'm_mtn_sunrise'], ['waves1', 'd22_nx_darksea4'], ['n_bed_his2'], ['n_bed_his'], ['n_candles'], ['d22_cdl2']]
import sys
ln={t:json.load(open(f'/tmp/d/{f}_lines.json')) for t,f in [('m','morning'),('n','night')]}
used=set();out={}
for tag,SP in dict(m=M,n=N).items():
    src=ln[tag];assert len(src)==len(SP),(tag,len(src),len(SP))
    lines=[]
    for l,c in zip(src,SP):
        n=max(1,min(3,round(len(l['text'].split())/(13 if tag=='m' else 15))))
        pick=[x for x in c if x in clips and clips[x] not in used][:n]
        for x in pick: used.add(clips[x])
        bad=[x for x in c if x not in clips]
        if bad: print('NOT IN LIB',bad)
        if not pick: print('EMPTY',tag,l['i'])
        lines.append(pick)
    out[tag]=lines
    short=[(l['i'],len(x)) for l,x in zip(src,lines) if len(x)<max(1,min(3,round(len(l['text'].split())/(13 if tag=='m' else 15))))]
    print(tag,sum(len(x) for x in lines),'shots; short:',short)
json.dump(dict(lines=out,clips=clips),open('/tmp/d/shotlines.json','w'),indent=0)
