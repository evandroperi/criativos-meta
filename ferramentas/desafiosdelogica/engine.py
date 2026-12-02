import os, math, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps

D = "/home/claude/dl/"
F = "/home/claude/fonts/"
OUT = D + "out/"; os.makedirs(OUT, exist_ok=True)
LOGO = Image.open("/home/claude/criativos-meta/amostras/logo-atividades-anos-iniciais.png").convert("RGBA")

INK = (26, 22, 44); WHITE = (255, 255, 255)
PURPLE = (112, 78, 232); LILAC = (186, 172, 252); LILAC2 = (226, 219, 255)
YEL = (255, 210, 0); GREEN = (0, 168, 96); RED = (232, 52, 72); BLUE = (20, 90, 220)
ORANGE = (255, 138, 30); MINT = (196, 244, 222); PINK = (255, 214, 226); SKY = (200, 230, 255)

def lil(size): return ImageFont.truetype(F + "LilitaOne-Regular.ttf", int(size))
def nun(size, w="ExtraBold"):
    f = ImageFont.truetype(F + "Nunito.ttf", int(size))
    try: f.set_variation_by_name(w)
    except Exception: pass
    return f
def hand(size): return ImageFont.truetype(F + "GochiHand-Regular.ttf", int(size))

PAGES = {}
def page(name):
    if name not in PAGES:
        p = D + ("solved/" if os.path.exists(D + "solved/" + name + ".png") else "raw/") + name + ".png"
        PAGES[name] = Image.open(p).convert("RGB")
    return PAGES[name]

# ---------- primitives ----------
def star(d, cx, cy, r, fill, outline=None, w=0):
    pts = []
    for i in range(10):
        a = -math.pi/2 + i*math.pi/5; rr = r if i % 2 == 0 else r*0.45
        pts.append((cx + rr*math.cos(a), cy + rr*math.sin(a)))
    d.polygon(pts, fill=fill, outline=outline, width=w)

def stars(d, x, y, n, r, total=5, on=YEL, off=(255, 255, 255, 90), gap=None):
    gap = gap or r*2.3
    for i in range(total): star(d, x + i*gap + r, y + r, r, on if i < n else off)

def shadow(img, box, radius=24, blur=22, off=(0, 14), alpha=90):
    sh = Image.new("RGBA", img.size, (0, 0, 0, 0))
    x0, y0, x1, y1 = box
    ImageDraw.Draw(sh).rounded_rectangle([x0+off[0], y0+off[1], x1+off[0], y1+off[1]], radius, fill=(0, 0, 0, alpha))
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(blur)))

def rounded(im, r):
    im = im.convert("RGBA"); m = Image.new("L", im.size, 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, im.width-1, im.height-1], r, fill=255); im.putalpha(m); return im

def paste_page(img, pg, x, y, w, angle=0, crop=None, radius=14, border=0, sh=True):
    """crop in fractions (l,t,r,b) of page"""
    if crop:
        W, H = pg.size; pg = pg.crop((int(crop[0]*W), int(crop[1]*H), int(crop[2]*W), int(crop[3]*H)))
    h = int(pg.height * w / pg.width); im = pg.resize((w, h), Image.LANCZOS)
    if border:
        b = Image.new("RGB", (w + 2*border, h + 2*border), WHITE); b.paste(im, (border, border)); im = b
    im = rounded(im, radius)
    if angle:
        im = im.rotate(angle, expand=True, resample=Image.BICUBIC)
    if sh: shadow(img, (x+8, y+8, x+im.width-8, y+im.height-8), radius=30, blur=26, off=(0, 18), alpha=110)
    img.alpha_composite(im, (int(x), int(y)))
    return im.size

def fit_text(d, text, font_fn, maxw, start, minsize=20):
    s = start
    while s > minsize and d.textlength(text, font=font_fn(s)) > maxw: s -= 2
    return s

def rich_line(d, x, y, parts, size, anchor="la", fnf=lil, maxw=None):
    """parts: list of (text, color, bg or None). x is left (anchor la) or center (anchor ma)."""
    f = fnf(size)
    total = sum(d.textlength(t, font=f) for t, c, b in parts)
    cx = x - total/2 if anchor == "ma" else x
    for t, c, b in parts:
        w = d.textlength(t, font=f)
        if b:
            pad = size*0.12
            d.rounded_rectangle([cx - pad*0.3, y + size*0.10, cx + w + pad*0.3, y + size*1.12], int(size*0.16), fill=b)
        d.text((cx, y), t, font=f, fill=c)
        cx += w
    return total

