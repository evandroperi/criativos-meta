from lib import *
from c3 import ANOS, wrap
W, H = 1080, 1350

def M16():  # trilha de tabuleiro
    img = grad(W, H, (200, 240, 210), (150, 215, 170)); d = ImageDraw.Draw(img)
    text(d, (W // 2, 70), "A trilha da Matemática", F("lilita", 72), GREEN, "mm")
    text(d, (W // 2, 145), "do 1º ao 5º ano", F("lilita", 56), RED, "mm")
    pts = [(150, 1100), (430, 1000), (170, 870), (430, 740), (170, 610), (430, 480), (260, 320)]
    d.line(pts, fill=(255, 240, 200), width=90, joint="curve")
    for p in pts: d.ellipse([p[0] - 45, p[1] - 45, p[0] + 45, p[1] + 45], fill=(255, 240, 200))
    d.line(pts, fill=(230, 200, 140), width=8, joint="curve")
    cols = [RED, ORANGE, GREEN2, BLUE, PURPLE]
    pgs = [GAB[1], GAB[6], GAB[11], GAB[16], GAB[21]]
    for k in range(5):
        x, y = pts[k + 1]
        d = ImageDraw.Draw(img)
        d.ellipse([x - 62, y - 62, x + 62, y + 62], fill=cols[k], outline=WHITE, width=6)
        text(d, (x, y - 12), f"{k+1}º", F("lilita", 52), WHITE, "mm"); text(d, (x, y + 30), "ANO", F("lilita", 26), WHITE, "mm")
    x, y = pts[0]; d.ellipse([x - 70, y - 70, x + 70, y + 70], fill=INK); text(d, (x, y), "INÍCIO", F("lilita", 34), YEL, "mm")
    x, y = pts[-1]; d.rounded_rectangle([x - 110, y - 70, x + 110, y + 70], 30, fill=YEL); text(d, (x, y - 14), "ANO", F("lilita", 38), INK, "mm"); text(d, (x, y + 24), "RESOLVIDO!", F("lilita", 32), RED, "mm")
    for pi, a, px, py in [(GAB[6], 4, 600, 250), (GAB[16], -4, 590, 640)]:
        s = rot(sheet(pi, 410), a); shadow_paste(img, s, (px, py), blur=16, alpha=120)
    pill(img, (W // 2, 1215), "312 atividades novas · com gabarito e BNCC", F("lilita", 38), INK, WHITE)
    namebar(img, H - 100, color=GREEN, h=100, size1=0, size2=0) if False else None
    d = ImageDraw.Draw(img); d.rectangle([0, H - 90, W, H], fill=GREEN)
    s = NAME1 + " · 1º AO 5º · VOL. 2"; text(d, (W // 2, H - 45), s, fit(s, "lilita", W - 60, 56), WHITE, "mm")
    put_logo(img, "tl", 110, pad=14); save(img, "M16")

def M17():  # quadro-negro
    img = Image.new("RGBA", (W, H), (150, 100, 60, 255)); d = ImageDraw.Draw(img)
    d.rectangle([34, 34, W - 34, H - 34], fill=(36, 70, 52))
    rng = np.random.default_rng(1); arr = np.asarray(img).copy()
    n = rng.integers(-10, 10, (H, W, 1)); arr[34:H - 34, 34:W - 34, :3] = np.clip(arr[34:H - 34, 34:W - 34, :3].astype(int) + n[34:H - 34, 34:W - 34], 0, 255)
    img = Image.fromarray(arr.astype(np.uint8)); d = ImageDraw.Draw(img)
    CH = (245, 245, 235)
    text(d, (W // 2, 100), "Combo Matemática", F("gochi", 96), CH, "mm")
    text(d, (W // 2, 190), "1º ao 5º ano · Volume 2", F("gochi", 70), (255, 230, 120), "mm")
    d.line([(150, 245), (930, 245)], fill=CH, width=4)
    y = 285
    for ano, n, txt in ANOS:
        text(d, (80, y), f"{ano}:", F("gochi", 52), (255, 200, 200));
        short = ", ".join(txt.split(", ")[:2])
        text(d, (270, y), short, fit(short, "gochi", 700, 54), CH)
        y += 92
    sh = rot(sheet(GAB[23], 330), 5)
    shadow_paste(img, sh, (690, 760), blur=10, alpha=120)
    d = ImageDraw.Draw(img)
    for xx, yy in [(780, 770), (960, 790)]: d.rectangle([xx, yy - 10, xx + 70, yy + 18], fill=(255, 240, 180, 230))
    text(d, (80, 800), "= 312 atividades", F("gochi", 70), (255, 230, 120))
    text(d, (80, 890), "+ gabarito", F("gochi", 64), CH)
    text(d, (80, 970), "+ 126 códigos BNCC", F("gochi", 64), CH)
    text(d, (80, 1050), "+ PowerPoint editável", F("gochi", 64), CH)
    d.ellipse([60, 1150, 560, 1270], outline=(255, 200, 200), width=5)
    text(d, (310, 1210), "atividades NOVAS!", F("gochi", 60), (255, 200, 200), "mm")
    put_logo(img, "br", 130, pad=60); save(img, "M17")

def M18():  # livro 3D
    img = grad(W, H, (255, 248, 225), (255, 220, 150)); d = ImageDraw.Draw(img)
    text(d, (W // 2, 80), "NOVO · VOLUME 2", F("lilita", 64), RED, "mm")
    # livro: capa em perspectiva + lombada + páginas
    cv = capa()
    bw, bh = 560, 560; x0, y0 = 300, 230; depth = 70
    canvas = Image.new("RGBA", (W, H), (0, 0, 0, 0)); cd = ImageDraw.Draw(canvas)
    # páginas (lado direito)
    cd.polygon([(x0 + bw, y0 + 20), (x0 + bw + depth, y0 - 10), (x0 + bw + depth, y0 + bh - 30), (x0 + bw, y0 + bh)], fill=(250, 250, 245))
    for k in range(10):
        yy = k * 6; cd.line([(x0 + bw + 5, y0 + 30 + yy * 0), (x0 + bw + 5, y0 + bh - 10)], fill=(220, 220, 210))
    # topo
    cd.polygon([(x0, y0), (x0 + depth, y0 - 30), (x0 + bw + depth, y0 - 10 - 20), (x0 + bw, y0 + 0)], fill=(240, 240, 232))
    face = persp(cv, [(x0, y0), (x0 + bw, y0 + 20), (x0 + bw, y0 + bh), (x0, y0 + bh - 10)], (W, H))
    canvas.alpha_composite(face)
    # lombada esquerda
    cd = ImageDraw.Draw(canvas); cd.polygon([(x0 - 40, y0 + 10), (x0, y0), (x0, y0 + bh - 10), (x0 - 40, y0 + bh - 20)], fill=(16, 50, 36))
    shadow_paste(img, canvas, (-40, 0), blur=26, off=(20, 30), alpha=150)
    # páginas saindo
    for k, (pi, a, px, py) in enumerate([(GAB[4], 12, 20, 420), (GAB[14], -8, 40, 700), (GAB[22], 7, 720, 760)]):
        s = rot(sheet(pi, 300), a); shadow_paste(img, s, (px, py), blur=14, alpha=120)
    d = ImageDraw.Draw(img)
    pill(img, (W // 2, 1135), "312 atividades novas, diferentes do Volume 1", F("lilita", 40), GREEN, WHITE)
    namebar(img, H - 140, color=INK, h=140, size1=70, size2=42)
    put_logo(img, "tl", 120, pad=18); save(img, "M18")

def M19():  # varal
    img = grad(W, H, (140, 210, 255), (225, 245, 255)); d = ImageDraw.Draw(img)
    text(d, (W // 2, 90), "Pendure o ano inteiro", F("lilita", 74), INK, "mm")
    text(d, (W // 2, 170), "de Matemática no varal", F("lilita", 60), BLUE, "mm")
    cols = [RED, ORANGE, GREEN2, BLUE, PURPLE]
    pgs = [14, 20, 28, 32, 46]  # 1º..5º ano
    def line_y(x, y0, sag): return y0 + sag * (1 - ((x - W / 2) / (W / 2)) ** 2)
    # 2 varais
    for row, (y0, ids) in enumerate([(300, [0, 1, 2]), (720, [3, 4])]):
        pts = [(x, line_y(x, y0, 60)) for x in range(-10, W + 20, 20)]
        d.line(pts, fill=(90, 70, 50), width=6)
        n = len(ids)
        for j, k in enumerate(ids):
            cx = W * (j + 1) / (n + 1); cy = line_y(cx, y0, 60)
            s = rot(sheet(pgs[k], 270 if n == 3 else 300), [3, -3, 2, -2, 3][k])
            shadow_paste(img, s, (cx - s.width // 2, cy - 8), blur=10, alpha=110)
            d = ImageDraw.Draw(img)
            d.rounded_rectangle([cx - 14, cy - 34, cx + 14, cy + 34], 6, fill=cols[k])
            pill(img, (int(cx), int(cy + (380 if n == 3 else 420))), f"{k+1}º ANO", F("lilita", 38), cols[k], WHITE)
            d = ImageDraw.Draw(img)
    pill(img, (W // 2, 1185), "312 atividades novas com gabarito", F("lilita", 44), YEL, INK)
    namebar(img, H - 120, color=GREEN, h=120, size1=60, size2=38)
    put_logo(img, "tr", 110, pad=14); save(img, "M19")

def M20():  # minimalista com 312
    img = Image.new("RGBA", (W, H), (255, 255, 255, 255)); d = ImageDraw.Draw(img)
    syms = [("+", RED, 120, 140, -10), ("−", BLUE, 900, 180, 0), ("×", GREEN2, 60, 1290, 15), ("÷", PURPLE, 1020, 1290, 0), ("=", ORANGE, 520, 140, 0)]
    for s, c, x, y, a in syms:
        t = Image.new("RGBA", (260, 260), (0, 0, 0, 0)); td = ImageDraw.Draw(t)
        td.rounded_rectangle([20, 20, 240, 240], 50, fill=c + (40,))
        text(td, (130, 125), s, F("lilita", 190), c, "mm")
        img.alpha_composite(rot(t, a), (x - 130, y - 130))
    d = ImageDraw.Draw(img)
    digits = [("3", RED), ("1", BLUE), ("2", GREEN2)]
    f = F("lilita", 430); x = W // 2 - 330
    for ch, c in digits:
        text(d, (x + 4, 360 + 14), ch, f, (0, 0, 0, 40)); text(d, (x, 360), ch, f, c)
        x += int(f.getlength(ch)) + 10
    text(d, (W // 2, 870), "atividades NOVAS", F("lilita", 74), INK, "mm")
    text(d, (W // 2, 960), "com gabarito e códigos da BNCC", F("nun", 44, "Bold"), (90, 90, 100), "mm")
    d.line([(W // 2 - 200, 1040), (W // 2 + 200, 1040)], fill=(220, 220, 225), width=4)
    text(d, (W // 2, 1120), "COMBO MATEMÁTICA", F("nun", 70, "Black"), GREEN, "mm")
    text(d, (W // 2, 1200), "1º AO 5º ANO · VOLUME 2", F("nun", 50, "ExtraBold"), RED, "mm")
    put_logo(img, (W // 2 - 99, 1250), 170); save(img, "M20")

if __name__ == "__main__":
    for f in (M16, M17, M18, M19, M20): f()
