#!/usr/bin/env python3
"""Shots for the 2 Shorts cut from the Thank You long (vertical). Same clips as the long so viewers see the same video.
Usage: shotspec_thankyou_shorts.py library.json probe_log.txt 1|2 out.json"""
import json, sys
clips = json.load(open(sys.argv[1]))
for ln in open(sys.argv[2]):
    p = ln.strip().split("|")
    if len(p) >= 5 and p[2] != "MISSING": clips[p[0]] = p[4]
SH = {
 "1": [["wake1@0.2", "coffee_light@0.1", "rain_win1@0.2"], ["man_paperwork@0.2"], ["patient_anx@0.2"], ["text_wom@0.2", "tired_office@0.3"],
       ["sunrise_tl2@0.1", "hands_up@0.2", "rays1@0.2"], ["door_wood@0.1", "door_open_man@0.2", "worship2@0.3"], ["walk_sunrise@0.1", "sun_mtn@0.2"]],
 "2": [["moon1@0.2", "candle1@0.3"], ["tear_bread@0.1", "hg_turn@0.3", "cross_a@0.2"], ["jail_row@0.1"], ["moon5@0.3", "star1@0.2", "candle6@0.4"],
       ["pray_group@0.3", "window_man1@0.2"], ["door_open2@0.2", "walk_back1@0.3"], ["bibr1@0.2", "sun_mtn@0.2"]],
}
L = SH[sys.argv[3]]
used = [x.split("@")[0] for l in L for x in l]
miss = [n for n in used if n not in clips]; assert not miss, miss
urls = [clips[u] for u in used]; assert len(urls) == len(set(urls)), "a clip repeats"
json.dump({"hook_cuts": [2, 4] if sys.argv[3] == "1" else [], "clips": {k: clips[k] for k in sorted(set(used))}, "lines": L}, open(sys.argv[4], "w"), indent=1)
print(sys.argv[3], len(used), "shots")
