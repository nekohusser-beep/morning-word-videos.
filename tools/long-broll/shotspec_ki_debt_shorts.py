#!/usr/bin/env python3
"""Shots for the 3 Kingdom Impact Shorts for 'The Debt You're Still Collecting' (vertical 1080x1920).
Usage: shotspec_ki_debt_shorts.py library.json probe_log.txt a|b|c out.json"""
import json, sys
clips = json.load(open(sys.argv[1]))
for ln in open(sys.argv[2]):
    p = ln.strip().split("|")
    if len(p) >= 5 and p[2] != "MISSING": clips[p[0]] = p[4]
# our own picture from the Dec 15 promo set (D5, text-free), Ken Burns, kept on a temp branch
clips["pots_photo"] = "https://raw.githubusercontent.com/nekohusser-beep/morning-word-videos./tmp-ki-assets/pots_photo.mp4"
SH = {
 "a": [["window_man2@0.2", "phone_cry@0.3"], ["oldman_frame@0.3", "dad_hold@0.3"], ["rain_win2@0.2"], ["door_open_man@0.2"],
       ["cash3@0.2", "countmoney@0.3"], ["storm1@0.2"], ["porch1@0.2", "door_wood@0.1"], ["cross_b@0.2", "rays2@0.2"], ["bibr5@0.2"]],
 "b": [["tuck1@0.2", "calc2@0.3"], ["hug_mother@0.2"], ["pots_photo@0.0"], ["sitbed@0.3"], ["dine_alone@0.2", "table_set@0.3"],
       ["sunrise_tl2@0.2", "riv1@0.2"], ["clouds_gold@0.2", "rays3@0.3"], ["boy_hug_dad@0.3", "dad_embrace@0.2"], ["bibr7@0.3"]],
 "c": [["phone4@0.2", "window_man1@0.2"], ["phone6@0.2", "text_wom@0.3"], ["walk_fog@0.2"], ["crucifix@0.2", "cross_drone@0.3"],
       ["cross_c@0.3"], ["door_open2@0.2", "walk_back1@0.2"], ["sunrise_tl4@0.2", "walk_sunrise@0.1"], ["bibr1@0.3"]],
}
L = SH[sys.argv[3]]
used = [x.split("@")[0] for l in L for x in l]
miss = [n for n in used if n not in clips]; assert not miss, miss
urls = [clips[u] for u in used]; assert len(urls) == len(set(urls)), "a clip repeats"
json.dump({"hook_cuts": [], "clips": {k: clips[k] for k in sorted(set(used))}, "lines": L}, open(sys.argv[4], "w"), indent=1)
print(sys.argv[3], len(used), "shots")
