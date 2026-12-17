"""The Divide Trap, Blessed Prayers Short. Hell-3-Days treatment: painted stills moved with depth parallax, word-synced slams, embers, hits.
python3 build_dt.py prev t1 t2 ...   -> prev/f_<t>.jpg     |    python3 build_dt.py full -> frames.mp4"""
import sys, json
from common import *
from para import Para

ART = 'art_gem/'
CX = 540

# ============ grades (baked into each still at load) ============
def g_dread(im):
    f = im.astype(np.float32); gray = f.mean(axis=2, keepdims=True)
    f = gray + (f - gray) * 0.86; f = (f - 118) * 1.14 + 114
    f[..., 0] *= 1.03; f[..., 2] *= 0.93
    return np.clip(f, 0, 255).astype(np.uint8)


def g_red(im):
    f = im.astype(np.float32); gray = f.mean(axis=2, keepdims=True)
    f = gray + (f - gray) * 0.80; f = (f - 120) * 1.18 + 112
    f[..., 0] *= 1.10; f[..., 1] *= 0.94; f[..., 2] *= 0.86
    return np.clip(f, 0, 255).astype(np.uint8)


def g_warm(im):
    f = im.astype(np.float32); f = (f - 124) * 1.08 + 128
    f[..., 0] *= 1.04; f[..., 2] *= 0.94
    return np.clip(f, 0, 255).astype(np.uint8)


def g_gold(im):
    f = im.astype(np.float32); f = (f - 124) * 1.06 + 128
    f[..., 0] *= 1.03; f[..., 2] *= 0.95
    return np.clip(f, 0, 255).astype(np.uint8)


_P = {}
def still(name, grade):
    if name not in _P: _P[name] = Para(f'{ART}{name}_1.jpg', f'{ART}{name}_1_d.png', grade=grade)
    return _P[name]


# ============ timeline anchors ============
tS = START
tTRI = wt('v2', 3)                                   # "broken": the turn
T_WIFE, T_BRO, T_CHURCH = wt('s6', 5) - 0.04, wt('s6', 7) - 0.06, wt('s6', 9) - 0.06
T_S2B = wt('s2', 4) - 0.02                            # "and there was no way up"
T_S7B = wt('s7', 8) - 0.10                            # "They're stuck in the same well"
T_PRB = wt('pr', 11) - 0.12                           # "In Jesus' name, amen"
T_HKB = wt('hook', 3) - 0.03                          # "the wrong enemy": punch-in

