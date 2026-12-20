from base import *
import sys

CODES = [('EF06MA03', 'operações'), ('EF06MA07', 'frações'), ('EF06MA25', 'ângulos'), ('EF07MA03', 'inteiros'),
         ('EF07MA18', 'equações'), ('EF08MA01', 'científica'), ('EF08MA08', 'sistemas'),
         ('EF09MA09', '2º grau'), ('EF09MA14', 'Pitágoras'), ('EF09MA06', 'funções')]


def mt11():
    im = new(C['ink']); gridbg(im, 54, col='#2A1F4A'); d = ImageDraw.Draw(im)
    d.text((60, 55), 'Cada exercício ligado', font=AB(56), fill='white')
    d.text((60, 128), 'a uma habilidade da', font=AB(56), fill='white')
    d.text((60, 200), 'BNCC', font=AB(124), fill=C['yel'])
    cols = [C['sky'], C['sky'], C['sky'], C['mint'], C['mint'], C['yel'], C['yel'], C['coral'], C['coral'], C['coral']]
    for i, ((code, lab), col) in enumerate(zip(CODES, cols)):
        x = 60 if i % 2 == 0 else 550; y = 390 + (i // 2) * 116
        d.rounded_rectangle([x, y, x + 470, y + 96], 18, fill='#2E2352', outline=col, width=4)
        d.rounded_rectangle([x, y, x + 20, y + 96], 8, fill=col)
        d.text((x + 42, y + 48), code, font=JB(38, 800), fill='white', anchor='lm')
        d.text((x + 448, y + 48), lab, font=SG(24, 600), fill=col, anchor='rm')
    d.text((60, 990), 'Os códigos ficam no gabarito, não na folha do aluno.', font=SG(32, 600), fill='#CDBEF0')
    namebar(im, bg=C['orq'], subc='white', accent=None)
    save(im, 11)


def mt12():
    im = new('#FFF7E0'); gridbg(im, 45, col='#F2E4BC'); d = ImageDraw.Draw(im)
    d.text((60, 55), 'Simulado', font=AB(74), fill=C['ink'])
    d.text((60, 145), 'ESTILO SAEB', font=AB(74), fill=C['orq'])
    d.text((60, 245), 'em todas as unidades, com cartão-resposta', font=SG(34, 600), fill='#555')
    sh = framed(sheet(14), 460, border=8, col='white')
    shadow_paste(im, sh, (60, 320), rot=-1.5)
    cw_, ch_ = 380, 600
    card = Image.new('RGBA', (cw_, ch_), (0, 0, 0, 0)); cd = ImageDraw.Draw(card)
    cd.rounded_rectangle([0, 0, cw_ - 1, ch_ - 1], 24, fill='white', outline=C['ink'], width=4)
    cd.text((cw_ / 2, 44), 'CARTÃO-RESPOSTA', font=AB(28), fill=C['ink'], anchor='mm')
    ans = [1, 3, 0, 2, 1, 3, 2, 0]
    for q in range(8):
        y = 96 + q * 60
        cd.text((34, y + 23), '%02d' % (q + 1), font=JB(28, 800), fill=C['ink'], anchor='lm')
        for k, L in enumerate('ABCD'):
            x = 106 + k * 64
            if k == ans[q]:
                cd.ellipse([x, y, x + 46, y + 46], fill=C['pen']); cd.text((x + 23, y + 23), L, font=SG(24, 700), fill='white', anchor='mm')
            else:
                cd.ellipse([x, y, x + 46, y + 46], outline='#888', width=3); cd.text((x + 23, y + 23), L, font=SG(24, 700), fill='#888', anchor='mm')
    shadow_paste(im, card, (600, 400), rot=3)
    namebar(im)
    save(im, 12)


def mt13():
    im = new(C['mint']); d = ImageDraw.Draw(im)
    for i in range(-H, W, 70): d.line([(i, 0), (i + H, H)], fill='#3EF0AA', width=22)
    d = ImageDraw.Draw(im)
    d.text((60, 55), 'Tem JOGO pronto', font=AB(70), fill=C['ink'])
    d.text((60, 140), 'em cada unidade', font=AB(70), fill='white')
    d.text((60, 240), 'Ex.: Dominó das frações, do 6º ano', font=SG(34, 700), fill=C['ink'])
    sh = framed(sheet(11), 470, border=10, col='white')
    shadow_paste(im, sh, ((W - sh.width) // 2, 310), rot=2, alpha=110)
    namebar(im)
    save(im, 13)


def mt14():
    im = vgrad('#F3E3FA', '#E3D2F7'); d = ImageDraw.Draw(im)
    card = [60, 60, 1020, CB + 10]
    d.rounded_rectangle([card[0] + 8, card[1] + 12, card[2] + 8, card[3] + 12], 40, fill='#CDB6E6')
    d.rounded_rectangle(card, 40, fill='white')
    d.ellipse([110, 110, 190, 190], fill=C['orq']); d.text((150, 150), '?', font=AB(48), fill='white', anchor='mm')
    d.text((215, 118), 'ENQUETE · professores', font=SG(28, 700), fill='#888')
    d.text((215, 156), 'Responda com sinceridade', font=SG(26, 500), fill='#AAA')
    y = mtext(d, 110, 235, 'Prof., quanto tempo você leva para montar uma lista de exercícios de Matemática?', AB(44), C['ink'], 860, lh=1.2)
    y += 30
    for o in ['1 hora, procurando na internet', 'Uma tarde inteira', 'O fim de semana todo']:
        d.rounded_rectangle([110, y, 970, y + 104], 26, outline='#D6CFE2', width=4)
        d.ellipse([140, y + 32, 180, y + 72], outline='#B9AECD', width=4)
        d.text((210, y + 52), o, font=SG(34, 600), fill='#555', anchor='lm'); y += 124
    d.rounded_rectangle([110, y, 970, y + 140], 26, fill=C['orq'])
    d.ellipse([140, y + 50, 180, y + 90], fill='white'); check(d, 147, y + 56, 26, C['orq'], 6)
    d.text((210, y + 46), '0 minutos:', font=AB(38), fill=C['yel'], anchor='lm')
    d.text((210, y + 98), 'já vem pronto, com gabarito', font=SG(34, 700), fill='white', anchor='lm')
    namebar(im)
    save(im, 14)


def mt15():
    im = new(C['paper']); gridbg(im, 45); d = ImageDraw.Draw(im)
    d.text((60, 55), 'Uma unidade completa,', font=AB(58), fill=C['ink'])
    d.text((60, 130), 'fatia por fatia', font=AB(58), fill=C['orq'])
    cx, cy, r = 540, 560, 300
    cols = [C['sky'], C['orq'], C['mint'], C['yel'], C['coral'], '#7C5CFF', C['sky'], C['orq'], C['mint'], C['yel'], C['coral']]
    n = len(SECTIONS); a0 = -90
    for i in range(n):
        a1 = a0 + 360 / n
        d.pieslice([cx - r, cy - r, cx + r, cy + r], a0, a1, fill=cols[i], outline='white', width=6)
        am = math.radians((a0 + a1) / 2)
        d.text((cx + r * .72 * math.cos(am), cy + r * .72 * math.sin(am)), str(i + 1), font=AB(38),
               fill=C['ink'] if cols[i] in (C['yel'], C['mint'], C['sky']) else 'white', anchor='mm')
        a0 = a1
    d.ellipse([cx - 115, cy - 115, cx + 115, cy + 115], fill='white')
    d.text((cx, cy - 30), '11', font=AB(76), fill=C['orq'], anchor='mm')
    d.text((cx, cy + 40), 'etapas', font=SG(30, 700), fill=C['ink'], anchor='mm')
    labels = [f'{i + 1} {s.title()}' for i, (s, _) in enumerate(SECTIONS)]
    rows, line = [], ''
    for lb in labels:
        t = (line + '   ' + lb).strip()
        if tw(d, t, SG(26, 600)) > 940: rows.append(line); line = lb
        else: line = t
    rows.append(line)
    y = 900
    for rw in rows: ctext(d, W / 2, y, rw, SG(26, 600), '#444'); y += 40
    namebar(im)
    save(im, 15)


def mt16():
    im = vgrad('#2A0B45', '#5A1886'); d = ImageDraw.Draw(im)
    d.text((60, 55), 'TUDO O QUE VEM NO MATERIAL,', font=AB(42), fill='white')
    d.text((60, 110), 'PLANIFICADO', font=AB(84), fill=C['yel'])
    s = 196; ox, oy = 150, 250
    faces = [(1, 0, '483', 'páginas', C['yel']), (0, 1, '4', 'cadernos\n6º ao 9º', C['sky']), (1, 1, 'BNCC', 'código em\ncada folha', C['orq']),
             (2, 1, '3', 'níveis de\nexercício', C['mint']), (1, 2, 'GABARITO', 'comentado', C['coral']), (1, 3, 'PDF', '+ PowerPoint\neditável', 'white')]
    def flap(pts): d.polygon(pts, fill='#E9DDF5', outline=C['ink'])
    flap([(ox, oy + s), (ox + 28, oy + s - 36), (ox + s - 28, oy + s - 36), (ox + s, oy + s)])
    flap([(ox + 3 * s, oy + s), (ox + 3 * s + 36, oy + s + 28), (ox + 3 * s + 36, oy + 2 * s - 28), (ox + 3 * s, oy + 2 * s)])
    flap([(ox, oy + 2 * s), (ox + 28, oy + 2 * s + 36), (ox + s - 28, oy + 2 * s + 36), (ox + s, oy + 2 * s)])
    for c, r, big, small, col in faces:
        x, y = ox + c * s, oy + r * s
        d.rectangle([x, y, x + s, y + s], fill=col, outline=C['ink'], width=6)
        fs = 76 if len(big) <= 3 else (50 if len(big) <= 4 else 32)
        d.text((x + s / 2, y + 74), big, font=AB(fs), fill=C['ink'], anchor='mm')
        d.multiline_text((x + s / 2, y + 148), small, font=SG(22, 700), fill=C['ink'], anchor='mm', align='center', spacing=2)
    tx = ox + 2 * s + 50
    d.text((tx, oy + 2 * s + 40), 'Recorte,', font=KA(46), fill='white')
    d.text((tx, oy + 2 * s + 96), 'dobre e monte', font=KA(46), fill='white')
    d.text((tx, oy + 2 * s + 152), 'seu ano letivo!', font=KA(46), fill=C['yel'])
    namebar(im, bg='white', fg=C['ink'], subc=C['orqd'], cta_bg=C['orq'], cta_fg='white', accent=None)
    save(im, 16)


def mt17():
    im = new('white'); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W, 310], fill=C['yel']); d = ImageDraw.Draw(im)
    d.text((60, 50), 'Antes da conta,', font=SG(50, 700), fill=C['ink'])
    d.text((60, 112), 'a explicação.', font=AB(78), fill=C['ink'])
    d.text((60, 228), 'Cada conteúdo começa com ENTENDA + exemplo', font=SG(34, 700), fill=C['orqd'])
    s4 = sheet(4)
    box = s4.crop((20, 90, 824, 330)).resize((944, int(240 * 944 / 804)), Image.LANCZOS)
    b = Image.new('RGB', (box.width + 16, box.height + 16), C['orq']); b.paste(box, (8, 8))
    shadow_paste(im, b, (60, 350))
    rest = s4.crop((20, 330, 824, 760)).resize((620, int(430 * 620 / 804)), Image.LANCZOS)
    shadow_paste(im, rest, (380, 700), rot=-1.5, alpha=80)
    d = ImageDraw.Draw(im)
    d.text((80, 720), '↓', font=SG(90, 700), fill=C['orq'])
    d.text((70, 840), 'depois,', font=KA(50), fill=C['pen'])
    d.text((70, 896), 'é praticar!', font=KA(50), fill=C['pen'])
    namebar(im)
    save(im, 17)


def mt18():
    im = vgrad('#C84BE0', '#7A1FA0'); gridbg(im, 60, col='#D978EE')
    im = Image.blend(im, vgrad('#C84BE0', '#7A1FA0'), .5); d = ImageDraw.Draw(im)
    d.text((60, 55), 'Matemática com', font=SG(48, 700), fill='white')
    d.text((60, 115), 'cara de', font=SG(48, 700), fill='white')
    d.text((60, 175), '6º AO', font=AB(92), fill=C['yel'])
    d.text((60, 280), '9º ANO', font=AB(92), fill=C['yel'])
    d.text((60, 400), 'nada de folhinha', font=KA(44), fill='white')
    d.text((60, 450), 'infantil!', font=KA(44), fill='white')
    t = teen(); sc = .58; t = t.resize((int(t.width * sc), int(t.height * sc)), Image.LANCZOS)
    tx = W - t.width - 6; ty = H - FH - t.height
    im.paste(t, (tx, ty), t)
    d = ImageDraw.Draw(im)
    y = 560
    for it in ['121 páginas por ano', 'Mapa mental', 'Jogos e Saeb', 'Gabarito + BNCC', 'Editável']:
        w = chip(d, 60, y, it, SG(30, 700), 'white', C['ink'], padx=20, h=62, r=31)
        check(d, 60 + w + 12, y + 14, 32, C['yel'], 8); y += 84
    namebar(im, accent=C['yel'])
    save(im, 18)


def mt19():
    random.seed(2)
    im = new('#C89B6D'); d = ImageDraw.Draw(im)
    for y in range(0, H, 9): d.line([(0, y), (W, y + random.randint(-3, 3))], fill='#BE9064', width=2)
    ttl = Image.new('RGBA', (820, 190), (0, 0, 0, 0)); td = ImageDraw.Draw(ttl)
    td.rectangle([0, 0, 819, 189], fill=C['ink'])
    td.text((36, 26), 'Problemas do dia a dia', font=AB(50), fill='white')
    td.text((36, 106), 'o aluno vê para que serve a conta', font=SG(36, 600), fill=C['yel'])
    shadow_paste(im, ttl, (60, 50), rot=-1.5)
    sh = framed(sheet(8), 430, border=0)
    shadow_paste(im, sh, (325, 300), rot=1, alpha=150)
    for txt, col, r, xy in [('Múltiplos e divisores na prática', C['yel'], -5, (30, 470)), ('Espaço para o cálculo e a resposta', '#9EF5CF', 5, (800, 690))]:
        st = Image.new('RGBA', (230, 230), (0, 0, 0, 0)); sd = ImageDraw.Draw(st)
        sd.rectangle([0, 0, 229, 229], fill=col)
        yy = 30
        for ln in wrap(sd, txt, KA(38), 200): sd.text((115, yy), ln, font=KA(38), fill=C['ink'], anchor='ma'); yy += 46
        shadow_paste(im, st, xy, rot=r)
    namebar(im)
    save(im, 19)


def mt20():
    im = new('#EDEFF3'); d = ImageDraw.Draw(im)
    card = [60, 60, 1020, CB + 10]
    d.rectangle([card[0] + 10, card[1] + 12, card[2] + 10, card[3] + 12], fill='#C9CDD6')
    d.rectangle(card, fill='white', outline=C['ink'], width=5)
    d.rectangle([60, 60, 1020, 190], fill=C['ink'])
    d.text((100, 88), 'FICHA TÉCNICA', font=RM(44), fill=C['yel'])
    d.text((100, 148), 'Matemática · Ensino Fundamental II', font=JB(26, 600), fill='white')
    rows = [('ANOS', '6º · 7º · 8º · 9º'), ('CADERNOS', '4 (um por ano)'), ('PÁGINAS', '121 · 121 · 121 · 120'),
            ('TOTAL', '483 páginas'), ('POR UNIDADE', '11 tipos de página'), ('EXERCÍCIOS', '3 níveis'),
            ('BNCC', 'código no gabarito'), ('GABARITO', 'comentado'), ('EXTRAS', 'jogo + simulado Saeb'),
            ('INCLUSÃO', 'atividade adaptada'), ('FORMATO', 'PDF + PPTX editável')]
    y = 210
    for i, (k, v) in enumerate(rows):
        if i % 2 == 0: d.rectangle([64, y, 1016, y + 66], fill='#F5F1FA')
        d.text((100, y + 33), k, font=JB(29, 800), fill=C['orqd'], anchor='lm')
        d.text((980, y + 33), v, font=JB(29, 600), fill=C['ink'], anchor='rm')
        y += 70
    random.seed(7); x = 100
    while x < 680:
        w_ = random.choice([3, 5, 8]); d.rectangle([x, y + 14, x + w_, y + 54], fill=C['ink']); x += w_ + random.choice([4, 6, 9])
    d.text((980, y + 34), 'MAT-6A9', font=JB(28, 800), fill=C['ink'], anchor='rm')
    namebar(im)
    save(im, 20)


if __name__ == '__main__':
    fns = [mt11, mt12, mt13, mt14, mt15, mt16, mt17, mt18, mt19, mt20]
    sel = [int(a) for a in sys.argv[1:]] or range(11, 21)
    for i in sel: fns[i - 11]()
