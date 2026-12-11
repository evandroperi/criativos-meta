import sys, math, random
sys.path.insert(0, "/home/claude/geo_ads")
from gen_geo import *
import numpy as np

OUT2 = D + "out2/"; os.makedirs(OUT2, exist_ok=True)
NAME = "Combo Geometria 1º ao 5º Ano"

# ---------------- fundos ----------------
def solid(c): return Image.new("RGBA", (W, H), tuple(c) + (255,))

def grad(c1, c2, vertical=True):
    a = np.linspace(0, 1, H if vertical else W)[:, None] if vertical else np.linspace(0, 1, W)[None, :]
    c1, c2 = np.array(c1), np.array(c2)
    g = (c1[None, None, :]*(1 - a[..., None]) + c2[None, None, :]*a[..., None])
    g = np.broadcast_to(g, (H, W, 3)).astype(np.uint8)
    return Image.fromarray(g, "RGB").convert("RGBA")

def noise(img, amt=10, seed=1):
    rng = np.random.default_rng(seed); a = np.array(img.convert("RGB")).astype(np.int16)
    a += rng.integers(-amt, amt + 1, (H, W, 1), dtype=np.int16); return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert("RGBA")

def graph_paper(base=(250, 252, 255), line=(190, 215, 245), big=(150, 190, 240)):
    img = solid(base); d = ImageDraw.Draw(img)
    for x in range(0, W, 30): d.line([(x, 0), (x, H)], fill=big if x % 150 == 0 else line, width=2 if x % 150 == 0 else 1)
    for y in range(0, H, 30): d.line([(0, y), (W, y)], fill=big if y % 150 == 0 else line, width=2 if y % 150 == 0 else 1)
    return img

def chalkboard():
    img = noise(grad((38, 78, 62), (28, 60, 48)), 9, 3)
    d = ImageDraw.Draw(img); d.rectangle([0, 0, W - 1, H - 1], outline=(140, 96, 52), width=26)
    return img

