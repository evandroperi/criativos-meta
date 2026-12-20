from base import *
import sys


def mt01():
    im = new(C['paper']); gridbg(im, 45, major=4); d = ImageDraw.Draw(im)
    mtext(d, 60, 60, 'A conta que todo professor de Matemática do 6º ao 9º queria ver:', SG(46, 700), C['ink'], 900)
    y = 230; xs = [140, 360, 580, 800]
    for i, (yr, pg, col) in enumerate(YEARS):
        x = xs[i]
        d.text((x, y), pg, font=JB(96, 800), fill=C['ink'], anchor='ma')
        pill(d, x, y + 150, yr + ' ano', SG(28, 700), col, C['ink'], padx=22, h=48)
        if i < 3: d.text((x + 110, y + 6), '+', font=JB(76, 600), fill=C['orq'], anchor='ma')
    d.line([(60, 440), (1020, 440)], fill=C['ink'], width=8)
    d.text((70, 470), '=', font=JB(140, 800), fill=C['orq'])
    d.text((230, 440), '483', font=JB(240, 800), fill=C['orq'])
    circle(d, 470, 590, 238, 128, col=C['red'], w=7, seed=3)
    d.text((760, 520), 'páginas\nprontas!', font=KA(62), fill=C['pen'], spacing=-6)
    cp = framed(capa(), 270, border=8)
    shadow_paste(im, cp, (70, 760), rot=-4)
    items = ['Explicação simples + exemplo', 'Exercícios em 3 níveis', 'BNCC + gabarito comentado', 'PDF + PowerPoint editável']
    yy = 790
    for t in items:
        check(d, 410, yy + 4, 32, C['orq'], 8); d.text((460, yy), t, font=SG(34, 700), fill=C['ink']); yy += 72
    namebar(im)
    save(im, 1)


