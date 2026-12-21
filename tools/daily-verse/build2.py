#!/usr/bin/env python3
"""Daily prayer Shorts in the two winning styles (Dec 16 2026, Neko: "use that style", "I don't want to repeat same pictures").
Morning = "Morning prayer for divine favor" (1,700 views): golden moving footage, every word on screen, the spoken word lit, a full prayer.
Night   = "Psalm 91:1 Bible verse for sleep" (951 views): near black, candle gold, serif words arriving as they are said, quiet rain.
Usage: KOKORO_DIR=<model dir> python3 build2.py eps/m-2026-12-21.json clips.json footage_dir out.mp4 [--audio-only | --still t1,t2,...]
clips.json: {"m-2026-12-21": ["WALK_18089046", ...]} in shot order: hook, verse, (verse 2), line or reference, prayer x3, close.
Every clip is used once per batch (usecheck.py). Voice sounds come from FIX in build.py."""
import json, os, re, subprocess, sys, math
import numpy as np, soundfile as sf, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
cv2.setNumThreads(1)
W, H, FPS = 1080, 1920, 30
HERE = os.path.dirname(os.path.abspath(__file__))
epf, clipf, FD, OUT = sys.argv[1:5]; FLAG = sys.argv[5:]
ep = json.load(open(epf)); ID = os.path.basename(epf)[:-5]; NIGHT = ID[0] == 'n'
clips = json.load(open(clipf))[ID]
G = '/usr/share/fonts/truetype/google-fonts/'
SANS, SERB, SERI, SANM = G+'Poppins-Bold.ttf', G+'ofl/crimsontext/CrimsonText-SemiBold.ttf', G+'ofl/crimsontext/CrimsonText-SemiBoldItalic.ttf', G+'Poppins-Medium.ttf'
GOLD, WHITE, CREAM = (255, 205, 92), (255, 255, 255), (246, 236, 214)
SR = 24000
# ---------- voice, sentence by sentence, with a time for every word ----------
src = open(os.path.join(HERE, 'build.py')).read(); ns = {}
from kokoro_onnx import Kokoro
KD = os.environ.get('KOKORO_DIR', '.'); k = Kokoro(f'{KD}/kokoro-v1.0.onnx', f'{KD}/voices-v1.0.bin')
ns.update(re=re, k=k, __name__='x'); exec(src[src.index('FIX = {'):src.index('def wrap')], ns); speak = ns['speak']
SPEED = ep.get('speed', 0.96)
def weight(w):
    p = k.tokenizer.phonemize(re.sub(r"[^A-Za-z']", '', w) or 'a', 'en-us')
    return len(re.sub(r'[ˈˌ ]', '', p)) + 1.2 + (p.count('ː') * 0.4)
def sentence(text):
    a, sr = speak(text, 'am_michael', SPEED); a = np.asarray(a, np.float32); assert sr == SR
    n = int(.01*SR); e = np.sqrt(np.convolve(a*a, np.ones(n*2)/(n*2), 'same'))[::n]; th = max(e.max()*.035, 1e-4); on = np.where(e > th)[0]
    s0, s1 = max(0, on[0]-2), min(len(e), on[-1]+5); a = a[s0*n:s1*n]; e = e[s0:s1]; D = len(a)/SR
    words = text.split(); ws = [weight(w) for w in words]
    quiet = []; i = 0
    while i < len(e):
        if e[i] < th:
            j = i
            while j < len(e) and e[j] < th: j += 1
            if j-i >= 8 and i > 5 and j < len(e)-5: quiet.append((i/100, j/100))
            i = j
        else: i += 1
    brk = [i for i, w in enumerate(words[:-1]) if re.search(r'[,;:.?!]$', w)]
    # match punctuation marks to quiet gaps in order, best total fit; a comma read straight through gets no gap
    voiced = D - sum(b-a_ for a_, b in quiet); tot = sum(ws)
    vt = [quiet[q][0] - sum(y-x for x, y in quiet[:q]) for q in range(len(quiet))]; nb, nq = len(brk), len(quiet)
    best = [[(0.0, None)]*(nq+1) for _ in range(nb+1)]
    for i in range(nb-1, -1, -1):
        for q in range(nq-1, -1, -1):
            gain = .75 - abs(vt[q]-voiced*sum(ws[:brk[i]+1])/tot) + min(.5, quiet[q][1]-quiet[q][0]) + (.2 if re.search(r'[;:.]$', words[brk[i]]) else 0)
            best[i][q] = max((best[i+1][q][0], 'b'), (best[i][q+1][0], 'q'), (best[i+1][q+1][0]+gain, 'm') if gain > .1 else (-1, 'q'))
    marks = []; i = q = 0
    while i < nb and q < nq:
        mv = best[i][q][1]
        if mv == 'm': marks.append((brk[i], quiet[q])); i += 1; q += 1
        elif mv == 'b': i += 1
        else: q += 1
    out = []; st = 0.0; i0 = 0
    for b, (qa, qb) in marks + [(len(words)-1, (D, D))]:
        seg = ws[i0:b+1]; t = st
        for w, x in zip(words[i0:b+1], seg):
            d = (qa-st)*x/sum(seg); out.append([w, t, t+d]); t += d
        st = qb; i0 = b+1
    return a, out
