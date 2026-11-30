#!/usr/bin/env python3
"""No Phone at Work: Kontext stills -> render art. Dre's head in A = the cleaned Black Friday head (Kontext keeps dropping
the goatee when Dre's hands change), so Dre is the same drawing as the approved Black Friday cut."""
import sys, importlib.util
from PIL import Image, ImageDraw, ImageFilter
BF = "/home/claude/morning-word-videos./tools/skip-voice/new-1126/ep-blackfriday/"
src = open(BF + "prep_art.py").read().split("cw = Image.open")[0]
g = {}; exec(compile(src, "bfprep", "exec"), g)
load, clean_head, AW, AH = g["load"], g["clean_head"], g["AW"], g["AH"]
head = clean_head(load(BF + "art-free/a2_11.webp"))
dx, dy = (int(sys.argv[1]), int(sys.argv[2])) if len(sys.argv) > 2 else (78, -62)
def with_head(im, rx=152, ry=150):
    m = Image.new("L", (AW, AH), 0); cx, cy = 832 + dx, 1012 + dy
    ImageDraw.Draw(m).ellipse([cx - rx, cy - ry - 4, cx + rx, cy + ry + 2], fill=255)
    sh = Image.new("RGB", (AW, AH)); sh.paste(head, (dx, dy))
    import numpy as np
    from scipy.ndimage import binary_fill_holes, binary_opening, label
    hsv = np.asarray(sh.convert("HSV")).astype(int)
    lowsat = (hsv[..., 1] < 70) & (np.asarray(m) > 0)        # head = white/black/grey; store glow is saturated
    lab, n = label(binary_opening(lowsat, iterations=2))
    if n:
        sizes = [(lab == i).sum() for i in range(1, n + 1)]; lowsat = lab == (1 + int(np.argmax(sizes)))
    hm = Image.fromarray((binary_fill_holes(lowsat) * 255).astype("uint8"))
    return Image.composite(sh, im, hm.filter(ImageFilter.GaussianBlur(1.2)))
A = with_head(load("art/a_rule2_11.webp")); A.save("art/A.jpg", quality=95)
print("mouth (BF coords)", g.get("MOUTH_XY"), "offset", dx, dy)
