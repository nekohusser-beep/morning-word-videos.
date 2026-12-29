import json,sys
SP=sys.argv[1]
L=json.load(open(SP+'/lib/lib.json'))
for ln in open(SP+'/pout/log.txt'):
    p=ln.strip().split('|')
    if len(p)>=6 and p[2] not in('MISSING','DLFAIL'):
        L.setdefault(p[0],{});
        if p[4]: L[p[0]]['hd']=p[4]
        if p[5]: L[p[0]]['uhd']=p[5]
        L[p[0]]['wh']=p[3]
DROP={'f_mom_daughter_hug3','f_roots_tree','f_burn_paper2','f_brothers_hug','f_gardening','g_chair_river','g_comfort_cemetery','g_man_cemetery_walk','g_man_photo_woman','g_tired_man_frame','g_flowers_headstone','g_headstone_close','g_wipe_headstone','g_woman_mourn'}
M=[['wake5','m_bed_sit1'],['f_wipe_tears','m_cry5'],['sunrise_tl5','m_bible_turn','rays1'],['m_kneel_cross'],['n_walk_street','m_sidewalk'],['f_big_roots','m_bible_read'],['seed1','pot6'],['type_phone3'],['couple_apart','m_couple_table'],['x_crucifix','m_cross_sunset'],['x_cross1'],['praym_b'],['w_church_pray','pray_knees'],['cpl_argue2','din3'],['desert_walkers','desert_aerial','bibr7'],['sun_horizon','m_sun_bright'],['pray_man','f_mom_daughter_hug2'],['text_wom','m_phone_shock'],['bib3','storm4'],['m_beach_walk2','walk_country'],['praym3','w_kneel'],['m_mtn_person'],['cpl_argue3','nw_rubface'],['m_roman_cols','bib2','m_bible_research'],['p_lock_woman','f_letter_senior'],['kneel_pray2','praym_d'],['mirror_look','f_wipe_tears_mirror'],['m_bible_hold','rays2'],['sea_sun2','m_sea_mtn_sr'],['f_burn_paper'],['knees_side','pray_bible'],['f_letter_woman','paperwork_cpl'],['bibr4','sunrise_tl2'],['crucifix','cave_out1','m_rays8'],['f_sisters_kitchen','ppl_hug'],['worship'],['hands_up','m_lake_sunrise','sunrise_clouds_hills'],['coffee_am','walk_sunrise']]
N=[['n_win_sad','moon2'],['g_chair_bedroom','phone_cry'],['star_lake','n_candle_light'],['n_wbed_emot'],['moon_tree2','n_stars3'],['g_rose_cross_headstone','star6'],['p_woman_pray'],['n_phone_bed1'],['g_empty_bedroom','n_hallway'],['cave_out2','g_cemetery_view'],['g_cry_gravestone','w_church_cry2'],['n_candles'],['g_widower_sit','candle5'],['g_tin_photos','nw_write4'],['rain_win3','n_rain_slide'],['g_album_cry'],['g_old_photo_sad','candle6'],['g_man_grief_loss','n_man_alone'],['river_canyon','m_fog_land'],['g_kneel_grave'],['w_church_cry3','pray_church'],['n_window_silh'],['n_bed_lie2','nx_phoneoff'],['n_stars9','sunrise_tl3'],['sunrise_tl4'],['wsleep1','nw_getsleep'],['g_elder_grief','n_elder_frame_cry'],['g_headstone_dolly','g_cemetery_drone','g_rose_bible_tomb'],['g_candle_headstone'],['cross_drone','grave2','m_rays7'],['clouds_gold','m_rays9'],['g_man_mourn','g_widower_wife'],['m_mtn_clouds','m_sea_clouds','sunrise_tl6'],['worship2'],['pray_group','star4','moon7'],['bed_sleep','moon8']]
ln={t:json.load(open(f'{SP}/d/{f}_lines.json')) for t,f in [('m','morning'),('n','night')]}
import re
ID=lambda u:re.search(r'video-files/(\d+)/',u).group(1)
used=set();out={};bad=0
for tag,SPx in dict(m=M,n=N).items():
    src=ln[tag];assert len(src)==len(SPx),(tag,len(src),len(SPx))
    lines=[]
    for l,c in zip(src,SPx):
        miss=[x for x in c if x not in L or 'hd' not in L[x]]
        if miss: print('MISSING',tag,l['i'],miss);bad+=1
        pick=[x for x in c if x in L and 'hd' in L[x] and x not in DROP and ID(L[x]['hd']) not in used]
        for x in pick: used.add(ID(L[x]['hd']))
        if not pick: print('EMPTY',tag,l['i'])
        lines.append(pick)
    out[tag]=lines; print(tag,sum(len(x) for x in lines),'shots')
clips={x:L[x]['hd'] for t in out for l in out[t] for x in l}
low=[(x,u) for x,u in clips.items() if not any(s in u for s in ['1920_','2048_','2560_','3840_','4096_','1080'])]
print('LOW RES?',low)
json.dump(dict(lines=out,clips=clips),open(SP+'/d/shotlines.json','w'),indent=0)
json.dump(L,open(SP+'/lib/lib_all.json','w'))
