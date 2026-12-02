#!/usr/bin/env python3
"""TJ-009 Pinterest pins K1-K7, 1000x1500 JPEG. Built Dec 2 2026. $0 (Pillow)."""
import os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

S = 2                       # supersample
W, H = 1000 * S, 1500 * S
OUT = '/home/claude/pins/out'
SRC = '/home/claude/pins/src'
UP = '/mnt/user-data/uploads/Claude-Work'
os.makedirs(OUT, exist_ok=True)

LORA = '/usr/share/fonts/truetype/google-fonts/Lora-Variable.ttf'
LORA_I = '/usr/share/fonts/truetype/google-fonts/Lora-Italic-Variable.ttf'
INTER = '/usr/share/fonts/opentype/inter/Inter-%s.otf'
INTERD = '/usr/share/fonts/opentype/inter/InterDisplay-%s.otf'

GOLD = (203, 170, 108)
CREAM = (246, 238, 222)
PAPER = (252, 248, 239)
INK = (28, 35, 64)
GREY = (120, 124, 140)


def lora(size, weight='Bold', italic=False):
    f = ImageFont.truetype(LORA_I if italic else LORA, int(size * S))
    try:
        names = f.get_variation_names()
        want = weight.encode() if names and isinstance(names[0], bytes) else weight
        if italic:
            cand = [n for n in names if weight.lower() in (n.decode() if isinstance(n, bytes) else n).lower()]
            f.set_variation_by_name(cand[0] if cand else names[0])
        else:
            f.set_variation_by_name(want)
    except Exception as e:  # static fallback
        print('font variation note:', e, file=sys.stderr)
    return f


def inter(size, weight='SemiBold', display=False):
    return ImageFont.truetype((INTERD if display else INTER) % weight, int(size * S))


def tw(d, text, font, track=0):
    if not track:
        return d.textlength(text, font=font)
    return sum(d.textlength(c, font=font) for c in text) + track * S * (len(text) - 1)


def draw_text(d, x, y, text, font, fill, track=0, anchor='l'):
    """anchor: l / c / r on x; y is top."""
    w = tw(d, text, font, track)
    if anchor == 'c':
        x -= w / 2
    elif anchor == 'r':
        x -= w
    if not track:
        d.text((x, y), text, font=font, fill=fill)
        return w
    for c in text:
        d.text((x, y), c, font=font, fill=fill)
        x += d.textlength(c, font=font) + track * S
    return w


def wrap(d, text, font, maxw, track=0):
    words, lines, cur = text.split(), [], ''
    for w in words:
        t = (cur + ' ' + w).strip()
        if tw(d, t, font, track) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def para(d, x, y, text, font, fill, maxw, lh, anchor='l', track=0):
    for ln in wrap(d, text, font, maxw, track):
        draw_text(d, x, y, ln, font, fill, track, anchor)
        y += lh
    return y


def gradient(top, bot):
    im = Image.new('RGB', (W, H), top)
    d = ImageDraw.Draw(im)
    for yy in range(H):
        t = yy / (H - 1)
        d.line([(0, yy), (W, yy)], fill=tuple(int(top[i] + (bot[i] - top[i]) * t) for i in range(3)))
    return im.convert('RGBA')


