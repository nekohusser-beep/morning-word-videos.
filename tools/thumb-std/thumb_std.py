# Blessed Prayers LONG thumbnail standard ("Hell look"): painted old-master art graded hot, huge 2-line title
# (white with red edge, then gold), one small kicker line, one gold icon. Nov 28 2026.
import math, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
ANTON = '/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf'  # edit to wherever Anton-Regular.ttf lives
W, H = 1280, 720

def cover(path, cx=0.5, cy=0.5, z=1.0):
    im = Image.open(path).convert('RGB'); iw, ih = im.size
    s = max(W / iw, H / ih) * z
    im = im.resize((int(iw * s) + 1, int(ih * s) + 1), Image.LANCZOS)
    x0 = int(min(max(cx * im.width - W / 2, 0), im.width - W)); y0 = int(min(max(cy * im.height - H / 2, 0), im.height - H))
    return im.crop((x0, y0, x0 + W, y0 + H))

def grade(im, mode):
    a = np.asarray(im).astype(np.float32)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    if mode == 'fire':
        a = (a - 128) * 1.25 + 128; a[..., 0] *= 1.10; a[..., 2] *= 0.75
        dark = np.clip(0.50 + 0.50 * (xx / W), 0.3, 1.0)[..., None]
        a = a * (0.80 + 0.20 * dark) * 1.30
        heat = np.clip((yy / H - 0.45) * 1.6, 0, 1)[..., None]
        a += heat * np.array([230, 64, 8], np.float32) * 0.85
    elif mode == 'gold':
        a = (a - 128) * 1.30 + 128; a[..., 0] *= 1.12; a[..., 1] *= 1.0; a[..., 2] *= 0.70
        dark = np.clip(0.35 + 0.65 * (xx / W), 0.25, 1.0)[..., None]   # left side dark for the title
        a = a * (0.55 + 0.45 * dark) * 1.25
        glow = np.exp(-(((xx - W * 0.78) / 330) ** 2 + ((yy - H * 0.36) / 260) ** 2))[..., None]
        a += glow * np.array([255, 200, 90], np.float32) * 0.55
    elif mode == 'heaven':
        a = (a - 120) * 1.35 + 120; a[..., 0] *= 1.08; a[..., 2] *= 0.78
        dark = np.clip(0.30 + 0.70 * (xx / W), 0.2, 1.0)[..., None]
        a = a * (0.50 + 0.50 * dark) * 1.30
        glow = np.exp(-(((xx - W * 0.74) / 360) ** 2 + ((yy - H * 0.40) / 300) ** 2))[..., None]
        a += glow * np.array([255, 224, 140], np.float32) * 0.75
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))

def text_mask(s, size, pad=40):
    f = ImageFont.truetype(ANTON, size); l, t, r, b = f.getbbox(s)
    m = Image.new('L', (r - l + 2 * pad, b - t + 2 * pad), 0)
    ImageDraw.Draw(m).text((pad - l, pad - t), s, font=f, fill=255)
    return m

def gold_fill(mask):
    w, h = mask.size; g = np.zeros((h, w, 3), np.float32); t = np.linspace(0, 1, h)[:, None]
    top = np.array([255, 243, 176], np.float32); mid = np.array([240, 176, 48], np.float32); low = np.array([140, 84, 10], np.float32)
    col = np.where(t < 0.5, top + (mid - top) * (t / 0.5), mid + (low - mid) * ((t - 0.5) / 0.5)); g[:] = col[:, None, :]
    m = np.asarray(mask.filter(ImageFilter.GaussianBlur(5))).astype(np.float32) / 255.0
    gy, gx = np.gradient(m); shade = np.clip(-(gx + gy) * 45.0, -0.6, 0.6)[..., None]
    img = Image.fromarray(np.clip(g * (1 + shade * 0.9), 0, 255).astype(np.uint8)).convert('RGBA'); img.putalpha(mask); return img

def glow_paste(canvas, rgba, cx, cy):
    glow = Image.new('RGBA', canvas.size, (0, 0, 0, 0)); gk = Image.new('RGBA', rgba.size, (255, 190, 70, 255)); gk.putalpha(rgba.split()[3])
    glow.paste(gk, (int(cx - rgba.width / 2), int(cy - rgba.height / 2)), gk); glow = glow.filter(ImageFilter.GaussianBlur(26)); canvas.alpha_composite(glow)
    sh = Image.new('RGBA', canvas.size, (0, 0, 0, 0)); sk = Image.new('RGBA', rgba.size, (0, 0, 0, 255)); sk.putalpha(rgba.split()[3].point(lambda v: int(v * 0.65)))
    sh.paste(sk, (int(cx - rgba.width / 2) + 10, int(cy - rgba.height / 2) + 14), sk); sh = sh.filter(ImageFilter.GaussianBlur(8)); canvas.alpha_composite(sh)
    canvas.alpha_composite(rgba, (int(cx - rgba.width / 2), int(cy - rgba.height / 2)))

def big(canvas, xy, s, size, fill, stroke, sw, shadow=14):
    f = ImageFont.truetype(ANTON, size)
    sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).text((xy[0] + 8, xy[1] + 14), s, font=f, fill=(0, 0, 0, 255), stroke_width=sw + 4, stroke_fill=(0, 0, 0, 255))
    canvas.alpha_composite(sh.filter(ImageFilter.GaussianBlur(shadow)))
    ImageDraw.Draw(canvas).text(xy, s, font=f, fill=fill, stroke_width=sw, stroke_fill=stroke)

def fit(s, max_w, max_size=275, min_size=120):
    size = max_size
    while size > min_size and ImageFont.truetype(ANTON, size).getlength(s) > max_w: size -= 5
    return size

def make(out, art, line1, line2, kicker, mode='fire', crop=(0.5, 0.5, 1.0), icon=None, max_w=760):
    canvas = grade(cover(art, *crop), mode).convert('RGBA')
    ray = Image.new('RGBA', (W, H), (0, 0, 0, 0)); rd = ImageDraw.Draw(ray)
    for i in range(14):
        ang = math.radians(-70 + i * 10); x0, y0 = 1030, 320
        rd.polygon([(x0, y0), (x0 + 1500 * math.cos(ang) - 40, y0 + 1500 * math.sin(ang)), (x0 + 1500 * math.cos(ang) + 40, y0 + 1500 * math.sin(ang))], fill=(255, 214, 120, 24))
    canvas.alpha_composite(ray.filter(ImageFilter.GaussianBlur(10)))
    if icon: icon(canvas)
    s1 = fit(line1, max_w); s2 = fit(line2, max_w); size = min(s1, s2, 250)
    big(canvas, (52, 6), line1, size, (255, 255, 255, 255), (190, 20, 10, 255), 10)
    big(canvas, (52, 6 + int(size * 0.93)), line2, size, (255, 214, 96, 255), (0, 0, 0, 255), 11)
    ks = fit(kicker, 800, 78, 40)
    big(canvas, (60, H - ks - 40), kicker, ks, (255, 255, 255, 255), (190, 20, 10, 255), 6)
    canvas.convert('RGB').save(out, quality=92); print('ok', out)

def icon_text(s, size, cx, cy, angle=0):
    def f(canvas):
        g = gold_fill(text_mask(s, size)).rotate(angle, expand=True, resample=Image.BICUBIC); glow_paste(canvas, g, cx, cy)
    return f
