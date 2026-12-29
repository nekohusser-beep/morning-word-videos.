#!/usr/bin/env python3
"""Mike J ringtone version: Skip's couch still with the phone on the armrest showing Mike J's cover (DistroKid promo card)."""
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy.ndimage import label, binary_fill_holes
AW, AH = 1144, 2048
card = Image.open("../mikej/distrokid_promocard.jpg").convert("RGB")
# polaroid photo corners on the promo card (TL, TR, BR, BL) -> flat 1000x1000 cover
src = [(152, 925), (745, 812), (942, 1278), (253, 1415)]
def coeffs(dst, src):
    A, B = [], []
    for (x, y), (u, v) in zip(dst, src):
        A += [[x, y, 1, 0, 0, 0, -u * x, -u * y], [0, 0, 0, x, y, 1, -v * x, -v * y]]; B += [u, v]
    return np.linalg.solve(np.array(A, float), np.array(B, float)).tolist()
S = 1000
cover = card.transform((S, S), Image.PERSPECTIVE, coeffs([(0, 0), (S, 0), (S, S), (0, S)], src), Image.BICUBIC)
cover.save("../mikej/cover_flat.jpg", quality=95)
im = Image.open("art/b_ring_11.webp").convert("RGB").resize((AW, AH), Image.LANCZOS)
a = np.asarray(im).astype(int)
x0, y0, x1, y1 = 820, 1150, 1010, 1470
box = a[y0:y1, x0:x1]; white = box.min(-1) > 200
lab, n = label(white); big = lab == (1 + int(np.argmax([(lab == i).sum() for i in range(1, n + 1)])))
big = binary_fill_holes(big); ys, xs = np.where(big)
sx0, sy0, sx1, sy1 = xs.min() + x0, ys.min() + y0, xs.max() + x0, ys.max() + y0
w, h = sx1 - sx0 + 1, sy1 - sy0 + 1
# portrait crop of the cover around Mike J (face + bike), keep the title off (the screen is small)
cw = int(S * w / h * 0.62); cx = 495
crop = cover.crop((cx - cw // 2, 45, cx + cw // 2, 45 + int(S * 0.6))).resize((w, h), Image.LANCZOS)
d = ImageDraw.Draw(crop); F = ImageFont.truetype("/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf", max(12, w // 6))
pass
m = Image.fromarray((big * 255).astype("uint8"))
im.paste(crop, (sx0, sy0), m.crop((0, 0, w, h)) if False else Image.fromarray((big[ys.min():ys.max() + 1, xs.min():xs.max() + 1] * 255).astype("uint8")))
im.save("art/B_ring.jpg", quality=95)
print("screen", sx0, sy0, w, h)