def mt02():
    im = vgrad('#7A1FA0', '#2A0B45'); gridbg(im, 60, col='#8B3AB4')
    im = Image.blend(im, vgrad('#7A1FA0', '#2A0B45'), .55); d = ImageDraw.Draw(im)
    ctext(d, W / 2, 60, 'FAÇA AS CONTAS, PROF.', AB(62), C['yel'])
    ctext(d, W / 2, 150, 'Matemática do 6º ao 9º ano, pronta para usar', SG(36, 600), 'white')
    cw, ch = 640, 860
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
        r, c = divmod(i, 4); x = 48 + c * (kw + gx); y = 310 + r * (kh + gy)
        bd.rounded_rectangle([x, y + 6, x + kw, y + kh + 6], 22, fill='#0C0C12')
        bd.rounded_rectangle([x, y, x + kw, y + kh], 22, fill=col)
        fs = 44 if len(k) <= 2 else (24 if '\n' in k else 28)
        bd.multiline_text((x + kw / 2, y + kh / 2), k, font=JB(fs, 800), fill='white' if k == '=' else C['ink'], anchor='mm', align='center', spacing=0)
    body = body.resize((int(cw * .84), int(ch * .84)), Image.LANCZOS)
    shadow_paste(im, body, ((W - body.width) // 2, 250), rad=24, off=(14, 20), alpha=150, rot=-3)
    namebar(im, bg=C['yel'], fg=C['ink'], subc=C['orqd'], cta_bg=C['ink'], cta_fg='white', accent=None)
    save(im, 2)


def ruled(im, top=170, step=56, margin=120):
    d = ImageDraw.Draw(im)
    for y in range(top, H, step): d.line([(0, y), (W, y)], fill='#BFD4EC', width=2)
    d.line([(margin, 0), (margin, H)], fill='#F19999', width=3)
    for y in (220, 600, 980): d.ellipse([28, y, 66, y + 38], fill='#E9E4DA')


def mt03():
    im = new('#FFFEF8'); ruled(im); d = ImageDraw.Draw(im)
    pill(d, 330, 100, 'PROBLEMA DO DIA', AB(40), C['orq'], 'white', padx=34, h=72, r=14)
    t = ('Uma professora dá aula do 6º ao 9º ano e não tem tempo para montar '
         'listas de exercícios. Quantas páginas prontas, com BNCC e gabarito, ela recebe?')
    y = 196
    for ln in wrap(d, t, KA(44, False), 860):
        d.text((150, y), ln, font=KA(44, False), fill=C['ink'], anchor='lm'); y += 56
    y += 36
    d.text((150, y), 'Resolução:', font=KA(50), fill=C['pen'], anchor='lm'); y += 64
    for ln in ['6º ano: 121 páginas', '7º ano: 121 páginas', '8º ano: 121 páginas', '9º ano: 120 páginas']:
        d.text((190, y), ln, font=KA(46, False), fill=C['pen'], anchor='lm'); y += 52
    d.line([(190, y - 14), (660, y - 14)], fill=C['pen'], width=4)
    d.text((190, y + 26), 'Total = 483 páginas', font=KA(56), fill=C['pen'], anchor='lm')
    check(d, 730, y - 10, 80, C['mint'], 14)
    y += 80
    d.rounded_rectangle([150, y, 960, y + 180], 16, outline=C['red'], width=6)
    for k, ln in enumerate(['R: 483 páginas prontas, com', 'gabarito comentado, BNCC', 'e versão editável.']):
        d.text((185, y + 38 + k * 52), ln, font=KA(40), fill=C['red'], anchor='lm')
    namebar(im, bg=C['orq'], subc='white', accent=None)
    save(im, 3)


def mt04():
    im = new(C['lav']); gridbg(im, 50, col='#E6CDF2'); d = ImageDraw.Draw(im)
    d.text((60, 60), 'Corrigir ficou rápido.', font=AB(64), fill=C['ink'])
    mtext(d, 60, 160, 'Cada caderno termina com GABARITO COMENTADO e o código BNCC de cada folha.', SG(34, 600), C['orqd'], 940)
    sh = framed(sheet(6), 470, border=0)
    shadow_paste(im, sh, (60, 290), rot=1.5)
    cwd, chh = 430, 600
    card = Image.new('RGBA', (cwd, chh), (0, 0, 0, 0)); cd = ImageDraw.Draw(card)
    cd.rounded_rectangle([0, 0, cwd - 1, chh - 1], 26, fill='white', outline=C['orq'], width=6)
    cd.rounded_rectangle([0, 0, cwd - 1, 96], 26, fill=C['orq']); cd.rectangle([0, 60, cwd - 1, 96], fill=C['orq'])
    cd.text((cwd / 2, 48), 'GABARITO', font=AB(44), fill='white', anchor='mm')
    y = 130
    for n, a in [('1)', '40 − 3 × 2 = 22'), ('2)', '157 ÷ 6 = 26 r 1'), ('3)', '7 × 23 = 161')]:
        cd.text((28, y), n, font=KA(36), fill=C['ink']); cd.text((76, y), a, font=KA(36, False), fill=C['pen'])
        check(cd, cwd - 60, y + 8, 30, C['mint'], 7); y += 76
    cd.line([(28, y + 6), (cwd - 28, y + 6)], fill='#DDD', width=3)
    cd.text((28, y + 28), 'Habilidade trabalhada:', font=SG(27, 700), fill=C['ink'])
    cd.rounded_rectangle([28, y + 76, 248, y + 134], 12, fill=C['ink'])
    cd.text((138, y + 105), 'EF06MA03', font=JB(32, 800), fill=C['yel'], anchor='mm')
    mtext(cd, 28, y + 152, 'Resolver e elaborar problemas com as quatro operações…', SG(24, 500), '#444', cwd - 56)
    shadow_paste(im, card, (580, 380), rot=-2)
    namebar(im)
    save(im, 4)


def mt05():
    im = new('white'); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W, 300], fill=C['sky']); gridbg(im, 50, col='#5EB5FF', box=(0, 0, W, 300)); d = ImageDraw.Draw(im)
    d.text((60, 50), 'O QUE O 6º ANO', font=AB(60), fill='white')
    d.text((60, 130), 'VAI ESTUDAR', font=AB(60), fill=C['ink'])
    d.text((60, 225), 'caderno do 6º ano · 121 páginas', font=SG(34, 600), fill='white')
    y = 340
    cols = [C['orq'], C['sky'], C['mint'], C['yel'], C['coral'], C['orq'], C['sky'], C['mint']]
    for i, t in enumerate(TOPICS['6º']):
        d.ellipse([60, y, 128, y + 68], fill=cols[i])
        d.text((94, y + 34), str(i + 1), font=AB(34), fill='white' if cols[i] in (C['orq'], C['sky'], C['coral']) else C['ink'], anchor='mm')
        d.text((150, y + 34), t, font=SG(34, 700), fill=C['ink'], anchor='lm'); y += 92
    cv = framed(sheet(2), 320, border=6, col='#EEE')
    shadow_paste(im, cv, (700, 345), rot=3)
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([690, 900, 1020, 1030], 22, fill=C['yel'])
    d.text((855, 940), 'E mais 3 cadernos:', font=SG(28, 700), fill=C['ink'], anchor='mm')
    d.text((855, 990), '7º, 8º e 9º ano', font=AB(30), fill=C['ink'], anchor='mm')
    namebar(im, sub='Fundamental II · BNCC · Gabarito · PDF + editável')
    save(im, 5)


