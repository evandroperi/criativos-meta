from base import *
import sys


def mt01():
    im = new(C['paper']); gridbg(im, 45, major=4); d = ImageDraw.Draw(im)
    mtext(d, 80, 90, 'A conta que todo professor de Matemática do 6º ao 9º queria ver:', SG(46, 700), C['ink'], 860)
    y = 330; xs = [105, 335, 565, 795]
    for i, (yr, pg, col) in enumerate(YEARS):
        x = xs[i] + 40
        d.text((x, y), pg, font=JB(100, 800), fill=C['ink'], anchor='ma')
        pill(d, x, y + 160, yr + ' ano', SG(30, 700), col, C['ink'], padx=22, h=50)
        if i < 3: d.text((x + 115, y + 6), '+', font=JB(80, 600), fill=C['orq'], anchor='ma')
    d.line([(90, 560), (990, 560)], fill=C['ink'], width=8)
    d.text((110, 590), '=', font=JB(150, 800), fill=C['orq'])
    d.text((260, 560), '483', font=JB(250, 800), fill=C['orq'])
    d.text((770, 700), 'páginas\nprontas!', font=KA(62), fill=C['pen'], spacing=-6)
    circle(d, 540, 735, 330, 150, col=C['red'], w=7, seed=3)
    cp = framed(capa(), 250, border=8)
    shadow_paste(im, cp, (80, 905), rot=-5)
    items = ['Explicação simples + exemplo', 'Exercícios em 3 níveis', 'BNCC + gabarito comentado', 'PDF + PowerPoint editável']
    yy = 935
    for t in items:
        check(d, 400, yy + 4, 34, C['orq'], 8); d.text((450, yy), t, font=SG(36, 700), fill=C['ink']); yy += 62
    footbar(im, 1220)
    save(im, 1)


def mt02():
    im = vgrad('#7A1FA0', '#2A0B45'); d = ImageDraw.Draw(im)
    gridbg(im, 60, col='#8B3AB4')
    im2 = vgrad('#7A1FA0', '#2A0B45'); im = Image.blend(im, im2, .55); d = ImageDraw.Draw(im)
    ctext(d, 470, 70, 'FAÇA AS CONTAS, PROF.', AB(54), C['yel'])
    ctext(d, 470, 150, 'Matemática do 6º ao 9º ano, pronta para usar', SG(36, 600), 'white')
    cx0, cy0, cw, ch = 220, 250, 640, 860
    body = Image.new('RGBA', (cw, ch), (0, 0, 0, 0)); bd = ImageDraw.Draw(body)
    bd.rounded_rectangle([0, 0, cw - 1, ch - 1], 56, fill='#1E1E2A', outline='#3A3A4C', width=6)
    bd.rounded_rectangle([40, 50, cw - 40, 270], 26, fill='#C9F2D6')
    bd.text((cw - 70, 66), '483', font=JB(128, 800), fill='#123524', anchor='ra')
    bd.text((70, 222), 'PÁGINAS · 4 CADERNOS', font=JB(26, 700), fill='#2C6B47')
    keys = [('6º', C['sky']), ('7º', C['mint']), ('8º', C['yel']), ('9º', C['coral']),
            ('BNCC', '#ECEAF4'), ('×', '#ECEAF4'), ('PDF', '#ECEAF4'), ('÷', '#ECEAF4'),
            ('GABA\nRITO', '#ECEAF4'), ('+', '#ECEAF4'), ('PPTX', '#ECEAF4'), ('−', '#ECEAF4'),
            ('JOGOS', '#ECEAF4'), ('SAEB', '#ECEAF4'), ('3\nNÍVEIS', '#ECEAF4'), ('=', C['orq'])]
    kw, kh, gx, gy = 122, 112, 22, 22
    for i, (k, col) in enumerate(keys):
        r, c = divmod(i, 4); x = 40 + c * (kw + gx) + 8; y = 310 + r * (kh + gy)
        bd.rounded_rectangle([x, y + 6, x + kw, y + kh + 6], 22, fill='#0C0C12')
        bd.rounded_rectangle([x, y, x + kw, y + kh], 22, fill=col)
        fc = 'white' if k == '=' else C['ink']
        fs = 44 if len(k) <= 2 else (24 if '\n' in k else 28)
        bd.multiline_text((x + kw / 2, y + kh / 2), k, font=JB(fs, 800), fill=fc, anchor='mm', align='center', spacing=0)
    shadow_paste(im, body, (cx0, cy0), rad=24, off=(14, 20), alpha=150, rot=-3)
    d = ImageDraw.Draw(im)
    d.rectangle([0, 1170, W, H], fill=C['yel'])
    ctext(d, W / 2, 1192, NAME, AB(52), C['ink'])
    pill(d, W / 2, 1295, 'VER DETALHES  →', AB(30), C['ink'], 'white', padx=46, h=62)
    save(im, 2)


