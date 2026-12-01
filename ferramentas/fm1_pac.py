import os, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter

R = "/home/claude/criativos-meta/"
V = R + "amostras/frasestextosvolume2/v2/"
OUT = "/home/claude/pac/out"; os.makedirs(OUT, exist_ok=True)
F = "/home/claude/fonts/"
INK = (20, 20, 22); GRAY = (110, 110, 118); BLUE = (0, 149, 246); YEL = (255, 214, 0)
TXT = "Professora, essa é a atividade que mais pedem pra gente: da frase ao texto, passo a passo."
RODAPE = "Produção de Frases e Textos · Volume II · 200 páginas editáveis"

def ui(size, w="Regular"):
    f = ImageFont.truetype(F + "Nunito.ttf", size)
    try: f.set_variation_by_name(w)
    except Exception: pass
    return f
LILITA = F + "LilitaOne-Regular.ttf"

def wrap(d, text, font, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= maxw: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def badge(d, cx, cy, r):
    pts = []
    for i in range(16):
        a = math.pi * 2 * i / 16; rr = r if i % 2 == 0 else r * 0.86
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    d.polygon(pts, fill=BLUE)
    d.line([(cx - r*0.38, cy + r*0.02), (cx - r*0.08, cy + r*0.32), (cx + r*0.42, cy - r*0.3)], fill=(255, 255, 255), width=max(3, int(r*0.22)), joint="curve")

def avatar(size):
    lg = Image.open(R + "amostras/logo-atividades-anos-iniciais.png").convert("RGBA")
    av = Image.new("RGBA", (size, size), (255, 255, 255, 255))
    s = size * 0.9 / lg.width; lg = lg.resize((int(lg.width*s), int(lg.height*s)), Image.LANCZOS)
    av.alpha_composite(lg, ((size-lg.width)//2, (size-lg.height)//2))
    m = Image.new("L", (size, size), 0); ImageDraw.Draw(m).ellipse([0, 0, size-1, size-1], fill=255); av.putalpha(m)
    ring = Image.new("RGBA", (size+8, size+8), (0, 0, 0, 0)); ImageDraw.Draw(ring).ellipse([0, 0, size+7, size+7], outline=(220, 220, 225), width=3)
    ring.alpha_composite(av, (4, 4)); return ring

def page():
    return Image.open(V + "f035.jpg").convert("RGB")

def header(img, x, y, av, nsize, hsize):
    d = ImageDraw.Draw(img); img.alpha_composite(avatar(av), (x, y)); d = ImageDraw.Draw(img)
    nf = ui(nsize, "ExtraBold"); name = "Atividades Anos Iniciais"; tx = x + av + 26
    d.text((tx, y + av*0.10), name, font=nf, fill=INK)
    badge(d, tx + d.textlength(name, font=nf) + nsize*0.75, y + av*0.10 + nsize*0.6, nsize*0.5)
    d.text((tx, y + av*0.10 + nsize*1.25), "@atividadesanosiniciais", font=ui(hsize), fill=GRAY)

def shadow_paste(img, im, xy, blur=18, off=(0, 10), alpha=80, radius=0):
    sh = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([xy[0]+off[0], xy[1]+off[1], xy[0]+im.width+off[0], xy[1]+im.height+off[1]], radius, fill=(0, 0, 0, alpha))
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(blur)))
    if radius:
        m = Image.new("L", im.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, im.width-1, im.height-1], radius, fill=255)
        im = im.convert("RGBA"); im.putalpha(m)
    img.alpha_composite(im.convert("RGBA"), xy)

