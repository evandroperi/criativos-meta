import sys; sys.path.insert(0, "/home/claude/dl")
from engine import *

# ---------------- visuals: draw into box (x0,y0,x1,y1) ----------------
def v_page(name, angle=-3, back=None, back_angle=6, crop=None):
    def f(img, box):
        x0, y0, x1, y1 = box; bw, bh = x1-x0, y1-y0
        pg = page(name)
        ar = pg.height/pg.width if not crop else (pg.height*(crop[3]-crop[1]))/(pg.width*(crop[2]-crop[0]))
        w = int(min(bw*0.86, bh*0.94/ar))
        if back:
            bp = page(back); bwid = int(w*0.86)
            paste_page(img, bp, x0 + bw*0.5 - bwid*0.5 + bw*0.16, y0 + bh*0.02, bwid, angle=back_angle, radius=12)
        h = int(w*ar)
        paste_page(img, pg, x0 + (bw-w)/2, y0 + (bh-h)/2, w, angle=angle, crop=crop, radius=14)
    return f

def v_fan(names, spread=9):
    def f(img, box):
        x0, y0, x1, y1 = box; bw, bh = x1-x0, y1-y0
        n = len(names); w = int(min(bw*0.62, bh*0.86/1.414)); h = int(w*1.414)
        for i, nm in enumerate(names):
            t = i - (n-1)/2
            paste_page(img, page(nm), x0 + bw/2 - w/2 + t*bw*0.16, y0 + (bh-h)/2 + abs(t)*bh*0.035, w, angle=-t*spread, radius=12)
    return f

def v_counter(names):
    fan = v_fan(names, spread=11)
    def f(img, box):
        fan(img, box); x0, y0, x1, y1 = box
        badge481(img, x1 - (x1-x0)*0.17, y0 + (y1-y0)*0.2, min(x1-x0, y1-y0)*0.2)
    return f

def v_levels(names):
    def f(img, box):
        x0, y0, x1, y1 = box; bw, bh = x1-x0, y1-y0
        n = 5; w = int(bw/n*1.0); w = min(w, int(bh*0.6/1.414))
        labels = ["INICIANTE", "EXPLORADOR", "INVESTIGADOR", "DETETIVE", "MESTRE"]
        cols = [(46, 196, 120), (40, 150, 240), (255, 170, 0), (255, 110, 40), (225, 45, 70)]
        step = (bw - w) / (n-1)
        for i in range(n):
            h = int(w*1.414); x = x0 + i*step
            y = y1 - h - bh*0.13 - i*(bh - h - bh*0.13)/(n-1)*0.85
            d = ImageDraw.Draw(img)
            # step block
            d.rounded_rectangle([x - 6, y + h*0.92, x + w + 6, y1], 18, fill=cols[i] + (255,))
            paste_page(img, page(names[i]), x, y, w, radius=10)
            d = ImageDraw.Draw(img)
            d.text((x + w/2, y + h + (y1 - y - h)*0.28), f"NÍVEL {i+1}", font=lil(w*0.16), fill=WHITE, anchor="mm")
            stars(d, x + w/2 - w*0.36, y + h + (y1 - y - h)*0.42, i+1, w*0.07, gap=w*0.155, off=(255, 255, 255, 110))
            d.text((x + w/2, y + h + (y1 - y - h)*0.75), labels[i], font=nun(w*0.085, "Black"), fill=WHITE, anchor="mm")
    return f

TYPES = ["Sudoku", "Quem é Quem?", "Travessias", "Sequências", "Palitos", "Balanças", "Pirâmides", "Labirintos",
         "Maior ou Menor", "Caminho", "Pinte e Descubra", "Grade de Somas", "Charadas", "Detetive"]
