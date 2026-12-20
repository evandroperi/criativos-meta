from base import *
import sys

CODES = [('EF06MA03', 'operações'), ('EF06MA07', 'frações'), ('EF06MA25', 'ângulos'), ('EF07MA03', 'inteiros'),
         ('EF07MA18', 'equações'), ('EF08MA01', 'científica'), ('EF08MA08', 'sistemas'),
         ('EF09MA09', '2º grau'), ('EF09MA14', 'Pitágoras'), ('EF09MA06', 'funções')]


def mt11():
    im = new(C['ink']); gridbg(im, 54, col='#2A1F4A'); d = ImageDraw.Draw(im)
    d.text((70, 70), 'Cada exercício ligado', font=AB(58), fill='white')
    d.text((70, 145), 'a uma habilidade da', font=AB(58), fill='white')
    d.text((70, 220), 'BNCC', font=AB(130), fill=C['yel'])
    pos = [(70, 420), (560, 420), (70, 545), (560, 545), (70, 670), (560, 670), (70, 795), (560, 795), (70, 920), (560, 920)]
    cols = [C['sky'], C['sky'], C['sky'], C['mint'], C['mint'], C['yel'], C['yel'], C['coral'], C['coral'], C['coral']]
    for (code, lab), (x, y), col in zip(CODES, pos, cols):
        d.rounded_rectangle([x, y, x + 450, y + 100], 18, fill='#2E2352', outline=col, width=4)
        d.rounded_rectangle([x, y, x + 20, y + 100], 8, fill=col)
        d.text((x + 44, y + 50), code, font=JB(40, 800), fill='white', anchor='lm')
        d.text((x + 430, y + 50), lab, font=SG(24, 600), fill=col, anchor='rm')
    mtext(d, 70, 1045, 'Os códigos ficam no gabarito, não na folha do aluno.', SG(32, 600), '#CDBEF0', 940)
    namebar(im, 210, bg=C['orq'], subc='white', accent=None)
    save(im, 11)


def mt12():
    im = new('#FFF7E0'); gridbg(im, 45, col='#F2E4BC'); d = ImageDraw.Draw(im)
    d.text((70, 60), 'Simulado', font=AB(76), fill=C['ink'])
    d.text((70, 150), 'ESTILO SAEB', font=AB(76), fill=C['orq'])
    d.text((70, 250), 'em todas as unidades, com cartão-resposta', font=SG(34, 600), fill='#555')
    sh = framed(sheet(14), 560, border=8, col='white')
    shadow_paste(im, sh, (60, 330), rot=-2)
    card = Image.new('RGBA', (400, 600), (0, 0, 0, 0)); cd = ImageDraw.Draw(card)
    cd.rounded_rectangle([0, 0, 399, 599], 24, fill='white', outline=C['ink'], width=4)
    cd.text((200, 40), 'CARTÃO-RESPOSTA', font=AB(28), fill=C['ink'], anchor='mm')
    ans = [1, 3, 0, 2, 1, 3, 2, 0]
    for q in range(8):
        y = 95 + q * 60
        cd.text((40, y + 22), '%02d' % (q + 1), font=JB(28, 800), fill=C['ink'], anchor='lm')
        for k, L in enumerate('ABCD'):
            x = 120 + k * 66
            if k == ans[q]:
                cd.ellipse([x, y, x + 46, y + 46], fill=C['pen'])
                cd.text((x + 23, y + 23), L, font=SG(24, 700), fill='white', anchor='mm')
            else:
                cd.ellipse([x, y, x + 46, y + 46], outline='#888', width=3)
                cd.text((x + 23, y + 23), L, font=SG(24, 700), fill='#888', anchor='mm')
    shadow_paste(im, card, (620, 470), rot=4)
    d = ImageDraw.Draw(im)
    namebar(im, 210)
    save(im, 12)


def mt13():
    im = new(C['mint']); d = ImageDraw.Draw(im)
    for i in range(-H, W, 70): d.line([(i, 0), (i + H, H)], fill='#3EF0AA', width=22)
    d = ImageDraw.Draw(im)
    d.text((70, 60), 'Tem JOGO pronto', font=AB(72), fill=C['ink'])
    d.text((70, 150), 'em cada unidade', font=AB(72), fill='white')
    d.text((70, 250), 'imprima, recorte e a turma aprende jogando', font=SG(34, 700), fill=C['ink'])
    sh = framed(sheet(11), 600, border=10, col='white')
    shadow_paste(im, sh, (240, 320), rot=3, alpha=110)
    d = ImageDraw.Draw(im)
    pill(d, 260, 1060, 'Dominó das frações (6º ano)', SG(28, 700), C['ink'], 'white', padx=24, h=56)
    namebar(im, 210)
    save(im, 13)