def ruled(im, top=170, step=56, margin=120):
    d = ImageDraw.Draw(im)
    for y in range(top, H, step): d.line([(0, y), (W, y)], fill='#BFD4EC', width=2)
    d.line([(margin, 0), (margin, H)], fill='#F19999', width=3)
    for y in (220, 640, 1060):
        d.ellipse([28, y, 66, y + 38], fill='#E9E4DA')


def mt03():
    im = new('#FFFEF8'); ruled(im); d = ImageDraw.Draw(im)
    pill(d, 330, 105, 'PROBLEMA DO DIA', AB(40), C['orq'], 'white', padx=34, h=72, r=14)
    t = ('Uma professora dá aula do 6º ao 9º ano e não tem tempo para montar '
         'listas de exercícios. Quantas páginas prontas, com BNCC e gabarito, ela recebe neste material?')
    y = 190
    for ln in wrap(d, t, KA(46, False), 860):
        d.text((150, y + 4), ln, font=KA(46, False), fill=C['ink'], anchor='lm'); y += 56
    y += 40
    d.text((150, y), 'Resolução:', font=KA(52), fill=C['pen'], anchor='lm'); y += 70
    lines = ['6º ano: 121 páginas', '7º ano: 121 páginas', '8º ano: 121 páginas', '9º ano: 120 páginas']
    for ln in lines:
        d.text((190, y), ln, font=KA(50, False), fill=C['pen'], anchor='lm'); y += 56
    d.line([(190, y - 18), (700, y - 18)], fill=C['pen'], width=4)
    d.text((190, y + 20), 'Total = 483 páginas', font=KA(60), fill=C['pen'], anchor='lm')
    bx = [150, y + 90, 990, y + 240]
    d.rounded_rectangle(bx, 16, outline=C['red'], width=6)
    d.text((180, y + 165), 'R: 483 páginas, com gabarito comentado,', font=KA(44), fill=C['red'], anchor='lm')
    d.text((180, y + 215), 'BNCC e versão editável.', font=KA(44), fill=C['red'], anchor='lm')
    check(d, 760, y - 30, 110, C['mint'], 16)
    footbar(im, 1215, bg=C['orq'])
    save(im, 3)


def mt04():
    im = new(C['lav']); gridbg(im, 50, col='#E6CDF2'); d = ImageDraw.Draw(im)
    mtext(d, 70, 70, 'Corrigir ficou rápido.', AB(66), C['ink'], 950)
    mtext(d, 70, 160, 'Cada caderno termina com GABARITO COMENTADO e o código BNCC de cada folha.', SG(36, 600), C['orqd'], 940)
    sh = framed(sheet(6), 560, border=0)
    shadow_paste(im, sh, (60, 300), rot=2)
    card = Image.new('RGBA', (470, 640), (0, 0, 0, 0)); cd = ImageDraw.Draw(card)
    cd.rounded_rectangle([0, 0, 469, 639], 26, fill='white', outline=C['orq'], width=6)
    cd.rounded_rectangle([0, 0, 469, 96], 26, fill=C['orq']); cd.rectangle([0, 60, 469, 96], fill=C['orq'])
    cd.text((235, 48), 'GABARITO', font=AB(46), fill='white', anchor='mm')
    rows = [('1)', '40 − 3 × 2 = 22'), ('2)', '157 ÷ 6 = 26 r 1'), ('3)', '7 × 23 = 161')]
    y = 130
    for n, a in rows:
        cd.text((30, y), n, font=KA(40), fill=C['ink']); cd.text((84, y), a, font=KA(40, False), fill=C['pen'])
        check(cd, 400, y + 6, 32, C['mint'], 7); y += 78
    cd.line([(30, y + 6), (440, y + 6)], fill='#DDD', width=3)
    cd.text((30, y + 30), 'Habilidade trabalhada:', font=SG(28, 700), fill=C['ink'])
    cd.rounded_rectangle([30, y + 80, 250, y + 140], 12, fill=C['ink'])
    cd.text((140, y + 110), 'EF06MA03', font=JB(32, 800), fill=C['yel'], anchor='mm')
    mtext(cd, 30, y + 160, 'Resolver e elaborar problemas com as quatro operações…', SG(25, 500), '#444', 410)
    shadow_paste(im, card, (560, 470), rot=-3)
    namebar(im, 200)
    save(im, 4)