COUNTS = [48, 32, 18, 60, 44, 30, 36, 18, 38, 28, 22, 28, 62, 17]
def v_mosaic(img, box):
    x0, y0, x1, y1 = box; bw, bh = x1-x0, y1-y0
    cols, rows = 5, 3; gw = bw/cols; gh = bh/rows
    pal = [PURPLE, (40, 150, 240), (0, 168, 96), (255, 138, 30), (225, 45, 70)]
    k = 0
    for r in range(rows):
        for c in range(cols):
            if k >= 14:
                # 481 total tile
                cx, cy = x0 + c*gw + gw/2, y0 + r*gh + gh/2
                badge481(img, cx, cy, min(gw, gh)*0.44)
                break
            tx, ty = x0 + c*gw, y0 + r*gh
            th = Image.open(D + f"thumbs/t{k+1:02d}.png").convert("RGB")
            w = int(gw*0.8); hh = int(min(gh*0.62, w*1.414)); th = th.crop((0, int(th.height*0.04), th.width, int(th.height*0.04) + int(th.width*hh/w)))
            paste_page(img, th, tx + (gw-w)/2, ty + 4, w, radius=8, sh=True)
            d = ImageDraw.Draw(img)
            lb = TYPES[k]; s = fit_text(d, lb, lambda z: nun(z, "Black"), gw*0.92, gw*0.12)
            d.rounded_rectangle([tx + gw*0.04, ty + hh + 10, tx + gw*0.96, ty + hh + 10 + s*1.9], 12, fill=pal[k % 5])
            d.text((tx + gw/2, ty + hh + 10 + s*0.95), lb, font=nun(s, "Black"), fill=WHITE, anchor="mm")
            d.text((tx + gw/2, ty + hh + 14 + s*2.35), f"{COUNTS[k]} desafios", font=nun(s*0.85, "Bold"), fill=INK, anchor="mm")
            k += 1
        else: continue
        break

def v_calendar(img, box):
    x0, y0, x1, y1 = box; bw, bh = x1-x0, y1-y0
    v_fan(["sudoku9", "maze", "palitos"], spread=8)(img, (x0 + bw*0.38, y0, x1, y1))
    d = ImageDraw.Draw(img)
    cw = bw*0.5; cx0 = x0; cy0 = y0 + bh*0.08; ch = bh*0.8
    shadow(img, (cx0, cy0, cx0+cw, cy0+ch), radius=28)
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([cx0, cy0, cx0+cw, cy0+ch], 28, fill=WHITE)
    d.rounded_rectangle([cx0, cy0, cx0+cw, cy0+ch*0.16], 28, fill=RED); d.rectangle([cx0, cy0+ch*0.1, cx0+cw, cy0+ch*0.16], fill=RED)
    d.text((cx0+cw/2, cy0+ch*0.08), "DESAFIO DO DIA", font=lil(cw*0.1), fill=WHITE, anchor="mm")
    days = ["S", "T", "Q", "Q", "S"]; gx = cw/5
    for i, dd in enumerate(days): d.text((cx0 + gx*(i+.5), cy0+ch*0.22), dd, font=nun(cw*0.06, "Black"), fill=(150, 150, 160), anchor="mm")
    n = 1
    for r in range(5):
        for c in range(5):
            cx, cy = cx0 + gx*(c+.5), cy0 + ch*0.32 + r*ch*0.14
            d.text((cx, cy), str(n), font=nun(cw*0.06, "Bold"), fill=INK, anchor="mm")
            d.line([(cx-gx*0.3, cy+4), (cx-gx*0.06, cy+gx*0.22), (cx+gx*0.32, cy-gx*0.22)], fill=GREEN, width=int(gx*0.09), joint="curve")
            n += 1

def v_turma(img, box):
    x0, y0, x1, y1 = box; bw, bh = x1-x0, y1-y0
    items = [("lab_n1", "COMEÇANDO", (46, 196, 120), 1), ("x07", "NO MEIO", (255, 170, 0), 3), ("sudoku9", "JÁ DOMINA", (225, 45, 70), 5)]
    w = int(min(bw/3*0.9, bh*0.7/1.414)); h = int(w*1.414); gap = (bw - 3*w)/2
    for i, (nm, lb, col, n) in enumerate(items):
        x = x0 + i*(w+gap); y = y0 + bh*0.04 + (2-i)*bh*0.04
        paste_page(img, page(nm), x, y, w, angle=[3, 0, -3][i], radius=12)
        d = ImageDraw.Draw(img); ly = y + h + bh*0.05
        d.rounded_rectangle([x, ly, x+w, ly + bh*0.16], 20, fill=col)
        d.text((x+w/2, ly + bh*0.05), lb, font=lil(w*0.13), fill=WHITE, anchor="mm")
        stars(d, x + w/2 - (n*w*0.13)/2, ly + bh*0.085, n, w*0.055, gap=w*0.13, total=n)

