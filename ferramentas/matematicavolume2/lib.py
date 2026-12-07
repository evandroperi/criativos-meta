from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps
import numpy as np, math, os

D = "/home/claude/mv2ads"
FD = "/home/claude/fonts"
OUT = D + "/out"; os.makedirs(OUT, exist_ok=True)

def F(name, size, var=None):
    p = {"lilita": "LilitaOne-Regular.ttf", "fred": "Fredoka.ttf", "nun": "Nunito.ttf",
         "gochi": "GochiHand-Regular.ttf", "chewy": "Chewy-Regular.ttf", "sniglet": "Sniglet-ExtraBold.ttf",
         "bubble": "BubblegumSans-Regular.ttf"}[name]
    f = ImageFont.truetype(f"{FD}/{p}", size)
    if var:
        try: f.set_variation_by_name(var)
        except Exception: pass
    return f

# cores
INK = (28, 28, 36); WHITE = (255, 255, 255); YEL = (255, 205, 30); RED = (226, 40, 46)
GREEN = (27, 67, 50); GREEN2 = (46, 160, 90); BLUE = (30, 110, 230); PURPLE = (140, 50, 230)
ORANGE = (255, 140, 30); CREAM = (255, 249, 236); SKY = (225, 240, 255)

NAME1 = "COMBO MATEMÁTICA"
NAME2 = "1º AO 5º ANO · VOLUME 2"

_pages = {}
def page(i):
    if i not in _pages:
        _pages[i] = Image.open(f"{D}/pg/{i:02d}.png").convert("RGB")
    return _pages[i]

GAB = [2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 26, 28, 30, 32, 34, 36, 38, 40, 42, 44, 46, 48, 50]
ALU = [3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23, 25, 27, 29, 31, 33, 35, 37, 39, 41, 43, 45, 47, 49, 51]
BON = [52, 53, 54, 55, 56]

def capa():
    return Image.open(f"{D}/am/capa.png").convert("RGB")

def logo(w=170):
    l = Image.open("/home/claude/brand/logo.png").convert("RGBA")
    h = int(l.height * w / l.width)
    return l.resize((w, h), Image.LANCZOS)

def put_logo(img, corner="tr", w=150, pad=24):
    l = logo(w); bw, bh = l.width + 28, l.height + 20
    badge = Image.new("RGBA", (bw, bh), (0, 0, 0, 0))
    ImageDraw.Draw(badge).rounded_rectangle([0, 0, bw - 1, bh - 1], 22, fill=(255, 255, 255, 245))
    badge.alpha_composite(l, (14, 10))
    W, H = img.size
    pos = {"tr": (W - bw - pad, pad), "tl": (pad, pad), "br": (W - bw - pad, H - bh - pad), "bl": (pad, H - bh - pad)}[corner] if isinstance(corner, str) else corner
    shadow_paste(img, badge, pos, blur=10, off=(0, 4), alpha=60)

def shadow_paste(base, im, pos, blur=18, off=(0, 12), alpha=110):
    im = im.convert("RGBA")
    a = im.split()[3]
    sh = Image.new("RGBA", (im.width + blur * 4, im.height + blur * 4), (0, 0, 0, 0))
    m = Image.new("L", sh.size, 0); m.paste(a, (blur * 2, blur * 2))
    m = m.filter(ImageFilter.GaussianBlur(blur)).point(lambda v: v * alpha // 255)
    sh.putalpha(m)
    base.alpha_composite(sh, (int(pos[0] - blur * 2 + off[0]), int(pos[1] - blur * 2 + off[1])))
    base.alpha_composite(im, (int(pos[0]), int(pos[1])))

def sheet(i, w, border=0, crop=None):
    p = page(i)
    if crop: p = p.crop(crop)
    h = int(p.height * w / p.width)
    s = p.resize((w, h), Image.LANCZOS).convert("RGBA")
    if border:
        b = Image.new("RGBA", (w + 2 * border, h + 2 * border), (255, 255, 255, 255)); b.alpha_composite(s, (border, border)); s = b
    return s

def rot(im, deg):
    return im.convert("RGBA").rotate(deg, resample=Image.BICUBIC, expand=True)

def round_corners(im, r):
    im = im.convert("RGBA"); m = Image.new("L", im.size, 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, im.width - 1, im.height - 1], r, fill=255)
    a = np.minimum(np.asarray(im.split()[3]), np.asarray(m)); im.putalpha(Image.fromarray(a)); return im

