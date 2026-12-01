import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter

R = "/home/claude/criativos-meta/"
PG = R + "amostras/frasestextosvolume2/v2/f055.jpg"
OUT = "/home/claude/pac/e8"; os.makedirs(OUT, exist_ok=True)
F = "/home/claude/fonts/"
CHEWY = F + "Chewy-Regular.ttf"; LILITA = F + "LilitaOne-Regular.ttf"; HAND = F + "GochiHand-Regular.ttf"
INK = (20, 20, 22); BLACK = (24, 24, 26); YEL = (255, 214, 0); BLUE = (25, 90, 200)
RED = (226, 57, 45); GREEN = (30, 160, 70); PURPLE = (124, 58, 237)

def fnt(p, s): return ImageFont.truetype(p, s)

def logo(size):
    lg = Image.open(R + "amostras/logo-atividades-anos-iniciais.png").convert("RGBA")
    s = size / lg.width; return lg.resize((size, int(lg.height * s)), Image.LANCZOS)

def filled_page():
    """f055 com as duas primeiras frases escritas à mão em azul."""
    pg = Image.open(PG).convert("RGBA"); d = ImageDraw.Draw(pg); h = fnt(HAND, 50)
    for txt, base in (("A menina dança", 322), ("feliz no balé.", 381), ("O menino solta", 594), ("pipa no parque.", 653)):
        d.text((375, base - 6), txt, font=h, fill=BLUE, anchor="ls")
    # visto verde ao lado de cada resposta
    for y in (360, 632):
        d.line([(880, y - 10), (898, y + 10), (935, y - 32)], fill=GREEN, width=8, joint="curve")
    return pg

def shadow_paste(img, im, xy, blur=16, off=(0, 10), alpha=90):
    sh = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rectangle([xy[0]+off[0], xy[1]+off[1], xy[0]+im.width+off[0], xy[1]+im.height+off[1]], fill=(0, 0, 0, alpha))
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(blur))); img.alpha_composite(im.convert("RGBA"), xy)

def center_fit(d, text, path, size, maxw):
    f = fnt(path, size)
    while d.textlength(text, font=f) > maxw: size -= 2; f = fnt(path, size)
    return f

def pill(d, cx, cy, text, fill, size=40, color=(255, 255, 255)):
    f = fnt(LILITA, size); w = d.textlength(text, font=f) + size * 1.4; h = size * 1.75
    d.rounded_rectangle([cx - w/2, cy - h/2, cx + w/2, cy + h/2], h/2, fill=fill)
    d.text((cx, cy + 2), text, font=f, fill=color, anchor="mm"); return w

def pills_row(d, cx, cy, W, size=40):
    items = (("200 PÁGINAS", RED), ("COM GABARITO", GREEN), ("100% EDITÁVEL", PURPLE))
    f = fnt(LILITA, size); ws = [d.textlength(t, font=f) + size * 1.4 for t, _ in items]
    gap = 24; total = sum(ws) + gap * 2
    while total > W:
        size -= 2; f = fnt(LILITA, size); ws = [d.textlength(t, font=f) + size * 1.4 for t, _ in items]; total = sum(ws) + gap * 2
    x = cx - total / 2
    for (t, c), w in zip(items, ws): pill(d, x + w/2, cy, t, c, size); x += w + gap