# name, t0, t1, cam0, cam1, grade, text-band cy (None = no band)     cam = (z, px, py, dx, dy, dz)
SHOTS = [
    ('fighters',   0.0,            T_HKB,          (1.00, 0.0, -1.0, -8, 0, 0.00),  (1.03, 0.0, -1.0, 0, 0, 0.01),  g_red,   1220),
    ('fighters',   T_HKB,          tS['s1'] - 0.06, (1.08, 0.0, -1.0, 2, 0, 0.02),   (1.14, 0.0, -1.0, 10, 0, 0.04), g_red,   1220),
    ('well_top',   tS['s1'] - 0.06, tS['s2'] - 0.05, (1.02, 0.0, 0.2, 0, -8, 0.00),   (1.30, 0.0, 0.5, 0, 10, 0.10),  g_dread, 700),
    ('rats_close', tS['s2'] - 0.05, T_S2B,          (1.10, -0.5, 0.6, -14, 0, 0.0),  (1.18, 0.5, 0.6, 14, 0, 0.02),  g_dread, 700),
    ('look_up',    T_S2B,          tS['s3'] - 0.05, (1.22, 0.0, 0.9, 0, 14, 0.0),    (1.28, 0.0, -0.9, 0, -14, 0.04), g_dread, 900),
    ('rats_fight', tS['s3'] - 0.05, tS['s4'] - 0.05, (1.06, 0.0, -0.5, -12, 0, 0.0),  (1.24, 0.0, -0.5, 12, 0, 0.08), g_red,   600),
    ('shadow_rim', tS['s5'] - 0.05, T_WIFE,         (1.04, 0.0, 0.2, 0, 10, 0.0),    (1.34, 0.0, -0.8, 0, -10, 0.08), g_dread, 1200),
    ('couple',     T_WIFE,         T_BRO,          (1.10, -0.3, 0.2, -10, 0, 0.0),  (1.18, 0.3, 0.2, 10, 0, 0.03),  g_dread, 480),
    ('brothers',   T_BRO,          T_CHURCH,       (1.10, 0.3, -0.6, 10, 0, 0.0),   (1.16, -0.3, -0.6, -10, 0, 0.03), g_red,  440),
    ('church',     T_CHURCH,       tS['v1'] - 0.05, (1.06, 0.0, -0.2, 0, 0, 0.0),    (1.22, 0.0, -0.4, 0, 0, 0.07),  g_dread, 1360),
    ('together',   tS['s7'] - 0.05, T_S7B,          (1.08, 0.0, 1.0, -8, 0, 0.0),    (1.16, 0.0, 1.0, 8, 0, 0.03),   g_warm,  680),
    ('together',   T_S7B,          tS['s8'] - 0.05, (1.46, 0.0, 1.0, 6, 0, 0.02),    (1.60, 0.0, 1.0, -6, 0, 0.05),  g_warm,  1420),
    ('reach_up',   tS['s8'] - 0.05, tS['v2'] - 0.05, (1.20, 0.0, 0.9, 0, 12, 0.0),    (1.26, 0.0, -0.8, 0, -12, 0.05), g_warm, 800),
    ('bird_free',  tS['v2'] - 0.05, tS['pr'] - 0.05, (1.04, 0.0, 0.3, 0, 12, 0.0),    (1.18, 0.0, -0.2, 0, -12, 0.05), g_gold, 1400),
    ('climb_out',  tS['pr'] - 0.05, T_PRB,          (1.06, -0.2, 0.2, -10, 4, 0.0),  (1.16, 0.2, 0.0, 10, -4, 0.04), g_gold,  430),
    ('pray_hands', T_PRB,          tS['cta'] - 0.05, (1.06, 0.0, 0.2, -8, 0, 0.0),    (1.18, 0.0, 0.2, 8, 0, 0.05),   g_gold,  430),
    ('dawn',       tS['cta'] - 0.05, TOTAL + 0.2,   (1.02, 0.0, 0.0, -12, 0, 0.0),   (1.12, 0.0, 0.0, 12, 0, 0.04),  g_gold,  None),
]
XF = {'climb_out': 0.40, 'pray_hands': 0.45, 'dawn': 0.45}     # crossfade-in length for the calm shots

# ============ procedural fire / ember background (from the Hell 3 Days kit) ============
LW, LH = 270, 480
_rng2 = np.random.default_rng(11)


def pnoise(h, w, oh, ow):
    g = _rng2.random((h, w)).astype(np.float32)
    big = np.tile(g, (3, 3))
    r = cv2.resize(big, (ow * 3, oh * 3), interpolation=cv2.INTER_CUBIC)
    return r[oh:2 * oh, ow:2 * ow]


N1 = pnoise(6, 4, 960, 270); N2 = pnoise(14, 8, 960, 270); N3 = pnoise(34, 18, 960, 270)
GY, GX = np.mgrid[0:LH, 0:LW].astype(np.float32)
PROF = (np.clip(GY / LH, 0, 1) ** 1.5 * 0.95 + 0.10).astype(np.float32)


def lut(g):
    def ramp(pts):
        xs = [p[0] for p in pts]; out = np.zeros((256, 3), np.float32)
        for c in range(3): out[:, c] = np.interp(np.linspace(0, 1, 256), xs, [p[1][c] for p in pts])
        return out
    red = ramp([(0, (0, 0, 0)), (0.22, (34, 3, 2)), (0.48, (150, 22, 6)), (0.74, (238, 84, 14)), (1.0, (255, 176, 64))])
    gold = ramp([(0, (0, 0, 0)), (0.22, (40, 26, 8)), (0.48, (156, 104, 22)), (0.74, (240, 178, 62)), (1.0, (255, 238, 160))])
    return (red * (1 - g) + gold * g).astype(np.uint8)


EMB = np.random.default_rng(5)
EP = [(EMB.random(), EMB.random(), 0.04 + 0.10 * EMB.random(), EMB.random() * 6.28, 0.7 + 1.9 * EMB.random()) for _ in range(150)]


def remap_tex(tex, offy, offx=0.0):
    my = (GY * 2 + offy).astype(np.float32); mx = (GX + offx).astype(np.float32)
    return cv2.remap(tex, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_WRAP)


