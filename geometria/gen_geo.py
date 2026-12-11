import sys, os, math, random
sys.path.insert(0, "/home/claude/dl")
import engine as E
from engine import (Image, ImageDraw, ImageFilter, INK, WHITE, PURPLE, YEL, GREEN, RED, BLUE, ORANGE,
                    lil, nun, hand, star, shadow, rounded, fit_text, title_block, chip, logo, bg)

D = "/home/claude/geo_ads/"
OUT = D + "out/"; os.makedirs(OUT, exist_ok=True)
NAVY = (20, 40, 92); TEAL = (0, 150, 140); GRED = (214, 40, 52)
PR = 2339 / 1654  # altura / largura da folha A4
W, H = 1080, 1350

YEARS = [("1º ANO", (232, 92, 110), "Em cima, embaixo, sólidos com objetos e figuras planas", "k1_03"),
         ("2º ANO", (245, 150, 40), "Caminhos no bairro, robô e o barco de figuras", "k2_34"),
         ("3º ANO", (0, 160, 150), "Planificações, vistas, cubinhos e tangram", "k3_36"),
         ("4º ANO", (40, 110, 225), "Plano quadriculado, ângulos e simetria", "k4_32"),
         ("5º ANO", (140, 80, 220), "Plano cartesiano, polígonos e ampliação", "k5_02")]

_P = {}
def pg(name):
    if name not in _P: _P[name] = Image.open(D + "raw/" + name + ".png").convert("RGB")
    return _P[name]

def put(img, name, x, y, w, angle=0, crop=None, radius=10, sh=True, border=0):
    return E.paste_page(img, pg(name), x, y, int(w), angle=angle, crop=crop, radius=radius, sh=sh, border=border)

def ratio(name, crop=None):
    w, h = pg(name).size
    if crop: w, h = w*(crop[2]-crop[0]), h*(crop[3]-crop[1])
    return h / w

def put_box(img, name, box, angle=0, crop=None, radius=10, border=0):
    """encaixa a folha (ou recorte) centrada dentro da caixa"""
    x0, y0, x1, y1 = box; r = ratio(name, crop)
    w = min(x1-x0, (y1-y0)/r); h = w*r
    put(img, name, x0 + (x1-x0-w)/2, y0 + (y1-y0-h)/2, w, angle=angle, crop=crop, radius=radius, border=border)
    return (x0 + (x1-x0-w)/2, y0 + (y1-y0-h)/2, w, h)

def seal(img, cx, cy, r, l1, l2, fill=GRED, rot=-10):
    """selo estourado"""
    S = Image.new("RGBA", (int(r*2.4), int(r*2.4)), (0, 0, 0, 0)); d = ImageDraw.Draw(S)
    c = r*1.2; pts = []
    for k in range(48):
        a = math.pi*2*k/48; rr = r if k % 2 == 0 else r*0.88
        pts.append((c + rr*math.cos(a), c + rr*math.sin(a)))
    d.polygon(pts, fill=fill)
    d.ellipse([c-r*0.78, c-r*0.78, c+r*0.78, c+r*0.78], outline=WHITE, width=max(3, int(r*0.04)))
    s1 = fit_text(d, l1, lil, r*1.3, int(r*0.42)); s2 = fit_text(d, l2, lil, r*1.25, int(r*0.30))
    d.text((c, c - r*0.06), l1, font=lil(s1), fill=WHITE, anchor="ms")
    d.text((c, c + r*0.08), l2, font=lil(s2), fill=YEL, anchor="mt")
    S = S.rotate(rot, resample=Image.BICUBIC)
    sh = Image.new("RGBA", S.size, (0, 0, 0, 0)); sh.putalpha(S.getchannel("A").point(lambda v: v*0.35))
    sh = Image.new("RGBA", S.size, (0, 0, 0, 0)); a = S.getchannel("A").filter(ImageFilter.GaussianBlur(8)).point(lambda v: int(v*0.35))
    sh.putalpha(a)
    img.alpha_composite(sh, (int(cx-c), int(cy-c+8))); img.alpha_composite(S, (int(cx-c), int(cy-c)))

def tag(d, x, y, text, size, fill, color=WHITE, anchor="la"):
    f = lil(size); tw = d.textlength(text, font=f); pw = tw + size*1.0; ph = size*1.45
    if anchor == "ma": x -= pw/2
    d.rounded_rectangle([x, y, x+pw, y+ph], ph/2, fill=fill, outline=WHITE, width=4)
    d.text((x+pw/2, y+ph/2+1), text, font=f, fill=color, anchor="mm")
    return pw

