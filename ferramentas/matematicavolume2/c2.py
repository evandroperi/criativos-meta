from lib import *
W, H = 1080, 1350

def M06():  # lupa no código BNCC
    img = grad(W, H, (255, 250, 235), (255, 236, 200)); d = ImageDraw.Draw(img)
    text(d, (60, 60), "Todos os", F("lilita", 62), INK)
    text(d, (60, 125), "126 CÓDIGOS", F("lilita", 116), RED)
    text(d, (60, 245), "da BNCC de Matemática", F("lilita", 62), INK)
    pi = GAB[20]
    sh = rot(sheet(pi, 640), 4)
    shadow_paste(img, sh, (60, 360), blur=20, off=(0, 16), alpha=120)
    # lupa
    p = page(pi); zoom = p.crop((10, 10, 560, 175))
    R = 230
    z = zoom.resize((int(zoom.width * 2 * R / zoom.height * 0.62), int(2 * R * 0.62)), Image.LANCZOS)
    circ = Image.new("RGBA", (2 * R, 2 * R), (255, 255, 255, 255)); circ.paste(z, (-40, (2 * R - z.height) // 2))
    m = Image.new("L", (2 * R, 2 * R), 0); ImageDraw.Draw(m).ellipse([0, 0, 2 * R - 1, 2 * R - 1], fill=255); circ.putalpha(m)
    lens = Image.new("RGBA", (2 * R + 260, 2 * R + 260), (0, 0, 0, 0)); ld = ImageDraw.Draw(lens)
    ld.line([(2 * R - 30, 2 * R - 30), (2 * R + 230, 2 * R + 230)], fill=(70, 45, 30), width=60)
    lens.alpha_composite(circ, (0, 0))
    ld.ellipse([0, 0, 2 * R - 1, 2 * R - 1], outline=(40, 40, 50), width=26)
    shadow_paste(img, lens, (430, 470), blur=20, off=(10, 20), alpha=140)
    pill(img, (W // 2, 1110), "no gabarito de cada página", F("lilita", 44), YEL, INK)
    namebar(img, H - 170, color=GREEN, h=170, size1=78, size2=46)
    put_logo(img, "tr", 140); save(img, "M06")

def M07():  # fichário com abas por ano
    img = Image.new("RGBA", (W, H), (236, 244, 252, 255)); d = ImageDraw.Draw(img)
    text(d, (60, 60), "5 cadernos NOVOS", F("lilita", 86), INK)
    text(d, (60, 160), "um para cada ano", F("lilita", 62), BLUE)
    cols = [RED, ORANGE, GREEN2, BLUE, PURPLE]
    bx, by, bw, bh = 90, 280, 690, 860
    # páginas atrás
    for k in range(4, -1, -1):
        s = sheet(GAB[k * 5 + 2], bw)
        s = s.crop((0, 0, bw, bh))
        off = k * 14
        tab = Image.new("RGBA", (bw + 190, bh), (0, 0, 0, 0)); td = ImageDraw.Draw(tab)
        ty = 20 + k * 150
        td.rounded_rectangle([bw - 30, ty, bw + 170, ty + 135], 28, fill=cols[k])
        text(td, (bw + 70, ty + 45), f"{k+1}º", F("lilita", 64), WHITE, "mm")
        text(td, (bw + 70, ty + 100), "ANO", F("lilita", 38), WHITE, "mm")
        tab.alpha_composite(s, (0, 0))
        shadow_paste(img, tab, (bx + off, by + off), blur=12, off=(4, 8), alpha=80)
    d = ImageDraw.Draw(img)
    namebar(img, H - 150, color=GREEN, h=150, size1=72, size2=44)
    pill(img, (W // 2, H - 200), "312 ATIVIDADES COM GABARITO", F("lilita", 42), YEL, INK)
    put_logo(img, "tr", 140); save(img, "M07")

def M08():  # leque de páginas
    img = grad(W, H, (88, 40, 190), (150, 70, 235)); d = ImageDraw.Draw(img)
    text(d, (W // 2, 90), NAME1, F("lilita", 88), WHITE, "mm")
    text(d, (W // 2, 180), NAME2, F("lilita", 56), YEL, "mm")
    pgs = [GAB[2], GAB[6], GAB[9], GAB[12], GAB[14], GAB[17], GAB[19], GAB[22], GAB[24]]
    cx, cy = W // 2, 1500
    n = len(pgs)
    for k, pi in enumerate(pgs):
        ang = -48 + k * 12
        s = sheet(pi, 330)
        pad = Image.new("RGBA", (s.width, s.height * 2 + 900), (0, 0, 0, 0)); pad.alpha_composite(s, (0, 0))
        r = pad.rotate(-ang, resample=Image.BICUBIC, expand=True, center=(s.width // 2, s.height + 900 // 2 + s.height // 2))
        # center of rotation maps to cx,cy
        rx = cx - r.width // 2; ry = cy - r.height // 2
        shadow_paste(img, r, (rx, ry - 260), blur=10, off=(0, 8), alpha=90)
    d = ImageDraw.Draw(img)
    pill(img, (W // 2, 1180), "312 atividades novas + gabarito", F("lilita", 48), YEL, INK)
    pill(img, (W // 2, 1275), "PDF + PowerPoint 100% editável", F("lilita", 38), WHITE, PURPLE)
    put_logo(img, "br", 120, pad=18); save(img, "M08")

def M09():  # parede de atividades + selo
    img = Image.new("RGBA", (W, H), (245, 245, 245, 255)); d = ImageDraw.Draw(img)
    tw = 200; th = int(tw * 1283 / 907)
    allp = GAB + ALU
    k = 0
    for r in range(-1, 6):
        for c in range(-1, 6):
            pi = allp[k % len(allp)]; k += 7
            s = sheet(pi, tw)
            x = c * (tw + 18) + (60 if r % 2 else -40); y = r * (th + 18) + 60
            shadow_paste(img, s, (x, y), blur=6, off=(0, 4), alpha=60)
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 70)); img.alpha_composite(ov)
    R = 300
    st = Image.new("RGBA", (2 * R, 2 * R), (0, 0, 0, 0)); sd = ImageDraw.Draw(st)
    sd.ellipse([0, 0, 2 * R - 1, 2 * R - 1], fill=YEL); sd.ellipse([22, 22, 2 * R - 23, 2 * R - 23], outline=INK, width=6)
    text(sd, (R, R - 60), "312", F("lilita", 230), INK, "mm")
    text(sd, (R, R + 105), "ATIVIDADES", F("lilita", 64), INK, "mm")
    text(sd, (R, R + 170), "NOVAS", F("lilita", 58), RED, "mm")
    shadow_paste(img, rot(st, -6), (W // 2 - R - 10, 330), blur=24, off=(0, 20), alpha=160)
    namebar(img, H - 230, color=RED, h=180, size1=86, size2=50)
    d = ImageDraw.Draw(img)
    d.rectangle([0, H - 50, W, H], fill=INK)
    text(d, (W // 2, H - 25), "com gabarito · códigos BNCC · editável", F("nun", 30, "Bold"), WHITE, "mm")
    put_logo(img, "tr", 140); save(img, "M09")

def M10():  # post de perfil
    img = Image.new("RGBA", (W, H), (255, 255, 255, 255)); d = ImageDraw.Draw(img)
    l = logo(110); av = Image.new("RGBA", (130, 130), (0, 0, 0, 0)); ad = ImageDraw.Draw(av)
    ad.ellipse([0, 0, 129, 129], fill=(255, 255, 255), outline=(220, 60, 120), width=5); av.alpha_composite(l, (10, (130 - l.height) // 2))
    img.alpha_composite(av, (50, 50)); d = ImageDraw.Draw(img)
    text(d, (200, 72), "Atividades Anos Iniciais", F("nun", 40, "ExtraBold"), INK)
    text(d, (200, 124), "@atividadesanosiniciais", F("nun", 32), (120, 120, 130))
    q = ["Professora, chegou a", "continuação da Matemática:", "312 atividades NOVAS,", "do 1º ao 5º ano 👇"]
    q[-1] = "do 1º ao 5º ano."
    y = 230
    for k, line in enumerate(q):
        text(d, (60, y), line, F("nun", 58, "ExtraBold"), RED if k == 2 else INK); y += 74
    sh = rot(sheet(GAB[11], 560), -2)
    shadow_paste(img, sh, (60, 560), blur=18, off=(0, 12), alpha=110)
    sh2 = rot(sheet(ALU[11], 400), 4)
    shadow_paste(img, sh2, (620, 700), blur=18, off=(0, 12), alpha=110)
    pill(img, (820, 640), "COM GABARITO", F("lilita", 40), RED, WHITE)
    namebar(img, H - 170, color=GREEN, h=170, size1=78, size2=46)
    save(img, "M10")

if __name__ == "__main__":
    for f in (M06, M07, M08, M09, M10): f()
