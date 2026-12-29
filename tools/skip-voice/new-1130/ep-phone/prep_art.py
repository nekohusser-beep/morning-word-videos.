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
dx, dy = (int(sys.argv[1]), int(sys.argv[2])) if len(sys.argv) > 2 and sys.argv[1] != "c1" else (72, -58)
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

def scaled_head(im, s, cx, cy):
    """Paste the approved head scaled by s with its centre (832, 1012) at (cx, cy)."""
    import numpy as np
    from scipy.ndimage import binary_fill_holes, binary_opening, label
    r = 195; crop = head.crop((832 - r, 1012 - r, 832 + r, 1012 + r))
    mk = Image.new("L", crop.size, 0); ImageDraw.Draw(mk).ellipse([4, 4, 2 * r - 4, 2 * r - 4], fill=255)
    hsv = np.asarray(crop.convert("HSV")).astype(int); low = (hsv[..., 1] < 70) & (np.asarray(mk) > 0)
    lab, n = label(binary_opening(low, iterations=2)); sizes = [(lab == i).sum() for i in range(1, n + 1)]
    low = binary_fill_holes(lab == (1 + int(np.argmax(sizes))))
    mk = Image.fromarray((low * 255).astype("uint8")); S = int(2 * r * s)
    crop, mk = crop.resize((S, S), Image.LANCZOS), mk.resize((S, S), Image.LANCZOS).filter(ImageFilter.GaussianBlur(1.5))
    out = im.copy(); out.paste(crop, (int(cx - S / 2), int(cy - S / 2)), mk); return out

if __name__ == "__main__" and len(sys.argv) > 3:
    s, cx, cy = float(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
    C = scaled_head(load("art/c_call3_11.webp"), s, cx, cy); C.save("art/C.jpg", quality=95)
    load("art/b_fix_11.webp").save("art/B.jpg", quality=95)

def fix_c1():
    """C = Dre's own drawing (c_call: hair cap with fade + goatee). Clock set to 11:00, jeans -> his black work pants."""
    import numpy as np, math
    im = load("art/c_call_11.webp"); s = 1144 / 752
    d = ImageDraw.Draw(im); cx, cy = 375 * s, 205 * s; R = 118 * s
    d.ellipse([cx - R * 0.72, cy - R * 0.72, cx + R * 0.72, cy + R * 0.72], fill=(236, 236, 234))
    for ang, L, W in ((-60, 0.45, 14), (-90, 0.66, 9)):          # hour hand at 11, minute hand at 12
        a = math.radians(ang + 0); x2 = cx + R * L * math.cos(math.radians(-90 - 30 if L < 0.5 else -90)); y2 = cy + R * L * math.sin(math.radians(-90 - 30 if L < 0.5 else -90))
        d.line([cx, cy, x2, y2], fill=(20, 20, 20), width=W)
    d.ellipse([cx - 9, cy - 9, cx + 9, cy + 9], fill=(20, 20, 20))
    a = np.asarray(im).astype(int); hsv = np.asarray(im.convert("HSV")).astype(int)
    yy = np.arange(a.shape[0])[:, None] * np.ones((1, a.shape[1]))
    jeans = (yy > 1700) & (hsv[..., 0] > 140) & (hsv[..., 0] < 185) & (hsv[..., 1] > 60)
    lum = a[..., :3].mean(-1, keepdims=True); a[jeans] = (np.clip(lum * 0.45, 15, 90) * np.ones(3))[jeans]
    Image.fromarray(a.astype("uint8")).save("art/C.jpg", quality=95)
if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "c1":
    fix_c1(); load("art/b_fix_11.webp").save("art/B.jpg", quality=95)

def night_call_c():
    """QA fix: Dre's 11 PM call reads as night + a visible call (call screen on his phone, 11 P.M. tag)."""
    import numpy as np
    im = Image.open("art/C.jpg").convert("RGB"); a = np.asarray(im).astype(float)
    hsv = np.asarray(im.convert("HSV")).astype(int)
    from scipy.ndimage import label, binary_dilation
    edge = binary_dilation(a.mean(-1) < 90, iterations=2)
    lab, n = label(~edge); H, W = lab.shape
    border = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    wall = np.isin(lab, list(border)) & (hsv[..., 1] > 12)          # every open area touching the frame edge = room
    wall = binary_dilation(wall, iterations=2) & ~(a.mean(-1) < 90)
    a[wall] = a[wall] * np.array([0.42, 0.44, 0.58])               # beige wall/floor -> dark night room
    im = Image.fromarray(np.clip(a, 0, 255).astype("uint8")); d = ImageDraw.Draw(im)
    from PIL import ImageFont
    F = lambda n: ImageFont.truetype("/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf", n)
    # "calling Skip" bubble beside the phone (QA v3: a screen pasted on the tilted phone read as a sticker)
    d.rounded_rectangle([40, 985, 380, 1055], 35, fill=(24, 150, 80), outline=(0, 0, 0), width=5)
    d.polygon([(150, 1052), (190, 1052), (165, 1085)], fill=(24, 150, 80), outline=(0, 0, 0))
    d.line([(150, 1052), (190, 1052)], fill=(24, 150, 80), width=7)
    d.text((210, 1020), "CALLING SKIP...", font=F(34), fill="white", anchor="mm")
    # 11 P.M. tag under the clock
    d.rounded_rectangle([452, 520, 692, 600], 14, fill=(220, 30, 40))
    d.text((572, 560), "11 P.M.", font=F(48), fill="white", anchor="mm")
    im.save("art/C_night.jpg", quality=95)
if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "night":
    night_call_c()