def wood():
    rng = np.random.default_rng(5); y = np.arange(H)[:, None]; x = np.arange(W)[None, :]
    v = np.sin(x/9.0 + 3*np.sin(y/140.0) + rng.normal(0, 0.02)) * 0.5 + 0.5
    plank = ((x // 270) % 2)*0.06
    base = np.array([196, 146, 96]); dark = np.array([150, 102, 60])
    k = (v*0.35 + plank)[..., None]
    a = (base*(1 - k) + dark*k).astype(np.uint8)
    img = Image.fromarray(np.broadcast_to(a, (H, W, 3)).copy()).convert("RGBA")
    d = ImageDraw.Draw(img)
    for xx in range(270, W, 270): d.line([(xx, 0), (xx, H)], fill=(120, 80, 46), width=3)
    return noise(img, 6, 8)

def kraft(): return noise(solid((214, 184, 140)), 14, 4)

def split(c1, c2, frac=0.5, diag=0):
    img = solid(c2); d = ImageDraw.Draw(img); xm = W*frac
    d.polygon([(0, 0), (xm + diag, 0), (xm - diag, H), (0, H)], fill=c1); return img

def confetti(base, cols, seed=2, n=26, alpha=255):
    img = solid(base); d = ImageDraw.Draw(img); r = random.Random(seed)
    for _ in range(n):
        x, y, s = r.randint(0, W), r.randint(0, H), r.randint(30, 80); c = r.choice(cols) + (alpha,); k = r.randint(0, 3)
        if k == 0: d.ellipse([x - s/2, y - s/2, x + s/2, y + s/2], fill=c)
        elif k == 1: d.polygon([(x, y - s/2), (x + s/2, y + s/2), (x - s/2, y + s/2)], fill=c)
        elif k == 2: d.rectangle([x - s/2, y - s/2, x + s/2, y + s/2], fill=c)
        else:
            pts = [(x + s/2*math.cos(a), y + s/2*math.sin(a)) for a in [i*math.pi/3 for i in range(6)]]; d.polygon(pts, fill=c)
    return img

def rays(c1, c2, cx=W/2, cy=H*0.55, n=24):
    img = solid(c1); d = ImageDraw.Draw(img)
    for i in range(n):
        if i % 2: continue
        a0, a1 = 2*math.pi*i/n, 2*math.pi*(i + 1)/n
        d.polygon([(cx, cy), (cx + 2000*math.cos(a0), cy + 2000*math.sin(a0)), (cx + 2000*math.cos(a1), cy + 2000*math.sin(a1))], fill=c2)
    return img

def glow_dark(c=(20, 24, 60), g=(80, 60, 200)):
    img = solid(c); L = Image.new("L", (W, H), 0); d = ImageDraw.Draw(L)
    d.ellipse([W*0.1, H*0.25, W*0.9, H*0.95], fill=190); L = L.filter(ImageFilter.GaussianBlur(160))
    col = Image.new("RGBA", (W, H), g + (255,)); col.putalpha(L); img.alpha_composite(col); return img

def dots_bg(base, dot, step=44, r=5):
    img = solid(base); d = ImageDraw.Draw(img)
    for y in range(0, H + step, step):
        for x in range(0, W + step, step):
            xx = x + (step/2 if (y//step) % 2 else 0); d.ellipse([xx - r, y - r, xx + r, y + r], fill=dot)
    return img

def stripes(c1, c2, w=70):
    img = solid(c1); d = ImageDraw.Draw(img)
    for k in range(-H, W + H, w*2): d.polygon([(k, 0), (k + w, 0), (k + w - H, H), (k - H, H)], fill=c2)
    return img

# ---------------- elementos ----------------
def page(img, name, cx, cy, h, angle=0, border=0, radius=12):
    """folha INTEIRA, centralizada em (cx, cy), com altura h"""
    w = h/PR; put(img, name, cx - w/2, cy - h/2, w, angle=angle, radius=radius, border=border); return w

def text(d, xy, t, size, fill=INK, anchor="ma", font=lil, stroke=0, sf=WHITE, maxw=None):
    if maxw: size = fit_text(d, t, font, maxw, size)
    d.text(xy, t, font=font(size), fill=fill, anchor=anchor, stroke_width=stroke, stroke_fill=sf); return size

def band(img, y, h, fill, t, col=WHITE, size=52):
    d = ImageDraw.Draw(img); d.rectangle([0, y, W, y + h], fill=fill); text(d, (W/2, y + h/2), t, size, col, "mm", maxw=980)

def ribbon(d, x, y, t, size, fill, col=WHITE, anchor="la"):
    return tag(d, x, y, t, size, fill, col, anchor)

def tiny_chips(img, y, items=CH, size=24):
    chips_row(ImageDraw.Draw(img), W/2, y, size, maxw=1010, items=items)

# ---------------- 20 criativos ----------------
def g01():  # amarelo, folha gigante à direita, texto empilhado à esquerda
    img = solid((255, 214, 0)); d = ImageDraw.Draw(img)
    page(img, "k4_06", 668, 690, 980, angle=-3)
    d = ImageDraw.Draw(img); logo(img, 40, 40, 160)
    for i, (t, c, s) in enumerate([("GEO", INK, 150), ("ME", INK, 150), ("TRIA", INK, 150)]):
        text(d, (40, 250 + i*150), t, s, c, "la", stroke=8, sf=WHITE)
    text(d, (44, 720), "1º ao 5º", 74, (210, 20, 40), "la", stroke=6)
    text(d, (44, 800), "ano", 74, (210, 20, 40), "la", stroke=6)
    ribbon(d, 40, 940, "GABARITO", 40, GRED); ribbon(d, 40, 1020, "BNCC", 40, BLUE); ribbon(d, 40, 1100, "EDITÁVEL", 40, PURPLE)
    band(img, 1260, 90, INK, NAME, size=50); return img

def g02():  # o tipográfico 42 (aprovado)
    return c_typo(None).convert("RGBA")

def g03():  # papel quadriculado, simetria gigante
    img = graph_paper(); d = ImageDraw.Draw(img); logo(img, 40, 36, 150)
    text(d, (W/2 + 70, 48), "Simetria com", 64, INK, "ma"); text(d, (W/2 + 70, 118), "gabarito colorido", 64, GRED, "ma")
    page(img, "k4_32", W/2, 735, 1010, angle=2, border=6)
    band(img, 1262, 88, BLUE, NAME, size=50); return img

def g04():  # lousa verde, tangram
    img = chalkboard(); d = ImageDraw.Draw(img)
    text(d, (W/2, 60), "Aula de geometria", 78, WHITE, "ma", font=hand); text(d, (W/2, 140), "pronta para imprimir!", 78, (255, 236, 120), "ma", font=hand)
    page(img, "k3_36", 430, 740, 940, angle=-3)
    logo(img, W - 36, 420, 170, anchor="ra")
    d = ImageDraw.Draw(img)
    for i, t in enumerate(["com", "gabarito", "colorido", "+ BNCC"]): text(d, (940, 700 + i*80), t, 64, (255, 236, 120) if i == 3 else WHITE, "ma", font=hand)
    text(d, (W/2, 1262), NAME, 52, (255, 236, 120), "ma", maxw=980); return img

def g05():  # mesa de madeira, mosaico + post-it
    img = wood(); d = ImageDraw.Draw(img)
    page(img, "k4_41", 420, 670, 1050, angle=3)
    note = Image.new("RGBA", (330, 330), (255, 236, 110, 255)); nd = ImageDraw.Draw(note)
    for i, t in enumerate(["Gabarito", "colorido", "+ BNCC ✓"]): nd.text((165, 70 + i*85), t, font=hand(70), fill=NAVY, anchor="mm")
    note = note.rotate(-8, expand=True, resample=Image.BICUBIC); shadow(img, (760, 210, 1060, 520), radius=4, blur=16, alpha=90); img.alpha_composite(note, (735, 180))
    logo(img, W - 40, 600, 200, anchor="ra"); d = ImageDraw.Draw(img)
    text(d, (945, 860), "4º ANO", 70, WHITE, "ma", stroke=6, sf=INK); text(d, (945, 950), "Mosaico", 50, WHITE, "ma", stroke=5, sf=INK)
    band(img, 1262, 88, (90, 50, 20), NAME, size=50); return img

def g06():  # azul escuro, atividade → gabarito gigante
    img = glow_dark((14, 26, 70), (40, 90, 210)); d = ImageDraw.Draw(img); logo(img, 40, 36, 150)
    text(d, (W/2 + 70, 46), "Corrigir ficou", 70, WHITE, "ma"); text(d, (W/2 + 70, 120), "fácil", 84, YEL, "ma")
    page(img, "a4_06", 300, 760, 760, angle=-5); page(img, "k4_06", 760, 800, 860, angle=4)
    d = ImageDraw.Draw(img); ribbon(d, 300, 1150, "ATIVIDADE", 38, (110, 116, 140), anchor="ma"); ribbon(d, 780, 1210, "GABARITO", 42, GRED, anchor="ma")
    text(d, (W/2, 1290), NAME, 44, WHITE, "ma", maxw=900); return img

def g07():  # rosa diagonal, mapa do tesouro
    img = split((255, 92, 120), (255, 226, 232), 0.42, 160); d = ImageDraw.Draw(img); logo(img, 40, 36, 150)
    text(d, (40, 250), "MAPA", 110, WHITE, "la", stroke=6, sf=(160, 20, 60), maxw=320); text(d, (40, 360), "DO", 110, WHITE, "la", stroke=6, sf=(160, 20, 60))
    text(d, (40, 470), "TESOURO", 96, YEL, "la", stroke=6, sf=(160, 20, 60), maxw=320)
    for i, t in enumerate(["plano", "cartesiano", "no 5º ano"]): text(d, (44, 600 + i*56), t, 46, WHITE, "la", font=lambda z: nun(z, "Black"))
    page(img, "k5_02", 755, 700, 1000, angle=3)
    band(img, 1262, 88, (160, 20, 60), NAME, size=50); return img

def g08():  # roxo degradê, guia do professor folha gigante
    img = grad((120, 80, 230), (60, 30, 140)); d = ImageDraw.Draw(img); logo(img, 40, 36, 150)
    text(d, (W/2 + 70, 44), "GUIA DO PROFESSOR", 70, WHITE, "ma", maxw=800); text(d, (W/2 + 70, 120), "explica cada conteúdo passo a passo", 40, YEL, "ma", font=lambda z: nun(z, "Black"), maxw=820)
    page(img, "gu_07", W/2, 740, 1030, angle=-2)
    band(img, 1262, 88, (40, 16, 100), NAME, size=50); return img

def g09():  # menta com bolinhas, molde do prisma
    img = dots_bg((200, 242, 222), (160, 222, 196)); d = ImageDraw.Draw(img); logo(img, 40, 36, 150)
    text(d, (W/2 + 80, 44), "Recorte, dobre", 76, INK, "ma"); text(d, (W/2 + 80, 124), "e monte!", 76, GREEN, "ma")
    page(img, "a4_21", 400, 760, 1000, angle=-3)
    d = ImageDraw.Draw(img)
    for i, t in enumerate(["CUBO", "PRISMA", "PIRÂMIDE"]): ribbon(d, 900, 420 + i*110, t, 44, [ORANGE, BLUE, PURPLE][i], anchor="ma")
    text(d, (900, 800), "moldes", 54, INK, "ma"); text(d, (900, 862), "prontos", 54, INK, "ma")
    band(img, 1262, 88, GREEN, NAME, size=50); return img

def g10():  # laranja com formas, 1º ano
    img = confetti((255, 150, 40), [(255, 190, 90), (255, 120, 20), (255, 210, 120)], seed=3); d = ImageDraw.Draw(img); logo(img, 40, 36, 150)
    text(d, (W/2 + 70, 40), "Geometria desde", 72, WHITE, "ma", stroke=6, sf=(170, 70, 0)); text(d, (W/2 + 70, 120), "o 1º ano", 84, YEL, "ma", stroke=6, sf=(170, 70, 0))
    page(img, "k1_03", W/2, 750, 1010, angle=-2)
    band(img, 1262, 88, (170, 70, 0), NAME, size=50); return img

def g11():  # branco com confete colorido, barco de figuras
    img = confetti((255, 255, 255), [(255, 200, 210), (200, 225, 255), (255, 236, 160), (200, 240, 220)], seed=9, n=34); d = ImageDraw.Draw(img); logo(img, 40, 36, 150)
    text(d, (W/2 + 70, 46), "2º ano: figuras", 70, INK, "ma"); text(d, (W/2 + 70, 122), "planas e sólidos", 70, (245, 150, 40), "ma")
    page(img, "k2_34", W/2, 745, 1000, angle=3, border=6)
    band(img, 1262, 88, (245, 150, 40), NAME, size=50); return img

def g12():  # metade azul / branco, mapa quadriculado
    img = split((40, 110, 225), (240, 246, 255), 0.36); d = ImageDraw.Draw(img); logo(img, 30, 36, 150)
    for i, t in enumerate(["PLANO", "QUADRI-", "CULADO"]): text(d, (30, 260 + i*96), t, 84, WHITE, "la", maxw=270)
    text(d, (32, 580), "4º ANO", 64, YEL, "la")
    tiny = [("Gabarito", GRED), ("BNCC", PURPLE), ("Editável", GREEN)]
    for i, (t, c) in enumerate(tiny): ribbon(d, 30, 700 + i*90, t, 40, c)
    page(img, "k4_02", 710, 690, 1060, angle=0, border=5)
    band(img, 1262, 88, NAVY, NAME, size=50); return img

def g13():  # papel kraft, guia aberto como livro
    img = kraft(); d = ImageDraw.Draw(img); logo(img, 40, 36, 150)
    text(d, (W/2 + 70, 44), "Como explicar, erros", 64, INK, "ma"); text(d, (W/2 + 70, 114), "comuns e perguntas", 64, (150, 30, 30), "ma")
    h = 720; w = h/PR; cx, yy = W/2, 260
    shadow(img, (cx - w - 6, yy - 6, cx + w + 6, yy + h + 6), radius=10, blur=26, alpha=120)
    put(img, "gu_09", cx - w - 2, yy, w, radius=4, sh=False); put(img, "gu_10", cx + 2, yy, w, radius=4, sh=False)
    g = Image.new("RGBA", (40, int(h)), (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
    for k in range(40): gd.line([(k, 0), (k, h)], fill=(0, 0, 0, int(80*(1 - abs(k - 20)/20))))
    img.alpha_composite(g, (int(cx - 20), int(yy)))
    d = ImageDraw.Draw(img); ribbon(d, W/2, 1010, "GUIA DO PROFESSOR · 2º AO 5º ANO", 42, (150, 30, 30), anchor="ma")
    text(d, (W/2, 1110), "Leve junto com as 210 atividades", 44, INK, "ma", font=lambda z: nun(z, "Black"))
    band(img, 1262, 88, (90, 60, 30), NAME, size=50); return img

def g14():  # céu claro, robô
    img = grad((150, 210, 255), (225, 244, 255)); d = ImageDraw.Draw(img)
    for cx, cy, s in [(150, 300, 1), (930, 180, 1.2), (900, 1000, 0.9), (120, 1100, 1)]:
        for dx, dy, r in [(0, 0, 60), (55, 10, 48), (-55, 12, 44), (25, -30, 50)]:
            d.ellipse([cx + dx*s - r*s, cy + dy*s - r*s, cx + dx*s + r*s, cy + dy*s + r*s], fill=(255, 255, 255, 255))
    logo(img, 40, 36, 150); d = ImageDraw.Draw(img)
    text(d, (W/2 + 70, 44), "Robô com giros", 76, NAVY, "ma"); text(d, (W/2 + 70, 124), "e trajetos", 76, BLUE, "ma")
    page(img, "k4_05", W/2, 745, 1000, angle=-3)
    band(img, 1262, 88, BLUE, NAME, size=50); return img

def g15():  # vermelho, capa do gabarito + folha
    img = rays((214, 40, 52), (232, 64, 74)); d = ImageDraw.Draw(img); logo(img, 40, 36, 150)
    text(d, (W/2 + 70, 40), "TODAS COM", 70, WHITE, "ma"); text(d, (W/2 + 70, 112), "GABARITO + BNCC", 80, YEL, "ma", maxw=820)
    page(img, "k1_01", 330, 760, 820, angle=-6); page(img, "k2_04", 740, 760, 920, angle=5)
    band(img, 1262, 88, (120, 10, 20), NAME, size=50); return img

def g16():  # fundo escuro neon, simetria nas letras
    img = glow_dark((16, 12, 30), (200, 40, 120)); d = ImageDraw.Draw(img); logo(img, 40, 36, 150)
    text(d, (W/2 + 70, 44), "Simetria nas letras", 70, WHITE, "ma", maxw=820); text(d, (W/2 + 70, 120), "A · B · C · D ... com gabarito", 44, (255, 150, 200), "ma", font=lambda z: nun(z, "Black"))
    page(img, "k4_36", W/2, 745, 1000, angle=2)
    d = ImageDraw.Draw(img); text(d, (W/2, 1280), NAME, 52, WHITE, "ma", maxw=980); return img

def g17():  # bônus, creme listrado
    img = stripes((255, 246, 222), (255, 238, 200)); d = ImageDraw.Draw(img); logo(img, 40, 36, 150)
    text(d, (W/2 + 70, 40), "Você leva junto", 86, INK, "ma"); text(d, (W/2 + 70, 136), "além das 210 atividades", 42, (150, 80, 0), "ma", font=lambda z: nun(z, "Black"))
    page(img, "a3_21", 250, 700, 640, angle=-8); page(img, "k5_01", 830, 700, 640, angle=8); page(img, "gu_01", W/2, 720, 760, angle=0)
    d = ImageDraw.Draw(img)
    for x, t, c in [(230, "MOLDES", ORANGE), (W/2, "GUIA DO PROFESSOR", TEAL), (850, "GABARITO", GRED)]: ribbon(d, x, 1130, t, 38, c, anchor="ma")
    band(img, 1262, 88, (150, 80, 0), NAME, size=50); return img

def g18():  # teal, cubinhos 3º ano
    img = stripes((0, 150, 140), (0, 138, 128), 50); d = ImageDraw.Draw(img); logo(img, 40, 36, 150)
    text(d, (W/2 + 70, 44), "3º ano: cubinhos,", 70, WHITE, "ma"); text(d, (W/2 + 70, 120), "vistas e tangram", 70, YEL, "ma")
    page(img, "k3_24", W/2, 745, 1000, angle=-2)
    band(img, 1262, 88, (0, 90, 84), NAME, size=50); return img

def g19():  # quadrinhos (mantido)
    return c_hq(None).convert("RGBA")

def g20():  # lilás: pilha dos 5 cadernos, folha da frente gigante
    img = grad((235, 226, 255), (205, 190, 250)); d = ImageDraw.Draw(img); logo(img, 40, 36, 150)
    text(d, (W/2 + 70, 44), "5 cadernos: 1º ao 5º", 70, INK, "ma", maxw=820); text(d, (W/2 + 70, 120), "42 atividades em cada um", 46, PURPLE, "ma", font=lambda z: nun(z, "Black"))
    names = ["a1_01", "a2_01", "a3_01", "a4_01", "a5_01"]
    for i, nm in enumerate(names):
        page(img, nm, 210 + i*125, 730, 780 + i*15, angle=(-6 + i*3))
    band(img, 1262, 88, PURPLE, NAME, size=50); return img

ALL = [g01, g02, g03, g04, g05, g06, g07, g08, g09, g10, g11, g12, g13, g14, g15, g16, g17, g18, g19, g20]
if __name__ == "__main__":
    only = sys.argv[1:]
    for i, f in enumerate(ALL, 1):
        id_ = f"GEO{i:02d}"
        if only and id_ not in only: continue
        f().convert("RGB").save(OUT2 + f"{id_}_geometria_feed_4x5.jpg", quality=93); print(id_, flush=True)