def header(img, top, h, logo_top=False, right=0, l1="A FRASE ESTÁ NA CABEÇA,", l2="MAS NÃO SAI NO PAPEL?", sub="Com a cena e o passo a passo, ela sai assim:", s1=92, s2=104, ss=44, logo_w=120):
    W = img.width; d = ImageDraw.Draw(img); d.rectangle([0, 0, W, top + h], fill=BLACK)
    mw = (W - 120 - 2*right) if logo_top else W - 2*(logo_w+30)
    f1 = center_fit(d, l1, CHEWY, s1, mw); f2 = center_fit(d, l2, CHEWY, s2, mw); fs = center_fit(d, sub, LILITA, ss, W - 120 - 2*right)
    y = top + 40
    if logo_top:
        lg = logo(logo_w); img.alpha_composite(lg, ((W - logo_w)//2, top + 20)); y = top + 30 + lg.height
    d.text((W//2, y), l1, font=f1, fill=(255, 255, 255), anchor="mt"); y += f1.size + 14
    d.text((W//2, y), l2, font=f2, fill=YEL, anchor="mt"); y += f2.size + 24
    d.text((W//2, y), sub, font=fs, fill=(230, 230, 230), anchor="mt")
    if not logo_top: lg = logo(logo_w); img.alpha_composite(lg, (W - logo_w - 18, top + 14))

def footer(img, y0, H, title_size=46, pill_size=40):
    W = img.width; d = ImageDraw.Draw(img); d.rectangle([0, y0, W, H], fill=YEL)
    t = "PRODUÇÃO DE FRASES E TEXTOS · VOLUME II"; f = center_fit(d, t, LILITA, title_size, W - 80)
    d.text((W//2, y0 + 30), t, font=f, fill=INK, anchor="mt")
    pills_row(d, W//2, y0 + 30 + f.size + 60, W - 60, pill_size)

def page_crop(width, frac_h):
    pg = filled_page(); s = width / pg.width
    pg = pg.resize((width, int(pg.height * s)), Image.LANCZOS)
    return pg.crop((0, int(0.02 * pg.height), width, int(frac_h * pg.height)))

# ---------- FEED 4:5
def feed():
    W, H = 1080, 1350; img = Image.new("RGBA", (W, H), (255, 255, 255, 255))
    header(img, 0, 330, logo_w=110)
    pg = page_crop(820, 0.60); shadow_paste(img, pg, ((W - pg.width)//2, 370))
    footer(img, 1160, H)
    img.convert("RGB").save(f"{OUT}/E8b_feed_4x5.png")

# ---------- STORIES 9:16 (250 px livres em cima e embaixo)
def stories():
    W, H = 1080, 1920; img = Image.new("RGBA", (W, H), (255, 255, 255, 255))
    d = ImageDraw.Draw(img); d.rectangle([0, 0, W, 250], fill=BLACK)
    header(img, 250, 470, True, s1=110, s2=124, ss=50, logo_w=130)
    pg = page_crop(1000, 0.48); shadow_paste(img, pg, ((W - pg.width)//2, 750))
    footer(img, 1430, H, 50, 44)
    img.convert("RGB").save(f"{OUT}/E8b_stories_9x16.png")

# ---------- REELS 9:16 (texto entre y 270 e 1240, fora dos 140 px da direita)
def reels():
    W, H = 1080, 1920; img = Image.new("RGBA", (W, H), (255, 255, 255, 255))
    d = ImageDraw.Draw(img); d.rectangle([0, 0, W, 270], fill=BLACK)
    header(img, 270, 420, True, 120, s1=100, s2=112, ss=44, logo_w=120)
    pg = page_crop(880, 1.0); top = 730
    pg = pg.crop((0, 0, pg.width, H - top + 20))
    shadow_paste(img, pg, (60, top))
    img.convert("RGB").save(f"{OUT}/E8b_reels_9x16.png")

# ---------- QUADRADO 1:1 (pequeno: uma ideia, letra gigante)
def quadrado():
    W = H = 1080; img = Image.new("RGBA", (W, H), (255, 255, 255, 255)); d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 300], fill=BLACK)
    d.text((W//2, 40), "A FRASE", font=fnt(CHEWY, 120), fill=(255, 255, 255), anchor="mt")
    d.text((W//2, 160), "NÃO SAI?", font=fnt(CHEWY, 120), fill=YEL, anchor="mt")
    pg = filled_page(); s = (W - 80) / (0.92 * pg.width); z = pg.resize((int(pg.width * s), int(pg.height * s)), Image.LANCZOS)
    x0 = int(0.045 * z.width); y0 = int(0.185 * z.height)
    crop = z.crop((x0, y0, x0 + W - 80, y0 + 570))
    shadow_paste(img, crop, (40, 335), alpha=60)
    d = ImageDraw.Draw(img); d.rectangle([40, 335, W - 41, 904], outline=(210, 210, 216), width=3)
    d.rectangle([0, 935, W, H], fill=YEL)
    lg = logo(150); img.alpha_composite(lg, (24, 935 + (145 - lg.height)//2)); d = ImageDraw.Draw(img)
    d.text((W//2 + 80, 1008), "COM A CENA, ELA SAI!", font=fnt(LILITA, 66), fill=INK, anchor="mm")
    img.convert("RGB").save(f"{OUT}/E8b_quadrado_1x1.png")

feed(); stories(); reels(); quadrado()
ims = [Image.open(f"{OUT}/{n}") for n in ("E8b_feed_4x5.png", "E8b_stories_9x16.png", "E8b_reels_9x16.png", "E8b_quadrado_1x1.png")]
h = 960; row = [i.resize((int(i.width*h/i.height), h)) for i in ims]
s = Image.new("RGB", (sum(r.width for r in row) + 100, h + 40), (60, 60, 60)); x = 20
for r in row: s.paste(r, (x, 20)); x += r.width + 20
s.save("/tmp/e8prev.jpg", quality=85); print("ok")