def v_before_after(before, after, crop=None):
    def f(img, box):
        x0, y0, x1, y1 = box; bw, bh = x1-x0, y1-y0
        w = int(min(bw*0.5, bh*0.86/1.414)); h = int(w*1.414)
        paste_page(img, page(before), x0 + bw*0.02, y0 + bh*0.1, w, angle=4, radius=12)
        paste_page(img, page(after), x1 - w - bw*0.02, y0 + bh*0.02, w, angle=-3, radius=12)
        d = ImageDraw.Draw(img)
        for (cx, txt, col) in [(x0 + bw*0.02 + w*0.45, "ANTES", (120, 120, 130)), (x1 - w*0.55 - bw*0.02, "DEPOIS", GREEN)]:
            tw = d.textlength(txt, font=lil(bw*0.055)) + 40
            d.rounded_rectangle([cx - tw/2, y1 - bh*0.1, cx + tw/2, y1 - bh*0.1 + bw*0.075], 18, fill=col)
            d.text((cx, y1 - bh*0.1 + bw*0.037), txt, font=lil(bw*0.055), fill=WHITE, anchor="mm")
        # arrow
        ax = x0 + bw/2; ay = y0 + bh*0.48; r = bw*0.06
        d.ellipse([ax-r, ay-r, ax+r, ay+r], fill=YEL)
        d.polygon([(ax-r*0.35, ay-r*0.45), (ax+r*0.5, ay), (ax-r*0.35, ay+r*0.45)], fill=INK)
    return f

def v_list(items, pagename="oque"):
    def f(img, box):
        x0, y0, x1, y1 = box; bw, bh = x1-x0, y1-y0
        w = int(bw*0.42)
        paste_page(img, page(pagename), x1 - w*0.95, y0 + bh*0.04, w, angle=-5, radius=12)
        d = ImageDraw.Draw(img)
        n = len(items); rh = bh/n
        for i, it in enumerate(items):
            y = y0 + i*rh + rh*0.12
            bx1 = x0 + bw*0.66
            shadow(img, (x0, y, bx1, y + rh*0.76), radius=22, blur=10, off=(0, 6), alpha=60)
            d = ImageDraw.Draw(img)
            d.rounded_rectangle([x0, y, bx1, y + rh*0.76], 22, fill=WHITE)
            r = rh*0.24; cx, cy = x0 + rh*0.42, y + rh*0.38
            d.ellipse([cx-r, cy-r, cx+r, cy+r], fill=GREEN)
            d.line([(cx-r*0.45, cy), (cx-r*0.1, cy+r*0.38), (cx+r*0.5, cy-r*0.38)], fill=WHITE, width=int(r*0.28), joint="curve")
            s = fit_text(d, it, lambda z: nun(z, "Black"), bx1 - cx - r - 30, rh*0.3)
            d.text((cx + r + 18, cy), it, font=nun(s, "Black"), fill=INK, anchor="lm")
    return f

def v_week(img, box):
    x0, y0, x1, y1 = box; bw, bh = x1-x0, y1-y0
    rows = [("SEG", "Sudoku", "sudoku9", (0.45, 0.05, 0.98, 0.5)), ("TER", "Palitos", "palitos", (0.05, 0.18, 0.98, 0.45)),
            ("QUA", "Labirinto", "maze", (0.15, 0.3, 0.85, 0.82)), ("QUI", "Detetive", "detetive", (0.05, 0.3, 0.98, 0.68)),
            ("SEX", "Charadas", "charadas", (0.05, 0.18, 0.98, 0.45))]
    cols = [PURPLE, (40, 150, 240), (0, 168, 96), (255, 138, 30), (225, 45, 70)]
    rh = bh/5
    for i, (dd, nm, pg, cr) in enumerate(rows):
        y = y0 + i*rh + rh*0.08; hh = rh*0.84
        shadow(img, (x0, y, x1, y+hh), radius=24, blur=10, off=(0, 6), alpha=60)
        d = ImageDraw.Draw(img)
        d.rounded_rectangle([x0, y, x1, y+hh], 24, fill=WHITE)
        d.rounded_rectangle([x0, y, x0 + bw*0.2, y+hh], 24, fill=cols[i]); d.rectangle([x0 + bw*0.1, y, x0 + bw*0.2, y+hh], fill=cols[i])
        d.text((x0 + bw*0.1, y + hh/2), dd, font=lil(hh*0.42), fill=WHITE, anchor="mm")
        d.text((x0 + bw*0.24, y + hh/2), nm, font=lil(hh*0.36), fill=INK, anchor="lm")
        p = page(pg); W, H = p.size; c = p.crop((int(cr[0]*W), int(cr[1]*H), int(cr[2]*W), int(cr[3]*H)))
        th = int(hh*0.86); tw = int(c.width*th/c.height); tw = min(tw, int(bw*0.38)); th2 = int(c.height*tw/c.width)
        c = rounded(c.resize((tw, th2), Image.LANCZOS), 10)
        img.alpha_composite(c, (int(x1 - tw - 14), int(y + (hh-th2)/2)))