def mt05():
    im = new('white'); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W, 300], fill=C['sky'])
    gridbg(im, 50, col='#5EB5FF', box=(0, 0, W, 300)); d = ImageDraw.Draw(im)
    d.text((70, 60), 'O QUE O 6º ANO', font=AB(60), fill='white')
    d.text((70, 140), 'VAI ESTUDAR', font=AB(60), fill=C['ink'])
    d.text((70, 230), 'caderno do 6º ano · 121 páginas', font=SG(34, 600), fill='white')
    y = 340
    cols = [C['orq'], C['sky'], C['mint'], C['yel'], C['coral'], C['orq'], C['sky'], C['mint']]
    for i, t in enumerate(TOPICS['6º']):
        d.ellipse([70, y, 140, y + 70], fill=cols[i]); d.text((105, y + 35), str(i + 1), font=AB(36), fill='white' if cols[i] in (C['orq'], C['sky'], C['coral']) else C['ink'], anchor='mm')
        d.text((165, y + 35), t, font=SG(36, 700), fill=C['ink'], anchor='lm'); y += 98
    cv = framed(sheet(2), 360, border=6, col='#EEE')
    shadow_paste(im, cv, (650, 360), rot=4)
    d = ImageDraw.Draw(im)
    pill(d, 830, 960, 'E mais 3 cadernos: 7º, 8º e 9º', SG(26, 700), C['yel'], C['ink'], padx=20, h=52)
    namebar(im, 200, sub='Fundamental II completo · BNCC · Gabarito · PDF + editável')
    save(im, 5)


def mt06():
    im = vgrad('#2A0B45', '#4B1470'); d = ImageDraw.Draw(im)
    ctext(d, W / 2, 60, 'DO 6º AO 9º ANO,', AB(62), 'white')
    ctext(d, W / 2, 140, 'DEGRAU POR DEGRAU', AB(62), C['yel'])
    sw, sh_ = 250, 150
    for i, (yr, pg, col) in enumerate(YEARS):
        x = 20 + i * sw; ytop = 830 - i * 170
        d.rectangle([x, ytop, x + sw - 10, 1140], fill=col)
        d.rectangle([x, ytop, x + sw - 10, ytop + 14], fill='white')
        d.text((x + 20, ytop + 26), yr + ' ANO', font=AB(40), fill=C['ink'])
        d.text((x + 20, ytop + 80), pg + ' páginas', font=SG(24, 700), fill=C['ink'])
        yy = ytop + 126
        for t in TOPICS[yr][:3]:
            for ln in wrap(d, '• ' + t, SG(23, 600), sw - 40):
                d.text((x + 20, yy), ln, font=SG(23, 600), fill=C['ink']); yy += 28
            yy += 4
    namebar(im, 180, bg='white', fg=C['ink'], subc=C['orqd'], cta_bg=C['orq'], cta_fg='white', accent=None)
    save(im, 6)


def mt07():
    im = new(C['paper']); gridbg(im, 45); d = ImageDraw.Draw(im)
    d.text((70, 60), 'Uma unidade,', font=AB(64), fill=C['ink'])
    d.text((70, 140), '11 tipos de página', font=AB(64), fill=C['orq'])
    d.text((70, 235), 'Tudo em sequência, do "entenda" à avaliação:', font=SG(34, 600), fill='#444')
    cols = [C['sky'], C['orq'], C['mint'], C['yel'], C['coral'], C['sky'], C['orq'], C['mint'], C['yel'], C['coral'], C['sky']]
    y = 310
    for i, (s, desc) in enumerate(SECTIONS):
        col = i % 2; row = i // 2
        x = 70 if col == 0 else 560; yy = y + row * 140
        if i == 10: x = 315
        card = [x, yy, x + 450, yy + 118]
        d.rounded_rectangle([card[0] + 6, card[1] + 8, card[2] + 6, card[3] + 8], 20, fill='#D8D2E6')
        d.rounded_rectangle(card, 20, fill='white', outline=C['ink'], width=3)
        d.rounded_rectangle([x + 16, yy + 16, x + 76, yy + 102], 14, fill=cols[i])
        d.text((x + 46, yy + 59), str(i + 1), font=AB(36), fill=C['ink'], anchor='mm')
        d.text((x + 96, yy + 22), s, font=AB(32), fill=C['ink'])
        d.text((x + 96, yy + 72), desc, font=SG(25, 600), fill='#555')
    footbar(im, 1190)
    save(im, 7)


def mt08():
    im = new(C['orq']); gridbg(im, 60, col='#D36CE8'); d = ImageDraw.Draw(im)
    d.text((70, 60), 'Antes dos exercícios,', font=SG(48, 700), fill='white')
    d.text((70, 120), 'um MAPA MENTAL', font=AB(80), fill=C['yel'])
    d.text((70, 225), 'do conteúdo inteiro, numa folha só.', font=SG(42, 700), fill='white')
    sh = framed(sheet(5), 760, border=10, col='white')
    shadow_paste(im, sh, (160, 320), rot=-2, alpha=150)
    st = Image.new('RGBA', (330, 150), (0, 0, 0, 0)); sd = ImageDraw.Draw(st)
    sd.rounded_rectangle([0, 0, 329, 149], 18, fill=C['yel'])
    sd.text((165, 50), 'Em todas as', font=KA(40), fill=C['ink'], anchor='mm'); sd.text((165, 100), 'unidades!', font=KA(48), fill=C['ink'], anchor='mm')
    shadow_paste(im, st, (720, 330), rot=8)
    namebar(im, 200)
    save(im, 8)