def vignette(im, strength=90):
    v = Image.new('L', (W // 8, H // 8), 0)
    d = ImageDraw.Draw(v)
    d.ellipse([-W // 40, -H // 40, W // 8 + W // 40, H // 8 + H // 40], fill=255)
    v = v.filter(ImageFilter.GaussianBlur(40)).resize((W, H))
    dark = Image.new('RGBA', (W, H), (0, 0, 0, strength))
    dark.putalpha(v.point(lambda a: int((255 - a) / 255 * strength)))
    im.alpha_composite(dark)
    return im


def frame(d, color, inset=30, width=2, ticks=True):
    i = inset * S
    d.rectangle([i, i, W - i, H - i], outline=color, width=width * S)
    if ticks:
        j, L = (inset + 12) * S, 34 * S
        for (cx, cy, sx, sy) in [(j, j, 1, 1), (W - j, j, -1, 1), (j, H - j, 1, -1), (W - j, H - j, -1, -1)]:
            d.line([(cx, cy), (cx + sx * L, cy)], fill=color, width=2 * S)
            d.line([(cx, cy), (cx, cy + sy * L)], fill=color, width=2 * S)


def pill(d, cx, y, text, font, fg, outline=None, fillc=None, track=3, padx=26, pady=12):
    w = tw(d, text, font, track)
    bb = font.getbbox('Hg')
    h = bb[3] - bb[1]
    x0, x1 = cx - w / 2 - padx * S, cx + w / 2 + padx * S
    y0, y1 = y, y + h + 2 * pady * S
    d.rounded_rectangle([x0, y0, x1, y1], radius=(y1 - y0) / 2, outline=outline, width=2 * S, fill=fillc)
    draw_text(d, cx, y + pady * S - bb[1], text, font, fg, track, 'c')
    return y1


def place(canvas, img, cx, cy, angle, shadow=110, blur=26, off=(12, 26)):
    rot = img.rotate(angle, expand=True, resample=Image.BICUBIC)
    cx, cy = int(cx * S), int(cy * S)
    if shadow:
        pad = 90 * S
        a = rot.split()[3].point(lambda v: int(v * shadow / 255))
        sh = Image.new('RGBA', (rot.width + 2 * pad, rot.height + 2 * pad), (0, 0, 0, 0))
        blk = Image.new('RGBA', rot.size, (0, 0, 0, 255))
        blk.putalpha(a)
        sh.paste(blk, (pad, pad))
        sh = sh.filter(ImageFilter.GaussianBlur(blur * S))
        canvas.alpha_composite(sh, (cx - rot.width // 2 - pad + off[0] * S, cy - rot.height // 2 - pad + off[1] * S))
    canvas.alpha_composite(rot, (cx - rot.width // 2, cy - rot.height // 2))


def rules(d, x0, x1, y, n, gap, color=(196, 188, 170)):
    for k in range(n):
        yy = y + k * gap * S
        d.line([(x0, yy), (x1, yy)], fill=color, width=max(2, S))
    return y + n * gap * S


def page(pw, ph, accent, left, right, blocks, foot='Kingdom Impact Shop  ·  layout preview'):
    """A cream journal page. blocks: list of dicts."""
    im = Image.new('RGBA', (pw * S, ph * S), PAPER + (255,))
    d = ImageDraw.Draw(im)
    m = 52 * S
    x0, x1 = m, pw * S - m
    y = 44 * S
    f_small = inter(15, 'Bold')
    draw_text(d, x0, y, left, f_small, accent, 2.5)
    draw_text(d, x1, y, right, f_small, GREY, 2.5, 'r')
    y += 30 * S
    d.line([(x0, y), (x1, y)], fill=accent, width=2 * S)
    y += 26 * S
    for b in blocks:
        k = b['k']
        if k == 'label':
            draw_text(d, x0, y, b['t'], inter(15, 'Bold'), accent, 2.5)
            y += 30 * S
        elif k == 'verse':
            y = para(d, x0, y, '“' + b['t'] + '”', lora(b.get('size', 25), 'Medium', italic=True), INK, x1 - x0, int(b.get('lh', 36) * S))
            y += 6 * S
            draw_text(d, x0, y, b['ref'], inter(16, 'SemiBold'), accent, 1)
            y += 40 * S
        elif k == 'text':
            y = para(d, x0, y, b['t'], lora(b.get('size', 30), b.get('w', 'SemiBold')), INK, x1 - x0, int(b.get('lh', 40) * S))
            y += b.get('after', 14) * S
        elif k == 'body':
            y = para(d, x0, y, b['t'], lora(b.get('size', 23), 'Regular'), (52, 58, 84), x1 - x0, int(b.get('lh', 33) * S))
            y += b.get('after', 22) * S
        elif k == 'lines':
            y += 26 * S
            y = rules(d, x0, x1, y, b['n'], b.get('gap', 42))
            y += b.get('after', -8) * S
        elif k == 'numlines':
            f = inter(16, 'SemiBold')
            y += 24 * S
            for n in range(1, b['n'] + 1):
                draw_text(d, x0, y - 18 * S, '%d.' % n, f, accent)
                d.line([(x0 + 30 * S, y), (x1, y)], fill=(196, 188, 170), width=max(2, S))
                y += b.get('gap', 42) * S
            y += b.get('after', -10) * S
    if foot:
        draw_text(d, pw * S / 2, ph * S - 34 * S, foot, inter(11, 'Medium'), (150, 150, 158), 1.5, 'c')
    d.rectangle([0, 0, pw * S - 1, ph * S - 1], outline=(226, 218, 200), width=S)
    return im


def badge(canvas, cx, cy, r, lines, fillc, fg, angle=-10):
    b = Image.new('RGBA', (2 * r * S, 2 * r * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(b)
    d.ellipse([0, 0, 2 * r * S - 1, 2 * r * S - 1], fill=fillc)
    d.ellipse([7 * S, 7 * S, 2 * r * S - 7 * S, 2 * r * S - 7 * S], outline=fg, width=S)
    total = sum(sz for _, sz, _ in lines) * 1.18 * S
    y = r * S - total / 2
    for t, sz, wgt in lines:
        f = inter(sz, wgt)
        draw_text(d, r * S, y, t, f, fg, 1.5, 'c')
        y += sz * 1.18 * S
    place(canvas, b, cx, cy, angle, shadow=90, blur=10, off=(4, 8))


def finish(canvas, name):
    out = canvas.convert('RGB').resize((1000, 1500), Image.LANCZOS)
    p = os.path.join(OUT, name)
    out.save(p, 'JPEG', quality=90, optimize=True, progressive=True)
    print(name, os.path.getsize(p))


def faith_base(top, bot, accent=GOLD):
    c = vignette(gradient(top, bot))
    d = ImageDraw.Draw(c)
    frame(d, accent)
    draw_text(d, W / 2, 62 * S, 'KINGDOM IMPACT SHOP', inter(19, 'SemiBold'), accent, 6, 'c')
    return c, d


def headline(d, y, lines, size, fill, lh=None, font=None):
    f = font or lora(size, 'Bold')
    lh = lh or size * 1.13
    for ln in lines:
        draw_text(d, W / 2, y * S, ln, f, fill, 0, 'c')
        y += lh
    return y


# ---------------- K1  sampler ----------------
def k1():
    c, d = faith_base((247, 240, 226), (236, 224, 201), accent=(160, 122, 58))
    navy = (22, 32, 66)
    pill(d, W / 2, 104 * S, 'FREE PRINTABLE', inter(22, 'Bold'), (255, 255, 255), fillc=(160, 122, 58), track=4)
    y = headline(d, 178, ['7-Day Prayer', 'Sampler'], 96, navy)
    draw_text(d, W / 2, (y + 8) * S, 'Start today. Miss a day? Start again.', lora(34, 'Medium', italic=True), (112, 84, 38), 0, 'c')
    pg = page(590, 760, (150, 112, 50), 'DAY 1', '7-DAY PRAYER SAMPLER', [
        {'k': 'label', 't': 'TODAY’S VERSE'},
        {'k': 'verse', 't': 'My voice shalt thou hear in the morning, O LORD; in the morning will I direct my prayer unto thee, and will look up.', 'ref': 'PSALM 5:3  ·  KJV', 'size': 27, 'lh': 39},
        {'k': 'label', 't': 'PROMPT'},
        {'k': 'text', 't': 'What are you bringing to God this morning?', 'size': 34, 'lh': 44, 'after': 0},
        {'k': 'lines', 'n': 6, 'gap': 44},
    ])
    place(c, pg, 500, 925, -3)
    d = ImageDraw.Draw(c)
    draw_text(d, W / 2, 1392 * S, 'FREE PDF  ·  9 PAGES  ·  PRINT AT HOME', inter(24, 'Bold'), navy, 3.5, 'c')
    finish(c, 'K1-free-7-day-prayer-sampler.jpg')


# ---------------- K2  undated journal ----------------
def k2():
    c, d = faith_base((16, 26, 56), (9, 15, 36))
    pill(d, W / 2, 104 * S, 'UNDATED  ·  30 DAYS', inter(22, 'Bold'), GOLD, outline=GOLD, track=4)
    y = headline(d, 176, ['A Prayer Journal', 'You Can Start', 'Any Day'], 84, CREAM, lh=94)
    pg = page(560, 790, (150, 112, 50), 'DAY ____', '30-DAY PRAYER JOURNAL', [
        {'k': 'label', 't': 'KING JAMES VERSE'},
        {'k': 'verse', 't': 'Be careful for nothing; but in every thing by prayer and supplication with thanksgiving let your requests be made known unto God.', 'ref': 'PHILIPPIANS 4:6  ·  KJV', 'size': 23, 'lh': 33},
        {'k': 'label', 't': 'PROMPT'},
        {'k': 'text', 't': 'What is weighing on you today?', 'size': 29, 'lh': 38, 'after': 0},
        {'k': 'lines', 'n': 2, 'gap': 38, 'after': 10},
        {'k': 'label', 't': 'I’M THANKFUL FOR'},
        {'k': 'numlines', 'n': 2, 'gap': 38, 'after': 0},
        {'k': 'label', 't': 'PRAYING FOR'},
        {'k': 'lines', 'n': 2, 'gap': 38},
    ])
    place(c, pg, 480, 975, -3)
    badge(c, 836, 560, 92, [('START', 30, 'ExtraBold'), ('ANY DAY', 30, 'ExtraBold')], GOLD, (22, 30, 60), angle=10)
    d = ImageDraw.Draw(c)
    draw_text(d, W / 2, 1396 * S, '41-PAGE PRINTABLE PDF  ·  $8.99', inter(24, 'Bold'), CREAM, 3.5, 'c')
    finish(c, 'K2-undated-30-day-prayer-journal.jpg')


# ---------------- K4  Morning Word ----------------
def k4():
    c, d = faith_base((58, 30, 52), (30, 15, 32))
    pill(d, W / 2, 104 * S, '31-DAY PRINTABLE DEVOTIONAL', inter(21, 'Bold'), GOLD, outline=GOLD, track=4)
    y = headline(d, 172, ['Morning Word'], 112, CREAM)
    fs_ = lora(33, 'Medium', italic=True)
    draw_text(d, W / 2, (y + 6) * S, 'A verse, a short reflection, a prayer,', fs_, (226, 200, 150), 0, 'c')
    draw_text(d, W / 2, (y + 50) * S, 'and a prompt for each day', fs_, (226, 200, 150), 0, 'c')
    pg = page(590, 770, (128, 52, 88), 'DAY ____', 'MORNING WORD', [
        {'k': 'label', 't': 'KING JAMES VERSE'},
        {'k': 'verse', 't': 'Cause me to hear thy lovingkindness in the morning; for in thee do I trust: cause me to know the way wherein I should walk; for I lift up my soul unto thee.', 'ref': 'PSALM 143:8  ·  KJV', 'size': 24, 'lh': 34},
        {'k': 'label', 't': 'REFLECTION'},
        {'k': 'body', 't': 'You don’t have to see the whole road this morning. Ask Him for the next step, then take it.', 'size': 24, 'lh': 34, 'after': 22},
        {'k': 'label', 't': 'PROMPT'},
        {'k': 'text', 't': 'Where do you need direction today?', 'size': 30, 'lh': 40, 'after': 0},
        {'k': 'lines', 'n': 3, 'gap': 42},
    ])
    place(c, pg, 500, 940, 2.5)
    d = ImageDraw.Draw(c)
    draw_text(d, W / 2, 1396 * S, '35 PAGES  ·  $7.99  ·  UNDATED', inter(24, 'Bold'), CREAM, 3.5, 'c')
    finish(c, 'K4-morning-word-31-day-devotional.jpg')


# ---------------- K7  instant gift ----------------
def k7():
    green_t, green_b = (16, 52, 42), (7, 26, 22)
    c, d = faith_base(green_t, green_b)
    pill(d, W / 2, 104 * S, 'INSTANT DOWNLOAD', inter(22, 'Bold'), (12, 36, 30), fillc=GOLD, track=4)
    y = headline(d, 178, ['Missed the', 'Shipping Cutoff?'], 88, CREAM, lh=100)
    y = para(d, W / 2, (y + 14) * S, 'This gift arrives as soon as you check out.', lora(40, 'SemiBold', italic=True), (232, 204, 146), 840 * S, 52 * S, 'c')
    # page peeking behind
    pg = page(520, 675, (150, 112, 50), 'DAY ____', '30-DAY PRAYER JOURNAL', [
        {'k': 'label', 't': 'KING JAMES VERSE'},
        {'k': 'lines', 'n': 3, 'gap': 36, 'after': 20},
        {'k': 'label', 't': 'PROMPT'},
        {'k': 'lines', 'n': 3, 'gap': 36, 'after': 20},
        {'k': 'label', 't': 'I’M THANKFUL FOR'},
        {'k': 'numlines', 'n': 3, 'gap': 36},
    ], foot=None)
    place(c, pg, 668, 925, 8)
    # journal cover, drawn new (not the Dec 1 JPEG)
    cw, ch = 520, 675
    cov = gradient((20, 31, 64), (11, 18, 42)).resize((cw * S, ch * S))
    cd = ImageDraw.Draw(cov)
    cd.rectangle([18 * S, 18 * S, cw * S - 18 * S, ch * S - 18 * S], outline=GOLD, width=2 * S)
    cd.rectangle([26 * S, 26 * S, cw * S - 26 * S, ch * S - 26 * S], outline=GOLD, width=S)
    draw_text(cd, cw * S / 2, 70 * S, 'KINGDOM IMPACT SHOP', inter(12, 'SemiBold'), GOLD, 3.5, 'c')
    f = lora(50, 'Bold')
    tx = cw * S / 2 - 34 * S
    draw_text(cd, tx, 150 * S, 'A 30-Day', f, CREAM, 0, 'c')
    draw_text(cd, tx, 208 * S, 'Prayer Journal', f, CREAM, 0, 'c')
    fi = lora(21, 'Medium', italic=True)
    draw_text(cd, tx, 286 * S, 'Scripture, gratitude, and room', fi, (214, 190, 140), 0, 'c')
    draw_text(cd, tx, 314 * S, 'to talk with God', fi, (214, 190, 140), 0, 'c')
    draw_text(cd, tx, 606 * S, 'PRINTABLE PDF  ·  UNDATED  ·  41 PAGES', inter(11, 'SemiBold'), (214, 190, 140), 2, 'c')
    # ribbon
    red = (150, 34, 44)
    rw = 38 * S
    RX = 205
    RY = 450
    cd.rectangle([cw * S / 2 - rw / 2 + RX * S, 0, cw * S / 2 + rw / 2 + RX * S, ch * S], fill=red)
    cd.rectangle([0, RY * S - rw / 2, cw * S, RY * S + rw / 2], fill=red)
    hl = (186, 62, 70)
    cd.line([(cw * S / 2 - rw / 2 + RX * S + 6 * S, 0), (cw * S / 2 - rw / 2 + RX * S + 6 * S, ch * S)], fill=hl, width=2 * S)
    cd.line([(0, RY * S - rw / 2 + 6 * S), (cw * S, RY * S - rw / 2 + 6 * S)], fill=hl, width=2 * S)
    bx, by = cw * S / 2 + RX * S, RY * S
    for sx in (-1, 1):
        cd.polygon([(bx, by), (bx + sx * 86 * S, by - 58 * S), (bx + sx * 96 * S, by + 4 * S), (bx + sx * 80 * S, by + 50 * S)], fill=red, outline=hl)
        cd.polygon([(bx, by), (bx + sx * 30 * S, by + 96 * S), (bx + sx * 56 * S, by + 84 * S), (bx + sx * 14 * S, by + 6 * S)], fill=(128, 26, 36))
    cd.ellipse([bx - 22 * S, by - 22 * S, bx + 22 * S, by + 22 * S], fill=hl, outline=red, width=2 * S)
    place(c, cov, 400, 950, -5)
    d = ImageDraw.Draw(c)
    draw_text(d, W / 2, 1378 * S, '30-DAY PRAYER JOURNAL  ·  PRINTABLE PDF  ·  $8.99', inter(21, 'Bold'), CREAM, 3, 'c')
    draw_text(d, W / 2, 1416 * S, 'Nothing has to ship. Print it at home or gift the file.', lora(22, 'Medium', italic=True), (214, 190, 140), 0, 'c')
    finish(c, 'K7-instant-prayer-journal-gift.jpg')


# ---------------- real PDF pages ----------------
def pdf_page(pdf, n, width):
    base = os.path.join(SRC, 'pg_%s_%d' % (os.path.basename(pdf)[:6], n))
    if not os.path.exists(base + '.png'):
        subprocess.run(['pdftoppm', '-r', '200', '-f', str(n), '-l', str(n), '-singlefile', '-png', pdf, base], check=True)
    im = Image.open(base + '.png').convert('RGBA')
    h = int(im.height * width * S / im.width)
    im = im.resize((width * S, h), Image.LANCZOS)
    ImageDraw.Draw(im).rectangle([0, 0, im.width - 1, im.height - 1], outline=(214, 208, 196), width=S)
    return im


# ---------------- K3  Etsy workbook ----------------
def k3():
    burg = (107, 31, 46)
    c = gradient((250, 244, 234), (238, 226, 208))
    d = ImageDraw.Draw(c)
    frame(d, burg)
    draw_text(d, W / 2, 62 * S, 'KINGDOM IMPACT SHOP', inter(19, 'SemiBold'), burg, 6, 'c')
    pill(d, W / 2, 104 * S, 'GUIDED KJV BIBLE STUDY', inter(22, 'Bold'), (255, 255, 255), fillc=burg, track=4)
    y = headline(d, 178, ['Not Another', 'Blank Notebook'], 92, (52, 20, 30), lh=104)
    y = para(d, W / 2, (y + 10) * S, 'Guided pages with Scripture and questions to answer', lora(33, 'Medium', italic=True), burg, 820 * S, 44 * S, 'c')
    pdf = UP + '/Etsy/originals/Deeper_Relationship_With_God_Workbook.pdf'
    back = pdf_page(pdf, 6, 520)
    front = pdf_page(pdf, 3, 560)
    place(c, back, 650, 960, 7, shadow=80)
    place(c, front, 420, 965, -4)
    d = ImageDraw.Draw(c)
    # cover the page bottoms with a soft footer band so text stays readable
    band = Image.new('RGBA', (W, 190 * S), (242, 232, 216, 255))
    c.alpha_composite(band, (0, H - 190 * S))
    d = ImageDraw.Draw(c)
    d.line([(60 * S, H - 190 * S), (W - 60 * S, H - 190 * S)], fill=burg, width=2 * S)
    frame(d, burg)
    draw_text(d, W / 2, 1346 * S, 'CHRISTIAN PRAYER JOURNAL WORKBOOK', inter(25, 'Bold'), (52, 20, 30), 3.5, 'c')
    draw_text(d, W / 2, 1392 * S, 'INSTANT PDF  ·  $7.99', inter(24, 'Bold'), burg, 3.5, 'c')
    finish(c, 'K3-christian-prayer-journal-workbook.jpg')


# ---------------- K5  playbook ----------------
INKB = (18, 22, 58)
INDIGO = (79, 70, 229)


def biz_base():
    c = gradient((246, 247, 252), (232, 235, 247))
    d = ImageDraw.Draw(c)
    d.rectangle([0, 0, W, 14 * S], fill=INKB)
    return c, d


def k5():
    c, d = biz_base()
    draw_text(d, W / 2, 70 * S, 'THE AI MARKETING TEAM PLAYBOOK', inter(22, 'Bold'), INDIGO, 4.5, 'c')
    f = inter(128, 'ExtraBold', display=True)
    draw_text(d, W / 2, 124 * S, 'You approve', f, INKB, 0, 'c')
    draw_text(d, W / 2, 262 * S, 'every post.', f, INKB, 0, 'c')
    d.line([(W / 2 - 90 * S, 440 * S), (W / 2 + 90 * S, 440 * S)], fill=INDIGO, width=6 * S)
    draw_text(d, W / 2, 466 * S, '27 pages  ·  19 prompts  ·  clear roles', inter(34, 'SemiBold'), (60, 66, 110), 0, 'c')
    pdf = UP + '/from-moneybags_MB-003_playbook.pdf'
    back = pdf_page(pdf, 19, 500)
    front = pdf_page(pdf, 10, 540)
    place(c, back, 660, 975, 6, shadow=70)
    place(c, front, 410, 990, -4, shadow=90)
    band = Image.new('RGBA', (W, 200 * S), INKB + (255,))
    c.alpha_composite(band, (0, H - 200 * S))
    d = ImageDraw.Draw(c)
    draw_text(d, W / 2, 1336 * S, 'Fill-in-the-blank templates for a one-person shop', inter(27, 'Medium'), (222, 226, 250), 0, 'c')
    pill(d, W / 2, 1390 * S, '$9.99  ·  INSTANT PDF', inter(25, 'Bold'), INKB, fillc=(255, 255, 255), track=3.5, padx=30, pady=13)
    finish(c, 'K5-ai-marketing-playbook.jpg')


# ---------------- K6  desk set ----------------
def k6():
    c, d = biz_base()
    draw_text(d, W / 2, 66 * S, 'MARKETING TEAM DESK SET', inter(22, 'Bold'), INDIGO, 4.5, 'c')
    f = inter(86, 'ExtraBold', display=True)
    draw_text(d, W / 2, 112 * S, 'The Playbook', f, INKB, 0, 'c')
    draw_text(d, W / 2, 206 * S, '+ 5 Add-On Pages', f, INKB, 0, 'c')
    cover = Image.open(UP + '/from-moneybags_MB-003_cover.png').convert('RGBA')
    cs = 430
    cover = cover.resize((cs * S, cs * S), Image.LANCZOS)
    mask = Image.new('L', cover.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, cover.width - 1, cover.height - 1], radius=26 * S, fill=255)
    cover.putalpha(mask)
    place(c, cover, 500, 560, 0, shadow=100, blur=22, off=(0, 20))
    d = ImageDraw.Draw(c)
    items = ['One-page setup card', 'Pre-publish quality checklist', '12 worked example prompts', 'Keep-it-current update sheet', 'Weekly analytics scorecard pad']
    y = 826
    fi = inter(37, 'SemiBold')
    for it in items:
        x = 150 * S
        r = 21 * S
        cy = (y + 24) * S
        d.ellipse([x - r, cy - r, x + r, cy + r], fill=INDIGO)
        d.line([(x - 10 * S, cy + 1 * S), (x - 3 * S, cy + 8 * S), (x + 11 * S, cy - 8 * S)], fill=(255, 255, 255), width=5 * S, joint='curve')
        draw_text(d, x + 44 * S, (y + 1) * S, it, fi, INKB)
        y += 82
    band = Image.new('RGBA', (W, 200 * S), INKB + (255,))
    c.alpha_composite(band, (0, H - 200 * S))
    d = ImageDraw.Draw(c)
    draw_text(d, W / 2, 1336 * S, 'You still approve every post.', inter(28, 'Medium'), (222, 226, 250), 0, 'c')
    pill(d, W / 2, 1390 * S, '$19.99  ·  INSTANT DOWNLOAD', inter(25, 'Bold'), INKB, fillc=(255, 255, 255), track=3.5, padx=30, pady=13)
    finish(c, 'K6-ai-marketing-desk-set.jpg')


if __name__ == '__main__':
    which = sys.argv[1:] or ['k1', 'k2', 'k3', 'k4', 'k5', 'k6', 'k7']
    for w in which:
        globals()[w]()
