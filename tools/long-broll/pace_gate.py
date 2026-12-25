#!/usr/bin/env python3
"""PACE GATE (Neko, Dec 25 2026: "Very robotic and slow speaking"). Reads a build's words.json and FAILS a dragging voice.
python3 tools/long-broll/pace_gate.py words.json [--long]
Shorts: 180+ words a minute, 20% or less dead air, no hole over 0.9 s. Longs: 170+, 24% or less, 1.6 s.
It measures pace only. It cannot hear 'robotic': say so to Neko, never write 'voice checked' on the strength of this."""
import json, sys
W = json.load(open(sys.argv[1])); lg = "--long" in sys.argv
wpm_min, air_max, hole_max = (170, 24, 1.6) if lg else (180, 20, .9)
d = W[-1]["t1"] - W[0]["t0"]; g = [(b["t0"] - a["t1"], a["w"], b["w"]) for a, b in zip(W, W[1:])]
wpm = 60 * len(W) / d; air = 100 * sum(x[0] for x in g if x[0] > .35) / d; hole = max(x for x in g if x[1].lower().strip(".,\"") != "amen" or x[0] > 1.2)  # a breath after Amen is fine
bad = [m for c, m in ((wpm < wpm_min, "too slow"), (air > air_max, "too much dead air"), (hole[0] > hole_max, 'long hole after "%s"' % hole[1])) if c]
print("PACE %s: %.0f words a minute, %.0f%% dead air, longest gap %.2f s %s" % ("FAIL" if bad else "PASS", wpm, air, hole[0], "; ".join(bad)))
sys.exit(1 if bad else 0)
