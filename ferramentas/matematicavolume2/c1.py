from lib import *
W, H = 1080, 1350

def M01():  # gráfico de barras feito de pilhas de folhas
    img = grad(W, H, (232, 246, 255), (255, 255, 255)); d = ImageDraw.Draw(img)
    text(d, (60, 70), "O ano inteiro de", F("lilita", 64), INK)
    text(d, (60, 140), "MATEMÁTICA", F("lilita", 104), BLUE)
    text(d, (60, 250), "em um gráfico só", F("lilita", 64), INK)
    # eixos
    x0, ybase = 120, 1060
    d.line([(x0, 380), (x0, ybase)], fill=INK, width=6); d.line([(x0, ybase), (1010, ybase)], fill=INK, width=6)
    vals = [60, 60, 64, 64, 64]; cols = [RED, ORANGE, GREEN2, BLUE, PURPLE]
    pgs = [4, 10, 8, 2, 6]  # 1º..5º ano (gabaritos)
    bw = 150; gap = 26
    for k, (v, c, pi) in enumerate(zip(vals, cols, pgs)):
        bx = x0 + 40 + k * (bw + gap)
        top = ybase - int((v - 40) * 22) - 120
        hh = ybase - top; p = page(pi); pw = int(p.width * hh / p.height)
        sh = p.resize((pw, hh), Image.LANCZOS).crop(((pw - bw) // 2, 0, (pw - bw) // 2 + bw, hh)).convert("RGBA")
        shadow_paste(img, sh, (bx, top), blur=8, off=(4, 6), alpha=90)
        d = ImageDraw.Draw(img)
        d.rectangle([bx, top, bx + bw, top + 22], fill=c)
        text(d, (bx + bw // 2, top - 46), str(v), F("lilita", 70), c, "mm", stroke=5)
        text(d, (bx + bw // 2, ybase + 40), f"{k+1}º ANO", F("lilita", 38), INK, "mm")
    pill(img, (W // 2, 1150), "312 ATIVIDADES NOVAS COM GABARITO", F("lilita", 44), YEL, INK)
    namebar(img, H - 140, h=140, size1=70, size2=42)
    put_logo(img, "tr", 140); save(img, "M01")

def M02():  # conta armada no caderno quadriculado
    img = Image.new("RGBA", (W, H), (252, 252, 247, 255)); d = ImageDraw.Draw(img)
    for x in range(0, W, 45): d.line([(x, 0), (x, H)], fill=(205, 222, 240), width=2)
    for y in range(0, H, 45): d.line([(0, y), (W, y)], fill=(205, 222, 240), width=2)
    d.line([(110, 0), (110, H)], fill=(240, 120, 120), width=4)
    text(d, (150, 60), "A conta da professora", F("gochi", 72), INK)
    text(d, (150, 140), "para o ano inteiro:", F("gochi", 72), INK)
    f = F("gochi", 118); x = 520
    rows = [("1º ano", "60"), ("2º ano", "60"), ("3º ano", "64"), ("4º ano", "64"), ("5º ano", "64")]
    y = 270
    for k, (a, b) in enumerate(rows):
        text(d, (x - 40, y + 60), a, F("gochi", 54), (90, 90, 110), "rm")
        text(d, (x + 260, y), b, f, (20, 40, 140), "ra")
        if k == 4: text(d, (x + 20, y + 4), "+", f, (20, 40, 140))
        y += 112
    d.line([(x, y + 14), (x + 280, y + 14)], fill=INK, width=8)
    text(d, (x + 270, y + 30), "312", F("gochi", 170), RED, "ra")
    # círculo vermelho
    d.ellipse([x + 20, y + 30, x + 300, y + 230], outline=RED, width=7)
    text(d, (x + 160, y + 270), "atividades NOVAS!", F("gochi", 64), RED, "mm")
    # página espiando
    sh = rot(sheet(GAB[7], 300, border=0), 8)
    shadow_paste(img, sh, (-40, 900))
    pill(img, (W // 2 + 160, 1190), "com gabarito e códigos BNCC", F("lilita", 40), YEL, INK)
    d = ImageDraw.Draw(img)
    text(d, (W // 2 + 160, 1270), NAME1 + " · VOLUME 2", fit(NAME1 + " · VOLUME 2", "lilita", 640, 52), GREEN, "mm")
    put_logo(img, "tr", 140); save(img, "M02")

def M03():  # calculadora gigante
    img = grad(W, H, (27, 67, 50), (14, 40, 30)); d = ImageDraw.Draw(img)
    text(d, (W // 2, 90), "Faça a conta:", F("lilita", 70), YEL, "mm")
    cx0, cy0, cx1, cy1 = 170, 170, 910, 1150
    calc = Image.new("RGBA", (cx1 - cx0, cy1 - cy0), (0, 0, 0, 0)); cd = ImageDraw.Draw(calc)
    cd.rounded_rectangle([0, 0, calc.width - 1, calc.height - 1], 60, fill=(55, 62, 80))
    cd.rounded_rectangle([10, 10, calc.width - 11, calc.height - 14], 54, fill=(72, 80, 102))
    cd.rounded_rectangle([60, 60, calc.width - 60, 300], 24, fill=(196, 222, 170))
    text(cd, (calc.width - 100, 190), "312", F("lilita", 190), (30, 50, 30), "rm")
    text(cd, (90, 100), "atividades novas", F("nun", 34, "Bold"), (60, 90, 60))
    keys = ["60", "+", "60", "+", "64", "+", "64", "+", "64", "=", "✓", "BNCC"]
    keys = [["7", "8", "9", "÷"], ["4", "5", "6", "×"], ["1", "2", "3", "−"], ["0", ".", "=", "+"]]
    kw, kh = 130, 120; gx = (calc.width - 4 * kw) // 5
    for r, row in enumerate(keys):
        for c, k in enumerate(row):
            x = gx + c * (kw + gx); y = 350 + r * (kh + 28)
            col = (255, 140, 30) if c == 3 else ((230, 60, 60) if k == "=" else (238, 240, 246))
            cd.rounded_rectangle([x, y + 8, x + kw, y + kh + 8], 26, fill=(30, 32, 44))
            cd.rounded_rectangle([x, y, x + kw, y + kh], 26, fill=col)
            text(cd, (x + kw // 2, y + kh // 2), k, F("lilita", 64), WHITE if c == 3 or k == "=" else INK, "mm")
    calc = rot(calc, -4)
    shadow_paste(img, calc, (cx0 - 20, cy0), blur=30, off=(0, 30), alpha=160)
    d = ImageDraw.Draw(img)
    text(d, (W // 2, 1210), NAME1, F("lilita", 74), WHITE, "mm")
    text(d, (W // 2, 1285), NAME2, F("lilita", 46), YEL, "mm")
    pill(img, (820, 205), "+ GABARITO", F("lilita", 40), RED, WHITE)
    put_logo(img, "tl", 130); save(img, "M03")

def M04():  # nota 10 / correção
    img = Image.new("RGBA", (W, H), (255, 236, 92, 255)); d = ImageDraw.Draw(img)
    text(d, (60, 60), "Corrigir 30 cadernos", F("lilita", 74), INK)
    text(d, (60, 140), "em minutos?", F("lilita", 74), INK)
    sh = sheet(GAB[1], 700, border=0)
    sh = rot(sh, -3)
    shadow_paste(img, sh, (190, 260), blur=24, off=(0, 20), alpha=130)
    d = ImageDraw.Draw(img)
    # selo nota 10
    st = Image.new("RGBA", (300, 300), (0, 0, 0, 0)); sd = ImageDraw.Draw(st)
    sd.ellipse([10, 10, 290, 290], outline=RED, width=14)
    text(sd, (150, 150), "10", F("chewy", 160), RED, "mm")
    shadow_paste(img, rot(st, -12), (730, 640), blur=6, alpha=40)
    d = ImageDraw.Draw(img)
    pill(img, (W // 2, 1085), "O GABARITO JÁ VEM RESPONDIDO EM VERMELHO", F("lilita", 38), RED, WHITE)
    namebar(img, H - 170, color=INK, h=170, size1=78, size2=46)
    put_logo(img, "tr", 140); save(img, "M04")

def M05():  # aluno x professor
    img = Image.new("RGBA", (W, H), (255, 255, 255, 255)); d = ImageDraw.Draw(img)
    d.polygon([(W // 2 + 60, 0), (W, 0), (W, H), (W // 2 - 60, H)], fill=(255, 232, 232))
    d.polygon([(0, 0), (W // 2 + 60, 0), (W // 2 - 60, H), (0, H)], fill=(230, 242, 255))
    text(d, (W // 2 + 90, 80), "Cada atividade em 2 versões", fit("Cada atividade em 2 versões", "lilita", W - 260, 64), INK, "mm")
    a = rot(sheet(ALU[3], 470), 3); g = rot(sheet(GAB[3], 470), -3)
    shadow_paste(img, a, (40, 210)); shadow_paste(img, g, (560, 230))
    pill(img, (275, 900), "FOLHA DO ALUNO", F("lilita", 40), BLUE, WHITE)
    pill(img, (805, 920), "FOLHA DO PROFESSOR", F("lilita", 40), RED, WHITE)
    d = ImageDraw.Draw(img)
    text(d, (805, 985), "resposta + código BNCC", F("nun", 34, "Bold"), RED, "mm")
    text(d, (275, 965), "limpa para imprimir", F("nun", 34, "Bold"), BLUE, "mm")
    namebar(img, H - 220, h=170, size1=78, size2=46)
    d = ImageDraw.Draw(img)
    text(d, (W // 2, H - 26), "312 atividades novas · PDF + PowerPoint editável", F("nun", 30, "Bold"), INK, "mm")
    put_logo(img, "tl", 120, pad=18); save(img, "M05")

if __name__ == "__main__":
    for f in (M01, M02, M03, M04, M05): f()
