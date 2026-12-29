#!/usr/bin/env python3
"""Search the prompts.chat library (CC0, public domain; 3,259 prompts, synced from github.com/f/awesome-chatgpt-prompts).
Usage: python3 tools/prompts-chat/find.py etsy listing      -> titles that match ALL words
       python3 tools/prompts-chat/find.py --show "Etsy"     -> full text of prompts whose title contains it
Refresh: copy prompts.csv from a fresh shallow clone of that repo."""
import csv, sys, os
csv.field_size_limit(10**9)
rows = list(csv.DictReader(open(os.path.join(os.path.dirname(__file__), "prompts.csv"), encoding="utf-8")))
a = sys.argv[1:]
if a and a[0] == "--show":
    q = " ".join(a[1:]).lower()
    for r in rows:
        if q in r["act"].lower():
            print(f"### {r['act']}\n{r['prompt']}\n")
else:
    ws = [w.lower() for w in a]
    for r in rows:
        t = (r["act"] + " " + r["prompt"]).lower()
        if all(w in t for w in ws):
            print("-", r["act"])