def sents(t): return [s for s in re.split(r'(?<=[.?!])\s+', t.strip()) if s]
track = []; T = 0.35; items = []   # items: (kind, words[[w,t0,t1]], t0, t1)
def sil(d): track.append(np.zeros(int(d*SR), np.float32))
sil(T)
PAUSE = {'hook': .45, 'verse': .40, 'ref': .65 if not NIGHT else .9, 'line': .65, 'prayer': .75, 'cta': .9}
for l in ep['lines']:
    ww = []; t0 = T; ss = sents(l['say'])
    for j, s in enumerate(ss):
        a, w = sentence(s); track.append(a); ww += [[x, T+p, T+q] for x, p, q in w]; T += len(a)/SR
        if j < len(ss)-1: g = .34 if not NIGHT else .46; sil(g); T += g
    items.append((l['k'], ww, t0, T, l)); g = PAUSE[l['k']]; sil(g); T += g
DUR = T + .25; sil(.25); voice = np.concatenate(track)
# align/<id>.json: word number -> second, where a listening pass (transcribe.yml) heard a word more than 0.3 s from the guess
if os.path.exists(f'{HERE}/align/{ID}.json'):
    fx = json.load(open(f'{HERE}/align/{ID}.json')); flat = [w for it in items for w in it[1]]
    for q, t in fx.items(): flat[int(q)][1] = t
    for q in range(1, len(flat)): flat[q][1] = max(flat[q][1], flat[q-1][1]+.04)
tmp = f'/tmp/b2_{ID}'; os.makedirs(tmp, exist_ok=True); sf.write(f'{tmp}/v.wav', voice, SR)
print(ID, 'dur %.1f' % DUR, ' '.join('%s@%.1f' % (x[0], x[2]) for x in items), flush=True)
json.dump([[i[0], i[1]] for i in items], open(f'{tmp}/words.json', 'w'))
if '--audio-only' in FLAG: sys.exit()
# on-screen words come from the printed text (capitals, LORD), timing from the spoken ones
def shown_words(l, ww):
    b = l['big'].split()
    return [[b[i], *ww[i][1:]] for i in range(len(ww))] if len(b) == len(ww) else ww
# ---------- groups of words on screen ----------
def chunks(ww, mx, hard):
    out = [[]]
    for i, w in enumerate(ww):
        out[-1].append(w); n = len(out[-1]); end = re.search(r'[.?!]$', w[0]); mid = re.search(r'[,;:]$', w[0])
        rest = 0
        for x in ww[i+1:]:
            rest += 1
            if re.search(r'[.?!]$', x[0]): break
        if end or (mid and n >= mx*.45 and rest > 1) or (n >= hard and rest > 2): out.append([])
    return [c for c in out if c]
groups = []  # dict(words, t0, t1, style)
for k_, ww, a, b, l in items:
    if k_ == 'hook': groups.append(dict(w=shown_words(l, ww), st='hook'))
    elif k_ == 'verse':
        sw = shown_words(l, ww); n = len(sw); parts = [sw]
        if n > 24:
            cuts = [i+1 for i, w in enumerate(sw[:-1]) if re.search(r'[:;.?]$', w[0])] or [i+1 for i, w in enumerate(sw[:-1]) if w[0].endswith(',')]
            want = 3 if n > 42 else 2; parts = []; last = 0
            for q in range(1, want):
                c = min([c for c in cuts if c > last+3], key=lambda c: abs(c-n*q/want)); parts.append(sw[last:c]); last = c
            parts.append(sw[last:])
        for p in parts: groups.append(dict(w=p, st='verse'))
    elif k_ == 'ref': groups.append(dict(w=[[l['big'], a, a+.3]], st='ref'))
    elif k_ == 'line': groups.append(dict(w=shown_words(l, ww), st='line'))
    elif k_ == 'prayer':
        for c in chunks(ww, 8 if NIGHT else 6, 10 if NIGHT else 7): groups.append(dict(w=c, st='prayer'))
    else: groups.append(dict(w=[[l['big'], a, a+.4]], st='cta', small=l['small'], ts=next((w[1] for w in ww if w[0].startswith('Type')), a+1)))