def post_card(w, page_w, txt_size, pad=48, page_h_max=None, crop_ratio=None):
    """O 'post' do FM1 como cartão (fundo branco), largura w."""
    tmp = Image.new("RGBA", (w, 4000), (255, 255, 255, 255)); d = ImageDraw.Draw(tmp)
    av = int(txt_size * 2.4); header(tmp, pad, pad, av, int(txt_size*0.95), int(txt_size*0.78))
    y = pad + av + 34; f = ui(txt_size, "SemiBold")
    for ln in wrap(d, TXT, f, w - 2*pad): d.text((pad, y), ln, font=f, fill=INK); y += int(txt_size*1.35)
    pg = page(); pg = pg.resize((page_w, int(page_w * pg.height / pg.width)), Image.LANCZOS)
    if crop_ratio: pg = pg.crop((0, 0, pg.width, int(pg.height*crop_ratio)))
    if page_h_max and pg.height > page_h_max:
        pg = pg.resize((int(page_h_max*pg.width/pg.height), page_h_max), Image.LANCZOS)
    top = y + 24; x = (w - pg.width)//2
    shadow_paste(tmp, pg, (x, top), blur=12, off=(0, 6), alpha=55)
    d = ImageDraw.Draw(tmp); d.rectangle([x, top, x+pg.width-1, top+pg.height-1], outline=(225, 225, 230), width=2)
    if crop_ratio:  # esmaecer a parte cortada
        fade = Image.new("RGBA", (pg.width, 140), (0, 0, 0, 0)); fd = ImageDraw.Draw(fade)
        for i in range(140): fd.line([(0, i), (pg.width, i)], fill=(255, 255, 255, int(255 * i / 140)))
        tmp.alpha_composite(fade, (x, top + pg.height - 140))
    y = top + pg.height + 30
    d.text((w//2, y + 16), RODAPE, font=ui(int(txt_size*0.62), "SemiBold"), fill=GRAY, anchor="mm")
    return tmp.crop((0, 0, w, y + 16 + pad))

def bg_soft(W, H):
    bg = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(bg)
    top, bot = (234, 244, 255), (255, 246, 214)
    for i in range(H):
        t = i / H; d.line([(0, i), (W, i)], fill=tuple(int(top[k]*(1-t) + bot[k]*t) for k in range(3)) + (255,))
    # bolinhas de papelaria suaves
    for (cx, cy, r, c) in ((90, 180, 120, (210, 230, 255, 255)), (W-60, 420, 160, (255, 232, 170, 255)), (60, H-260, 140, (255, 225, 160, 255)), (W-120, H-120, 110, (205, 228, 255, 255))):
        ImageDraw.Draw(bg).ellipse([cx-r, cy-r, cx+r, cy+r], fill=c)
    return bg.filter(ImageFilter.GaussianBlur(40))

def pill(img, cx, cy, text, size=40, fill=YEL, color=INK):
    d = ImageDraw.Draw(img); f = ImageFont.truetype(LILITA, size)
    w = d.textlength(text, font=f) + size*1.6; h = size*1.7
    d.rounded_rectangle([cx-w/2, cy-h/2, cx+w/2, cy+h/2], h/2, fill=fill); d.text((cx, cy), text, font=f, fill=color, anchor="mm")

# ---- 1) FEED 4:5 — o FM1 vencedor, sem mudar nada
def feed():
    Image.open(R + "formatos/F1_post_perfil_v2.png").convert("RGB").save(f"{OUT}/FM1_feed_4x5.png")

# ---- 2) STORIES 9:16 — post "compartilhado no story": cartão sobre fundo suave
#      zona segura: 250 px livres em cima (perfil/tempo) e 250 px embaixo (botão)
def stories():
    W, H = 1080, 1920; img = bg_soft(W, H)
    card = post_card(980, 530, 48)
    if card.height > 1260: card = card.resize((int(card.width*1260/card.height), 1260), Image.LANCZOS)
    x = (W - card.width)//2; y = 270
    shadow_paste(img, card, (x, y), blur=30, off=(0, 18), alpha=70, radius=36)
    pill(img, W//2, y + card.height + 80, "200 PÁGINAS · GABARITO · 100% EDITÁVEL", 38)
    img.convert("RGB").save(f"{OUT}/FM1_stories_9x16.png")

# ---- 3) REELS 9:16 — Reels cobre mais: ~14% em cima, ~35% embaixo (legenda + botão)
#      e ~120 px à direita (curtir/comentar). Tudo importante entre y 270 e y 1240.
def reels():
    W, H = 1080, 1920; img = Image.new("RGBA", (W, H), (255, 255, 255, 255)); d = ImageDraw.Draw(img)
    header(img, 60, 280, 110, 42, 33); d = ImageDraw.Draw(img)
    f = ui(52, "Bold"); y = 440
    for ln in wrap(d, TXT, f, 860): d.text((60, y), ln, font=f, fill=INK); y += 70
    pg = page(); pw = 900; pg = pg.resize((pw, int(pw*pg.height/pg.width)), Image.LANCZOS)
    top = y + 34; pg = pg.crop((0, 0, pg.width, H - top + 40)); x = 60
    shadow_paste(img, pg, (x, top), blur=14, off=(0, 8), alpha=60)
    d = ImageDraw.Draw(img); d.rectangle([x, top, x+pg.width-1, H+5], outline=(225, 225, 230), width=2)
    img.convert("RGB").save(f"{OUT}/FM1_reels_9x16.png")

# ---- 4) QUADRADO 1:1 — coluna direita, busca, Marketplace, Messenger, Audience Network
#      aparece pequeno: texto maior, folha cortada mostrando os 3 primeiros exercícios
def quadrado():
    W, H = 1080, 1080; img = Image.new("RGBA", (W, H), (255, 255, 255, 255)); d = ImageDraw.Draw(img)
    header(img, 50, 40, 96, 38, 30); d = ImageDraw.Draw(img)
    f = ui(44, "Bold"); y = 172
    for ln in wrap(d, "Professora, essa é a atividade que mais pedem pra gente: da frase ao texto.", f, 980): d.text((50, y), ln, font=f, fill=INK); y += 58
    pg = page(); pw = 760; pg = pg.resize((pw, int(pw*pg.height/pg.width)), Image.LANCZOS)
    top = y + 26; avail = H - top - 40; pg = pg.crop((0, 0, pg.width, avail))
    x = (W - pg.width)//2
    shadow_paste(img, pg, (x, top), blur=12, off=(0, 6), alpha=55)
    fade = Image.new("RGBA", (pg.width + 40, 170), (0, 0, 0, 0)); fd = ImageDraw.Draw(fade)
    for i in range(170): fd.line([(0, i), (pg.width+40, i)], fill=(255, 255, 255, int(255 * min(1, i / 120))))
    img.alpha_composite(fade, (x - 20, H - 170))
    pill(img, W//2, H - 70, "200 PÁGINAS · GABARITO · EDITÁVEL", 34)
    img.convert("RGB").save(f"{OUT}/FM1_quadrado_1x1.png")

feed(); stories(); reels(); quadrado(); print("ok")