def v_codes(img, box):
    x0, y0, x1, y1 = box; bw, bh = x1-x0, y1-y0
    w = int(min(bw*0.5, bh*0.8/1.414))
    paste_page(img, page("gab_sud"), x0 + bw*0.0, y0 + bh*0.06, w, angle=5, radius=12)
    paste_page(img, page("bncc_sud"), x0 + bw*0.26, y0 + bh*0.0, w, angle=-3, radius=12)
    d = ImageDraw.Draw(img)
    codes = ["EF01MA09", "EF02MA12", "EF03MA05", "EF04MA15", "EF05MA11", "EF35LP04"]
    cols = [PURPLE, (40, 150, 240), (0, 168, 96), (255, 138, 30), (225, 45, 70), INK]
    for i, c in enumerate(codes):
        cy = y0 + bh*0.06 + i*bh*0.145
        cx = x1 - bw*0.02
        f = nun(bw*0.045, "Black"); tw = d.textlength(c, font=f) + bw*0.06
        shadow(img, (cx - tw, cy, cx, cy + bw*0.08), radius=20, blur=8, off=(0, 5), alpha=70)
        d = ImageDraw.Draw(img)
        d.rounded_rectangle([cx - tw, cy, cx, cy + bw*0.08], 20, fill=cols[i])
        d.text((cx - tw/2, cy + bw*0.04), c, font=f, fill=WHITE, anchor="mm")

# ---------------- square visuals (zoom) ----------------
def sq_crop(name, crop):
    def f(img, box):
        x0, y0, x1, y1 = box; bw, bh = x1-x0, y1-y0
        p = page(name); W, H = p.size
        c = p.crop((int(crop[0]*W), int(crop[1]*H), int(crop[2]*W), int(crop[3]*H)))
        s = min(bw/c.width, bh/c.height); c = c.resize((int(c.width*s), int(c.height*s)), Image.LANCZOS)
        img.paste(c, (int(x0 + (bw-c.width)/2), int(y0 + (bh-c.height)/2)))
    return f

# ---------------- specs ----------------
S = []
def add(**k): S.append(k)

add(id="C01", nome="481 desafios", bg=(LILAC, LILAC2), kicker="LANÇAMENTO",
    title=["*481 desafios*", "de lógica prontos", "pra imprimir"], sub="Do 1º ao 5º ano · 14 tipos · 5 níveis · com gabarito",
    vis=v_counter(["maze", "sudoku9", "piramide", "pinte"]), sq=["481", "DESAFIOS"], sqvis=None, pill="481 desafios do 1º ao 5º ano")
add(id="C02", nome="2 anos sem repetir", bg=(YEL, (255, 236, 150)), kicker="DESAFIO DO DIA",
    title=["1 desafio por dia", "dura *mais de 2 anos*"], sub="481 desafios: dá pra 2 anos letivos inteiros sem repetir nenhum",
    vis=v_calendar, sq=["2 ANOS", "SEM REPETIR"], sqvis=sq_crop("caminho", (0.24, 0.18, 0.76, 0.54)), pill="481 desafios = 2 anos de desafio do dia")
add(id="C03", nome="5 níveis", bg=(SKY, (236, 246, 255)), kicker="5 NÍVEIS",
    title=["Do _nível 1_", "ao *nível 5*"], sub="Cada aluno no seu nível: do primeiro passo ao desafio de mestre",
    vis=v_levels(["lab_n1", "sud_n2", "x07", "char", "sudoku9"]), sq=["5 NÍVEIS", "DE DESAFIO"], sqvis=None, pill="5 níveis · 481 desafios")