for i, g in enumerate(groups):
    g['t0'] = g['w'][0][1] - .12; nx = groups[i+1]['w'][0][1]-.12 if i+1 < len(groups) else DUR
    g['t1'] = nx
# ---------- layers ----------
FONT = {}
def font(p, s): return FONT.setdefault((p, s), ImageFont.truetype(p, s))
def layout(words, f, mw, d):
    sp = d.textlength(' ', font=f); rows = [[]]; x = 0
    for i, w in enumerate(words):
        wl = d.textlength(w, font=f)
        if rows[-1] and x+wl > mw: rows.append([]); x = 0
        rows[-1].append((i, x, wl)); x += wl+sp
    return [(r, r[-1][1]+r[-1][2]) for r in rows]
def balanced(words, f, mw, d):
    n = len(layout(words, f, mw, d)); lo, hi = mw*.45, mw
    while hi-lo > 8:
        m = (lo+hi)/2
        if len(layout(words, f, m, d)) <= n and max(x[1] for x in layout(words, f, m, d)) <= m+1: hi = m
        else: lo = m
    return layout(words, f, hi, d)
dd = ImageDraw.Draw(Image.new('RGB', (4, 4)))
CY = 900
def prep(g):
    st = g['st']; words = [w[0] for w in g['w']]
    if st in ('ref', 'cta'): words = words[0].split()
    n = len(' '.join(words))
    if st == 'hook': fp, s, mw = (SERB, 128, 900) if NIGHT else (SANS, 112, 930)
    elif st == 'verse': fp, s, mw = SERB, (112 if n < 60 else 102 if n < 110 else 92 if n < 150 else 82), 940
    elif st == 'line': fp, s, mw = SANS, (78 if n < 60 else 70), 900
    elif st == 'prayer': fp, s, mw = (SERI, 96, 880) if NIGHT else (SANS, 92, 920)
    elif st == 'ref': fp, s, mw = SERB, 104, 960
    else: fp, s, mw = (SERB, 124, 900) if NIGHT else (SANS, 104, 920)
    f = font(fp, s); rows = balanced(words, f, mw, dd); lh = int(s*(1.16 if fp != SANS else 1.24)); hh = len(rows)*lh
    y0 = CY-hh//2; g['box'] = (max(0, y0-60), min(H, y0+hh+(230 if st in ('cta',) else 90)))
    pos = {}
    for r, (row, wl) in enumerate(rows):
        for i, x, _ in row: pos[i] = ((W-wl)/2+x, y0+r*lh)
    g.update(f=f, pos=pos, ws=words, n=len(words)); g['lay'] = {}
def layer(g, cur, small=False):
    """BGR premultiplied + inverse alpha (3 channel) for the box, with words up to cur said and cur lit."""
    key = (cur, small)
    if key in g['lay']: return g['lay'][key]
    y0, y1 = g['box']; st = g['st']
    ink = Image.new('RGBA', (W, y1-y0), (0, 0, 0, 0)); d = ImageDraw.Draw(ink); sh = Image.new('L', (W, y1-y0), 0); sd = ImageDraw.Draw(sh)
    reveal = NIGHT and st in ('verse', 'prayer', 'hook')
    for i, w in enumerate(g['ws']):
        x, y = g['pos'][i]; y -= y0
        if st in ('ref',): c, a = GOLD, 255
        elif st == 'cta': c, a = (GOLD if NIGHT else WHITE), 255
        elif i > cur: c, a = WHITE, (0 if reveal else 170 if st in ('verse', 'line') else 235)
        elif i == cur: c, a = GOLD, 255
        else: c, a = (CREAM if NIGHT else WHITE), 255
        if a:
            d.text((x, y), w, font=g['f'], fill=c+(a,)); sd.text((x, y+3), w, font=g['f'], fill=min(a, 235), stroke_width=0 if NIGHT else 5)
    if small:
        fs = font(SANM, 46); yy = max(p[1] for p in g['pos'].values()) + g['f'].size*1.5 - y0
        for row, wl in balanced(g['small'].split(), fs, 820, dd):
            for i, x, _ in row:
                w = g['small'].split()[i]; d.text(((W-wl)/2+x, yy), w, font=fs, fill=(CREAM if NIGHT else GOLD)+(255,)); sd.text(((W-wl)/2+x, yy+2), w, font=fs, fill=220, stroke_width=3)
            yy += 62
    a = np.array(sh); q = cv2.resize(a, None, fx=.25, fy=.25, interpolation=cv2.INTER_AREA); q = cv2.resize(cv2.GaussianBlur(q, (0, 0), 4.5), (W, y1-y0))
    s = cv2.max(cv2.convertScaleAbs(q, alpha=1.15), cv2.convertScaleAbs(cv2.GaussianBlur(a, (0, 0), 3), alpha=.8))
    I = np.array(ink); ia = I[..., 3]; inv = cv2.multiply(255-ia, 255-cv2.convertScaleAbs(s, alpha=.86), scale=1/255)
    fg = cv2.multiply(I[..., 2::-1], cv2.merge([ia]*3), scale=1/255)
    g['lay'][key] = (fg, cv2.merge([inv]*3)); return g['lay'][key]