def ember_layer(t, g, k=1.0, n=150):
    lay = np.zeros((LH, LW, 3), np.float32)
    ec = np.array([255, 150 + 90 * g, 50 + 130 * g], np.float32)
    for (x0, y0, sp, ph, sz) in EP[:n]:
        yy = (y0 - t * sp * (0.6 + 0.8 * g)) % 1.0; xx = (x0 + 0.03 * math.sin(t * 1.3 + ph)) % 1.0
        a = 0.5 + 0.5 * math.sin(t * 3 + ph)
        cv2.circle(lay, (int(xx * LW), int(yy * LH)), max(1, int(sz)), (ec * a * k).tolist(), -1, cv2.LINE_AA)
    return cv2.GaussianBlur(lay, (0, 0), 1.2) * 1.15


def fire_bg(t, g, br, burst=0.0, beam=0.0):
    n = 0.52 * remap_tex(N1, -t * 22, t * 1.5) + 0.30 * remap_tex(N2, -t * 46, -t * 2.5) + 0.18 * remap_tex(N3, -t * 90, 0)
    heat = np.clip((n * PROF * 1.45 - 0.26) * 2.3, 0, 1)
    heat = np.clip(heat * (0.9 + 0.1 * math.sin(t * 7.3)), 0, 1)
    img = lut(g)[(heat * 255).astype(np.uint8)].astype(np.float32)
    img += ember_layer(t, g)
    if beam > 0:
        cx = LW * 0.5; col = np.exp(-((GX - cx) ** 2) / (2 * (LW * 0.11) ** 2)) * (1 - 0.6 * GY / LH)
        img += col[..., None] * beam * np.array([255, 214, 120], np.float32) * 0.55
    if burst > 0:
        rr = np.sqrt(((GX - LW * 0.5) / (LW * 0.55)) ** 2 + ((GY - LH * 0.46) / (LH * 0.40)) ** 2)
        img += np.exp(-rr * rr * 1.4)[..., None] * burst * np.array([255, 236, 170], np.float32)
    img = np.clip(img * br, 0, 255).astype(np.uint8)
    return cv2.resize(img, (W, H), interpolation=cv2.INTER_CUBIC)


def atmosphere(fr, t, g, k_emb, fog):
    """floating embers / dust in the light + slow drifting haze over a still (low-res, additive)"""
    lay = ember_layer(t * 0.55, g, k_emb, n=110)
    if fog > 0:
        n = 0.6 * remap_tex(N1, t * 9, t * 6) + 0.4 * remap_tex(N2, -t * 14, t * 9)
        tint = np.array([120, 96, 70], np.float32) * (1 - g) + np.array([200, 170, 110], np.float32) * g
        lay += (np.clip(n - 0.42, 0, 1) * fog)[..., None] * tint
    lay = cv2.resize(np.clip(lay, 0, 255).astype(np.uint8), (W, H), interpolation=cv2.INTER_CUBIC)
    return cv2.add(fr, lay)


# ============ text ============
AL_ = 1.13


def anton(lines, size, cx, cy, maxw=900, fill=WHITE, stroke=7, shadow=16):
    f, s = fit(lines, ANTON, size, maxw)
    return layout(lines, f, cx, cy, fill=fill, stroke=stroke, shadow=shadow, lh=int(s * AL_), key=('A', s)), s


def W_(line, idx): return [wt(line, i) for i in idx]


