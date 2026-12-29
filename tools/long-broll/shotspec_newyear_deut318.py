#!/usr/bin/env python3
"""Shots for the New Year prayer 'He Is Already There' (Deuteronomy 31:8). Every clip used once; new Pexels clips first.
Usage: shotspec_newyear_deut318.py jer_shots.json np_shots.json probe_log.txt out.json"""
import json, sys
clips = {**json.load(open(sys.argv[1]))["clips"], **json.load(open(sys.argv[2]))["clips"]}
for ln in open(sys.argv[3]):
    p = ln.strip().split("|")
    if len(p) >= 5 and p[2] != "MISSING": clips[p[0]] = p[4]
L = [
 ["fw1@0.25", "snowroad3@0.2", "walk_sunrise@0.0"],                                  # 0 never seen (hook)
 ["doc3@0.1"], ["whse1@0.05"], ["table_xmas2@0.3"], ["hike1@0.12"],                   # 1-4
 ["fog_mtn@0.1", "field1@0.2"],                                                      # 5 Deut 31:8
 ["desert_mtn@0.1", "oldman_face@0.2", "riv1@0.1", "desert_walkers@0.05", "riv8@0.3"],   # 6 Joshua
 ["bibr5@0.2", "cl_sunset@0.2", "table_eat@0.4", "fw3@0.5", "snowroad2@0.3"],   # 7 how we pray
 ["wwinb@0.2", "grave3@0.2", "cal_wall@0.3"],                                        # 8 last year
 ["candle6@0.3", "bibr7@0.5", "sun_mtn@0.1", "field2@0.4"],                          # 9 Phil 3
 ["ruins_clouds@0.2", "stone_wall@0.2", "sea_tl@0.3"],                               # 10 Lam 3
 ["beach_tl@0.5"],                                                                   # 11
 ["candle3@0.3"],                                                                    # 12 pray with me
 ["pray_group@0.2", "snowdrive3@0.3", "hands_up@0.2", "grave2@0.5", "worship2@0.2"], # 13
 ["desert_d1@0.3", "desert_d2@0.2", "walk_desert@0.4"],                              # 14 Moses desert
 ["cl_move@0.05", "desert_couple@0.1"],                                              # 15 Ex 33
 ["cal_write@0.3", "cal_mark@0.3", "type_phone4@0.2"],                               # 16 write it
 ["door_open2@0.2", "oldman_frame@0.4"],                                             # 17 home
 ["table_fam@0.6"],                                                                  # 18 Josh 24:15
 ["hallway@0.3", "cpl2@0.2", "cpl4@0.1", "wwinc@0.2", "table_set@0.2"],              # 19
 ["man_paperwork@0.3"],                                                              # 20 money
 ["bread4@0.2", "bread2@0.1"],                                                       # 21 bread
 ["whse2@0.1", "bread6@0.4", "calc1@0.3", "work_stress@0.6", "food1@0.35"],          # 22
 ["doc5@0.4", "wake1@0.1"],                                                          # 23 body
 ["sea_sun2@0.5", "riv3@0.2"],                                                       # 24 Ps 46:1
 ["doc7@0.2", "doc4@0.4", "woman_hospbed@0.3", "doc6@0.3", "rays2@0.3"],             # 25
 ["phone_cry@0.3", "cpl1@0.3", "window_man1@0.3"],                                   # 26 people
 ["porch1@0.0", "boy_run_dad@0.25", "dad_hold@0.4"],                                 # 27 Luke 15
 ["boy_hug_dad@0.3"],                                                                # 28 ran
 ["pray_knees@0.2", "walk_back1@0.2", "ppl_hug@0.2", "fam_hug@0.2"],                 # 29
 ["coffee_am@0.2", "bibr4@0.2", "bibr1@0.4"],                                        # 30 walk
 ["sun_tl3@0.4", "wheat3@0.2"],                                                      # 31 Ps 90:14
 ["wake5@0.3", "bibr3@0.3", "pray_bible@0.3", "dad_embrace@0.2"],                    # 32
 ["bench1@0.2", "clock1@0.3"],                                                       # 33 never trusted
 ["riv4@0.2", "sun_tl5@0.4"],                                                        # 34 2 Cor
 ["crucifix@0.2", "cross_c@0.6", "bible_church@0.3"],                                # 35 Rom 10:9
 ["cross_drone@0.2", "candle4@0.3", "pray_church@0.3"],                              # 36 tell Him
 ["snowdrive2@0.2"],                                                                 # 37
 ["walk_fog@0.2", "cl_tl2@0.1", "farmer@0.2", "riv6@0.2", "desert_road2@0.2", "pray_man@0.3"],  # 38
 ["dad_cheer@0.4", "food4@0.2"],                                                     # 39 pass it on
 ["desert_dawn@0.3", "sunrise_clouds_hills@0.2"],                                    # 40 Ps 121
 ["walk_country@0.3"],                                                               # 41 go on in
]
used = [x.split("@")[0] for l in L for x in l]
miss = [n for n in used if n not in clips]; assert not miss, miss
assert len(used) == len(set(clips[u] for u in used)), "a clip repeats"
json.dump({"hook_heads": [[5, "READY OR NOT"]], "hook_cuts": [3, 7], "clips": {k: clips[k] for k in sorted(set(used))}, "lines": L}, open(sys.argv[4], "w"), indent=1)
print(len(used), "shots, no repeats")