def mt09():
    im = new('white'); gridbg(im, 50, col='#EEF1F6'); d = ImageDraw.Draw(im)
    d.text((70, 60), 'Exercícios em', font=SG(52, 700), fill=C['ink'])
    d.text((70, 120), '3 NÍVEIS', font=AB(110), fill=C['orq'])
    d.text((70, 260), 'do básico ao desafio, na mesma unidade', font=SG(36, 600), fill='#444')
    base_y = 1160
    data = [(7, 'NÍVEL 1', 'básico', C['mint'], 330), (10, 'NÍVEL 2', 'intermediário', C['yel'], 520), (13, 'NÍVEL 3', 'desafio', C['coral'], 700)]
    for i, (pg, lab, sub, col, hgt) in enumerate(data):
        x = 70 + i * 330
        d.rectangle([x, base_y - hgt, x + 290, base_y], fill=col)
        th = framed(sheet(pg), 250, border=4, col='white')
        im.paste(th.crop((0, 0, th.width, min(th.height, hgt - 120))), (x + 20, base_y - hgt + 110))
        d = ImageDraw.Draw(im)
        d.text((x + 145, base_y - hgt + 18), lab, font=AB(40), fill=C['ink'], anchor='ma')
        d.text((x + 145, base_y - hgt + 66), sub, font=SG(28, 700), fill=C['ink'], anchor='ma')
    d.line([(40, base_y), (1040, base_y)], fill=C['ink'], width=6)
    footbar(im, base_y + 3)
    save(im, 9)


def bubble(d, x, y, w, text, me=False, f=None, time='19:42'):
    f = f or SG(31, 500)
    lines = wrap(d, text, f, w - 50); h = len(lines) * 40 + 58
    bg = '#DCF8C6' if me else 'white'
    if me: x = W - 40 - w
    d.rounded_rectangle([x, y, x + w, y + h], 22, fill=bg)
    yy = y + 20
    for ln in lines: d.text((x + 26, yy), ln, font=f, fill='#1B1B1B'); yy += 40
    d.text((x + w - 20, y + h - 14), time, font=SG(22, 500), fill='#888', anchor='rs')
    return y + h + 22


def mt10():
    im = new('#ECE5DD'); d = ImageDraw.Draw(im)
    for i in range(0, W, 90):
        for j in range(140, H, 90): d.ellipse([i + 30, j + 30, i + 38, j + 38], fill='#E2D9CE')
    d.rectangle([0, 0, W, 140], fill='#5B2C83')
    d.ellipse([30, 30, 110, 110], fill=C['orq']); d.text((70, 70), '∑', font=SG(52, 700), fill='white', anchor='mm')
    d.text((135, 32), 'Professores de Matemática', font=SG(40, 700), fill='white')
    d.text((135, 84), 'Ana, Carla, Rodrigo, você…', font=SG(28, 500), fill='#E5D4F2')
    y = 168
    d.text((60, y), 'Carla', font=SG(26, 700), fill='#C2185B'); y += 36
    y = bubble(d, 40, y, 760, 'Gente, alguém tem material de Matemática do 6º ao 9º com gabarito? Tô montando lista até de madrugada…')
    d.text((60, y), 'Ana', font=SG(26, 700), fill='#2E7D32'); y += 36
    y = bubble(d, 40, y, 640, 'Uso esse aqui. Um caderno por ano, tudo na BNCC.')
    cp = framed(capa(), 250, border=10, col='white', radius=18)
    shadow_paste(im, cp, (40, y), rad=6, off=(2, 4), alpha=40); y += cp.height + 22
    d = ImageDraw.Draw(im)
    y = bubble(d, 40, y, 760, '483 páginas: explicação, mapa mental, 3 níveis de exercício, jogo, simulado Saeb e gabarito comentado. E é editável!')
    y = bubble(d, 0, y, 560, 'Socorro, me passa o nome!!', me=True)
    footbar(im, H - 150, sub='BNCC · gabarito · PDF + editável')
    save(im, 10, pos='tr')


if __name__ == '__main__':
    import os; os.makedirs(OUT, exist_ok=True)
    fns = [mt01, mt02, mt03, mt04, mt05, mt06, mt07, mt08, mt09, mt10]
    sel = [int(a) for a in sys.argv[1:]] or range(1, 11)
    for i in sel: fns[i - 1]()
