import math, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
import numpy as np

W, H = 1080, 1350
D = '/home/claude/edfc/'
F = D + 'fonts/'

def font(name, size):
    m = {'kb': 'Kanit-Black.ttf', 'kbi': 'Kanit-BlackItalic.ttf', 'kbold': 'Kanit-Bold.ttf', 'km': 'Kanit-Medium.ttf',
         'bb': 'BarlowCondensed-Black.ttf', 'bbi': 'BarlowCondensed-BlackItalic.ttf', 'bx': 'BarlowCondensed-ExtraBold.ttf',
         'bs': 'BarlowCondensed-SemiBold.ttf', 'bm': 'BarlowCondensed-Medium.ttf', 'bu': 'Bungee-Regular.ttf'}
    return ImageFont.truetype(F + m[name], size)

def rgba(c, a=255):
    if isinstance(c, str):
        c = c.lstrip('#'); c = tuple(int(c[i:i+2], 16) for i in (0, 2, 4))
    return tuple(c[:3]) + (a,)

# ---------- text ----------
def tsize(d, txt, f):
    b = d.textbbox((0, 0), txt, font=f); return b[2] - b[0], b[3] - b[1], b

def text(img, xy, txt, f, fill='#ffffff', anchor='la', stroke=0, sfill='#000000', shadow=None, sh_off=(0, 8), sh_blur=10):
    """draw text, optional soft shadow"""
    if shadow:
        lay = Image.new('RGBA', img.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
        ld.text((xy[0] + sh_off[0], xy[1] + sh_off[1]), txt, font=f, fill=rgba(shadow, 150), anchor=anchor, stroke_width=stroke, stroke_fill=rgba(shadow, 150))
        lay = lay.filter(ImageFilter.GaussianBlur(sh_blur)); img.alpha_composite(lay)
    d = ImageDraw.Draw(img)
    d.text(xy, txt, font=f, fill=rgba(fill), anchor=anchor, stroke_width=stroke, stroke_fill=rgba(sfill))

def fit(txt, fname, maxw, start, d=None):
    d = d or ImageDraw.Draw(Image.new('RGB', (10, 10)))
    s = start
    while s > 10:
        f = font(fname, s)
        if tsize(d, txt, f)[0] <= maxw: return f
        s -= 2
    return font(fname, s)

def wrap(d, txt, f, maxw):
    words = txt.split(); lines = []; cur = ''
    for w in words:
        t = (cur + ' ' + w).strip()
        if tsize(d, t, f)[0] <= maxw: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def para(img, x, y, txt, f, fill, maxw, lh=1.15, anchor='la'):
    d = ImageDraw.Draw(img)
    for ln in wrap(d, txt, f, maxw):
        d.text((x, y), ln, font=f, fill=rgba(fill), anchor=anchor)
        y += int(f.size * lh)
    return y

# ---------- shapes ----------
def rrect(img, box, r, fill, outline=None, width=0, shadow=False, sh_off=(0, 14), sh_blur=22, sh_a=110):
    if shadow:
        lay = Image.new('RGBA', img.size, (0, 0, 0, 0))
        ImageDraw.Draw(lay).rounded_rectangle([box[0] + sh_off[0], box[1] + sh_off[1], box[2] + sh_off[0], box[3] + sh_off[1]], r, fill=(0, 0, 0, sh_a))
        img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(sh_blur)))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle(box, r, fill=rgba(fill) if fill else None, outline=rgba(outline) if outline else None, width=width)

