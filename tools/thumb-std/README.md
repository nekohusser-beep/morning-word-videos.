# thumb-std: Blessed Prayers long-video thumbnail standard (the "Hell look")
Nov 28 2026, Neko: "Something animated, something vividly appealing... draw people in from just the visual alone." The Hell / 3 Days look is the standard for every long Bible video.

- ramp.py: ramp(src, dst, stops, lo, hi, gamma) turns a bright old-master painting into a hot duotone (fire = black/red/orange/gold, night = navy/gold). Use it before make() on pale art.
- thumb_std.py: make(out, art, line1, line2, kicker, mode='fire'|'gold'|'heaven'|'none', crop=(cx,cy,z), icon=None). 1280x720 JPEG: huge Anton 2-line title (white with red edge, then gold), small kicker, light rays. icon_text('1', size, cx, cy, angle) adds a gold glow numeral.
- Needs the Anton font path (GF + 'ofl/anton/Anton-Regular.ttf' from Google Fonts clone; edit the ANTON constant at the top of thumb_std.py).
- Rules: line 1 is the viewer's tension or the controversy, line 2 is the payoff; art is a public-domain painting (Wikimedia Commons Special:FilePath through fetch-batch.yml); no Harrowing-of-Hell painting, no Satan or demon figure under a verse.
- Redo set (ready, not swapped on live videos): long-thumbs/redo-2026-11-28/.