for g in groups: prep(g)
# brand: fixed all the way through
br = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(br)
def spaced(y, t, f, c, gap):
    wl = sum(d.textlength(ch, font=f) for ch in t)+gap*(len(t)-1); x = (W-wl)/2
    for ch in t: d.text((x, y), ch, font=f, fill=c, anchor='lm', stroke_width=0); x += d.textlength(ch, font=f)+gap
    return wl
if NIGHT:
    spaced(300, ep['label'].upper(), font(SANM, 34), GOLD+(235,), 5); d.line([(W/2-60, 350), (W/2+60, 350)], fill=GOLD+(200,), width=3)
else:
    spaced(290, 'MORNING PRAYER', font(SANS, 42), WHITE+(245,), 7); d.line([(W/2-60, 338), (W/2+60, 338)], fill=GOLD+(255,), width=4)
spaced(1500, 'BLESSED PRAYERS', font(SANM, 32), (CREAM if NIGHT else WHITE)+(230,), 8)
ba = np.array(br); bs = cv2.GaussianBlur(ba[..., 3], (0, 0), 7); BI = cv2.merge([cv2.multiply(255-ba[..., 3], 255-cv2.convertScaleAbs(bs, alpha=1.6), scale=1/255)]*3)
BF = cv2.multiply(ba[..., 2::-1], cv2.merge([ba[..., 3]]*3), scale=1/255); BR = [(250, 370), (1465, 1535)]
# shade: darker where the words sit, plus edges
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); band = np.exp(-((yy-CY)/520)**2)
if NIGHT:
    r = np.hypot((xx-W/2)/(W*.75), (yy-CY)/(H*.5)); M_ = np.clip(.60-.14*band-.24*r, .14, 1)
    glow = np.exp(-(np.hypot((xx-W/2)/620, (yy-1120)/760))**2); GL = np.stack([glow*8, glow*22, glow*40], -1).astype(np.uint8)
else: M_ = np.clip(1.0-.40*band-.10*np.abs(yy-H/2)/(H/2), .3, 1); GL = None
MASK = cv2.merge([(M_*255).astype(np.uint8)]*3)
def grade(f):
    if NIGHT:   # pull colour toward candle light
        g_ = cv2.cvtColor(cv2.cvtColor(f, cv2.COLOR_BGR2GRAY), cv2.COLOR_GRAY2BGR); g_ = cv2.multiply(g_, (.62, .86, 1.12, 1)); f = cv2.addWeighted(f, .45, g_, .55, 0)
    else: f = cv2.multiply(f, (.93, 1.0, 1.05, 1))
    f = cv2.multiply(f, MASK, scale=1/255); return cv2.add(f, GL) if GL is not None else f