def parse(line, base, hi, hibg):
    """'*481*' -> highlighted. '_x_' -> colored text"""
    out = []; buf = ""; mode = None
    i = 0
    while i < len(line):
        ch = line[i]
        if ch in "*_":
            if buf: out.append((buf, base if mode is None else (hi if mode == "_" else base), hibg if mode == "*" else None)); buf = ""
            mode = None if mode == ch else ch
        else: buf += ch
        i += 1
    if buf: out.append((buf, base if mode is None else (hi if mode == "_" else base), hibg if mode == "*" else None))
    return out

def title_block(d, lines, x, y, maxw, size, base=INK, hi=PURPLE, hibg=YEL, anchor="la", lh=1.08):
    for ln in lines:
        plain = ln.replace("*", "").replace("_", "")
        s = fit_text(d, plain, lil, maxw, size)
        rich_line(d, x, y, parse(ln, base, hi, hibg), s, anchor=anchor)
        y += int(s*lh)
    return y

def chip(d, x, y, text, size, fill, color=WHITE, anchor="la", check=True):
    f = nun(size, "Black")
    tw = d.textlength(text, font=f); cw = size*1.05 if check else 0
    w = tw + size*1.3 + cw; h = size*1.75
    if anchor == "ma": x = x - w/2
    d.rounded_rectangle([x, y, x+w, y+h], h/2, fill=fill)
    tx = x + size*0.65
    if check:
        cx, cy = tx + size*0.38, y + h/2
        d.line([(cx-size*0.32, cy), (cx-size*0.06, cy+size*0.26), (cx+size*0.36, cy-size*0.26)], fill=color, width=max(3, int(size*0.2)), joint="curve")
        tx += cw
    d.text((tx, y + h/2), text, font=f, fill=color, anchor="lm")
    return w, h

def logo(img, x, y, w, plate=True, anchor="la"):
    s = w / LOGO.width; lg = LOGO.resize((int(LOGO.width*s), int(LOGO.height*s)), Image.LANCZOS)
    if anchor == "ra": x = x - lg.width - (24 if plate else 0)
    if plate:
        pad = int(w*0.08)
        d = ImageDraw.Draw(img)
        d.rounded_rectangle([x-pad, y-pad, x+lg.width+pad, y+lg.height+pad], int(lg.height*0.28), fill=WHITE)
    img.alpha_composite(lg, (int(x), int(y)))
    return lg.size

def bg(w, h, c1, c2=None, dots=True, seed=1):
    c2 = c2 or c1
    img = Image.new("RGBA", (w, h))
    d = ImageDraw.Draw(img)
    for yy in range(h):
        t = yy/h; d.line([(0, yy), (w, yy)], fill=tuple(int(c1[i]*(1-t)+c2[i]*t) for i in range(3)))
    if dots:
        rnd = random.Random(seed); ov = Image.new("RGBA", (w, h), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
        for _ in range(26):
            cx, cy = rnd.randint(0, w), rnd.randint(0, h); r = rnd.randint(8, 22)
            if rnd.random() < .5: star(od, cx, cy, r, (255, 255, 255, 70))
            else: od.ellipse([cx-r/2, cy-r/2, cx+r/2, cy+r/2], fill=(255, 255, 255, 60))
        img.alpha_composite(ov)
    return img

def badge481(img, cx, cy, r, sub="DESAFIOS"):
    d = ImageDraw.Draw(img)
    pts = []
    for i in range(32):
        a = i*math.pi/16; rr = r if i % 2 == 0 else r*0.9
        pts.append((cx + rr*math.cos(a), cy + rr*math.sin(a)))
    shadow(img, (cx-r, cy-r, cx+r, cy+r), radius=int(r), blur=16, off=(0, 8), alpha=80)
    d = ImageDraw.Draw(img)
    d.polygon(pts, fill=RED)
    d.text((cx, cy - r*0.12), "481", font=lil(r*0.78), fill=WHITE, anchor="mm")
    d.text((cx, cy + r*0.42), sub, font=nun(r*0.2, "Black"), fill=WHITE, anchor="mm")