add(id="C04", nome="Sudoku", bg=(MINT, (236, 252, 244)), kicker="48 SUDOKUS",
    title=["Do sudoku de figuras", "ao *sudoku 9x9*"], sub="Figuras, sílabas, letras, 6x6, X, par e ímpar e Killer",
    vis=v_page("sudoku9", angle=-3, back="sud_fig", crop=(0,0,1,0.53)), sq=["SUDOKU", "9x9"], sqvis=sq_crop("sudoku9", (0.40, 0.155, 0.97, 0.51)), pill="48 sudokus em 5 níveis")
add(id="C05", nome="Labirinto gigante", bg=(PINK, (255, 238, 244)), kicker="LABIRINTOS",
    title=["Seus alunos vão", "*pedir mais um*"], sub="Do labirinto pequeno com figuras ao labirinto gigante",
    vis=v_page("maze", angle=3, back="lab_n1", back_angle=-7, crop=(0,0,1,0.86)), sq=["LABIRINTO", "GIGANTE"], sqvis=sq_crop("maze", (0.12, 0.29, 0.86, 0.84)), pill="18 labirintos · do pequeno ao gigante")
add(id="C06", nome="Detetive", bg=(LILAC, LILAC2), kicker="DESAFIO DO DETETIVE",
    title=["Quem escondeu o", "*caderno da Duda?*"], sub="Leia as pistas, elimine os suspeitos e descubra o culpado",
    vis=v_page("detetive", angle=-3, back="det_n1", crop=(0,0,1,0.69)), sq=["QUEM", "FOI?"], sqvis=sq_crop("detetive", (0.04, 0.31, 0.96, 0.66)), pill="17 mistérios pra resolver")
add(id="C07", nome="Pinte e descubra", bg=(SKY, (236, 246, 255)), kicker="PINTE E DESCUBRA",
    title=["Pinte pelos números", "e surge um… *dinossauro!*"], sub="Grades de 5x5 até 12x12: lógica que vira desenho",
    vis=v_page("pinte", angle=3, crop=(0,0,1,0.9)), sq=["PINTE E", "DESCUBRA"], sqvis=sq_crop("pinte", (0.12, 0.23, 0.95, 0.87)), pill="22 desenhos escondidos")
add(id="C08", nome="Palitos", bg=(YEL, (255, 236, 150)), kicker="VOCÊ CONSEGUE?",
    title=["4 + 6 = 2", "*Mova só 2 palitos*"], sub="44 desafios dos palitos: mover, tirar ou pôr palitos",
    vis=v_page("palitos", angle=-3, crop=(0,0,1,0.54)), sq=["4 + 6 = 2 ?", "MOVA 2 PALITOS"], sqvis=sq_crop("pal_raw", (0.05, 0.18, 0.95, 0.32)), pill="A resposta está no gabarito")
add(id="C09", nome="Quadrado mágico", bg=(MINT, (236, 252, 244)), kicker="QUADRADO MÁGICO",
    title=["Tudo tem que", "somar *15*"], sub="Pirâmides, quadrados e triângulos mágicos: a conta vira jogo",
    vis=v_page("magico", angle=3, back="piramide", back_angle=-6, crop=(0,0,1,0.53)), sq=["QUADRADO", "MÁGICO"], sqvis=sq_crop("magico", (0.14, 0.19, 0.97, 0.5)), pill="36 pirâmides e quadrados mágicos")
add(id="C10", nome="Quem é quem", bg=(PINK, (255, 238, 244)), kicker="QUEM É QUEM?",
    title=["10 pistas, 5 andares.", "*Quem mora onde?*"], sub="Tabelas de detetive: leitura, atenção e raciocínio juntos",
    vis=v_page("quemequem", angle=-3, crop=(0,0,1,0.95)), sq=["QUEM É", "QUEM?"], sqvis=sq_crop("quemequem", (0.08, 0.46, 0.9, 0.93)), pill="32 desafios de Quem é Quem?")
add(id="C11", nome="Caminho dos números", bg=(LILAC, LILAC2), kicker="CAMINHO DOS NÚMEROS",
    title=["De 1 a 49", "*sem pular nenhuma casa*"], sub="Sequência numérica e localização num desafio só",
    vis=v_page("caminho", angle=3, crop=(0,0,1,0.54)), sq=["DE 1", "A 49"], sqvis=sq_crop("caminho", (0.24, 0.18, 0.76, 0.54)), pill="28 caminhos dos números")