# ---------- shots ----------
t_of = {}
for g in groups: t_of.setdefault(g['st'], []).append(g['t0'])
pr = [g for g in groups if g['st'] == 'prayer']; starts = [0.0]; v = t_of['verse']; starts.append(v[0])
pre = [t_of['ref'][0]] if NIGHT else ([v[len(v)//2]] if len(v) > 1 else []) + [t_of['ref'][0]]
starts += pre; tail = [t_of['cta'][0]]; np_ = len(clips) - len(starts) - 1
p0, p1 = pr[0]['t0'], t_of['cta'][0]
sent_starts = [g['t0'] for i, g in enumerate(pr) if i == 0 or re.search(r'[.?!]$', pr[i-1]['w'][-1][0])]
ps = [p0]
for q in range(1, np_):
    want = p0+(p1-p0)*q/np_; c = [s for s in sent_starts if s > ps[-1]+2.5]; ps.append(min(c or [want], key=lambda s: abs(s-want)))
starts += ps + tail; assert len(starts) == len(clips), (len(starts), len(clips))
XF = .6 if NIGHT else .45
class Shot:
    def __init__(s, name, a, b):
        s.c = cv2.VideoCapture(f'{FD}/{name}.mp4'); s.n = int(s.c.get(7)); s.a, s.b = a, b; need = (b-a)*FPS+2; s.name = name
        s.rate = min(1.0, (s.n-3)/need); s.i = -1; s.off = max(0, min(int((s.n-need)*.35), s.n-need-1)) if s.rate == 1 else 0; s.f = None
        if s.rate < .8: print('  SLOW', name, round(s.rate, 2), 'needs', round(b-a, 1))
        if s.off: s.c.set(cv2.CAP_PROP_POS_FRAMES, s.off)
    def at(s, t):
        want = min(int((t-s.a)*FPS*s.rate), s.n-int(s.off)-2)
        while s.i < want:
            ok, f = s.c.read()
            if not ok: break
            s.f = f; s.i += 1
        z = 1.0+.055*(t-s.a)/(s.b-s.a); M = np.float32([[z, 0, W/2*(1-z)], [0, z, H/2*(1-z)]]); return cv2.warpAffine(s.f, M, (W, H), flags=cv2.INTER_LINEAR)
shots = [Shot(n, max(0, st-XF/2), (starts[i+1] if i+1 < len(starts) else DUR)+XF/2) for i, (n, st) in enumerate(zip(clips, starts))]
print('  shots', [round(s.b-s.a, 1) for s in shots], flush=True)
def paste(f, y0, y1, fg, inv): roi = f[y0:y1]; cv2.add(cv2.multiply(roi, inv, scale=1/255), fg, dst=roi)
FADEW = .28 if NIGHT else .10
def frame(t):
    act = [s for s in shots if s.a <= t < s.b] or [shots[-1]]; f = act[0].at(t)
    if len(act) > 1: x = (t-act[1].a)/(act[0].b-act[1].a); f = cv2.addWeighted(f, 1-x, act[1].at(t), x, 0)
    f = grade(f); g = next((g for g in groups if g['t0'] <= t < g['t1']), None)
    if g:
        tm = [w[1] for w in g['w']]; cur = max([i for i, x in enumerate(tm) if x <= t+.03], default=-1); sm = 'ts' in g and t >= g['ts']-.1
        if g['st'] in ('ref', 'cta'): cur = 0
        fg, inv = layer(g, cur, sm)
        if cur >= 0 and g['st'] not in ('ref', 'cta'):
            x = (t+.03-tm[cur])/FADEW
            if x < 1: f0, i0 = layer(g, cur-1, sm); fg = cv2.addWeighted(f0, 1-x, fg, x, 0); inv = cv2.addWeighted(i0, 1-x, inv, x, 0)
        o = min(1, (t-g['t0'])/(.30 if NIGHT else .12), (g['t1']-t)/(.22 if NIGHT else .08)) if g is not groups[-1] else min(1, (t-g['t0'])/.3)
        if g is groups[0]: o = 1 if t < g['t1']-.2 else o
        if o < 1: fg = cv2.convertScaleAbs(fg, alpha=o); inv = cv2.addWeighted(inv, o, np.full_like(inv, 255), 1-o, 0)
        paste(f, *g['box'], fg, inv)
    for y0, y1 in BR: paste(f, y0, y1, BF[y0:y1], BI[y0:y1])
    return f
if '--still' in FLAG:
    for x in FLAG[FLAG.index('--still')+1].split(','): cv2.imwrite(f'{tmp}/s{float(x):05.1f}.jpg', frame(float(x)))
    sys.exit()
N_ = int(DUR*FPS)
af = '[1:a]aresample=48000,highpass=f=70,acompressor=threshold=-20dB:ratio=2.2:attack=8:release=160[v];'
if NIGHT: af += f"anoisesrc=d={DUR:.2f}:c=pink:r=48000:a=0.5:seed=7,highpass=f=350,lowpass=f=5200,volume=-32dB,afade=in:d=1.5,afade=out:st={DUR-1.6:.2f}:d=1.6[r];[v][r]amix=2:normalize=0[m];[m]"
else: af += '[v]'
af += 'pan=stereo|c0=c0|c1=c0,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[a]'
p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', f'{tmp}/v.wav',
    '-filter_complex', af, '-map', '0:v', '-map', '[a]', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '21', '-maxrate', '5M', '-bufsize', '10M', '-pix_fmt', 'yuv420p',
    '-c:a', 'aac', '-b:a', '160k', '-t', f'{N_/FPS:.3f}', '-movflags', '+faststart', OUT], stdin=subprocess.PIPE)
for i in range(N_): p.stdin.write(frame(i/FPS).tobytes())
p.stdin.close(); assert p.wait() == 0; print('built', OUT, flush=True)