BL = []
# ---- hook: "You are fighting the wrong enemy." (text above and below the two faces) ----
h1, _ = anton([['YOU', 'ARE', 'FIGHTING']], 150, CX, 400, 940)
h3, _ = anton([['THE', 'WRONG']], 200, CX, 1150)
h4, _ = anton([[('ENEMY.', RED)]], 340, CX, 1400)
BL.append(Block(h1 + h3 + h4, [0.0, wt('hook', 1), wt('hook', 2), wt('hook', 3), wt('hook', 4), wt('hook', 5)], tS['s1'] - 0.12, fo=0.08))
# ---- s1: "Eighty rats fell into a dry well." ----
a1, _ = anton([[('80', GOLD), 'RATS']], 300, CX, 520)
a2, _ = anton([['FELL', 'INTO', 'A']], 140, CX, 735)
a3, _ = anton([['DRY', 'WELL.']], 210, CX, 900)
BL.append(Block(a1 + a2 + a3, W_('s1', range(7)), tS['s2'] - 0.10, fo=0.08))
# ---- s2: "The food ran out, and there was no way up." ----
b1, _ = anton([['THE', 'FOOD']], 190, CX, 560)
b1b, _ = anton([['RAN', ('OUT,', RED)]], 230, CX, 770)
BL.append(Block(b1 + b1b, W_('s2', range(4)), T_S2B - 0.04, fo=0.06))
b2, _ = anton([['AND', 'THERE', 'WAS']], 120, CX, 800)
b3, _ = anton([['NO', 'WAY', ('UP.', RED)]], 250, CX, 990)
BL.append(Block(b2 + b3, W_('s2', range(4, 10)), tS['s3'] - 0.10, fo=0.08))
# ---- s3: "So they turned on each other." ----
c1, _ = anton([['SO', 'THEY']], 130, CX, 400)
c2, _ = anton([[('TURNED', RED)]], 320, CX, 610)
c3, _ = anton([['ON', 'EACH', 'OTHER.']], 150, CX, 830)
BL.append(Block(c1 + c2 + c3, W_('s3', range(6)), tS['s4'] - 0.10, fo=0.08))
# ---- s4: "That's the divide trap." ----
d1, _ = anton([[('THEY', GOLD), ('CALL', GOLD), ('IT', GOLD), ('THE', GOLD)]], 120, CX, 620)
d2, _ = anton([['DIVIDE']], 330, CX, 870)
d3, _ = anton([[('TRAP.', RED)]], 420, CX, 1250)
BL.append(Block(d1 + d2 + d3, W_('s4', range(6)), tS['s5'] - 0.10, fo=0.10))
# ---- s5: "The enemy never has to touch you." ----
e1, _ = anton([['THE', ('ENEMY', RED)]], 190, CX, 1010)
e2, _ = anton([['NEVER', 'HAS', 'TO']], 150, CX, 1200)
e3, _ = anton([['TOUCH', 'YOU.']], 210, CX, 1390)
BL.append(Block(e1 + e2 + e3, W_('s5', range(7)), tS['s6'] - 0.08, fo=0.08))
# ---- s6: "He just gets you fighting / your wife. / Your brother. / Your own church." ----
f1, _ = anton([['HE', 'JUST', 'GETS', 'YOU']], 130, CX, 1100)
f2, _ = anton([[('FIGHTING', RED)]], 270, CX, 1300)
BL.append(Block(f1 + f2, W_('s6', range(5)), T_WIFE - 0.03, fo=0.05))
f3, _ = anton([['YOUR']], 130, CX, 340); f4, _ = anton([[('WIFE.', GOLD)]], 340, CX, 570)
BL.append(Block(f3 + f4, W_('s6', (5, 6)), T_BRO - 0.03, fo=0.05))
f5, _ = anton([['YOUR']], 130, CX, 330); f6, _ = anton([[('BROTHER.', GOLD)]], 240, CX, 510)
BL.append(Block(f5 + f6, W_('s6', (7, 8)), T_CHURCH - 0.03, fo=0.05))
f7, _ = anton([['YOUR', 'OWN']], 140, CX, 1240); f8, _ = anton([[('CHURCH.', GOLD)]], 300, CX, 1440)
BL.append(Block(f7 + f8, W_('s6', (9, 10, 11)), tS['v1'] - 0.10, fo=0.08))
# ---- verses ----
VF = font(LORAI, 100, 600)
LF = font(MONT, 44, 800)


def verse(text, cy, line_id, label, maxw=920):
    lines = wrap(text, VF, maxw); lh = 136
    toks = [ln.split() for ln in lines]
    L = layout(toks, VF, W / 2, cy, fill=WARM, stroke=3, shadow=18, lh=lh, key='v100', sh_alpha=240)
    n = sum(len(t) for t in toks)
    assert n == len(AL[line_id]['heard']), (line_id, n, len(AL[line_id]['heard']))
    times = [wt(line_id, i) for i in range(n)]
    top = cy - lh * len(lines) / 2.0 - 78
    lab = layout([[label]], LF, W / 2, top, fill=GOLD, stroke=3, shadow=10, track=7, key='lab')
    return L, times, lab


