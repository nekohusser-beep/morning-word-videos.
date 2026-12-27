import json,sys
sys.path.insert(0,'.')
exec(open('mkshots.py').read().split('def make')[0])
exec('def make'+open('mkshots.py').read().split('def make')[1])
M=[['wake5','m_anxious','bed_man_think'],['m_phone_shock','w_phone_stress'],['m_lake_sunrise','mist_lake'],['sunrise_tl2','m_rays1'],
['m_bible_turn','coffee_am'],['m_tea_window'],['p_door_wood','p_crossroads'],['p_hike_morning'],['p_road_forest_dr','m_fog_rural'],['praym2','pray_bible'],
['d22_jail_row','d22_jail_sleep'],['desert_walkers'],['desert_dawn','desert_aerial'],['kneel_bed','nx_pray4'],
['clock1','sandtimer1','alone_window'],['man_time'],['eagle2','m_mtn_drone'],['praym_d','m_sr_tl4'],
['mirror_tears','nw_rubface'],['m_write_nb'],['bibr4','m_rays8'],['nx_prayclose','m_kneel_cross'],
['hosp_wait1','g_man_grief_loss'],['m_bed_sit2'],['bible_open2','stream5'],['w_church_pray','hands_up'],
['walk_sunrise'],['crucifix'],['cross_drone','m_cross_sunset'],['cave_out1','m_rays9'],['m_sea_clouds','clouds_gold'],
['pray_knees'],['w_kneel','kneel_pray2'],['m_beach_walk2','sun_horizon'],['m_mtn_sunrise','sunrise_clouds_hills'],['worship','m_bible_hold'],
['sunrise_tl3','m_sun_bright'],['m_street_walk2','m_crosswalk']]
N=[['n_bed_lie2','n_bed_his','n_phone_bed1'],['n_clock5','n_win_sad'],['wheat3','field1','farmer'],['field2','seed1'],
['candle4'],['n_stars3'],['clock4','sandtimer2','n_clock1'],['cal_wall'],['star_lake','moon3'],['praym3','n_candles'],
['calc2','cash1','d22_man_paperwork'],['countmoney'],['bread2','sea_sun2'],['kneel_pray2','candle5'],
['g_widower_sit','n_dining_alone','g_chair_bedroom'],['n_elder_frame_cry'],['g_old_photo_sad','w_bed_tear'],['n_chair_sad','candle1'],
['d22_tired_office','nx_shortsofa'],['n_win_beside'],['m_mtn_clouds2','m_wave_rock1'],['wsleep1','n_bed_his2'],
['candle6','fire5'],['d22_fire4'],['riv4','river_rocks'],['p_woman_pray','w_church_cry2'],
['walk_silh','cross_a'],['cross_b','cave_out2'],['sunrise_tl4','m_rays7'],['nw_rise','p_bird_free'],
['praym_b'],['pray_church','moon7'],['sun_tl3','lake_fog'],['nw_boysleep1','bed_sleep'],['sunrise_tl5','dirt_sunrise'],['sun_tl5','m_sunrise_v']]
SA=[['w_anxious','bed_man_think'],['nw_rubface','type_phone1'],['m_lake_sunrise','mist_lake'],['m_rays7'],['m_mtn_sunrise','m_sr_tl4'],['pray_bible','hands_up'],['m_street_walk2','m_beach_walk2']]
SB=[['nw_rubface','mirror_tears'],['walk_sunrise'],['m_fog_land'],['m_sea_mtn_sr','sun_mtn'],['kneel_bed','nx_pray4'],['m_mtn_person','m_rays7']]
SC=[['n_bed_lie2','n_bed_his'],['n_clock5','n_win_sad'],['m_fog_rural','sun_mtn'],['star_lake'],['moon3','star4'],['n_candles','wsleep1'],['moon7','n_stars3']]
SD=[['n_elder_frame_cry','g_elder_grief'],['g_album_cry','n_chair_sad'],['n_dining_alone'],['g_tin_photos','moon8'],['m_cry2','nx_pray4'],['star_mtn','m_sr_tl4'],['n_win_beside','star1']]
SY=[['n_bed_lie2','n_bed_his'],['n_clock5','n_win_sad'],['m_fog_rural','sun_mtn','star_lake'],['m_rays7','m_lake_sunrise'],
['n_clock5@0.6' if False else 'nx_phonebed3','n_hallway'],['n_rain_slide'],['moon3','star4'],['praym_a','n_candles'],
['nw_boysleep1','n_win_beside'],['m_mtn_sunrise'],['m_sea_clouds','stream5'],['wsleep1','pray_knees'],
['kneel_bed'],['pray_church','moon7'],['mist_lake','m_mtn_person'],['star1','n_stars3'],['walk_sunrise','m_sr_tl4'],['star_mtn','rays3']]
for tag,S,uhd,hc in [('m',M,0,[3,7]),('n',N,0,[3,6]),('sa',SA,1,[3]),('sb',SB,1,[3]),('sc',SC,1,[3]),('sd',SD,1,[3]),('sy',SY,1,[3])]:
    d=make(S,bool(uhd));d['hook_cuts']=hc;json.dump(d,open(f'shots_{tag}.json','w'),indent=1);print(tag,len(S),'ok')