def persp(im, quad, size):
    """map im onto quad [(x0,y0)tl,(x1,y1)tr,(x2,y2)br,(x3,y3)bl] in canvas of size"""
    im = im.convert("RGBA"); w, h = im.size
    src = [(0, 0), (w, 0), (w, h), (0, h)]
    A = []; B = []
    for (x, y), (u, v) in zip(quad, src):
        A.append([x, y, 1, 0, 0, 0, -u * x, -u * y]); B.append(u)
        A.append([0, 0, 0, x, y, 1, -v * x, -v * y]); B.append(v)
    c = np.linalg.solve(np.array(A, float), np.array(B, float))
    return im.transform(size, Image.PERSPECTIVE, tuple(c), Image.BICUBIC)

def grad(W, H, c1, c2, vertical=True):
    a = np.linspace(0, 1, H if vertical else W)
    c1 = np.array(c1, float); c2 = np.array(c2, float)
    line = (c1[None] * (1 - a[:, None]) + c2[None] * a[:, None]).astype(np.uint8)
    if vertical: arr = np.repeat(line[:, None, :], W, axis=1)
    else: arr = np.repeat(line[None, :, :], H, axis=0)
    return Image.fromarray(arr, "RGB").convert("RGBA")

def text(d, xy, s, font, fill=INK, anchor="la", stroke=0, sfill=WHITE, spacing=0):
    d.text(xy, s, font=font, fill=fill, anchor=anchor, stroke_width=stroke, stroke_fill=sfill)

def fit(s, name, maxw, start, var=None, minsize=20):
    sz = start
    while sz > minsize:
        f = F(name, sz, var)
        if f.getlength(s) <= maxw: return f
        sz -= 2
    return F(name, minsize, var)

def pill(img, xy, s, font, bg=YEL, fg=INK, padx=34, pady=16, anchor="mm", r=None, shadow=True):
    d = ImageDraw.Draw(img)
    l, t, rr, b = d.textbbox((0, 0), s, font=font, anchor="lt")
    w = rr - l + 2 * padx; h = b - t + 2 * pady
    x, y = xy
    if anchor == "mm": x -= w // 2; y -= h // 2
    elif anchor == "lm": y -= h // 2
    p = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    pd = ImageDraw.Draw(p); pd.rounded_rectangle([0, 0, w - 1, h - 1], r if r is not None else h // 2, fill=bg)
    pd.text((padx - l, pady - t), s, font=font, fill=fg, anchor="lt")
    if shadow: shadow_paste(img, p, (x, y), blur=8, off=(0, 5), alpha=70)
    else: img.alpha_composite(p, (x, y))
    return (x, y, x + w, y + h)

def namebar(img, y, color=GREEN, fg=WHITE, accent=YEL, h=150, size1=78, size2=46):
    """faixa com o nome do produto"""
    W = img.width; d = ImageDraw.Draw(img)
    d.rectangle([0, y, W, y + h], fill=color)
    text(d, (W // 2, y + h * 0.36), NAME1, fit(NAME1, "lilita", W - 80, size1), fg, "mm")
    text(d, (W // 2, y + h * 0.76), NAME2, fit(NAME2, "lilita", W - 80, size2), accent, "mm")

def save(img, code):
    img.convert("RGB").save(f"{OUT}/{code}_feed_4x5.png")

YEAR_GAB = {1: [4, 14, 24, 34, 44], 2: [10, 20, 30, 40, 50], 3: [8, 18, 28, 38, 48], 4: [2, 12, 22, 32, 42], 5: [6, 16, 26, 36, 46]}
YEAR_ALU = {1: [9, 19, 29, 39, 49], 2: [5, 15, 25, 35, 45], 3: [3, 13, 23, 33, 43], 4: [7, 17, 27, 37, 47], 5: [11, 21, 31, 41, 51]}
