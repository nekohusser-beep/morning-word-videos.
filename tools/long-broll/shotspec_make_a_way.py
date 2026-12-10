import json, glob
clips = {}
for f in glob.glob('probe/p*/strips/log.txt'):
    for ln in open(f):
        p = ln.strip().split('|')
        if len(p) >= 5 and p[2] != 'MISSING': clips[p[0]] = p[4]
L = [
 ["man_time@0.03","door_lock_key@0.3","calc1@0.3","hosp_doors@0.2","rain_win1@0.3","phone_cry@0.1","desert_road5@0.5"],  # 0 hook
 ["mancount@0.1"],                       # 1 bill
 ["door_openclose@0.05"],                # 2 door closed
 ["woman_hospbed@0.1"],                  # 3 sick
 ["phone_cry@0.5"],                      # 4 stopped calling
 ["desert_road2@0.1","rays3@0.15"],      # 5 God builds roads
 ["sunrise_tl4@0.25","river_canyon@0.1"],# 6 Isaiah 43:19
 ["walk_country@0.1","desert_road4@0.3"],# 7 walls one at a time
 ["bible_point@0.1","desert_walkers@0.05","desert_drone_walk@0.1","desert_person@0.3","desert_dune_man@0.05"], # 8 exile
 ["rays1@0.1","waves_crash@0.3","waves1@0.1","desert_couple@0.1"],  # 9 Red Sea
 ["clouds_sun@0.1","bible_read1@0.1","walk_fog@0.1","waves1@0.6","desert_aerial@0.05","stream5@0.1"], # 10
 ["door_lock_woman@0.1","walk_silh@0.1","sunrise_tl2@0.05"],  # 11
 ["type_phone1@0.1","type_phone3@0.1","type_phone5@0.1"],     # 12 comments
 ["calc2@0.1","man_paperwork@0.2","man_time@0.08"],               # 13 money wall
 ["rays2@0.1","clouds_gold@0.1","sunrise_tl5@0.2"],           # 14 Phil 4:19
 ["candle1@0.1"],                                              # 15 pray with me
 ["pray_man@0.1","calc1@0.6","countmoney@0.2","candle3@0.2","rays3@0.6","sunrise_tl6@0.3"], # 16 prayer money
 ["type_phone4@0.1"],                                          # 17 supplied
 ["office_empty@0.1","fired_pack@0.1","window_man1@0.1"],   # 18 shut door
 ["bible_point@0.6","door_open_man@0.05","rays1@0.6","walk_country@0.6"], # 19 Rev 3:8
 ["pray_man@0.55","door_openclose@0.5","candle4@0.2","sunrise_tl3@0.3"],  # 20 prayer door
 ["type_phone3@0.6","walk_silh@0.6"],                          # 21 type amen
 ["hosp_hall1@0.35","hosp_wait_area@0.1","hosp_wait1@0.2","couple_closeup@0.2"], # 22 sick
 ["rays2@0.6","woman_hospbed@0.55"],                           # 23 Ps 46:1
 ["patient_anx@0.1"],                                          # 24 1 Pet 5:7
 ["couple_hands1@0.1","hosp_doors@0.6","woman_hospbed@0.3","candle5@0.2","elder_hands_walk@0.05","rays3@0.35"], # 25 prayer sick
 ["type_phone5@0.6"],                                          # 26 type name
 ["couple_apart@0.05","window_man2@0.6","candle6@0.2","man_leaves_woman@0.3"], # 27 broken bond
 ["bible_read1@0.6","couple_apart@0.6","lake_fog@0.1"],        # 28 Rom 12:18
 ["pray_man@0.3","type_phone1@0.6","hug_mother@0.1","hug_boy_dad@0.3"],   # 29 prayer relationship
 ["lake_fog@0.5","clouds_gold@0.5"],                           # 30 breath
 ["clock1@0.1","rain_win2@0.1","window_man2@0.1"],             # 31 waiting
 ["eagle2@0.1","bird_fly@0.1","walk_country@0.35"],            # 32 Isa 40:31
 ["bible_point@0.35","candle4@0.6"],                           # 33 Phil 4:6
 ["clock4@0.1","rain_win4@0.1","bed_man_think@0.2","sunrise_tl6@0.6"],   # 34 prayer waiting
 ["rain_win3@0.1","clouds_sun@0.6"],                           # 35 forgot?
 ["walk_fog@0.6","bed_man2@0.45","desert_aerial@0.6"],         # 36 sin wall
 ["cross1@0.05","walk_silh@0.3","cross1@0.55","sunrise_tl2@0.4"], # 37 John 14:6
 ["candle3@0.6","rays1@0.35","sunrise_clouds_hills@0.1"],      # 38 come to Him
 ["river_men@0.1","stream_cross@0.1","river_rocks@0.1","fire4@0.1","fire2@0.3"], # 39 through waters/fire
 ["type_phone4@0.6","walk_back1@0.2"],                         # 40 subscribe
 ["sunrise_tl3@0.65"],                                         # 41 receive blessing
 ["clouds_gold@0.2","sun_horizon@0.4"],                        # 42 blessing
 ["desert_road2@0.6"],                                         # 43 go in peace
]
need = {x.split('@')[0] for l in L for x in l}
miss = need - set(clips); assert not miss, miss
json.dump({"clips": {k: clips[k] for k in sorted(need)}, "lines": L,
           "hook_cuts": [2, 3, 5, 8, 11, 13],
           "hook_heads": [[3, "HOW IT LOOKS"], [8, "FROM WHERE YOU STAND"], [13, "RIGHT NOW"]]},
          open('vo/shots.json', 'w'), indent=1)
print(len(L), sum(len(l) for l in L), "shots,", len(need), "clips")
