from lib import *
W, H = 1080, 1350
ANOS = [("1º ANO", "60", "números até 100, contas com dominós, sequências, sólidos, calendário e gráficos"),
        ("2º ANO", "60", "números até 1000, material dourado, conta armada, dobro e metade, relógio e medidas"),
        ("3º ANO", "64", "até 9 999, tabuadas, multiplicação e divisão, frações, planificações e dinheiro"),
        ("4º ANO", "64", "frações e decimais, divisão pela chave, ângulos, simetria, área e temperatura"),
        ("5º ANO", "64", "porcentagem, decimais, plano cartesiano, volume, probabilidade e gráfico de linhas")]

def wrap(d, s, font, maxw):
    words = s.split(); lines = []; cur = ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= maxw: cur = t
        else: lines.append(cur); cur = w
    lines.append(cur); return lines

def M11():  # jornal
    img = Image.new("RGBA", (W, H), (246, 240, 226, 255)); d = ImageDraw.Draw(img)
    text(d, (W // 2, 70), "JORNAL DA PROFESSORA", F("lilita", 74), INK, "mm")
    d.line([(40, 120), (W - 40, 120)], fill=INK, width=4); d.line([(40, 130), (W - 40, 130)], fill=INK, width=2)
    text(d, (W // 2, 152), "EDIÇÃO ESPECIAL · MATEMÁTICA", F("nun", 28, "Bold"), INK, "mm")
    d.line([(40, 176), (W - 40, 176)], fill=INK, width=2)
    hl = ["CHEGOU O VOLUME 2:", "312 ATIVIDADES NOVAS", "DO 1º AO 5º ANO"]
    y = 200
    for k, l in enumerate(hl):
        f = fit(l, "lilita", W - 100, 104); text(d, (W // 2, y), l, f, RED if k == 1 else INK, "ma"); y += 112
    # foto = capa
    c = capa().resize((470, 470)); cimg = Image.new("RGBA", (490, 490), WHITE); cimg.paste(c, (10, 10))
    shadow_paste(img, rot(cimg, -2), (50, 560), blur=10, alpha=80)
    d = ImageDraw.Draw(img)
    text(d, (290, 1080), "Nova coleção, com gabarito", F("nun", 26, "BoldItalic"), (80, 80, 80), "mm")
    # colunas de texto
    x = 580; y = 570; f = F("nun", 31, "SemiBold")
    paras = ["Professoras do 1º ao 5º ano já podem planejar a matemática do ano com atividades que NÃO repetem as do Volume 1.",
             "Cada folha vem com a versão do professor: resposta em vermelho e o código da BNCC.",
             "São 126 códigos de Matemática, em PDF pronto e PowerPoint editável."]
    for p in paras:
        for l in wrap(d, p, f, 450): text(d, (x, y), l, f, INK); y += 40
        y += 22
    d.line([(560, 570), (560, 1090)], fill=(120, 110, 90), width=2)
    namebar(img, H - 200, color=INK, h=160, size1=78, size2=46)
    d = ImageDraw.Draw(img); text(d, (W // 2, H - 22), "toque em ver detalhes e veja as páginas", F("nun", 28, "Bold"), INK, "mm")
    put_logo(img, (W - 210, 1010), 150); save(img, "M11")

def M12():  # quiz
    img = grad(W, H, (255, 120, 60), (240, 60, 100)); d = ImageDraw.Draw(img)
    text(d, (W // 2, 110), "Rápido:", F("lilita", 64), WHITE, "mm")
    text(d, (W // 2, 270), "7 × 8 = ?", F("lilita", 210), WHITE, "mm", stroke=10, sfill=(150, 20, 50))
    opts = ["54", "56", "58"]
    for k, o in enumerate(opts):
        x = 150 + k * 290; y = 430
        ok = o == "56"
        b = Image.new("RGBA", (240, 150), (0, 0, 0, 0)); bd = ImageDraw.Draw(b)
        bd.rounded_rectangle([0, 0, 239, 149], 34, fill=(255, 255, 255) if not ok else (60, 200, 110))
        text(bd, (120, 75), o, F("lilita", 96), INK if not ok else WHITE, "mm")
        shadow_paste(img, b, (x, y), blur=10, alpha=80)
    d = ImageDraw.Draw(img); text(d, (W // 2 + 145, 610), "✔ acertou!", F("lilita", 44), WHITE, "mm")
    sh = rot(sheet(GAB[13], 470), -4); shadow_paste(img, sh, (70, 680), blur=16, alpha=120)
    d = ImageDraw.Draw(img)
    y = 720
    for l in ["Seus alunos", "treinam isso e", "MUITO mais em", "312 atividades", "novas, com", "gabarito."]:
        text(d, (580, y), l, F("lilita", 60), WHITE if "MUITO" not in l else YEL); y += 70
    namebar(img, H - 170, color=WHITE, fg=RED, accent=INK, h=170, size1=78, size2=46)
    put_logo(img, "tr", 130); save(img, "M12")

def M13():  # celular com notificações
    img = grad(W, H, (40, 30, 80), (20, 20, 40)); d = ImageDraw.Draw(img)
    pw, ph = 640, 1200; px, py = (W - pw) // 2, 80
    cc = capa().crop((60, 330, 1080, 1080)); sc = ph / cc.height
    cc = cc.resize((int(cc.width * sc), ph)); scr = cc.crop(((cc.width - pw) // 2, 0, (cc.width - pw) // 2 + pw, ph)).convert("RGBA")
    scr = Image.alpha_composite(scr, Image.new("RGBA", scr.size, (0, 0, 0, 90)))
    sd = ImageDraw.Draw(scr)
    text(sd, (pw // 2, 120), "07:30", F("nun", 120, "SemiBold"), WHITE, "mm")
    notes = [("✅", "312 atividades novas", "de Matemática, 1º ao 5º ano"), ("📝", "Gabarito completo", "todas as respostas em vermelho"),
             ("📚", "126 códigos da BNCC", "em cada folha do professor"), ("💻", "PowerPoint editável", "+ PDF pronto para imprimir"),
             ("🎁", "2 bônus", "Mapa da BNCC e Avaliações")]
    y = 250
    for ic, t1, t2 in notes:
        n = Image.new("RGBA", (pw - 50, 150), (0, 0, 0, 0)); nd = ImageDraw.Draw(n)
        nd.rounded_rectangle([0, 0, n.width - 1, 149], 32, fill=(255, 255, 255, 235))
        nd.rounded_rectangle([20, 30, 110, 120], 22, fill=GREEN)
        if ic == "✅": nd.line([(42, 76), (60, 96), (92, 56)], fill=YEL, width=10)
        else: text(nd, (65, 75), {"📝": "A+", "📚": "BNCC", "💻": "PPT", "🎁": "+2"}[ic], F("lilita", 40 if ic == "📝" else 30), YEL, "mm")
        text(nd, (130, 38), t1, F("nun", 36, "ExtraBold"), INK)
        text(nd, (130, 86), t2, F("nun", 28, "SemiBold"), (90, 90, 100))
        text(nd, (n.width - 24, 34), "agora", F("nun", 24), (120, 120, 130), "ra")
        scr.alpha_composite(n, (25, y)); y += 168
    phone = Image.new("RGBA", (pw + 40, ph + 40), (0, 0, 0, 0)); pd = ImageDraw.Draw(phone)
    pd.rounded_rectangle([0, 0, pw + 39, ph + 39], 80, fill=(15, 15, 20))
    scr = round_corners(scr, 64); phone.alpha_composite(scr, (20, 20))
    pd.rounded_rectangle([pw // 2 - 70, 36, pw // 2 + 110, 76], 20, fill=(15, 15, 20))
    shadow_paste(img, phone, (px - 20, py - 20), blur=30, off=(0, 20), alpha=180)
    namebar(img, H - 150, color=YEL, fg=INK, accent=RED, h=150, size1=74, size2=44)
    put_logo(img, "tl", 110, pad=16); save(img, "M13")

def M14():  # mural de post-its
    img = Image.new("RGBA", (W, H), (196, 150, 100, 255)); d = ImageDraw.Draw(img)
    rng = np.random.default_rng(3)
    arr = np.asarray(img).copy(); noise = rng.integers(-18, 18, (H, W, 1)); arr[..., :3] = np.clip(arr[..., :3].astype(int) + noise, 0, 255); img = Image.fromarray(arr.astype(np.uint8))
    d = ImageDraw.Draw(img)
    card = Image.new("RGBA", (980, 200), (0, 0, 0, 0)); cd = ImageDraw.Draw(card)
    cd.rectangle([0, 0, 979, 199], fill=WHITE)
    text(cd, (490, 70), NAME1, F("lilita", 80), GREEN, "mm"); text(cd, (490, 150), NAME2, F("lilita", 50), RED, "mm")
    shadow_paste(img, rot(card, 1), (50, 40), blur=10, alpha=100)
    cols = [(255, 236, 120), (255, 180, 200), (170, 230, 255), (190, 245, 170), (255, 205, 140)]
    pos = [(60, 290, -4), (560, 300, 3), (60, 640, 2), (560, 650, -3), (300, 960, 2)]
    for (ano, n, txt), c, (x, y, a) in zip(ANOS, cols, pos):
        p = Image.new("RGBA", (460, 330), c + (255,)); pdd = ImageDraw.Draw(p)
        text(pdd, (24, 18), f"{ano} · {n} ativ.", F("gochi", 52), INK)
        yy = 90
        for l in wrap(pdd, txt, F("gochi", 38), 410): text(pdd, (24, yy), l, F("gochi", 38), (40, 40, 70)); yy += 44
        shadow_paste(img, rot(p, a), (x, y), blur=10, off=(4, 10), alpha=110)
        d = ImageDraw.Draw(img); d.ellipse([x + 210, y - 4, x + 250, y + 36], fill=RED)
    sh = rot(sheet(GAB[18], 230), 6); shadow_paste(img, sh, (800, 990), blur=10, alpha=110)
    pill(img, (360, 1300), "com gabarito e códigos BNCC", F("lilita", 40), INK, YEL)
    put_logo(img, "tr", 110, pad=14); save(img, "M14")

def M15():  # caixinha de perguntas
    img = grad(W, H, (255, 90, 160), (255, 170, 60)); d = ImageDraw.Draw(img)
    q = Image.new("RGBA", (900, 330), (0, 0, 0, 0)); qd = ImageDraw.Draw(q)
    qd.rounded_rectangle([0, 0, 899, 329], 50, fill=WHITE)
    qd.rounded_rectangle([0, 0, 899, 110], 50, fill=INK); qd.rectangle([0, 60, 899, 110], fill=INK)
    text(qd, (450, 58), "Faça uma pergunta", F("nun", 40, "ExtraBold"), WHITE, "mm")
    text(qd, (450, 175), "Tem matemática NOVA do 1º ao 5º", F("nun", 44, "ExtraBold"), INK, "mm")
    text(qd, (450, 245), "com gabarito e BNCC? 🙏".replace(" 🙏", ""), F("nun", 44, "ExtraBold"), INK, "mm")
    shadow_paste(img, rot(q, -2), (90, 70), blur=16, alpha=110)
    d = ImageDraw.Draw(img)
    text(d, (W // 2, 470), "Tem sim! 👇".replace(" 👇", ""), F("lilita", 110), WHITE, "mm", stroke=8, sfill=(200, 40, 100))
    c = capa().resize((440, 440)).convert("RGBA"); c = round_corners(c, 30)
    shadow_paste(img, rot(c, -5), (60, 580), blur=20, alpha=140)
    sh = rot(sheet(GAB[16], 400), 5); shadow_paste(img, sh, (580, 560), blur=20, alpha=140)
    d = ImageDraw.Draw(img)
    pill(img, (W // 2, 1085), "312 atividades novas com gabarito", F("lilita", 46), YEL, INK)
    pill(img, (W // 2, 1170), "126 códigos BNCC · PowerPoint editável", F("lilita", 38), INK, WHITE)
    namebar(img, H - 140, color=WHITE, fg=GREEN, accent=RED, h=140, size1=70, size2=42)
    put_logo(img, "br", 110, pad=8) if False else None
    put_logo(img, (W - 190, 470 - 50), 120)
    save(img, "M15")

if __name__ == "__main__":
    for f in (M11, M12, M13, M14, M15): f()