def kicker(d, x, y, text, size, fill=INK):
    f = nun(size, "Black"); tw = d.textlength(text, font=f)
    d.rounded_rectangle([x, y, x + tw + size*1.6, y + size*1.8], size*0.9, fill=fill)
    d.text((x + size*0.8, y + size*0.9), text, font=f, fill=WHITE, anchor="lm")

CH = [("GABARITO + BNCC", GRED), ("EDITÁVEL NO POWERPOINT", PURPLE), ("1º AO 5º ANO", BLUE)]
def chips_row(d, cx, y, size, maxw=1000, items=CH):
    def widths(sz):
        f = nun(sz, "Black"); return [d.textlength(t, font=f) + sz*1.3 + sz*1.05 for t, c in items], sz*0.45
    ws, gap = widths(size)
    while sum(ws) + gap*(len(ws)-1) > maxw: size -= 1; ws, gap = widths(size)
    x = cx - (sum(ws) + gap*(len(ws)-1))/2
    for (t, c), w in zip(items, ws): chip(d, x, y, t, size, c); x += w + gap

def footer(img, color=NAVY):
    d = ImageDraw.Draw(img)
    d.rectangle([0, 1196, W, H], fill=color)
    t = "Combo Geometria 1º ao 5º Ano"
    d.text((W/2, 1214), t, font=lil(fit_text(d, t, lil, 960, 54)), fill=WHITE, anchor="ma")
    chips_row(d, W/2, 1282, 26, maxw=1000)

# ---------------- visuais ----------------
def v_fan(names, tilt=5):
    def f(img, box):
        x0, y0, x1, y1 = box; bw, bh = x1-x0, y1-y0; n = len(names)
        w = min(bw*(0.60 if n == 2 else 0.47), bh*0.92/PR); h = w*PR
        if n == 2: xs = [x0 + bw*0.03, x1 - bw*0.03 - w]; ang = [tilt, -tilt]; order = [0, 1]
        else: xs = [x0, x0 + (bw-w)/2, x1 - w]; ang = [tilt+2, 0, -tilt-2]; order = [0, 2, 1]
        for i in order:
            yy = y0 + (bh-h)/2 + (0 if (n == 3 and i == 1) else bh*0.035)
            put(img, names[i], xs[i], yy, w, angle=ang[i])
    return f

