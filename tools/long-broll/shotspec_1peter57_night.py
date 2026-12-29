#!/usr/bin/env python3
"""Shots for the night prayer 'Give Him the Worry Before You Sleep' (1 Peter 5:7).
Calm bedtime pace (about 6 s a shot), night footage first, no lightning flashes, every clip used once.
Usage: shotspec_1peter57_night.py jer_shots.json probe_log.txt out.json"""
import json, sys
clips = dict(json.load(open(sys.argv[1]))["clips"])
for ln in open(sys.argv[2]):
    p = ln.strip().split("|")
    if len(p) >= 5 and p[2] != "MISSING": clips[p[0]] = p[4]
L = [
 ["bed_c@0.3", "moon7@0.1", "bed_a@0.6"],                                                     # 0 still awake
 ["cash3@0.1"], ["wwin1@0.05"], ["patient_anx@0.1"], ["phone4@0.3"],                          # 1-4 money, talk, results, child
 ["bed_b@0.6"], ["bib1@0.1"],                                                                 # 5-6 1 Pet 5:7
 ["praym3@0.1", "pray_bible@0.3", "cdl1@0.1"],                                                # 7 one piece at a time
 ["net1@0.05", "net3@0.02", "net4@0.1", "rain_win2@0.3"],                                     # 8 casting
 ["bible_read4@0.5", "pray_church@0.3", "car_hood1@0.2", "wwin4@0.1"],                        # 9 all
 ["bib3@0.1", "rays1@0.3"],                                                                   # 10 the reason
 ["walk_silh@0.3", "sea2@0.1", "fire5@0.1", "fire4@0.1", "sun_horizon@0.3"],                  # 11 Peter
 ["cdl4@0.1", "bed_man_think@0.3"],                                                           # 12 let's pray
 ["star3@0.05", "drive3@0.1", "water2@0.1", "din3@0.1", "rlamp@0.6", "cross_b@0.1"],          # 13 thanks
 ["calc2@0.5", "man_paperwork@0.3", "cash1@0.7", "desert_aerial@0.3", "door_open_man@0.1", "candle4@0.3"],  # 14 money
 ["clock1@0.5", "office_empty@0.5", "drive1@0.1", "window_man2@0.4", "bible_open2@0.4", "moon8@0.1"],       # 15 tomorrow
 ["moon3@0.1", "star_mtn@0.1"],                                                               # 16 come back
 ["wwin7@0.1", "hosp_doors@0.2", "hosp_hall1@0.2", "woman_hospbed@0.5", "rays2@0.3", "couple_hands1@0.3"],  # 17 bodies
 ["phone6@0.1", "phone1@0.1", "couple_apart@0.5", "sitbed@0.4", "walk_back1@0.3", "hug_mother@0.5"],        # 18 people
 ["bed_e@0.1", "pray_knees@0.3", "rain_win1@0.6", "waves1@0.4"],                              # 19 what we did wrong
 ["moon6@0.02", "window_man1@0.3", "cdl2@0.1"],                                               # 20 fear
 ["lboat1@0.1", "moon5@0.1", "storm1@0.35", "bible_church@0.3", "candle6@0.3", "bible_read1@0.3"],          # 21 storm
 ["phone_cry@0.3", "moon4@0.5"],                                                              # 22 carest thou not
 ["waves_crash@0.3", "star_lake@0.5"],                                                        # 23 peace, be still
 ["lake_fog@0.3", "water1@0.5", "bed_sleep@0.5"],                                             # 24 He cares
 ["praym2@0.3", "candle3@0.4"],                                                               # 25 empty hands
 ["moon1@0.02", "star6@0.1", "tuck1@0.1", "wsleep1@0.1"],                                     # 26 never sleeps
 ["water4@0.5", "stream5@0.3", "candle5@0.4"],                                                # 27 your peace
 ["star1@0.6", "phone5@0.02"],                                                                # 28 lay me down
 ["sunrise_tl2@0.3", "sunrise_tl5@0.5"],                                                      # 29 new every morning
 ["cross_a@0.3"],                                                                             # 30 amen
 ["moon2@0.2", "fire6@0.1", "type_phone1@0.3", "star4@0.6"],                                  # 31 rest
]
need = sorted({x.split("@")[0] for l in L for x in l})
used = [x.split("@")[0] for l in L for x in l]; assert len(used) == len(set(clips[u] for u in used)), "a clip repeats"
miss = [n for n in need if n not in clips]; assert not miss, miss
json.dump({"hook_heads": [[2, "LIGHTS OFF"], [6, "MIND STILL ON"]], "hook_cuts": [2, 6],
           "clips": {k: clips[k] for k in need}, "lines": L}, open(sys.argv[3], "w"), indent=1)
print(len(need), "clips,", sum(map(len, L)), "shots")