def mt06():
    im = vgrad('#2A0B45', '#4B1470'); d = ImageDraw.Draw(im)
    ctext(d, W / 2, 60, 'DO 6º AO 9º ANO,', AB(62), 'white')
    ctext(d, W / 2, 140, 'DEGRAU POR DEGRAU', AB(62), C['yel'])
    sw = 240; x0 = (W - 4 * sw - 30) // 2; base = CB + 10
    tops = [790, 620, 450, 280]
    for i, (yr, pg, col) in enumerate(YEARS):
        x = x0 + i * (sw + 10); ytop = tops[i]
        d.rectangle([x, ytop, x + sw, base], fill=col)
        d.rectangle([x, ytop, x + sw, ytop + 12], fill='white')
        d.text((x + 20, ytop + 26), yr + ' ANO', font=AB(38), fill=C['ink'])
        d.text((x + 20, ytop + 78), pg + ' páginas', font=SG(24, 700), fill=C['ink'])
        yy = ytop + 122
        for t in TOPICS[yr]:
            lines = wrap(d, '• ' + t, SG(23, 600), sw - 36)
            if yy + len(lines) * 28 > base - 16: break
            for ln in lines: d.text((x + 20, yy), ln, font=SG(23, 600), fill=C['ink']); yy += 28
            yy += 6
    namebar(im, bg='white', fg=C['ink'], subc=C['orqd'], cta_bg=C['orq'], cta_fg='white', accent=None)
    save(im, 6)


def mt07():
    im = new(C['paper']); gridbg(im, 45); d = ImageDraw.Draw(im)
    d.text((60, 55), 'Uma unidade,', font=AB(62), fill=C['ink'])
    d.text((60, 130), '11 tipos de página', font=AB(62), fill=C['orq'])
    d.text((60, 222), 'Tudo em sequência, do "entenda" à avaliação:', font=SG(32, 600), fill='#444')
    cols = [C['sky'], C['orq'], C['mint'], C['yel'], C['coral'], C['sky'], C['orq'], C['mint'], C['yel'], C['coral'], C['sky']]
    for i, (s, desc) in enumerate(SECTIONS):
        row = i // 2; x = 60 if i % 2 == 0 else 555; yy = 295 + row * 128
        if i == 10: x = 308
        card = [x, yy, x + 460, yy + 108]
        d.rounded_rectangle([card[0] + 6, card[1] + 8, card[2] + 6, card[3] + 8], 20, fill='#D8D2E6')
        d.rounded_rectangle(card, 20, fill='white', outline=C['ink'], width=3)
        d.rounded_rectangle([x + 16, yy + 14, x + 74, yy + 94], 14, fill=cols[i])
        d.text((x + 45, yy + 54), str(i + 1), font=AB(34), fill=C['ink'], anchor='mm')
        d.text((x + 94, yy + 18), s, font=AB(30), fill=C['ink'])
        d.text((x + 94, yy + 64), desc, font=SG(24, 600), fill='#555')
    namebar(im)
    save(im, 7)


def mt08():
    im = new(C['orq']); gridbg(im, 60, col='#D36CE8'); d = ImageDraw.Draw(im)
    d.text((60, 55), 'Antes dos exercícios,', font=SG(46, 700), fill='white')
    d.text((60, 112), 'um MAPA MENTAL', font=AB(78), fill=C['yel'])
    d.text((60, 215), 'do conteúdo inteiro, numa folha só.', font=SG(40, 700), fill='white')
    sh = framed(sheet(5), 480, border=10, col='white')
    shadow_paste(im, sh, (230, 300), rot=-1.5, alpha=150)
    st = Image.new('RGBA', (240, 150), (0, 0, 0, 0)); sd = ImageDraw.Draw(st)
    sd.rounded_rectangle([0, 0, 239, 149], 18, fill=C['yel'])
    sd.text((120, 48), 'Em todas as', font=KA(36), fill=C['ink'], anchor='mm'); sd.text((120, 100), 'unidades!', font=KA(44), fill=C['ink'], anchor='mm')
    shadow_paste(im, st, (790, 620), rot=8)
    namebar(im)
    save(im, 8)