def v_grid(names, cols=4, gap=16):
    def f(img, box):
        x0, y0, x1, y1 = box; rows = math.ceil(len(names)/cols)
        w = min((x1-x0-gap*(cols-1))/cols, ((y1-y0-gap*(rows-1))/rows)/PR); h = w*PR
        tx = x0 + (x1-x0 - (cols*w + gap*(cols-1)))/2; ty = y0 + (y1-y0 - (rows*h + gap*(rows-1)))/2
        for i, nm in enumerate(names):
            put(img, nm, tx + (i % cols)*(w+gap), ty + (i//cols)*(h+gap), w, radius=8)
    return f

def v_zoom(name, crop, label=None, small=True, lab_col=GRED):
    def f(img, box):
        x0, y0, x1, y1 = box; bw, bh = x1-x0, y1-y0
        r = ratio(name, crop); zw = min(bw*(0.86 if small else 1.0), bh/r); zh = zw*r
        zx = x0 + (bw-zw)/2 + (bw*0.07 if small else 0); zy = y0 + (bh-zh)/2
        put(img, name, zx, zy, zw, crop=crop, radius=22, border=6)
        if small:
            sw = bw*0.27; put(img, name, x0, y1 - sw*PR, sw, angle=-6, radius=8, border=4)
        if label:
            d = ImageDraw.Draw(img); tag(d, zx + zw/2, zy + zh - 30, label, 40, lab_col, anchor="ma")
    return f

def v_tablet(name, caption, crop=(0, 0.06, 1, 0.66)):
    def f(img, box):
        x0, y0, x1, y1 = box; bw, bh = x1-x0, y1-y0
        r = ratio(name, crop); fw = min(bw*0.94, (bh-30)/(r) + 60); fh = (fw-60)*r + 60
        fx = x0 + (bw-fw)/2; fy = y0 + (bh-fh)/2
        shadow(img, (fx, fy, fx+fw, fy+fh), radius=46, blur=22, alpha=110)
        d = ImageDraw.Draw(img)
        d.rounded_rectangle([fx, fy, fx+fw, fy+fh], 46, fill=(28, 28, 34))
        d.rounded_rectangle([fx+6, fy+6, fx+fw-6, fy+fh-6], 42, outline=(70, 70, 80), width=2)
        put(img, name, fx+30, fy+30, fw-60, crop=crop, radius=12, sh=False)
        d = ImageDraw.Draw(img)
        s = fit_text(d, caption, lil, fw-140, 58); tw = d.textlength(caption, font=lil(s))
        cy = fy + fh - 40
        d.rounded_rectangle([x0 + bw/2 - tw/2 - 26, cy - s*0.75, x0 + bw/2 + tw/2 + 26, cy + s*0.75], 16, fill=YEL)
        d.text((x0 + bw/2, cy + 2), caption, font=lil(s), fill=INK, anchor="mm")
    return f

def v_pair(a, b, crop=(0, 0, 1, 0.62), la="ATIVIDADE", lb="GABARITO"):
    def f(img, box):
        x0, y0, x1, y1 = box; bw, bh = x1-x0, y1-y0
        r = ratio(a, crop); w = min((bw-40)/2, (bh-70)/r); h = w*r
        xa = x0 + (bw - 2*w - 40)/2; xb = xa + w + 40; yy = y0 + 60
        put(img, a, xa, yy, w, crop=crop, angle=2, radius=14, border=5)
        put(img, b, xb, yy, w, crop=crop, angle=-2, radius=14, border=5)
        d = ImageDraw.Draw(img)
        tag(d, xa + w/2, y0 + 4, la, 38, (90, 96, 120), anchor="ma")
        tag(d, xb + w/2, y0 + 4, lb, 38, GRED, anchor="ma")
        # seta
        cx, cy = x0 + bw/2, yy + h*0.5
        d.ellipse([cx-46, cy-46, cx+46, cy+46], fill=YEL, outline=WHITE, width=5)
        d.polygon([(cx-16, cy-22), (cx+22, cy), (cx-16, cy+22)], fill=INK)
    return f

def v_years(img, box):
    x0, y0, x1, y1 = box; bw, bh = x1-x0, y1-y0
    rh = bh/5; d = ImageDraw.Draw(img)
    for i, (lab, col, txt, nm) in enumerate(YEARS):
        y = y0 + i*rh; tw = (rh-14)/PR
        shadow(img, (x0, y+6, x1, y+rh-6), radius=22, blur=10, off=(0, 5), alpha=55); d = ImageDraw.Draw(img)
        d.rounded_rectangle([x0, y+6, x1, y+rh-6], 22, fill=WHITE)
        d.rounded_rectangle([x0, y+6, x0+190, y+rh-6], 22, fill=col); d.rectangle([x0+160, y+6, x0+190, y+rh-6], fill=col)
        d.text((x0+95, y+rh/2), lab, font=lil(46), fill=WHITE, anchor="mm")
        tx0 = x0 + 214; tmax = bw - 214 - tw - 40
        words = txt.split(); lines = [""]
        for wd in words:
            t = (lines[-1] + " " + wd).strip()
            if d.textlength(t, font=nun(32, "ExtraBold")) > tmax: lines.append(wd)
            else: lines[-1] = t
        ly = y + rh/2 - len(lines)*20
        for l in lines: d.text((tx0, ly), l, font=nun(32, "ExtraBold"), fill=INK); ly += 40
        put(img, nm, x1 - tw - 20, y+10, tw, crop=(0, 0, 1, 1), radius=4, sh=False, border=2)
        d = ImageDraw.Draw(img)

def v_steps(names):
    def f(img, box):
        x0, y0, x1, y1 = box; bw, bh = x1-x0, y1-y0; n = len(names)
        w = bw/(n*0.66 + 0.34); h = w*PR
        if h > bh*0.80: h = bh*0.80; w = h/PR
        step = (bw - w)/(n-1); dy = (bh - h - w*0.2)/(n-1)
        for i, nm in enumerate(names):
            x = x0 + i*step; y = y1 - h - i*dy
            put(img, nm, x, y, w, radius=8)
            d = ImageDraw.Draw(img); s = int(w*0.26)
            d.ellipse([x + w/2 - s*0.75, y - s*0.7, x + w/2 + s*0.75, y + s*0.8], fill=YEARS[i][1], outline=WHITE, width=5)
            d.text((x + w/2, y + s*0.05), f"{i+1}º", font=lil(s), fill=WHITE, anchor="mm")
    return f

def v_checklist(items, name):
    def f(img, box):
        x0, y0, x1, y1 = box; bw, bh = x1-x0, y1-y0
        sw = min(bw*0.44, bh*0.95/PR)
        put(img, name, x1 - sw, y0 + (bh - sw*PR)/2, sw, angle=4)
        nx1 = x1 - sw*0.9
        shadow(img, (x0, y0+bh*0.05, nx1, y1-bh*0.05), radius=20, blur=14, alpha=60)
        d = ImageDraw.Draw(img)
        d.rounded_rectangle([x0, y0+bh*0.05, nx1, y1-bh*0.05], 20, fill=(255, 251, 205))
        ny = y0 + bh*0.05; nh = bh*0.90; lh = nh/(len(items)+0.6)
        for i in range(len(items)+1):
            yy = ny + lh*(i+0.9); d.line([(x0+20, yy), (nx1-20, yy)], fill=(170, 200, 240), width=2)
        d.line([(x0+70, ny), (x0+70, ny+nh)], fill=(240, 130, 130), width=3)
        for i, t in enumerate(items):
            yy = ny + lh*(i+0.9) - 6
            s = fit_text(d, t, hand, nx1 - x0 - 120, int(lh*0.66))
            d.text((x0+90, yy), t, font=hand(s), fill=NAVY, anchor="ls")
            cx, cy = x0 + 42, yy - s*0.35
            d.line([(cx-14, cy), (cx-3, cy+12), (cx+16, cy-14)], fill=GREEN, width=7, joint="curve")
    return f

def v_guide(img, box):
    """guia aberto: duas páginas lado a lado como livro"""
    x0, y0, x1, y1 = box; bw, bh = x1-x0, y1-y0
    w = min(bw/2 - 10, bh*0.94/PR); h = w*PR; cx = x0 + bw/2; yy = y0 + (bh-h)/2
    shadow(img, (cx-w-8, yy-8, cx+w+8, yy+h+8), radius=18, blur=24, alpha=100)
    put(img, "gu_07", cx - w - 2, yy, w, radius=6, sh=False)
    put(img, "gu_10", cx + 2, yy, w, radius=6, sh=False)
    d = ImageDraw.Draw(img)
    for k in range(14): d.line([(cx-14+k*2, yy), (cx-14+k*2, yy+h)], fill=(0, 0, 0, 0), width=1)
    g = Image.new("RGBA", (40, int(h)), (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
    for k in range(20): gd.line([(k, 0), (k, h)], fill=(0, 0, 0, int(70*(1-abs(k-20)/20)) if k < 20 else 0))
    img.alpha_composite(g, (int(cx-20), int(yy)))

def v_bonus(img, box):
    x0, y0, x1, y1 = box; bw, bh = x1-x0, y1-y0
    items = [("gu_01", "GUIA DO\nPROFESSOR", TEAL), ("k5_01", "GABARITO\n+ BNCC", GRED), ("a3_21", "MOLDES\nPARA MONTAR", ORANGE)]
    cw = (bw - 40)/3; d = ImageDraw.Draw(img)
    for i, (nm, lab, col) in enumerate(items):
        cx0 = x0 + i*(cw+20)
        shadow(img, (cx0, y0, cx0+cw, y1), radius=26, blur=14, alpha=60); d = ImageDraw.Draw(img)
        d.rounded_rectangle([cx0, y0, cx0+cw, y1], 26, fill=WHITE, outline=col, width=5)
        pw_ = cw - 44; ph = pw_*PR
        if ph > bh - 170: ph = bh - 170; pw_ = ph/PR
        put(img, nm, cx0 + (cw-pw_)/2, y0 + 24, pw_, radius=8)
        d = ImageDraw.Draw(img)
        ly = y0 + 24 + ph + 22
        for j, l in enumerate(lab.split("\n")):
            d.text((cx0 + cw/2, ly + j*46), l, font=lil(fit_text(d, l, lil, cw-30, 42)), fill=col, anchor="ma")
        d.ellipse([cx0 + cw - 56, y0 - 18, cx0 + cw + 10, y0 + 48], fill=GREEN, outline=WHITE, width=4)
        d.line([(cx0+cw-38, y0+16), (cx0+cw-26, y0+28), (cx0+cw-6, y0+2)], fill=WHITE, width=7, joint="curve")

# ---------------- layout padrão ----------------
def feed(s):
    cu = s.get("custom")
    if cu: return cu(s)
    img = bg(W, H, s["bg"][0], s["bg"][1], seed=sum(map(ord, s["id"])) % 99)
    d = ImageDraw.Draw(img)
    logo(img, 56, 48, 150)
    if s.get("kicker"):
        f = nun(26, "Black"); tw = d.textlength(s["kicker"], font=f); kicker(d, W - 56 - tw - 26*1.6, 60, s["kicker"], 26)
    hb = WHITE if s["bg"][0] == YEL else YEL
    y = title_block(d, s["title"], W/2, 168, 960, s.get("ts", 96), anchor="ma", hibg=hb)
    if s.get("sub"):
        ss = fit_text(d, s["sub"], lambda z: nun(z, "Bold"), 940, 36)
        d.text((W/2, y + 6), s["sub"], font=nun(ss, "Bold"), fill=(50, 46, 70), anchor="ma"); y += ss + 24
    s["vis"](img, (56, y + 22, W - 56, 1176))
    if s.get("seal"): seal(img, *s["seal"])
    footer(img, s.get("foot", NAVY))
    return img.convert("RGB")

def outlined(d, xy, text, font, fill, stroke, sw, anchor="ma"):
    d.text(xy, text, font=font, fill=fill, anchor=anchor, stroke_width=sw, stroke_fill=stroke)

def c_giant(s):
    """fundo amarelo, GEOMETRIA gigante (estilo do estático vencedor antigo)"""
    img = Image.new("RGBA", (W, H), (255, 228, 0, 255)); d = ImageDraw.Draw(img)
    outlined(d, (W/2, 44), "COMBO DE ATIVIDADES", lil(80), NAVY, WHITE, 6)
    outlined(d, (W/2, 128), "GEOMETRIA", lil(fit_text(d, "GEOMETRIA", lil, 1010, 210)), (210, 20, 40), WHITE, 10)
    v_fan(["a4_01", "k4_06"], tilt=4)(img, (24, 400, 650, 1180))
    d = ImageDraw.Draw(img); x = 850
    outlined(d, (x, 430), "210", lil(190), (210, 20, 40), WHITE, 8)
    outlined(d, (x, 630), "ATIVIDADES", lil(66), (210, 20, 40), WHITE, 5)
    outlined(d, (x, 730), "1º AO 5º", lil(88), NAVY, WHITE, 6)
    outlined(d, (x, 826), "ANO", lil(88), NAVY, WHITE, 6)
    outlined(d, (x, 950), "+ GUIA DO", lil(56), (210, 20, 40), WHITE, 5)
    outlined(d, (x, 1010), "PROFESSOR", lil(56), (210, 20, 40), WHITE, 5)
    logo(img, W - 40, 1090, 150, anchor="ra")
    d = ImageDraw.Draw(img)
    d.rectangle([0, 1215, W, H], fill=(150, 16, 50))
    t = "Gabarito colorido · Códigos BNCC · Editável"
    d.text((W/2, 1282), t, font=lil(fit_text(d, t, lil, 1000, 60)), fill=WHITE, anchor="mm")
    return img.convert("RGB")

def c_typo(s):
    """fundo branco, tipografia, rodapé verde (estilo campeão de Interpretação)"""
    img = Image.new("RGBA", (W, H), WHITE + (255,)); d = ImageDraw.Draw(img)
    logo(img, 56, 48, 150, plate=False)
    d.text((W/2, 150), "GEOMETRIA 1º AO 5º ANO", font=lil(fit_text(d, "GEOMETRIA 1º AO 5º ANO", lil, 960, 88)), fill=INK, anchor="ma")
    d.text((W/2, 236), "42", font=lil(290), fill=(40, 110, 225), anchor="ma")
    d.text((W/2, 535), "atividades por ano, com todas as", font=nun(46, "Black"), fill=INK, anchor="ma")
    d.text((W/2, 590), "habilidades de Geometria da BNCC", font=nun(46, "Black"), fill=(40, 110, 225), anchor="ma")
    y = 680
    for lab, col, txt, nm in YEARS:
        d.rounded_rectangle([90, y, 240, y+70], 35, fill=col); d.text((165, y+36), lab, font=lil(34), fill=WHITE, anchor="mm")
        d.text((265, y+35), txt, font=nun(fit_text(d, txt, lambda z: nun(z, "ExtraBold"), 730, 34), "ExtraBold"), fill=INK, anchor="lm")
        y += 90
    d.rectangle([0, 1150, W, H], fill=(0, 150, 80))
    t = "Combo Geometria 1º ao 5º Ano"
    d.text((W/2, 1190), t, font=lil(fit_text(d, t, lil, 980, 62)), fill=WHITE, anchor="ma")
    t = "Gabarito com BNCC · Guia do Professor · Editável"
    d.text((W/2, 1280), t, font=nun(fit_text(d, t, lambda z: nun(z, "Black"), 980, 40), "Black"), fill=YEL, anchor="ma")
    return img.convert("RGB")

def c_bncc(s):
    """zoom no cabeçalho do gabarito com os códigos"""
    img = bg(W, H, (255, 232, 232), (255, 250, 246), seed=7); d = ImageDraw.Draw(img)
    logo(img, 56, 48, 150)
    kicker(d, W - 56 - d.textlength("BNCC", font=nun(26, "Black")) - 26*1.6, 60, "BNCC", 26, fill=GRED)
    y = title_block(d, ["Cada atividade com", "o *código da BNCC*"], W/2, 168, 960, 92, anchor="ma")
    d.text((W/2, y + 6), "Objeto de conhecimento e habilidade no topo do gabarito", font=nun(32, "Bold"), fill=(50, 46, 70), anchor="ma")
    x, yy, w, h = put_box(img, "k4_06", (70, y + 70, W - 70, y + 70 + 300), crop=(0.03, 0.025, 0.97, 0.13), radius=18, border=6)
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([x - 10, yy - 10, x + w + 10, yy + h + 10], 24, outline=GRED, width=7)
    tag(d, W/2, yy + h + 18, "CÓDIGO DA HABILIDADE", 36, GRED, anchor="ma")
    put_box(img, "k4_06", (90, yy + h + 110, W/2 - 20, 1170), angle=3, radius=8)
    put_box(img, "k5_02", (W/2 + 20, yy + h + 110, W - 90, 1170), angle=-3, radius=8)
    footer(img); return img.convert("RGB")

# ---------------- HQ (quadrinhos) ----------------
def c_hq(s):
    import importlib.util
    S = 2; F = "/home/claude/fonts/"; A = "/home/claude/hq/art/"
    from PIL import ImageFont
    def cf(sz): return ImageFont.truetype(F + "ComicNeue-Bold.ttf", int(sz*S))
    def cfi(sz): return ImageFont.truetype(F + "ComicNeue-BoldItalic.ttf", int(sz*S))
    CINK = (17, 17, 17); CREAM = (245, 240, 226); CY = (255, 214, 0); CBL = (20, 70, 170); CR = (220, 40, 50)
    im = Image.new("RGB", (W*S, H*S), CREAM); d = ImageDraw.Draw(im)
    def panel(src, box, focus):
        x0, y0, x1, y1 = [v*S for v in box]; pw, ph = x1-x0, y1-y0
        a = Image.open(src).convert("RGB"); sc = max(pw/a.width, ph/a.height)
        a = a.resize((math.ceil(a.width*sc), math.ceil(a.height*sc)), Image.LANCZOS)
        cx = int((a.width-pw)*focus[0]); cy = int((a.height-ph)*focus[1])
        im.paste(a.crop((cx, cy, cx+pw, cy+ph)), (x0, y0)); d.rectangle([x0, y0, x1, y1], outline=CINK, width=6*S)
    def caption(x, y, t):
        f = cfi(22); tw = d.textlength(t, font=f)
        d.rectangle([x*S, y*S, x*S + tw + 24*S, y*S + 38*S], fill=CY, outline=CINK, width=3*S); d.text((x*S + 12*S, y*S + 6*S), t, font=f, fill=CINK)
    def balloon(cx, cy, lines, tail=None, size=24, think=False):
        f = cf(size); ws = [d.textlength(l, font=f) for l in lines]; lh = f.size*1.08; h = lh*len(lines); w = max(ws)
        CX, CYy = cx*S, cy*S; rx, ry = w/2*1.32 + 16*S, h/2*1.45 + 14*S; lw = 4*S
        if think:
            for k in range(14):
                a = 2*math.pi*k/14; px, py = CX + rx*0.86*math.cos(a), CYy + ry*0.86*math.sin(a); r = min(rx, ry)*0.34
                d.ellipse([px-r, py-r, px+r, py+r], fill=CINK)
            for k in range(14):
                a = 2*math.pi*k/14; px, py = CX + rx*0.86*math.cos(a), CYy + ry*0.86*math.sin(a); r = min(rx, ry)*0.34 - lw
                d.ellipse([px-r, py-r, px+r, py+r], fill="white")
            d.ellipse([CX-rx*0.88, CYy-ry*0.88, CX+rx*0.88, CYy+ry*0.88], fill="white")
            if tail:
                tx, ty = tail[0]*S, tail[1]*S
                for t, r in ((0.55, 11), (0.8, 7)):
                    px = CX + (tx-CX)*t; py = CYy + (ty-CYy)*t; d.ellipse([px-r*S, py-r*S, px+r*S, py+r*S], fill="white", outline=CINK, width=3*S)
        else:
            if tail:
                tx, ty = tail[0]*S, tail[1]*S; ang = math.atan2(ty-CYy, tx-CX); pa = ang + math.pi/2; bw = 20*S
                bx, by = CX + rx*0.7*math.cos(ang), CYy + ry*0.7*math.sin(ang)
                d.polygon([(bx + bw*math.cos(pa), by + bw*math.sin(pa)), (tx, ty), (bx - bw*math.cos(pa), by - bw*math.sin(pa))], fill=CINK)
                d.ellipse([CX-rx, CYy-ry, CX+rx, CYy+ry], fill=CINK)
                d.polygon([(bx + (bw-lw*1.6)*math.cos(pa), by + (bw-lw*1.6)*math.sin(pa)), (tx - lw*1.8*math.cos(ang), ty - lw*1.8*math.sin(ang)),
                           (bx - (bw-lw*1.6)*math.cos(pa), by - (bw-lw*1.6)*math.sin(pa))], fill="white")
            else: d.ellipse([CX-rx, CYy-ry, CX+rx, CYy+ry], fill=CINK)
            d.ellipse([CX-rx+lw, CYy-ry+lw, CX+rx-lw, CYy+ry-lw], fill="white")
        y = CYy - h/2
        for l in lines: d.text((CX, y), l, font=f, fill=CINK, anchor="ma"); y += lh
    M = 22
    panel(A + "e1.png", (M, M, W-M, 430), (0.5, 0.18))
    caption(M+14, M+14, "SEGUNDA-FEIRA. AULA DE GEOMETRIA.")
    balloon(850, 118, ["PROFE, O QUE É", "UM ÂNGULO RETO?"], tail=(905, 300), size=24)
    balloon(170, 215, ["COMO EU EXPLICO", "ISSO FÁCIL?.."], think=True, tail=(420, 220), size=21)
    balloon(610, 150, ["SOCORRO!"], think=True, tail=(560, 210), size=21)
    panel(A + "e2.png", (M, 446, W-M, 846), (0.5, 0.08))
    caption(M+14, 446+14, "NA SALA DOS PROFESSORES.")
    balloon(870, 548, ["EU USO ESSE GUIA.", "TEM O PASSO A PASSO", "DE CADA CONTEÚDO", "E GABARITO!"], tail=(800, 640), size=21)
    balloon(190, 548, ["SÉRIO?!", "COM BNCC E TUDO?"], tail=(290, 640), size=22)
    panel(A + "e3.png", (M, 862, 640, 1196), (0.5, 0.0))
    caption(M+14, 862+14, "NA AULA SEGUINTE.")
    balloon(470, 1000, ["É O CANTO", "DO CADERNO!"], tail=(400, 960), size=22)
    x0, y0, x1, y1 = [v*S for v in (656, 862, W-M, 1196)]
    d.rectangle([x0, y0, x1, y1], fill="white")
    p = pg("gu_07"); cr = p.crop((int(0.03*p.width), int(0.07*p.width*PR*0+0.075*p.height), int(0.97*p.width), int(0.40*p.height)))
    pw = x1-x0-20*S; ph = int(cr.height*pw/cr.width)
    if ph > y1-y0-70*S: ph = y1-y0-70*S; pw = int(cr.width*ph/cr.height)
    cr = cr.resize((pw, ph), Image.LANCZOS); im.paste(cr, (x0 + (x1-x0-pw)//2, y0 + 58*S))
    d.rectangle([x0, y0, x1, y1], outline=CINK, width=6*S)
    caption(656+14, 862+14, "O SEGREDO: O GUIA")
    px0 = x0 + (x1-x0-pw)//2; py0 = y0 + 58*S
    cx_, cy_ = px0 + int(pw*0.50), py0 + int(ph*0.80)
    d.ellipse([cx_-int(pw*0.15), cy_-int(ph*0.24), cx_+int(pw*0.15), cy_+int(ph*0.22)], outline=CR, width=5*S)
    bf = cf(30); t = "RETO = 90°, O CANTINHO!"
    d.rounded_rectangle([x0 + 24*S, py0 + ph + 16*S, x1 - 24*S, py0 + ph + 70*S], 12*S, fill=CR)
    d.text(((x0+x1)//2, py0 + ph + 43*S), t, font=bf, fill="white", anchor="mm")
    im = im.resize((W, H), Image.LANCZOS).convert("RGBA"); d = ImageDraw.Draw(im)
    FY = 1212
    d.rounded_rectangle([M, FY, W-M, H-M], 18, fill=CBL)
    logo(im, M+30, FY+22, 140, plate=True)
    d.text((260, FY+10), "Combo Geometria 1º ao 5º Ano", font=lil(56), fill="white")
    d.text((262, FY+74), "Guia do professor · gabarito colorido com BNCC · editável", font=ImageFont.truetype(F + "ComicNeue-Bold.ttf", 25), fill=(255, 236, 140))
    return im.convert("RGB")

# ---------------- especificações ----------------
LB = ((214, 232, 255), (246, 250, 255)); LY = (YEL, (255, 240, 170)); LP = ((232, 222, 255), (250, 247, 255))
LG = ((214, 244, 232), (248, 253, 250)); LR = ((255, 224, 228), (255, 248, 246)); LO = ((255, 232, 205), (255, 249, 240))
S = [
 dict(id="GEO01", kicker="ANO TODO", title=["Atividades de *Geometria*", "para o ano todo!"], sub="Do 1º ao 5º ano, com gabarito colorido e BNCC",
      vis=v_fan(["k4_32", "k3_36", "k4_06"]), bg=LB),
 dict(id="GEO02", kicker="1º AO 5º", title=["O que cada ano", "*aprende*"], sub="42 atividades por ano, todas as habilidades da BNCC",
      vis=v_years, bg=((255, 255, 255), (238, 244, 255))),
 dict(id="GEO03", kicker="GABARITO", title=["Corrigir ficou", "*fácil*"], sub="Gabarito colorido com todas as respostas",
      vis=v_pair("a4_06", "k4_06", crop=(0, 0.02, 1, 0.62)), bg=LR, seal=(930, 1070, 110, "BNCC", "EM CADA FOLHA")),
 dict(id="GEO04", kicker="HEY TEACHER", title=["Hey Teacher,", "*vem ver!*"], sub="Geometria do 1º ao 5º ano, pronta para imprimir",
      vis=v_tablet("k4_32", "simetria com gabarito colorido", crop=(0, 0.02, 1, 0.56)), bg=LY),
 dict(id="GEO05", custom=c_giant),
 dict(id="GEO06", kicker="GUIA DO PROFESSOR", title=["Explique cada conteúdo", "*passo a passo*"], sub="Como explicar, erros comuns e perguntas para a turma",
      vis=v_guide, bg=LG, ts=86),
 dict(id="GEO07", custom=c_bncc),
 dict(id="GEO08", kicker="4º ANO", title=["Simetria que", "*encanta a turma*"], sub="Malhas coloridas, espelho, letras e mosaicos",
      vis=v_zoom("k4_32", (0.03, 0.13, 0.97, 0.55), label="COM GABARITO"), bg=LP),
 dict(id="GEO09", kicker="3º ANO", title=["Tangram, vistas", "e *cubinhos*"], sub="Atividades que a turma faz com as mãos",
      vis=v_fan(["k3_24", "k3_36", "a3_06"]), bg=LG),
 dict(id="GEO10", kicker="PLANIFICAÇÕES", title=["Recorte, dobre", "e *monte!*"], sub="Moldes de cubo, prisma e pirâmides prontos para imprimir",
      vis=v_fan(["a3_21", "a4_21", "a5_21"]), bg=LO),
 dict(id="GEO11", kicker="5º ANO", title=["Plano cartesiano", "com *mapa do tesouro*"], sub="Coordenadas, polígonos e ampliação no 5º ano",
      vis=v_zoom("k5_02", (0.03, 0.145, 0.97, 0.56), label="GABARITO + BNCC", lab_col=PURPLE), bg=LP),
 dict(id="GEO12", kicker="1º ANO", title=["Geometria desde", "o *1º ano*"], sub="Em cima, embaixo, rola ou não rola e figuras planas",
      vis=v_fan(["k1_03", "k1_22", "a1_28"]), bg=LR),
 dict(id="GEO13", kicker="LOCALIZAÇÃO", title=["Robô, setas e", "*caminhos*"], sub="Trajetos e localização com gabarito traçado em vermelho",
      vis=v_grid(["k2_04", "k2_11", "k4_05", "k4_06"], cols=2, gap=22), bg=LB),
 dict(id="GEO14", kicker="EDITÁVEL", title=["PDF + *PowerPoint*", "100% editável"], sub="Troque nomes, enunciados e figuras como quiser",
      vis=v_tablet("a4_03", "edite tudo no PowerPoint", crop=(0, 0.02, 1, 0.56)), bg=LO),
 dict(id="GEO15", kicker="AULA PRONTA", title=["A aula de geometria", "*já está pronta*"], sub=None,
      vis=v_checklist(["Folha pronta", "Gabarito colorido", "Código da BNCC", "Guia do professor", "Editável"], "k4_25"), bg=LG),
 dict(id="GEO16", custom=c_typo),
 dict(id="GEO17", kicker="BÔNUS", title=["Você *leva junto*"], sub="Além das 210 atividades do 1º ao 5º ano",
      vis=v_bonus, bg=LY, ts=110),
 dict(id="GEO18", kicker="GABARITO", title=["Todas com gabarito", "*colorido*"], sub="Respostas em vermelho e código da BNCC no topo",
      vis=v_grid(["k4_02", "k4_41", "k3_08", "k2_34", "k5_24", "k4_22", "k1_12", "k4_36"], cols=4), bg=LR),
 dict(id="GEO19", custom=c_hq),
 dict(id="GEO20", kicker="SEQUÊNCIA", title=["Do *1º ao 5º*", "em sequência"], sub="Cada ano retoma e avança, com a cor do seu ano",
      vis=v_steps(["a1_01", "a2_01", "a3_01", "a4_01", "a5_01"]), bg=((255, 255, 255), (240, 244, 255))),
]

if __name__ == "__main__":
    only = sys.argv[1:]
    for s in S:
        if only and s["id"] not in only: continue
        feed(s).save(OUT + f"{s['id']}_geometria_feed_4x5.jpg", quality=93)
        print(s["id"], "ok", flush=True)