def mt14():
    im = vgrad('#F3E3FA', '#E3D2F7'); d = ImageDraw.Draw(im)
    card = [60, 80, 1020, 1100]
    d.rounded_rectangle([card[0] + 8, card[1] + 12, card[2] + 8, card[3] + 12], 40, fill='#CDB6E6')
    d.rounded_rectangle(card, 40, fill='white')
    d.ellipse([110, 130, 190, 210], fill=C['orq']); d.text((150, 170), '?', font=AB(48), fill='white', anchor='mm')
    d.text((215, 140), 'ENQUETE · professores', font=SG(28, 700), fill='#888')
    d.text((215, 178), 'Responda com sinceridade', font=SG(26, 500), fill='#AAA')
    y = mtext(d, 110, 260, 'Prof., quanto tempo você leva para montar uma lista de exercícios de Matemática?', AB(46), C['ink'], 860, lh=1.2)
    opts = ['1 hora, procurando na internet', 'Uma tarde inteira', 'O fim de semana todo']
    y += 40
    for o in opts:
        d.rounded_rectangle([110, y, 970, y + 110], 26, outline='#D6CFE2', width=4)
        d.ellipse([140, y + 35, 180, y + 75], outline='#B9AECD', width=4)
        d.text((210, y + 55), o, font=SG(36, 600), fill='#555', anchor='lm'); y += 135
    d.rounded_rectangle([110, y, 970, y + 140], 26, fill=C['orq'])
    d.ellipse([140, y + 50, 180, y + 90], fill='white'); check(d, 146, y + 55, 28, C['orq'], 6)
    d.text((210, y + 46), '0 minutos:', font=AB(38), fill=C['yel'], anchor='lm')
    d.text((210, y + 98), 'já vem pronto, com gabarito', font=SG(34, 700), fill='white', anchor='lm')
    footbar(im, 1170, sub='483 páginas · BNCC · gabarito · editável')
    save(im, 14)


def mt15():
    im = new(C['paper']); gridbg(im, 45); d = ImageDraw.Draw(im)
    d.text((70, 60), 'Uma unidade completa,', font=AB(58), fill=C['ink'])
    d.text((70, 135), 'fatia por fatia', font=AB(58), fill=C['orq'])
    cx, cy, r = 540, 690, 330
    cols = [C['sky'], C['orq'], C['mint'], C['yel'], C['coral'], '#7C5CFF', C['sky'], C['orq'], C['mint'], C['yel'], C['coral']]
    n = len(SECTIONS); a0 = -90
    pie = Image.new('RGBA', (W, H), (0, 0, 0, 0)); pd = ImageDraw.Draw(pie)
    for i in range(n):
        a1 = a0 + 360 / n
        pd.pieslice([cx - r, cy - r, cx + r, cy + r], a0, a1, fill=cols[i], outline='white', width=6)
        am = math.radians((a0 + a1) / 2)
        pd.text((cx + r * .72 * math.cos(am), cy + r * .72 * math.sin(am)), str(i + 1), font=AB(40), fill=C['ink'] if cols[i] in (C['yel'], C['mint'], C['sky']) else 'white', anchor='mm')
        a0 = a1
    pd.ellipse([cx - 120, cy - 120, cx + 120, cy + 120], fill='white')
    im.paste(pie, (0, 0), pie); d = ImageDraw.Draw(im)
    d.text((cx, cy - 34), '11', font=AB(80), fill=C['orq'], anchor='mm')
    d.text((cx, cy + 40), 'etapas', font=SG(32, 700), fill=C['ink'], anchor='mm')
    y = 1050
    labels = [f'{i + 1} {s.title()}' for i, (s, _) in enumerate(SECTIONS)]
    line = ''; rows = []
    for lb in labels:
        t = (line + '   ' + lb).strip()
        if tw(d, t, SG(25, 600)) > 960: rows.append(line); line = lb
        else: line = t
    rows.append(line)
    for rw in rows: ctext(d, W / 2, y, rw, SG(25, 600), '#444'); y += 36
    footbar(im, 1200)
    save(im, 15)


