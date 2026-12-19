#!/usr/bin/env python3
"""Shots for 'Hard to Say Thank You This Morning?' (Psalm 100:4). Every clip used once (checked by URL).
Usage: shotspec_thankyou_ps1004.py library.json probe_log.txt out.json"""
import json, sys
clips = json.load(open(sys.argv[1]))
for ln in open(sys.argv[2]):
    p = ln.strip().split("|")
    if len(p) >= 5 and p[2] != "MISSING": clips[p[0]] = p[4]
L = [
 ["wake1@0.2", "coffee_light@0.1", "rain_win1@0.2"],                 # 0 hook
 ["man_paperwork@0.2"], ["patient_anx@0.2"], ["text_wom@0.2", "tired_office@0.3"],   # 1-3
 ["sunrise_tl2@0.1", "hands_up@0.2", "rays1@0.2"],                   # 4 say it anyway
 ["door_wood@0.1", "door_open_man@0.2", "worship2@0.3"],             # 5 Ps 100:4 gates
 ["walk_sunrise@0.1", "bibr1@0.2", "coffee_hold@0.1", "sun_mtn@0.2"],# 6
 ["moon1@0.2", "candle1@0.3"],                                       # 7 worst night
 ["tear_bread@0.1", "candle5@0.3", "bread4@0.2", "cdl1@0.2", "table_eat@0.3"],  # 8 1 Cor 11
 ["moon3@0.2", "hg_turn@0.3", "cross_a@0.2"],                        # 9 same night
 ["jail_row@0.1"],                                                   # 10 stocks
 ["moon5@0.3", "star1@0.2", "candle6@0.4"],                          # 11 Acts 16:25
 ["pray_group@0.3", "window_man1@0.2"],                              # 12 they heard
 ["door_open2@0.2", "walk_back1@0.3"],                               # 13 a door
 ["type_phone1@0.2", "type_phone3@0.3", "phone1@0.2"],               # 14 comments
 ["wake5@0.2", "wsleep1@0.4"], ["bed_sleep@0.3", "sunrise_tl3@0.2"], # 15-16 woke up, Ps 3:5
 ["bed_a@0.2", "sitbed@0.2", "rlamp@0.3"],                           # 17
 ["sunrise_tl4@0.1", "sun_horizon@0.2", "clouds_gold@0.2"],          # 18 Lam 3
 ["coffee_am@0.2", "mug_faceless@0.2"], ["candle3@0.3"],             # 19-20
 ["kneel_bed@0.1", "praym2@0.2", "sunrise_tl5@0.2", "pray_bible@0.3", "rays2@0.2"],  # 21 prayer 1
 ["fam_hug@0.2", "ppl_hug@0.2"], ["bible_read1@0.2"],                # 22-23 people, Phil 1:3
 ["pray_church@0.2", "bible_church@0.3"],                            # 24 chains
 ["phone4@0.2", "couple_hands1@0.2", "hug_mother@0.3", "dine_alone@0.2"],  # 25 one face
 ["table_set@0.2", "cpl4@0.2"],                                # 26 a gift
 ["knees_side@0.1", "cpl2@0.2", "hug_boy_dad@0.3", "praym3@0.2", "table_fam@0.4"],   # 27 prayer 2
 ["work_stress@0.3", "hosp_wait1@0.2"], ["pray_man@0.2", "bibr3@0.3"],               # 28-29
 ["doc4@0.2", "office_empty@0.2", "fired_pack@0.3", "couple_apart@0.2", "hosp_hall1@0.2"],  # 30
 ["field1@0.2"],                                                     # 31
 ["desert_aerial@0.1", "wheat3@0.2", "farmer@0.3", "desert_road2@0.2", "desert_dawn@0.2"],  # 32 Habakkuk
 ["desert_dune_man@0.2", "sun_tl3@0.3"], ["bibr4@0.2", "clouds_sun@0.2"], ["walk_fog@0.2"],  # 33-35
 ["kneel_pray2@0.1", "storm1@0.2", "lake_fog@0.2", "candle4@0.3", "sunrise_tl6@0.2"],        # 36 prayer 3
 ["food1@0.2", "car_btn@0.1", "food4@0.3"], ["slice_bread_old@0.2"],                         # 37-38
 ["bread6@0.2", "table_xmas2@0.3"], ["rays3@0.2", "sun_tl5@0.3", "star_lake@0.2"],           # 39-40
 ["cash1@0.2", "factory1@0.3", "countmoney@0.2"], ["bible_open2@0.2", "riv1@0.2"], ["window_man2@0.3"],  # 41-43
 ["water1@0.2", "drive1@0.2", "bib1@0.3", "sunrise_clouds_hills@0.2"],                       # 44 prayer 4
 ["desert_walkers@0.1", "walk_desert@0.2"],                                                  # 45 ten men
 ["walk_silh@0.2", "desert_drone_walk@0.2", "desert_couple@0.3", "desert_mtn@0.2", "oldman_face@0.3"],  # 46 Luke 17
 ["walk_country@0.3", "eagle2@0.2"], ["cdl4@0.2"], ["cl_sunset@0.2"],                      # 47-49
 ["crucifix@0.2", "cross_b@0.3", "fire5@0.3", "cave_out1@0.1"],                            # 50 the gift, empty grave
 ["cross_drone@0.2", "bible_read4@0.2", "star_mtn@0.2"], ["riv4@0.2", "sea_sun2@0.3"],       # 51-52
 ["fire4@0.3", "cdl2@0.2", "riv3@0.2", "waves1@0.2", "riv6@0.2"],                            # 53 prayer 5
 ["sea_tl@0.2", "beach_tl@0.3"], ["phone6@0.2", "coffee_am2@0.2", "drive3@0.3"],             # 54-55
 ["type_phone4@0.2", "type_phone5@0.3", "porch1@0.2"],                                       # 56 send it
 ["river_canyon@0.2", "lboat1@0.3", "field2@0.2", "riv8@0.2"],                               # 57 final prayer
]
used = [x.split("@")[0] for l in L for x in l]
miss = [n for n in used if n not in clips]; assert not miss, miss
urls = [clips[u] for u in used]; dup = [u for u in used if urls.count(clips[u]) > 1]
assert not dup, ("a clip repeats", dup)
json.dump({"hook_cuts": [2, 4], "clips": {k: clips[k] for k in sorted(set(used))}, "lines": L}, open(sys.argv[3], "w"), indent=1)
print(len(L), "lines,", len(used), "shots, no repeats")
