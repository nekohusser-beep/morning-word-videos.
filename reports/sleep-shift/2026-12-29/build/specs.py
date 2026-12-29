import json
exec(open('mkshots.py').read())
LA=json.load(open('lines_all.json'))
def get(ref):
    t,i=ref[0],int(ref[1:]); return dict(LA[t][i])
SCR={'x00':"OUT OF CONTROL?",'x01':"FULL PRAYER ON OUR CHANNEL",'x02':"WORRIED ABOUT TOMORROW?",'x03':"I LET GO",
     'x04':"FEEL ALONE TONIGHT?",'x05':"FULL PRAYER ON OUR CHANNEL",'x06':"AWAKE AT 3 AM?",'x07':"YOU NEVER LEFT"}
SH={'sa':['x00','m02','m26','m28','m29','x03','x01'],
'sb':['x02','m15','m16','m17','m33','m35','x01'],
'sc':['x04','n01','n02','n03','n26','n27','n28','x07','x05'],
'sd':['x06','n23','n24','n25','n11','n12','n32','x05']}
for tag,refs in SH.items():
    out=[]
    for k,r in enumerate(refs):
        l=get(r); l['i']=k; l['sec']=k
        if r in SCR: l['screen']=SCR[r]
        out.append(l)
    json.dump(out,open(f'L_{tag}.json','w'),indent=1,ensure_ascii=False)
for tag in 'mna': json.dump(LA[tag],open(f'L_{tag}.json','w'),indent=1,ensure_ascii=False)
M=[['m_anxious','w_phone_stress','m_bed_sit1'],['bed_man_think','nw_rubface'],['m_lake_sunrise','mist_lake'],['lake_fog','m_mtn_clouds'],
['sunrise_tl2','coffee_am'],['m_coffee_top'],['alone_window','m_tea_window'],['clock4','sandtimer1'],['bible_read1','m_bible_turn'],['nx_prayclose','praym_d'],
['cpl_argue1','man_text1'],['m_couple_table'],['bibr1','m_rays1'],['w_church_pray','hands_up'],['cal_wall','m_write_nb'],['m_coffee_man'],
['m_bible_read','sunrise_tl3'],['w_kneel','kneel_pray2'],['d22_doc4','m_hosp_area'],['elder_hands_walk'],['bib2','m_mtn_sunrise'],['p_woman_pray','m_kneel_cross'],
['m_write_paper','p_map_hold'],['p_crossroads'],['walk_country','p_compass1'],['nx_pray4','pray_bible'],['s_boat_rough','s_waves_storm'],['s_storm_clouds_sea','sea_sun2'],
['m_sea_clouds','m_wave_rock1'],['crucifix','cross_drone','cave_out1'],['m_cross_sunset','m_rays9'],['knees_side'],['kneel_bed'],['m_beach_walk2','sun_horizon'],
['m_bible_hold','bible_open2'],['sunrise_tl4','clouds_gold'],['m_crosswalk','sun_tl3']]
N=[['n_bed_lie2','n_phone_bed1','n_bed_his'],['n_win_sad','n_window_silh'],['star_lake','moon3'],['n_candles'],['n_stars3','moon_tree2'],['candle4'],
['dine_alone','g_empty_bedroom'],['p_house_isolated'],['bed_sleep','moon7'],['p_woman_pray','candle5'],['n_walk_street','n_city_ny'],['n_man_alone'],
['bibr3','n_candle_light'],['kneel_pray2','candle3'],['couple_apart','n_elder_sad'],['d22_elder_window'],['dad_hold','boy_hug_dad'],['nx_prayclose'],
['w_church_cry2','n_chair_sad'],['m_cry6'],['rain_win1','n_rain_slide'],['w_church_pray','d22_cdl2'],['n_clock5','nx_phonebed3'],['n_stars9'],
['moon8','star_mtn'],['pray_church'],['walk_silh','m_roman_cols'],['crucifix','cross_b'],['cross_a','cave_out2','m_rays7'],['sunrise_tl4','sunrise_tl3'],
['nx_pray4'],['knees_side','n_win_beside'],['lake_fog','riv4'],['wsleep1','nw_boysleep1'],['sun_tl3','dirt_sunrise'],['star1','star4']]
SA=[['w_anxious','sitbed'],['m_lake_sunrise','mist_lake'],['s_waves_storm','s_storm_clouds_sea'],['m_sea_clouds','s_trees_sway2'],['rays3','m_rays7'],['pray_bible','hands_up'],['m_mtn_sunrise','m_sr_tl4']]
SB=[['nw_rubface','man_time'],['m_tea_window'],['m_bible_read','bible_open2'],['praym_d','w_church_pray'],['m_beach_walk2','m_mtn_person'],['m_fog_rural','sun_mtn'],['m_sea_mtn_sr','dirt_sunrise']]
SC=[['n_bed_lie2'],['n_win_sad','n_win_beside'],['star_lake','moon3'],['n_candles'],['rays3'],['moon7','m_rays7'],['sun_mtn','dirt_sunrise'],['knees_side','kneel_bed'],['star_mtn','star4']]
SD=[['n_clock5','nx_phonebed3'],['n_stars3'],['moon8','star1'],['pray_church','n_candles'],['n_bed_his'],['m_bible_read','d22_cdl2'],['mist_lake','d22_riv1'],['m_sea_mtn_sr','star_mtn']]
A=[['f_wipe_tears','w_anxious'],['d22_elder_window','sitbed'],['f_burn_paper','g_tin_photos'],['bible_open2','m_bible_read'],['rays3','m_lake_sunrise'],['m_mtn_person','m_beach_walk2'],['pray_bible','hands_up'],['m_sr_tl4','sun_mtn']]
for tag,S,uhd,hc in [('m',M,0,[3,7]),('n',N,0,[3,6]),('sa',SA,1,[3]),('sb',SB,1,[3]),('sc',SC,1,[1]),('sd',SD,1,[3]),('a',A,1,[3])]:
    n=len(json.load(open(f'L_{tag}.json')))
    assert n==len(S),(tag,n,len(S))
    d=make(S,bool(uhd));d['hook_cuts']=hc;json.dump(d,open(f'shots_{tag}.json','w'),indent=1);print(tag,len(S),'ok')
