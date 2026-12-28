import json
exec(open('mkshots.py').read())
LA=json.load(open('lines_all.json'))
def get(ref):
    t,i=ref[0],int(ref[1:]); return dict(LA[t][i])
SCR={'x00':"TIRED OF BEING STRONG?",'x01':"FULL PRAYER ON OUR CHANNEL",'x02':"DOING THE MATH AGAIN?",'x03':"SAME PRAYER ALL YEAR?",'x04':"FULL PRAYER ON OUR CHANNEL",'x05':"GOD STOPPED LISTENING?",'x07':"FULL PRAYER ON OUR CHANNEL",'x09':"HE HEARD YOU",'x10':"KEEP ASKING"}
SH={'sa':['x03','m01','m02','m03','x10','m16','m34','x04'],
'sb':['x05','x09','m11','m12','m13','x04'],
'sc':['x00','n01','n02','n03','n31','n33','x01'],
'sd':['x02','n11','n12','n15','n16','n13','x07'],
'sy':['x00','n01','n02','n03','n05','n07','n08','n09','n11','n12','n15','n16','n19','n20','n21','n23','n24','n25','n31','n32','n33','n34','x07']}
for tag,refs in SH.items():
    out=[]
    for k,r in enumerate(refs):
        l=get(r); l['i']=k; l['sec']=k
        if r in SCR: l['screen']=SCR[r]
        out.append(l)
    json.dump(out,open(f'L_{tag}.json','w'),indent=1,ensure_ascii=False)
for tag in 'mn': json.dump(LA[tag],open(f'L_{tag}.json','w'),indent=1,ensure_ascii=False)
M=[['m_bed_sit1','m_anxious','bed_man_think'],['alone_window','m_tea_window'],['m_fog_land','m_mtn_clouds'],['bible_read1','m_bible_turn'],
['sunrise_tl2','coffee_am'],['m_coffee_top'],['nx_prayclose','m_cry5'],['m_write_nb'],['m_lake_sunrise','m_rays1'],['praym_d','pray_bible'],
['m_phone_black','window_man1'],['m_sea_clouds'],['bibr1','m_bible_read'],['w_church_pray','hands_up'],['door_wood','door_open_man'],['walk_country'],
['bib2','m_rays8'],['w_kneel','kneel_pray2'],['n_photos_vint','m_book_open'],['m_write_paper'],['m_mtn_sunrise','sun_mtn'],['p_woman_pray','m_kneel_cross'],
['clock1','sandtimer1'],['cal_wall'],['wheat3','seed1','farmer'],['nx_pray4','praym2'],['m_roman_cols','walk_fog'],['crucifix','cross_drone'],
['cross_a','cave_out1'],['m_cross_sunset','m_rays9'],['pray_knees'],['kneel_bed'],['m_beach_walk2','sun_horizon'],['m_bible_hold','bible_open2'],
['worship','m_sun_bright'],['sunrise_tl3','clouds_gold'],['m_street_walk2','m_crosswalk']]
N=[['n_bed_lie2','n_bed_his','n_phone_bed1'],['n_win_sad','n_window_silh'],['star_lake','moon3'],['n_candles'],['n_stars3','moon_tree2'],['candle4'],
['d22_hug_mother','d22_fam_hug'],['desert_walkers','desert_aerial'],['desert_mtn','desert_d1'],['p_woman_pray','candle5'],['calc2','cash1','d22_man_paperwork'],['countmoney'],
['bread2','bib3'],['kneel_pray2','candle3'],['d22_tired_office','work_stress'],['office_empty'],['nw_getsleep','wsleep1'],['n_bed_his2'],
['d22_woman_hospbed','d22_hosp_hall1'],['p_mom_son_sleep'],['moon7','n_stars9'],['nw_boysleep1','nw_window_night'],['n_chair_sad','m_cry6'],['n_win_beside'],
['rain_win1','n_rain_slide'],['w_church_cry2','nx_prayclose'],['walk_silh','cross_b'],['crucifix','cave_out2'],['cross_a','m_rays7'],['sunrise_tl4','nw_rise'],
['pray_church'],['nx_pray4','n_candle_light'],['lake_fog','riv4'],['bed_sleep','moon8'],['sun_tl3','dirt_sunrise'],['star_mtn','m_sunrise_v']]
SA=[['w_anxious','bed_man_think'],['m_tea_window','sitbed'],['m_fog_land','mist_lake'],['m_bible_read'],['hallway','praym_d'],['bible_open2','m_rays7'],['pray_bible','hands_up'],['m_mtn_sunrise','m_sr_tl4']]
SB=[['nw_rubface','man_text_bed'],['type_phone1','m_tea_window'],['m_sea_clouds'],['bible_open2','m_lake_sunrise'],['praym_d','w_church_pray'],['m_mtn_person','m_rays7']]
SC=[['n_bed_lie2','n_bed_his'],['n_win_sad','n_win_beside'],['star_lake','moon3'],['n_candles'],['nx_pray4','knees_side'],['wsleep1','moon7'],['star_mtn','star4']]
SD=[['d22_man_paperwork','nx_phonebed3'],['n_clock5'],['bread4','stream5'],['man_time'],['p_mom_son_sleep','wsleep1'],['pray_church','n_candles'],['star1','n_stars3']]
SY=[['n_bed_lie2','n_bed_his'],['n_win_sad','n_win_beside'],['star_lake','moon3'],['n_candles'],['stream5'],['d22_sheep_rest','shep_man'],['m_fog_rural','sun_mtn'],['nx_pray4'],
['d22_man_paperwork'],['bread4','m_lake_sunrise'],['man_time'],['wsleep1','nw_boysleep1'],['p_mom_son_sleep'],['moon7','star4'],['knees_side'],['n_chair_sad'],
['n_rain_slide'],['w_church_pray'],['kneel_bed'],['mist_lake','m_mtn_person'],['s_misty_boat','n_stars3'],['m_sr_tl4','rays3'],['star_mtn','star1']]
for tag,S,uhd,hc in [('m',M,0,[3,7]),('n',N,0,[3,6]),('sa',SA,1,[3]),('sb',SB,1,[3]),('sc',SC,1,[3]),('sd',SD,1,[3]),('sy',SY,1,[3])]:
    n=len(json.load(open(f'L_{tag}.json')))
    assert n==len(S),(tag,n,len(S))
    d=make(S,bool(uhd));d['hook_cuts']=hc;json.dump(d,open(f'shots_{tag}.json','w'),indent=1);print(tag,len(S),'ok')
