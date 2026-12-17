#!/usr/bin/env python3
"""Shots for 'This Is Not How You Planned It' (Jeremiah 29:11). Usage: shotspec_jer2911.py mway_shots.json probe_log.txt out.json"""
import json, sys
clips = dict(json.load(open(sys.argv[1]))["clips"])
for ln in open(sys.argv[2]):
    p = ln.strip().split("|")
    if len(p) >= 5 and p[2] != "MISSING": clips[p[0]] = p[4]
L = [
 ["cal_circle@0.35", "hg_hand@0.35"],                                             # 0 not how you planned it
 ["fired_pack@0.1"],                                                               # 1 the job
 ["man_leaves_woman@0.3"],                                                         # 2 the marriage
 ["calc1@0.3", "countmoney@0.2", "hg_turn@0.4"],                                   # 3 bank account, age
 ["ruins_clouds@0.1", "sunrise_tl4@0.25"],                                         # 4 God's plan didn't
 ["dirt_sunrise@0.02", "sunrise_tl5@0.2"],                                         # 5 Jer 29:11
 ["office_empty@0.1", "dine_alone@0.1", "hosp_hall1@0.35", "cross_a@0.02"],        # 6 five places
 ["coffee_am2@0.1", "coffee_am@0.5", "bible_church@0.1", "stone_wall@0.1", "desert_walkers@0.05"],  # 7 coffee mug, exile
 ["bible_read4@0.45"],                                                             # 8 the verse before
 ["ruins_clouds@0.5", "desert_drone_walk@0.1", "desert_aerial@0.05"],              # 9 Jer 29:10
 ["sandtimer2@0.05", "desert_dune_man@0.05", "framer@0.3", "plant_seeds@0.3"],     # 10 seventy years, build, plant
 ["window_man2@0.1", "walk_country@0.1"],                                          # 11 a place you did not choose
 ["type_phone1@0.1", "type_phone3@0.1", "type_phone5@0.1"],                        # 12 comment
 ["man_time@0.03", "fired_pack@0.5", "factory1@0.1", "factory_night@0.1"],               # 13 work
 ["bible_open2@0.1", "walk_back1@0.1", "door_open_man@0.05"],                      # 14 Prov 16:9
 ["candle1@0.1"],                                                                  # 15 pray with me
 ["pray_church@0.1", "factory2@0.1", "walk_silh@0.1", "rays3@0.15"],               # 16 prayer work
 ["couple_apart@0.05", "dine_alone@0.35", "phone_cry@0.1"],                        # 17 a person
 ["bandage@0.1", "bandage@0.6"],                                                   # 18 Ps 147:3
 ["lake_fog@0.1", "clouds_sun@0.1"],                                               # 19 Heb 13:5
 ["pray_knees@0.1", "rain_win1@0.3", "hug_mother@0.1", "candle3@0.2"],             # 20 prayer person
 ["patient_anx@0.1", "hosp_doors@0.2", "hosp_wait1@0.2"],                          # 21 body
 ["hosp_hall1@0.7", "waves_crash@0.3", "rays2@0.1"],                        # 22 Ps 73:26
 ["woman_hospbed@0.1", "couple_hands1@0.1", "candle5@0.2", "sunrise_tl2@0.05"],    # 23 prayer body
 ["calc2@0.1", "car_hood1@0.4", "man_paperwork@0.2"],                              # 24 money
 ["clouds_gold@0.1", "bird_fly@0.1", "stream5@0.1"],                               # 25 Phil 4:19
 ["bible_read1@0.1", "eagle2@0.1", "sunrise_clouds_hills@0.1"],                    # 26 Matt 6:34
 ["pray_man@0.1", "calc1@0.6", "candle4@0.2", "sunrise_tl6@0.3"],                  # 27 prayer money
 ["lake_fog@0.5", "waves1@0.1", "cross_drone@0.3"],                                # 28 breath
 ["hg_view@0.1", "cal_circle@0.1", "window_man1@0.1"],                             # 29 time
 ["hg_close@0.05", "rays1@0.1"],                                                   # 30 Ps 31:15
 ["clock1@0.1", "rain_win2@0.1", "sun_horizon@0.1"],                               # 31 Hab 2:3
 ["bed_man_think@0.2", "clock4@0.1", "plant_seeds@0.75", "desert_couple@0.1"],     # 32 prayer time
 ["cross_drone@0.05", "crucifix@0.1", "rain_win4@0.1"],                            # 33 worst day
 ["bible_read4@0.1", "crucifix@0.5", "cross1@0.05"],                               # 34 Acts 2:23
 ["cross_a@0.75", "pray_bible@0.75"],                                               # 35 Rom 5:8
 ["sunrise_tl3@0.3", "rays1@0.6"],                                                 # 36 Acts 2:24
 ["cross_b@0.02", "dirt_sunrise@0.4"],                                             # 37 worst day
 ["pray_bible@0.1", "walk_silh@0.6"],                                              # 38 never trusted
 ["bible_open2@0.65", "cross_a@0.55"],                                             # 39 Rom 10:9
 ["pray_man@0.55", "candle6@0.2", "cross_a@0.8"],                                  # 40 say it to Him
 ["bible_read1@0.6", "walk_country@0.6"],                                          # 41 Jer 29:13
 ["candle1@0.6"],                                                                  # 42 one last prayer
 ["pray_church@0.6", "walk_fog@0.1", "dirt_sunrise@0.7", "river_canyon@0.1"],      # 43 last prayer
 ["type_phone4@0.1", "hug_boy_dad@0.3"],                                           # 44 subscribe
 ["sunrise_tl3@0.65"],                                                             # 45 blessing
 ["clouds_gold@0.5", "sun_horizon@0.4"],                                           # 46 blessing
 ["desert_road2@0.1"],                                                             # 47 go in peace
]
need = sorted({x.split("@")[0] for l in L for x in l})
miss = [n for n in need if n not in clips]; assert not miss, miss
json.dump({"clips": {k: clips[k] for k in need}, "lines": L}, open(sys.argv[3], "w"), indent=1)
print(len(L), "lines", sum(map(len, L)), "shots", len(need), "clips")
