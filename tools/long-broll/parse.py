#!/usr/bin/env python3
"""Parse a long-video script (``` block with (m:ss), [ON SCREEN: X] and spoken lines) into lines.json.
Each spoken line keeps the ON SCREEN text in force and a 'section' index (a blank line or (m:ss) starts a new one).
Usage: parse.py script.md out.json"""
import json, re, sys
src = open(sys.argv[1]).read()
body = src.split("## Spoken script", 1)[1]
body = body.split("```", 2)[1]
lines, screen, sec, prev_blank = [], "", 0, False
for raw in body.splitlines():
    s = raw.strip()
    if not s:
        prev_blank = True; continue
    if re.fullmatch(r"\(\d+:\d\d\)", s):
        sec += 1; prev_blank = False; continue
    m = re.fullmatch(r"\[ON SCREEN: (.+)\]", s)
    if m:
        screen = m.group(1); prev_blank = False; continue
    if prev_blank and lines:
        sec += 1
    prev_blank = False
    lines.append({"i": len(lines), "sec": sec, "screen": screen, "text": s})
json.dump(lines, open(sys.argv[2], "w"), indent=1, ensure_ascii=False)
print(len(lines), "lines,", sum(len(l["text"].split()) for l in lines), "words")