def mt09():
    im = new('white'); gridbg(im, 50, col='#EEF1F6'); d = ImageDraw.Draw(im)
    d.text((60, 55), 'Exercícios em', font=SG(50, 700), fill=C['ink'])
    d.text((60, 112), '3 NÍVEIS', font=AB(106), fill=C['orq'])
    d.text((60, 250), 'do básico ao desafio, na mesma unidade', font=SG(34, 600), fill='#444')
    base = CB + 10
    data = [(7, 'NÍVEL 1', 'básico', C['mint'], 440), (10, 'NÍVEL 2', 'intermediário', C['yel'], 570), (13, 'NÍVEL 3', 'desafio', C['coral'], 700)]
    for i, (pg, lab, sub, col, hgt) in enumerate(data):
        x = 60 + i * 330; top = base - hgt
        d.rectangle([x, top, x + 300, base], fill=col)
        d.text((x + 150, top + 18), lab, font=AB(38), fill=C['ink'], anchor='ma')
        d.text((x + 150, top + 64), sub, font=SG(26, 700), fill=C['ink'], anchor='ma')
        th = framed(sheet(pg), 196, border=4, col='white')
        im.paste(th, (x + 52, top + 112)); d = ImageDraw.Draw(im)
    d.line([(40, base), (1040, base)], fill=C['ink'], width=6)
    namebar(im)
    save(im, 9)


def bubble(d, x, y, w, text, me=False, f=None, time='19:42'):
    f = f or SG(30, 500)
    lines = wrap(d, text, f, w - 52); h = len(lines) * 40 + 58
    if me: x = W - 40 - w
    d.rounded_rectangle([x, y, x + w, y + h], 22, fill='#DCF8C6' if me else 'white')
    yy = y + 20
    for ln in lines: d.text((x + 26, yy), ln, font=f, fill='#1B1B1B'); yy += 40
    d.text((x + w - 20, y + h - 12), time, font=SG(22, 500), fill='#888', anchor='rs')
    return y + h + 22


def mt10():
    im = new('#ECE5DD'); d = ImageDraw.Draw(im)
    for i in range(0, W, 90):
        for j in range(140, H, 90): d.ellipse([i + 30, j + 30, i + 38, j + 38], fill='#E2D9CE')
    d.rectangle([0, 0, W, 130], fill='#5B2C83')
    d.ellipse([40, 25, 120, 105], fill=C['orq']); d.text((80, 65), '∑', font=SG(52, 700), fill='white', anchor='mm')
    d.text((145, 28), 'Professores de Matemática', font=SG(40, 700), fill='white')
    d.text((145, 80), 'Ana, Carla, Rodrigo, você…', font=SG(28, 500), fill='#E5D4F2')
    y = 160
    y = bubble(d, 40, y, 800, 'Gente, alguém tem material de Matemática do 6º ao 9º com gabarito? Tô montando lista até de madrugada…')
    y = bubble(d, 40, y, 660, 'Uso esse aqui. Um caderno por ano, tudo na BNCC.')
    cp = framed(capa(), 230, border=10, col='white', radius=18)
    shadow_paste(im, cp, (40, y), rad=6, off=(2, 4), alpha=40); y += cp.height + 22
    d = ImageDraw.Draw(im)
    y = bubble(d, 40, y, 880, '483 páginas: mapa mental, 3 níveis, jogo, Saeb e gabarito comentado. E é editável!')
    y = bubble(d, 0, y, 520, 'Socorro, me passa o nome!!', me=True)
    namebar(im, sub='BNCC · gabarito · PDF + editável')
    save(im, 10)


if __name__ == '__main__':
    import os; os.makedirs(OUT, exist_ok=True)
    fns = [mt01, mt02, mt03, mt04, mt05, mt06, mt07, mt08, mt09, mt10]
    sel = [int(a) for a in sys.argv[1:]] or range(1, 11)
    for i in sel: fns[i - 1]()