def mt16():
    im = vgrad('#2A0B45', '#5A1886'); d = ImageDraw.Draw(im)
    d.text((60, 60), 'TUDO O QUE VEM NO MATERIAL,', font=AB(40), fill='white')
    d.text((60, 115), 'PLANIFICADO', font=AB(84), fill=C['yel'])
    s = 215; ox, oy = 540 - s * 1.5 - 60, 250
    faces = [(1, 0, '483', 'páginas', C['yel']), (0, 1, '4', 'cadernos\n6º ao 9º', C['sky']), (1, 1, 'BNCC', 'código em\ncada folha', C['orq']),
             (2, 1, '3', 'níveis de\nexercício', C['mint']), (1, 2, 'GABARITO', 'comentado', C['coral']), (1, 3, 'PDF', '+ PowerPoint\neditável', 'white')]
    for c, r, big, small, col in faces:
        x, y = ox + c * s, oy + r * s
        d.rectangle([x, y, x + s, y + s], fill=col, outline=C['ink'], width=6)
        fs = 80 if len(big) <= 3 else (52 if len(big) <= 4 else 34)
        d.text((x + s / 2, y + 82), big, font=AB(fs), fill=C['ink'], anchor='mm')
        d.multiline_text((x + s / 2, y + 160), small, font=SG(23, 700), fill=C['ink'], anchor='mm', align='center', spacing=2)
    for c, r in [(0, 1), (2, 1), (1, 3)]:
        x, y = ox + c * s, oy + r * s
    # flaps
    def flap(pts): d.polygon(pts, fill='#E9DDF5', outline=C['ink'])
    flap([(ox, oy + s), (ox + 30, oy + s - 40), (ox + s - 30, oy + s - 40), (ox + s, oy + s)])
    flap([(ox + 3 * s, oy + s), (ox + 3 * s + 40, oy + s + 30), (ox + 3 * s + 40, oy + 2 * s - 30), (ox + 3 * s, oy + 2 * s)])
    flap([(ox, oy + 2 * s), (ox + 30, oy + 2 * s + 40), (ox + s - 30, oy + 2 * s + 40), (ox + s, oy + 2 * s)])
    d.line([(ox + s * 2 + 20, oy + 2 * s + 60), (ox + s * 2 + 70, oy + 2 * s + 110)], fill='white', width=4)
    d.text((ox + s * 2 + 30, oy + 2 * s + 30), 'dobre aqui ✂', font=KA(34), fill='white') if False else None
    d.text((ox + 2 * s + 30, oy + 2 * s + 120), 'Recorte, dobre e', font=KA(40), fill='white')
    d.text((ox + 2 * s + 30, oy + 2 * s + 168), 'monte seu ano!', font=KA(40), fill=C['yel'])
    namebar(im, 210, bg='white', fg=C['ink'], subc=C['orqd'], cta_bg=C['orq'], cta_fg='white', accent=None)
    save(im, 16)


def mt17():
    im = new('white'); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W, 330], fill=C['yel']); d = ImageDraw.Draw(im)
    d.text((70, 60), 'Antes da conta,', font=SG(52, 700), fill=C['ink'])
    d.text((70, 125), 'a explicação.', font=AB(80), fill=C['ink'])
    d.text((70, 235), 'Cada conteúdo começa com ENTENDA + exemplo', font=SG(34, 700), fill=C['orqd'])
    s4 = sheet(4)
    box = s4.crop((20, 90, 824, 330)).resize((960, int(240 * 960 / 804)), Image.LANCZOS)
    b = Image.new('RGB', (box.width + 16, box.height + 16), C['orq']); b.paste(box, (8, 8))
    shadow_paste(im, b, (52, 380))
    d = ImageDraw.Draw(im)
    rest = s4.crop((20, 330, 824, 760)).resize((700, int(430 * 700 / 804)), Image.LANCZOS)
    shadow_paste(im, rest, (190, 720), rot=-2, alpha=80)
    d = ImageDraw.Draw(im)
    d.text((70, 700), '↓', font=SG(80, 700), fill=C['orq'])
    d.text((60, 820), 'depois', font=KA(44), fill=C['pen']); d.text((60, 866), 'pratica!', font=KA(44), fill=C['pen'])
    namebar(im, 210)
    save(im, 17)