v1L, v1t, v1lab = verse('For we wrestle not against flesh and blood.', 1000, 'v1', 'EPHESIANS 6:12')
BL.append(Block(v1L, v1t, tS['s7'] - 0.12, style='soft', fo=0.12))
BL.append(Block(v1lab, [tS['v1'] + 0.02], tS['s7'] - 0.12, style='soft', fo=0.12))
v2L, v2t, v2lab = verse('The snare is broken, and we are escaped.', 1420, 'v2', 'PSALM 124:7')
BL.append(Block(v2L, v2t, tS['pr'] - 0.14, style='soft', fo=0.14))
BL.append(Block(v2lab, [tS['v2'] + 0.02], tS['pr'] - 0.14, style='soft', fo=0.14))
# ---- s7: "The one beside you is not your enemy. / They're stuck in the same well you are." ----
g1, _ = anton([['THE', 'ONE', 'BESIDE', 'YOU']], 130, CX, 450)
g2, _ = anton([['IS', ('NOT', RED), 'YOUR']], 190, CX, 630)
g3, _ = anton([['ENEMY.']], 270, CX, 830)
BL.append(Block(g1 + g2 + g3, W_('s7', range(8)), T_S7B - 0.05, fo=0.10))
g4, _ = anton([['BECAUSE', "THEY'RE", 'STUCK']], 120, CX, 1230)
g5, _ = anton([['IN', 'THE', ('SAME', GOLD), ('WELL', GOLD)]], 190, CX, 1390, 960)
g6, _ = anton([['YOU', 'ARE.']], 150, CX, 1560)
BL.append(Block(g4 + g5 + g6, W_('s7', range(8, 17)), tS['s8'] - 0.10, fo=0.10))
# ---- s8: "So quit swinging, and look up." ----
i1, _ = anton([['SO', 'QUIT', 'SWINGING,']], 140, CX, 600)
i2, _ = anton([['AND']], 110, CX, 735)
i3, _ = anton([[('LOOK', GOLD), ('UP.', GOLD)]], 340, CX, 940)
BL.append(Block(i1 + i2 + i3, W_('s8', range(6)), tS['v2'] - 0.10, fo=0.10))
# ---- prayer (soft, Montserrat, in the sky) ----
PF = font(MONT, 80, 800)
PK = dict(fill=WHITE, stroke=4, shadow=14, track=3, lh=112, key='p80', sh_alpha=235)
p1 = layout([['LORD,', 'TURN', 'US', 'BACK'], ['TO', 'EACH', 'OTHER,']], PF, CX, 430, **PK)
BL.append(Block(p1, W_('pr', range(7)), wt('pr', 7) - 0.05, style='soft', fo=0.10))
p2 = layout([['AND', 'BACK', 'TO', ('YOU.', GOLD)]], PF, CX, 430, **PK)
BL.append(Block(p2, W_('pr', range(7, 11)), T_PRB - 0.02, style='soft', fo=0.12))
p3 = layout([['IN', ("JESUS'", GOLD), 'NAME,'], [('AMEN.', GOLD)]], PF, CX, 430, **PK)
BL.append(Block(p3, W_('pr', range(11, 15)), tS['cta'] - 0.12, style='soft', fo=0.12))
# ---- close: "Type amen, and send this to the one you've been fighting with." ----
k1, _ = anton([['TYPE', ('AMEN', GOLD)]], 250, CX, 450)
k2, _ = anton([['AND', 'SEND', 'THIS', 'TO']], 120, CX, 1380)
k3, _ = anton([['THE', 'ONE', "YOU'VE", 'BEEN']], 110, CX, 1500)
k4, _ = anton([[('FIGHTING', RED), 'WITH.']], 150, CX, 1630)
BL.append(Block(k1 + k2 + k3 + k4, W_('cta', range(12)), TOTAL + 1.0, fo=0.10))

VIG_MID = vignette(0.70, 2.0, band=(980, 420, 0.48))      # title on fire
VIG_V1 = vignette(0.72, 2.0, band=(960, 320, 0.30))
_VG = {}
def vg(cy):
    if cy not in _VG: _VG[cy] = vignette(0.58, 2.0, band=(cy, 300, 0.42) if cy else None)
    return _VG[cy]


def shake(fr, k, seed):
    r = np.random.default_rng(seed)
    return np.roll(np.roll(fr, int(r.integers(-16, 17) * k), axis=1), int(r.integers(-22, 23) * k), axis=0)


def smooth(p): return eio(clamp(p))


def shot_frame(s, t):
    name, t0, t1, a, b, grade, band = s
    u = clamp((t - t0) / max(t1 - t0, 1e-3)); u = u * (0.7 + 0.3 * u)          # eases out of the cut, keeps moving
    c = [a[i] + (b[i] - a[i]) * u for i in range(6)]
    fl = 1.0 + 0.030 * math.sin(t * 7.3) + 0.018 * math.sin(t * 13.1 + 1.0)    # torch flicker
    return still(name, grade).frame(c[0], c[1], c[2], c[3], c[4], c[5], bright=fl)