add(id="C12", nome="14 tipos", bg=(WHITE, (244, 240, 255)), kicker="14 TIPOS",
    title=["*14 tipos* de desafio", "num só material"], sub="481 desafios · 282 páginas · 16 arquivos em PDF",
    vis=v_mosaic, sq=["14 TIPOS", "481 DESAFIOS"], sqvis=None, pill="14 tipos · 481 desafios")
add(id="C13", nome="Turma toda", bg=(YEL, (255, 236, 150)), kicker="TURMA HETEROGÊNEA",
    title=["Uma turma, *vários níveis*.", "Um só material."], sub="Os níveis não indicam o ano: cada criança avança no seu ritmo",
    vis=v_turma, sq=["TODA A", "TURMA"], sqvis=None, pill="Serve do 1º ao 5º ano")
add(id="C14", nome="Terminou antes", bg=(SKY, (236, 246, 255)), kicker="CANTINHO DA LÓGICA",
    title=["\"Profe, terminei!\"", "*E agora?*"], sub="Deixe desafios prontos pra quem termina antes",
    vis=v_fan(["charadas", "maze", "sudoku9"], spread=10), sq=["TERMINOU", "ANTES?"], sqvis=sq_crop("charadas", (0.04, 0.13, 0.97, 0.3)), pill="481 desafios pra quem termina antes")
add(id="C15", nome="Bônus", bg=(LILAC, LILAC2), kicker="BÔNUS",
    title=["Certificado de", "*Detetive da Lógica*"], sub="Certificados, selos de nível e de incentivo, ficha da turma e trilha do aluno",
    vis=v_fan(["bonus2", "cert", "bonus5"], spread=9), sq=["SELOS E", "CERTIFICADOS"], sqvis=sq_crop("bonus2", (0.03, 0.06, 0.97, 0.5)), pill="Bônus: certificados e selos")
add(id="C16", nome="Gabarito e BNCC", bg=(MINT, (236, 252, 244)), kicker="PLANEJAMENTO PRONTO",
    title=["Gabarito completo", "e *códigos da BNCC*"], sub="Em cada arquivo, prontos pro planejamento e pro diário",
    vis=v_codes, sq=["COM GABARITO", "E BNCC"], sqvis=None, pill="Gabarito + BNCC em cada tipo")
add(id="C17", nome="Conta sem parecer conta", bg=(PINK, (255, 238, 244)), kicker="CÁLCULO MENTAL",
    title=["Treina as contas", "*sem parecer conta*"], sub="Pirâmides de somas, balanças e grades: cálculo mental virando desafio",
    vis=v_page("piramide", angle=-3, back="x06", back_angle=7, crop=(0,0,1,0.55)), sq=["A CONTA", "VIRA JOGO"], sqvis=sq_crop("piramide", (0.1, 0.18, 0.9, 0.555)), pill="Lógica + matemática + leitura")
add(id="C18", nome="Antes e depois", bg=(WHITE, (244, 240, 255)), kicker="ANTES × DEPOIS",
    title=["Antes: *folha em branco*", "Depois: _cérebro ligado_"], sub="Sudoku 9x9 do nível 5, com gabarito pra conferir",
    vis=v_before_after("x01", "sudoku9"), sq=["ANTES", "DEPOIS"], sqvis=None, pill="Com gabarito completo")
add(id="C19", nome="O que você recebe", bg=(YEL, (255, 236, 150)), kicker="O QUE VEM NO MATERIAL",
    title=["Tudo o que", "você *recebe*"], sub=None,
    vis=v_list(["481 desafios de lógica", "14 tipos diferentes", "5 níveis de dificuldade", "282 páginas em 16 PDFs", "Gabarito + códigos da BNCC", "Certificados, selos e fichas"]),
    sq=["282", "PÁGINAS"], sqvis=None, pill="Pronto pra imprimir")
add(id="C20", nome="Semana pronta", bg=(LILAC, LILAC2), kicker="RODÍZIO SEMANAL",
    title=["Sua semana de", "*desafios pronta*"], sub="5 a 10 minutos por dia, na entrada ou depois do recreio",
    vis=v_week, sq=["5 A 10", "MINUTOS"], sqvis=sq_crop("maze", (0.16, 0.29, 0.86, 0.84)), pill="Um desafio diferente por dia")