def paste(img, im, xy, shadow=False, sh_off=(0, 18), sh_blur=26, sh_a=120):
    im = im.convert('RGBA')
    if shadow:
        a = im.split()[3]
        sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); sh.putalpha(a.point(lambda v: v * sh_a // 255))
        pad = sh_blur * 3
        big = Image.new('RGBA', (im.width + pad * 2, im.height + pad * 2), (0, 0, 0, 0)); big.paste(sh, (pad, pad))
        big = big.filter(ImageFilter.GaussianBlur(sh_blur))
        _ac(img, big, (int(xy[0] - pad + sh_off[0]), int(xy[1] - pad + sh_off[1])))
    _ac(img, im, (int(xy[0]), int(xy[1])))

def _ac(img, im, xy):
    lay = Image.new('RGBA', img.size, (0, 0, 0, 0)); lay.paste(im, xy, im); img.alpha_composite(lay)

def rot(im, ang):
    return im.convert('RGBA').rotate(ang, resample=Image.BICUBIC, expand=True)

# ---------- assets ----------
_pages = {}
def page(p, w=None):
    """clean page (without the purple header of the sample), as RGBA"""
    if p not in _pages:
        im = Image.open(D + f'am/{p}.jpg').convert('RGB')
        a = np.array(im).astype(int)
        diff = np.abs(a - np.array([242, 238, 255])).sum(2) > 30
        diff[:228] = False
        ys, xs = np.where(diff)
        box = (xs.min(), ys.min(), xs.max() + 1, ys.max() + 1)
        pg = im.crop(box)
        # trim drop shadow: trim right/bottom grey columns
        _pages[p] = pg.convert('RGBA')
    im = _pages[p]
    if w: im = im.resize((w, int(im.height * w / im.width)), Image.LANCZOS)
    return im

def page_zoom(p, box_frac, w):
    """crop a region of page in fractions (x0,y0,x1,y1) and scale to width w"""
    pg = page(p)
    b = (int(box_frac[0] * pg.width), int(box_frac[1] * pg.height), int(box_frac[2] * pg.width), int(box_frac[3] * pg.height))
    c = pg.crop(b)
    return c.resize((w, int(c.height * w / c.width)), Image.LANCZOS)

def framed(im, border=10, color='#ffffff', r=14):
    out = Image.new('RGBA', (im.width + border * 2, im.height + border * 2), (0, 0, 0, 0))
    ImageDraw.Draw(out).rounded_rectangle([0, 0, out.width - 1, out.height - 1], r, fill=rgba(color))
    out.paste(im, (border, border))
    return out

_chars = {}
def char(i, h):
    k = (i, h)
    if k not in _chars:
        im = Image.open(D + f'chars/c{i}.png').convert('RGBA')
        _chars[k] = im.resize((int(im.width * h / im.height), h), Image.LANCZOS)
    return _chars[k]

def cover(w):
    im = Image.open(D + 'capa-educacao-fisica-1-ao-5.png').convert('RGBA')
    return im.resize((w, w), Image.LANCZOS)

def logo(img, x, y, w=210, pill=True, anchor='lt'):
    lg = Image.open('/home/claude/brand/logo.png').convert('RGBA')
    lg = lg.resize((w, int(lg.height * w / lg.width)), Image.LANCZOS)
    pw, ph = lg.width + 36, lg.height + 20
    if anchor == 'rt': x -= pw
    if anchor == 'ct': x -= pw // 2
    if anchor == 'rb': x -= pw; y -= ph
    if anchor == 'lb': y -= ph
    if pill:
        rrect(img, [x, y, x + pw, y + ph], ph // 2, '#ffffff', shadow=True, sh_off=(0, 6), sh_blur=10, sh_a=70)
    _ac(img, lg, (x + 18, y + 10))
    return (x, y, x + pw, y + ph)

def cta(img, cx, y, txt='VER DETALHES', bg='#FFD23F', fg='#14123A', size=44, anchor='c'):
    d = ImageDraw.Draw(img); f = font('kbi', size)
    tw, th, b = tsize(d, txt + '  ›', f)
    pw, ph = tw + 90, int(size * 1.75)
    x = cx - pw // 2 if anchor == 'c' else cx
    rrect(img, [x, y, x + pw, y + ph], ph // 2, bg, shadow=True, sh_off=(0, 10), sh_blur=14, sh_a=110)
    d.text((x + pw // 2, y + ph // 2 + 2), txt + '  ›', font=f, fill=rgba(fg), anchor='mm')
    return (x, y, x + pw, y + ph)

def tag(img, x, y, txt, bg, fg='#ffffff', f=None, padx=22, pady=10, r=None, ang=0, anchor='l'):
    f = f or font('bx', 36)
    d = ImageDraw.Draw(img)
    tw, th, b = tsize(d, txt, f)
    w, h = tw + padx * 2, int(f.size * 1.0) + pady * 2
    lay = Image.new('RGBA', (w, h), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
    ld.rounded_rectangle([0, 0, w - 1, h - 1], r if r is not None else h // 2, fill=rgba(bg))
    ld.text((w // 2, h // 2), txt, font=f, fill=rgba(fg), anchor='mm')
    if ang: lay = rot(lay, ang)
    if anchor == 'c': x -= lay.width // 2
    if anchor == 'r': x -= lay.width
    paste(img, lay, (x, y), shadow=True, sh_off=(0, 6), sh_blur=8, sh_a=80)
    return (x, y, x + lay.width, y + lay.height)

def name_bar(img, y, bg='#14123A', fg='#ffffff', acc='#FFD23F', h=86):
    """faixa do nome do produto"""
    d = ImageDraw.Draw(img)
    d.rectangle([0, y, W, y + h], fill=rgba(bg))
    f = font('kbi', 46)
    t1, t2 = 'EDUCAÇÃO FÍSICA', ' 1º AO 5º ANO'
    w1 = tsize(d, t1, f)[0]; w2 = tsize(d, t2, f)[0]
    x = (W - w1 - w2) // 2
    d.text((x, y + h // 2), t1, font=f, fill=rgba(fg), anchor='lm')
    d.text((x + w1, y + h // 2), t2, font=f, fill=rgba(acc), anchor='lm')

# ---------- backgrounds ----------
def noise(img, amt=10, seed=1):
    rng = np.random.default_rng(seed)
    a = np.array(img).astype(np.int16)
    n = rng.integers(-amt, amt + 1, (img.height, img.width, 1))
    a[..., :3] = np.clip(a[..., :3] + n, 0, 255)
    return Image.fromarray(a.astype(np.uint8), img.mode)

def vgrad(w, h, c1, c2):
    a = np.linspace(0, 1, h)[:, None, None]
    c1 = np.array(rgba(c1)[:3]); c2 = np.array(rgba(c2)[:3])
    arr = (c1 * (1 - a) + c2 * a).repeat(w, 1)
    return Image.fromarray(arr.astype(np.uint8)).convert('RGBA')

def radial(w, h, cx, cy, r, c_in, c_out):
    y, x = np.mgrid[0:h, 0:w]
    t = np.clip(np.sqrt((x - cx) ** 2 + (y - cy) ** 2) / r, 0, 1)[..., None]
    ci = np.array(rgba(c_in)[:3]); co = np.array(rgba(c_out)[:3])
    return Image.fromarray((ci * (1 - t) + co * t).astype(np.uint8)).convert('RGBA')

def bg_wood(seed=3):
    """piso de ginásio (taco de madeira) com linhas pintadas"""
    rng = random.Random(seed)
    img = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(img)
    pw = 72; x = -20
    while x < W:
        base = (206 + rng.randint(-14, 10), 150 + rng.randint(-14, 10), 92 + rng.randint(-12, 8))
        y = -rng.randint(0, 300)
        while y < H:
            L = rng.randint(260, 520)
            c = tuple(max(0, min(255, v + rng.randint(-10, 10))) for v in base)
            d.rectangle([x, y, x + pw - 2, y + L - 2], fill=c + (255,))
            for k in range(6):
                gx = x + rng.randint(4, pw - 6)
                d.line([gx, y + 4, gx + rng.randint(-3, 3), y + L - 6], fill=tuple(v - 18 for v in c) + (255,), width=1)
            d.line([x, y + L - 2, x + pw, y + L - 2], fill=(120, 80, 45, 255), width=2)
            y += L
        d.line([x + pw - 2, 0, x + pw - 2, H], fill=(130, 88, 50, 255), width=3)
        x += pw
    img = noise(img, 6, seed)
    # varnish light
    gl = radial(W, H, W * 0.5, H * 0.25, 900, '#ffffff', '#000000').convert('L').point(lambda v: v * 70 // 255)
    img = Image.composite(Image.new('RGBA', (W, H), (255, 245, 225, 255)), img, gl)
    return img

def court_lines(img, color='#ffffff', width=10, style='futsal'):
    d = ImageDraw.Draw(img); c = rgba(color)
    if style == 'futsal':
        d.line([0, H * 0.62, W, H * 0.62], fill=c, width=width)
        d.ellipse([W / 2 - 200, H * 0.62 - 200, W / 2 + 200, H * 0.62 + 200], outline=c, width=width)
        d.ellipse([W / 2 - 14, H * 0.62 - 14, W / 2 + 14, H * 0.62 + 14], fill=c)
    elif style == 'key':
        d.rectangle([W * 0.28, H - 420, W * 0.72, H + 20], outline=c, width=width)
        d.arc([W * 0.28, H - 420 - 240, W * 0.72, H - 420 + 240], 180, 360, fill=c, width=width)

def bg_court(color='#1E6FD9', line='#ffffff', style='futsal', seed=5):
    img = vgrad(W, H, color, color)
    img = noise(img, 7, seed)
    sh = radial(W, H, W * 0.5, H * 0.35, 1100, '#000000', '#000000')
    v = radial(W, H, W * 0.5, H * 0.4, 1000, '#ffffff', '#000000').convert('L')
    dark = Image.new('RGBA', (W, H), (0, 0, 0, 255))
    img = Image.composite(img, dark, v.point(lambda p: 150 + p * 105 // 255))
    court_lines(img, line, 12, style)
    return img

def bg_track(seed=7):
    img = vgrad(W, H, '#C9452F', '#A9331F'); img = noise(img, 14, seed)
    d = ImageDraw.Draw(img)
    # curved lanes (top-left curve)
    cx, cy = -260, 1650
    for i in range(9):
        r = 900 + i * 135
        d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(255, 255, 255, 235), width=9)
    return img

def bg_grass(seed=9):
    img = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(img)
    for i in range(0, H, 150):
        d.rectangle([0, i, W, i + 150], fill=rgba('#2FA14A' if (i // 150) % 2 == 0 else '#279142'))
    img = noise(img, 12, seed)
    return img

def bg_chalk(seed=11):
    img = radial(W, H, W * 0.5, H * 0.4, 1100, '#1F5A45', '#0E3226'); img = noise(img, 10, seed)
    return img

def chalk_marks(img, rng=None, n=6, color=(255, 255, 255, 70)):
    rng = rng or random.Random(4)
    d = ImageDraw.Draw(img)
    f = font('kbold', 60)
    for i in range(n):
        x, y = rng.randint(40, W - 80), rng.randint(40, H - 80)
        d.text((x, y), rng.choice('XO'), font=f, fill=color)
    for i in range(4):
        x0, y0 = rng.randint(60, W - 300), rng.randint(60, H - 300)
        x1, y1 = x0 + rng.randint(120, 260), y0 + rng.randint(-160, 160)
        d.line([x0, y0, (x0 + x1) // 2, y0 - 40, x1, y1], fill=color, width=5, joint='curve')
        ang = math.atan2(y1 - y0 + 40, x1 - (x0 + x1) // 2)
        for s in (2.6, -2.6):
            d.line([x1, y1, x1 - 30 * math.cos(ang + s / 3), y1 - 30 * math.sin(ang + s / 3)], fill=color, width=5)

def bg_night(c1='#0B0F2E', c2='#1B1F5C', glow='#3D5AFE', seed=13):
    img = vgrad(W, H, c1, c2)
    g = radial(W, H, W * 0.5, H * 0.18, 720, glow, c1).convert('RGBA')
    m = radial(W, H, W * 0.5, H * 0.18, 720, '#ffffff', '#000000').convert('L').point(lambda v: v * 150 // 255)
    img = Image.composite(g, img, m)
    return noise(img, 5, seed)

def speed(img, color=(255, 255, 255, 40), n=18, seed=2, ang=-18):
    rng = random.Random(seed)
    lay = Image.new('RGBA', (W * 2, H * 2), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for i in range(n):
        y = rng.randint(0, H * 2); x = rng.randint(-200, W * 2)
        L = rng.randint(200, 700); w = rng.randint(4, 22)
        d.rounded_rectangle([x, y, x + L, y + w], w // 2, fill=color)
    lay = lay.rotate(ang, resample=Image.BICUBIC).crop((W // 2, H // 2, W // 2 + W, H // 2 + H))
    img.alpha_composite(lay)

def diag_bg(c1, c2, band=140, ang=24):
    img = Image.new('RGBA', (W * 2, H * 2), rgba(c1)); d = ImageDraw.Draw(img)
    for x in range(0, W * 2, band * 2):
        d.rectangle([x, 0, x + band, H * 2], fill=rgba(c2))
    img = img.rotate(ang, resample=Image.BICUBIC).crop((W // 2, H // 2, W // 2 + W, H // 2 + H))
    return img

def halftone(img, box, color=(255, 255, 255, 60), step=26, maxr=8, dirn='x'):
    d = ImageDraw.Draw(img)
    x0, y0, x1, y1 = box
    for y in range(y0, y1, step):
        for x in range(x0, x1, step):
            t = (x - x0) / max(1, (x1 - x0)) if dirn == 'x' else (y - y0) / max(1, (y1 - y0))
            r = maxr * (1 - t)
            if r > 0.8: d.ellipse([x - r, y - r, x + r, y + r], fill=color)

def save(img, n):
    img.convert('RGB').save(D + f'out/EF{n:02d}.jpg', quality=93)