HITS = [(0.0, 0.22, 0.55, True), (wt('hook', 5), 0.24, 0.90, True), (tS['s1'] - 0.06, 0.14, 0.30, False), (wt('s3', 2), 0.22, 0.80, True),
        (wt('s4', 4), 0.16, 0.45, False), (wt('s4', 5), 0.28, 1.00, True),
        (T_WIFE, 0.14, 0.40, False), (T_BRO, 0.14, 0.40, False), (T_CHURCH, 0.16, 0.50, False), (tTRI, 0.14, 0.20, False)]


def frame_at(t, i):
    g = smooth((t - (tTRI - 0.3)) / 1.2)                       # 0 red/dread -> 1 gold
    # ---- background ----
    if tS['s4'] - 0.05 <= t < tS['s5'] - 0.05:                 # title slam on fire
        pt = 0.5 * (1 + math.sin(t * 2 * math.pi * 1.25))
        k = clamp((t - wt('s4', 5)) / 0.5)
        fr = fire_bg(t, 0.0, 0.70 + 0.10 * pt + 0.25 * math.exp(-max(0, t - wt('s4', 5)) * 5) * (t >= wt('s4', 5)))
        fr = mul(fr, VIG_MID)
    elif tS['v1'] - 0.05 <= t < tS['s7'] - 0.05:               # verse 1 on quiet embers, turning gold
        gg = smooth((t - tS['v1']) / 1.6) * 0.75
        fr = fire_bg(t, gg, 0.50 + 0.10 * gg, beam=0.55 * smooth((t - tS['v1']) / 1.2))
        fr = mul(fr, VIG_V1)
    else:
        cur = None; prev = None
        for n, s in enumerate(SHOTS):
            if s[1] <= t < s[2]: cur = s; prev = SHOTS[n - 1] if n else None; break
        if cur is None: cur = SHOTS[-1]; prev = SHOTS[-2]
        fr = shot_frame(cur, t)
        xf = XF.get(cur[0], 0.0)
        if xf and prev is not None and prev[0] != cur[0] and t < cur[1] + xf:
            q = smooth((t - cur[1]) / xf); pf = shot_frame(prev, t)
            fr = cv2.addWeighted(pf, 1 - q, fr, q, 0)
        emb = 0.55 if g < 0.5 else 0.85
        fr = atmosphere(fr, t, g, emb, 0.16 if g < 0.5 else 0.10)
        fr = mul(fr, vg(cur[6]))
    # gold burst on "broken"
    if tTRI - 0.10 <= t < tTRI + 0.9:
        bk = (t - (tTRI - 0.10)) / 0.10 if t < tTRI else math.exp(-(t - tTRI) / 0.28)
        fr = cv2.addWeighted(fr, 1.0, np.full_like(fr, (255, 236, 170)), 0.62 * clamp(bk), 0)
    fr = grain(fr, i, 5.0)
    # ---- text ----
    for b in BL: b.draw(fr, t)
    brand(fr, 0.66)
    # ---- hits ----
    for t0, dur, k, gl in HITS:
        if t0 <= t < t0 + dur:
            kk = k * (1 - (t - t0) / dur)
            if gl: fr = glitch(fr, kk, i)
            fr = shake(fr, kk, i + 99)
    if t > TOTAL - 0.40: fr = cv2.convertScaleAbs(fr, alpha=max(0.0, (TOTAL - t) / 0.40))
    return fr


if __name__ == '__main__':
    if sys.argv[1] == 'prev':
        os.makedirs('prev', exist_ok=True)
        for s in sys.argv[2:]:
            t = float(s); fr = frame_at(t, int(t * FPS)); Image.fromarray(fr).save(f'prev/f_{t:05.2f}.jpg', quality=88)
    else:
        n = int(round(TOTAL * FPS)); part, parts = int(sys.argv[2]), int(sys.argv[3])
        i0, i1 = n * part // parts, n * (part + 1) // parts
        wr = writer(f'seg{part}.tmp.mp4')
        for i in range(i0, i1):
            wr.stdin.write(frame_at(i / FPS, i).tobytes())
            if (i - i0) % 150 == 0: print('part', part, 'frame', i, '/', i1, flush=True)
        wr.stdin.close(); wr.wait(); os.rename(f'seg{part}.tmp.mp4', f'seg{part}.mp4'); print('frames', i1 - i0)