def mt18():
    im = vgrad('#C84BE0', '#7A1FA0'); gridbg(im, 60, col='#D978EE')
    im = Image.blend(im, vgrad('#C84BE0', '#7A1FA0'), .5); d = ImageDraw.Draw(im)
    d.text((60, 70), 'Matemática com', font=SG(54, 700), fill='white')
    d.text((60, 135), 'cara de', font=SG(54, 700), fill='white')
    d.text((60, 200), '6º AO 9º ANO', font=AB(86), fill=C['yel'])
    d.text((60, 310), 'nada de folhinha infantil', font=KA(46), fill='white')
    t = teen(); t = t.resize((int(t.width * .66), int(t.height * .66)), Image.LANCZOS)
    im.paste(t, (W - t.width + 40, H - 210 - t.height + 6), t)
    d = ImageDraw.Draw(im)
    items = ['121 páginas por ano', 'Mapa mental', 'Jogos e Saeb', 'Gabarito + BNCC', 'Editável']
    y = 430
    for it in items:
        w = chip(d, 60, y, it, SG(32, 700), 'white', C['ink'], padx=20, h=64, r=32)
        check(d, 60 + w + 12, y + 14, 34, C['yel'], 8); y += 88
    namebar(im, 210, accent=C['yel'])
    save(im, 18)


def mt19():
    im = new('#FCEEDB'); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W, H], fill='#C89B6D')
    for y in range(0, H, 9): d.line([(0, y), (W, y + random.randint(-3, 3))], fill='#BE9064', width=2)
    d = ImageDraw.Draw(im)
    sh = framed(sheet(8), 640, border=0)
    shadow_paste(im, sh, (220, 260), rot=1, alpha=150)
    ttl = Image.new('RGBA', (760, 200), (0, 0, 0, 0)); td = ImageDraw.Draw(ttl)
    td.rectangle([0, 0, 759, 199], fill=C['ink'])
    td.text((40, 30), 'Problemas do dia a dia', font=AB(50), fill='white')
    td.text((40, 110), 'o aluno vê para que serve a conta', font=SG(36, 600), fill=C['yel'])
    shadow_paste(im, ttl, (40, 50), rot=-2)
    notes = [('Múltiplos e divisores na prática', C['yel'], -6, (40, 560)), ('Espaço para o cálculo e a resposta', '#9EF5CF', 5, (760, 760))]
    for txt, col, r, xy in notes:
        st = Image.new('RGBA', (290, 260), (0, 0, 0, 0)); sd = ImageDraw.Draw(st)
        sd.rectangle([0, 0, 289, 259], fill=col)
        yy = 40
        for ln in wrap(sd, txt, KA(42), 250): sd.text((145, yy), ln, font=KA(42), fill=C['ink'], anchor='ma'); yy += 50
        shadow_paste(im, st, xy, rot=r)
    namebar(im, 210)
    save(im, 19)


def mt20():
    im = new('#EDEFF3'); d = ImageDraw.Draw(im)
    card = [80, 70, 1000, 1150]
    d.rectangle([card[0] + 10, card[1] + 12, card[2] + 10, card[3] + 12], fill='#C9CDD6')
    d.rectangle(card, fill='white', outline=C['ink'], width=5)
    d.rectangle([80, 70, 1000, 200], fill=C['ink'])
    d.text((120, 100), 'FICHA TÉCNICA', font=RM(46), fill=C['yel'])
    d.text((120, 160), 'Matemática · Ensino Fundamental II', font=JB(26, 600), fill='white')
    rows = [('ANOS', '6º · 7º · 8º · 9º'), ('CADERNOS', '4 (um por ano)'), ('PÁGINAS', '121 · 121 · 121 · 120'),
            ('TOTAL', '483 páginas'), ('POR UNIDADE', '11 tipos de página'), ('EXERCÍCIOS', '3 níveis'),
            ('BNCC', 'código no gabarito'), ('GABARITO', 'comentado'), ('EXTRAS', 'jogo + simulado Saeb'),
            ('INCLUSÃO', 'atividade adaptada'), ('FORMATO', 'PDF + PPTX editável')]
    y = 230
    for i, (k, v) in enumerate(rows):
        if i % 2 == 0: d.rectangle([84, y - 8, 996, y + 64], fill='#F5F1FA')
        d.text((120, y + 28), k, font=JB(30, 800), fill=C['orqd'], anchor='lm')
        d.text((960, y + 28), v, font=JB(30, 600), fill=C['ink'], anchor='rm')
        y += 76
    random.seed(7); x = 120
    while x < 700:
        w_ = random.choice([3, 5, 8]); d.rectangle([x, 1085, x + w_, 1130], fill=C['ink']); x += w_ + random.choice([4, 6, 9])
    d.text((960, 1108), 'MAT-6A9', font=JB(28, 800), fill=C['ink'], anchor='rm')
    footbar(im, 1190)
    save(im, 20)


if __name__ == '__main__':
    fns = [mt11, mt12, mt13, mt14, mt15, mt16, mt17, mt18, mt19, mt20]
    sel = [int(a) for a in sys.argv[1:]] or range(11, 21)
    for i in sel: fns[i - 11]()
