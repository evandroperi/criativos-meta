import sys, math, random
sys.path.insert(0, '/home/claude/m69')
import base as B
from base import *
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps

E = '/home/claude/er/'
S = E + 'src/'
OUTD = E + 'out/'
B.NAME = 'ENSINO RELIGIOSO 1º AO 5º ANO'
SUBT = 'Plano + aula + atividades · 817 págs · BNCC · PDF + editável'


def fnt(name, s, w='400'):
    m = {'abril': 'abril-fatface-abril-fatface', 'bagel': 'bagel-fat-one-bagel-fat-one', 'bebas': 'bebas-neue-bebas-neue',
         'bowlby': 'bowlby-one-bowlby-one', 'caveat': 'caveat-caveat', 'cinzel': 'cinzel-decorative-cinzel-decorative',
         'dmserif': 'dm-serif-display-dm-serif-display', 'fraunces': 'fraunces-fraunces', 'monoton': 'monoton-monoton',
         'marker': 'permanent-marker-permanent-marker', 'righteous': 'righteous-righteous', 'shrik': 'shrikhand-shrikhand',
         'elite': 'special-elite-special-elite', 'ultra': 'ultra-ultra', 'yeseva': 'yeseva-one-yeseva-one'}
    return ImageFont.truetype(E + '%s-latin-%s-normal.woff' % (m[name], w), s)


def fig(p): return Image.open(S + 'f%02d.png' % p).convert('RGB')
def cell(p, i, pad=6):
    r, c = divmod(i, 3); return fig(p).crop((c * 300 + pad, r * 300 + pad, c * 300 + 300 - pad, r * 300 + 300 - pad))
def capa(): return Image.open(S + 'capa.png').convert('RGB')


def lineart(img, col, bg=None):
    """converte desenho P&B em traço colorido sobre transparente"""
    g = ImageOps.grayscale(img); a = g.point(lambda v: 255 - v)
    o = Image.new('RGBA', img.size, col); o.putalpha(a)
    if bg:
        b = Image.new('RGBA', img.size, bg); b.alpha_composite(o); return b
    return o


def foot(im, bg='#1B1035', fg='white', subc='#D9C6F2', cta_bg='#FFD60A', cta_fg='#1B1035', accent='#FFD60A'):
    d = ImageDraw.Draw(im); y0 = H - FH
    d.rectangle([0, y0, W, H], fill=bg)
    if accent: d.rectangle([0, y0, W, y0 + 10], fill=accent)
    lg = B.LOGO.copy(); lg.thumbnail((140, 140), Image.LANCZOS)
    b = Image.new('RGBA', (lg.width + 24, lg.height + 24), (0, 0, 0, 0))
    ImageDraw.Draw(b).rounded_rectangle([0, 0, b.width - 1, b.height - 1], 24, fill='white'); b.alpha_composite(lg, (12, 12))
    im.paste(b, (50, y0 + (FH - b.height) // 2 + 4), b)
    x = 250; d = ImageDraw.Draw(im)
    d.text((x, y0 + 36), B.NAME, font=AB(40), fill=fg)
    d.text((x, y0 + 98), SUBT, font=SG(25, 600), fill=subc)
    f = AB(26); w = tw(d, 'VER DETALHES  →', f)
    d.rounded_rectangle([x, y0 + 146, x + w + 64, y0 + 204], 29, fill=cta_bg)
    d.text((x + 32, y0 + 175), 'VER DETALHES  →', font=f, fill=cta_fg, anchor='lm')


def fitfont(d, text, maker, maxw, start):
    s = start
    while s > 10 and d.textlength(text, font=maker(s)) > maxw: s -= 2
    return maker(s)


def out(im, i): im.convert('RGB').save(OUTD + 'ER%02d.jpg' % i, quality=92)


def paste_rgba(im, obj, xy):
    base = im.convert('RGBA'); base.alpha_composite(obj.convert('RGBA'), (int(xy[0]), int(xy[1]))); im.paste(base.convert('RGB'))


# ---------------------------------------------------------------- 01 número gigante
def er01():
    im = new('#0F3D2E'); d = ImageDraw.Draw(im)
    d.text((60, 70), 'SEU ANO INTEIRO DE', font=fnt('bebas', 64), fill='#9FE3B8')
    d.text((60, 128), 'ENSINO RELIGIOSO EM', font=fnt('bebas', 64), fill='#9FE3B8')
    d.text((W // 2, 190), '817', font=fnt('abril', 400), fill='#FFE14D', anchor='ma')
    d.text((W // 2, 640), 'páginas prontas', font=fnt('fraunces', 76, '900'), fill='white', anchor='ma')
    cp = framed(capa(), 330, border=8, col='white')
    shadow_paste(im, cp.rotate(-4, expand=True, fillcolor=(0, 0, 0, 0)) if False else cp, (W - 60 - cp.width, 760), rot=-4)
    d = ImageDraw.Draw(im)
    y = 790
    for t in ['360 planos de aula', '360 aulas com atividade', '32 habilidades BNCC', '1º ao 5º ano']:
        d.ellipse([60, y + 12, 84, y + 36], fill='#FFE14D'); d.text((100, y), t, font=SG(40, 700), fill='white'); y += 62
    foot(im, bg='#08261C', accent='#FFE14D', cta_bg='#FFE14D', subc='#9FE3B8'); out(im, 1)


# ---------------------------------------------------------------- 02 vitral
def er02():
    random.seed(7); im = new('#111'); d = ImageDraw.Draw(im)
    cols = ['#C62828', '#1565C0', '#F9A825', '#2E7D32', '#6A1B9A', '#00838F', '#EF6C00', '#AD1457']
    pts = [(random.randint(-100, W + 100), random.randint(-100, CB + 100)) for _ in range(70)]
    # voronoi simples por amostragem em baixa resolução
    import numpy as np
    cc = [random.choice(cols) for _ in pts]
    rgb = np.array([Image.new('RGB', (1, 1), c).getpixel((0, 0)) for c in cc], dtype=np.uint8)
    P = np.array(pts, dtype=np.float32); ys, xs = np.mgrid[0:H // 2, 0:W // 2] * 2
    dd = (xs[..., None] - P[:, 0]) ** 2 + (ys[..., None] - P[:, 1]) ** 2
    sm = Image.fromarray(rgb[dd.argmin(-1)])
    big = sm.resize((W, H), Image.NEAREST)
    edges = big.filter(ImageFilter.FIND_EDGES).convert('L').point(lambda v: 255 if v > 10 else 0).filter(ImageFilter.MaxFilter(11))
    im.paste(big); im.paste((20, 20, 20), mask=edges)
    glow = Image.new('RGBA', (W, H), (255, 255, 255, 40)); paste_rgba(im, glow, (0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([110, 230, W - 110, 830], 40, fill='#FFF8E7', outline='#1A1A1A', width=10)
    d.text((W // 2, 285), 'PLANO · AULA · ATIVIDADE', font=fnt('cinzel', 40, '900'), fill='#6A1B9A', anchor='ma')
    d.text((W // 2, 350), '360', font=fnt('cinzel', 250, '900'), fill='#1A1A1A', anchor='ma')
    d.text((W // 2, 620), 'aulas prontas', font=fnt('cinzel', 62, '700'), fill='#C62828', anchor='ma')
    d.text((W // 2, 720), 'do 1º ao 5º ano, em ordem, com BNCC', font=SG(34, 600), fill='#333', anchor='ma')
    foot(im, bg='#1A1A1A', accent='#F9A825', cta_bg='#F9A825'); out(im, 2)


# ---------------------------------------------------------------- 03 cupom fiscal
def er03():
    im = new('#2B2B2B'); d = ImageDraw.Draw(im)
    x0, x1, y0, y1 = 170, W - 170, 60, CB - 10
    paper = Image.new('RGB', (x1 - x0, y1 - y0), '#FBFBF5'); pd = ImageDraw.Draw(paper)
    # serrilha embaixo
    for x in range(0, paper.width, 30): pd.polygon([(x, paper.height), (x + 15, paper.height - 18), (x + 30, paper.height)], fill='#2B2B2B')
    fe = lambda s: fnt('elite', s); pw = paper.width
    pd.text((pw // 2, 40), 'ESCOLA DA PROFESSORA', font=fe(38), fill='#222', anchor='ma')
    pd.text((pw // 2, 90), 'ENSINO RELIGIOSO · ANO LETIVO', font=fe(28), fill='#555', anchor='ma')
    pd.text((30, 140), '-' * 60, font=fe(26), fill='#888')
    items = [('Planos de aula', '360'), ('Aulas passo a passo', '360'), ('Atividades p/ colorir', '✓'), ('Habilidades BNCC', '32'),
             ('Trimestres planejados', '15'), ('Avaliações + bilhete', '15'), ('Certificado 5º ano', '1'), ('Páginas no total', '817'),
             ('Arquivo editável PPTX', '✓')]
    y = 185
    for a, b in items:
        pd.text((40, y), a, font=fe(32), fill='#222'); pd.text((pw - 40, y), b, font=fe(32), fill='#222', anchor='ra'); y += 54
    pd.text((30, y), '-' * 60, font=fe(26), fill='#888'); y += 45
    pd.text((40, y), 'TEMPO PLANEJANDO', font=fe(34), fill='#222'); pd.text((pw - 40, y), '0h', font=fe(40), fill='#C62828', anchor='ra'); y += 70
    pd.text((pw // 2, y), '*** ANO RESOLVIDO ***', font=fe(34), fill='#222', anchor='ma'); y += 60
    for i in range(46): pd.rectangle([40 + i * 13, y, 40 + i * 13 + (3 if i % 3 else 7), y + 60], fill='#222')
    paper = paper.crop((0, 0, pw, min(paper.height, y + 100)))
    sh = paper.rotate(2, expand=True, resample=Image.BICUBIC, fillcolor='#2B2B2B')
    im.paste(sh, ((W - sh.width) // 2, 50))
    foot(im, bg='#111', accent='#C62828', cta_bg='#FFFFFF'); out(im, 3)


# ---------------------------------------------------------------- 04 calendário 72 aulas
def er04():
    im = new('#FFF4E0'); d = ImageDraw.Draw(im)
    d.text((60, 60), '2 aulas por semana', font=fnt('bebas', 92), fill='#E65100')
    d.text((60, 150), '= 72 aulas no ano.', font=fnt('bebas', 92), fill='#1B1035')
    d.text((60, 250), 'Todas prontas. Em cada ano, do 1º ao 5º.', font=SG(36, 600), fill='#5D4037')
    cols, rows, s, g = 12, 6, 70, 10
    gx = (W - (cols * s + (cols - 1) * g)) // 2; gy = 330
    tri = ['#00897B', '#F57C00', '#D81B60']
    for i in range(72):
        r, c = divmod(i, cols); x = gx + c * (s + g); y = gy + r * (s + g)
        col = tri[i // 24]
        d.rounded_rectangle([x, y, x + s, y + s], 12, fill=col)
        check(d, x + 16, y + 18, 38, col='white', w=7)
    y = gy + rows * (s + g) + 20
    for k, (t, c) in enumerate(zip(['1º tri · 24 aulas', '2º tri · 24 aulas', '3º tri · 24 aulas'], tri)):
        x = 60 + k * 330; d.rounded_rectangle([x, y, x + 300, y + 60], 30, fill=c); d.text((x + 150, y + 30), t, font=SG(28, 700), fill='white', anchor='mm')
    foot(im, bg='#1B1035', accent='#F57C00', cta_bg='#F57C00', cta_fg='white'); out(im, 4)


# ---------------------------------------------------------------- 05 mandala dourada
def er05():
    im = new('#0B0B1E'); d = ImageDraw.Draw(im); cx, cy = W // 2, 470
    gold = '#E8C15A'
    for k, r in enumerate(range(80, 560, 40)):
        n = 8 + k * 4
        for i in range(n):
            a = 2 * math.pi * i / n + (k % 2) * math.pi / n
            x, y = cx + r * math.cos(a), cy + r * math.sin(a); rr = 6 + k
            d.ellipse([x - rr, y - rr, x + rr, y + rr], outline=gold, width=2)
        d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(232, 193, 90, 90), width=1)
    ov = Image.new('RGBA', (W, H), (11, 11, 30, 170)); paste_rgba(im, ov, (0, 0)); d = ImageDraw.Draw(im)
    f = fnt('fraunces', 84, '900')
    y = mtext(d, W // 2, 200, 'Você ainda monta aula de Ensino Religioso do zero?', f, 'white', W - 160, 1.08, 'center')
    d.text((W // 2, y + 40), 'Pare. Está tudo pronto:', font=fnt('caveat', 64, '700'), fill=gold, anchor='ma')
    d.text((W // 2, y + 130), 'plano + aula + atividade', font=SG(46, 700), fill='white', anchor='ma')
    d.text((W // 2, y + 195), 'para 360 aulas, do 1º ao 5º ano', font=SG(40, 500), fill='#CFCFE8', anchor='ma')
    foot(im, bg='#05050F', accent=gold, cta_bg=gold, subc='#CFCFE8'); out(im, 5)


# ---------------------------------------------------------------- 06 equação
def er06():
    im = new('#FFD60A'); d = ImageDraw.Draw(im)
    d.text((W // 2, 70), 'A FÓRMULA DE CADA AULA', font=fnt('bowlby', 52), fill='#1B1035', anchor='ma')
    cards = [('PLANO', 'objetivo, passo a passo, avaliação', '#1B1035', 'white'),
             ('AULA', 'roteiro pronto para conduzir', '#E53935', 'white'),
             ('ATIVIDADE', 'folha do aluno para colorir', 'white', '#1B1035')]
    y = 180
    for k, (t, s, bg, fg) in enumerate(cards):
        d.rounded_rectangle([110, y, W - 110, y + 170], 34, fill=bg, outline='#1B1035', width=6)
        d.text((W // 2, y + 28), t, font=fnt('bowlby', 66), fill=fg, anchor='ma')
        d.text((W // 2, y + 118), s, font=SG(32, 600), fill=fg, anchor='ma')
        y += 170
        if k < 2: d.text((W // 2, y - 4), '+', font=fnt('bowlby', 70), fill='#1B1035', anchor='ma'); y += 72
    d.text((W // 2, y + 8), '× 360 aulas', font=fnt('bowlby', 76), fill='#1B1035', anchor='ma')
    foot(im, bg='#1B1035', accent='#E53935', cta_bg='#E53935', cta_fg='white'); out(im, 6)


# ---------------------------------------------------------------- 07 símbolos das tradições
def er07():
    im = new('#F6F1E7'); d = ImageDraw.Draw(im)
    d.text((W // 2, 60), 'Uma sala.', font=fnt('dmserif', 92), fill='#1B1035', anchor='ma')
    d.text((W // 2, 160), 'Muitas tradições.', font=fnt('dmserif', 92), fill='#B23A48', anchor='ma')
    cols = ['#B23A48', '#2E5EAA', '#E0A100', '#2E7D32', '#6A1B9A', '#00838F', '#D84315', '#AD1457', '#37474F']
    s = 200; gx = (W - 3 * s - 2 * 40) // 2; gy = 300
    for i in range(9):
        r, c = divmod(i, 3); x = gx + c * (s + 40); y = gy + r * (s + 30)
        d.ellipse([x, y, x + s, y + s], fill='white', outline=cols[i], width=6)
        ic = lineart(cell(22, i, 30).resize((140, 140), Image.LANCZOS), cols[i])
        paste_rgba(im, ic, (x + 30, y + 30)); d = ImageDraw.Draw(im)
    d.text((W // 2, gy + 3 * s + 2 * 30 + 26), 'Respeito à diversidade em todas as aulas', font=SG(36, 700), fill='#1B1035', anchor='ma')
    foot(im, bg='#2A1A3A', accent='#E0A100', cta_bg='#E0A100'); out(im, 7)


# ---------------------------------------------------------------- 08 neon números
def er08():
    im = new('#14002B'); d = ImageDraw.Draw(im)
    rows = [('5', 'anos completos', '#FF4FD8'), ('72', 'aulas por ano', '#3DF5FF'), ('360', 'planos de aula', '#FFE14D'),
            ('817', 'páginas', '#7CFF6B'), ('32', 'habilidades BNCC', '#FF8A3D')]
    y = 50
    glow = Image.new('RGBA', (W, H), (0, 0, 0, 0)); gd = ImageDraw.Draw(glow)
    for n, t, c in rows:
        f = fnt('monoton', 120)
        gd.text((70, y), n, font=f, fill=c); d.text((70, y), n, font=f, fill=c)
        d.text((70 + tw(d, '360', fnt('monoton', 120)) + 50, y + 44), t, font=fnt('righteous', 58), fill='white')
        y += 205
    glow = glow.filter(ImageFilter.GaussianBlur(14)); paste_rgba(im, glow, (0, 0))
    d = ImageDraw.Draw(im); y = 50
    for n, t, c in rows:
        d.text((70, y), n, font=fnt('monoton', 120), fill=c); y += 205
    foot(im, bg='#0A0016', accent='#FF4FD8', cta_bg='#FF4FD8', cta_fg='white', subc='#BFA9E8'); out(im, 8)


# ---------------------------------------------------------------- 09 mural de cortiça
def er09():
    im = new('#B9875A'); d = ImageDraw.Draw(im)
    random.seed(3)
    for _ in range(9000):
        x, y = random.randint(0, W), random.randint(0, H); c = random.choice(['#A87548', '#C99A6B', '#9C6B40'])
        d.ellipse([x, y, x + 3, y + 3], fill=c)
    notes = [('PLANO\nPRONTO', '#FFF176', -5), ('AULA PASSO\nA PASSO', '#F8BBD0', 4), ('ATIVIDADE\nP/ COLORIR', '#B3E5FC', -3),
             ('BNCC\n32 HAB.', '#C8E6C9', 5), ('AVALIAÇÃO\n+ BILHETE', '#FFCC80', -4), ('PDF +\nEDITÁVEL', '#E1BEE7', 3)]
    pos = [(70, 60), (560, 90), (90, 430), (580, 440), (70, 790), (570, 800)]
    fm = fnt('marker', 56)
    for (t, c, r), (x, y) in zip(notes, pos):
        n = Image.new('RGBA', (420, 300), c); nd = ImageDraw.Draw(n)
        nd.multiline_text((210, 150), t, font=fm, fill='#222', anchor='mm', align='center', spacing=6)
        shadow_paste(im, n, (x, y), rot=r, rad=12)
        d = ImageDraw.Draw(im); px_ = x + 210; d.ellipse([px_ - 16, y + 4, px_ + 16, y + 36], fill='#D32F2F')
    foot(im, bg='#3E2723', accent='#FFF176', cta_bg='#FFF176'); out(im, 9)


# ---------------------------------------------------------------- 10 conversa de whatsapp
def er10():
    im = new('#ECE5DD'); d = ImageDraw.Draw(im)
    random.seed(1)
    for _ in range(160):
        x, y = random.randint(0, W), random.randint(0, H); d.text((x, y), random.choice('✦✧·'), font=SG(22), fill='#DDD3C7')
    d.rectangle([0, 0, W, 130], fill='#075E54'); d.ellipse([40, 25, 120, 105], fill='#B2DFDB')
    d.text((80, 65), 'P', font=SG(44, 700), fill='#075E54', anchor='mm')
    d.text((145, 32), 'Prof. Ana (3º ano)', font=SG(38, 700), fill='white'); d.text((145, 80), 'online', font=SG(26, 400), fill='#C8E6C9')
    msgs = [(0, 'Amiga, de onde você tirou essas aulas de Ensino Religioso??'),
            (1, 'Achei um material com plano, aula e atividade de TODAS as aulas!'),
            (1, '72 aulas por ano, do 1º ao 5º. 817 páginas!'),
            (0, 'E tem BNCC?'), (1, 'As 32 habilidades. E é editável!'), (0, 'Me manda o link AGORA')]
    y = 170; f = SG(36, 500)
    for side, t in msgs:
        lines = wrap(d, t, f, 640); h = len(lines) * 46 + 40; w = max(tw(d, l, f) for l in lines) + 60
        x = 50 if side == 0 else W - 50 - w
        d.rounded_rectangle([x, y, x + w, y + h], 24, fill='white' if side == 0 else '#DCF8C6')
        yy = y + 20
        for l in lines: d.text((x + 30, yy), l, font=f, fill='#111'); yy += 46
        y += h + 22
    foot(im, bg='#075E54', accent='#25D366', cta_bg='#25D366', cta_fg='white', subc='#C8E6C9'); out(im, 10)


# ---------------------------------------------------------------- 11 folhas para colorir
def er11():
    im = vgrad('#FFE0EC', '#E0F2FF'); d = ImageDraw.Draw(im)
    d.text((W // 2, 60), 'Toda aula tem', font=fnt('shrik', 76), fill='#7B1FA2', anchor='ma')
    d.text((W // 2, 160), 'folha para colorir', font=fnt('shrik', 76), fill='#E91E63', anchor='ma')
    picks = [(25, 8), (33, 5), (34, 0), (39, 1)]
    pos = [(100, 290, -6), (590, 285, 5), (110, 675, 4), (600, 670, -5)]
    for (p, i), (x, y, r) in zip(picks, pos):
        c = cell(p, i, 10).resize((320, 320), Image.LANCZOS)
        sheet_ = Image.new('RGB', (360, 375), 'white'); sheet_.paste(c, (20, 20))
        sd = ImageDraw.Draw(sheet_); sd.line([(30, 355), (330, 355)], fill='#BBB', width=2)
        shadow_paste(im, sheet_, (x, y), rot=r, rad=14)
    foot(im, bg='#4A148C', accent='#E91E63', cta_bg='#E91E63', cta_fg='white'); out(im, 11)


# ---------------------------------------------------------------- 12 enquete
def er12():
    im = vgrad('#833AB4', '#FD1D1D'); d = ImageDraw.Draw(im)
    d.rounded_rectangle([80, 140, W - 80, 990], 40, fill='white')
    f = fnt('righteous', 58)
    mtext(d, W // 2, 190, 'Quanto tempo você gasta planejando Ensino Religioso?', f, '#222', W - 260, 1.12, 'center')
    opts = ['Horas toda semana', 'Copio da internet', 'Improviso na hora']
    y = 470
    for t in opts:
        d.rounded_rectangle([140, y, W - 140, y + 100], 50, fill='#F2F2F2', outline='#DDD', width=3)
        d.ellipse([170, y + 30, 210, y + 70], outline='#833AB4', width=5)
        d.text((240, y + 50), t, font=SG(38, 700), fill='#222', anchor='lm')
        y += 125
    d.text((W // 2, y + 25), 'Ou zero minuto: já vem tudo pronto.', font=SG(36, 700), fill='#833AB4', anchor='ma')
    foot(im, bg='#2B0F3D', accent='#FCAF45', cta_bg='#FCAF45'); out(im, 12)


# ---------------------------------------------------------------- 13 carta datilografada
def er13():
    im = new('#3B2A20'); d = ImageDraw.Draw(im)
    p = Image.new('RGB', (900, 960), '#F3E9D2'); pd = ImageDraw.Draw(p)
    random.seed(4)
    for _ in range(3000):
        x, y = random.randint(0, 899), random.randint(0, 919); pd.point((x, y), fill='#E3D6B8')
    fe = fnt('elite', 42)
    txt = ('Querida professora,\n\nSei que Ensino Religioso é aquela aula que ninguém te ensinou a planejar.\n\n'
           'Por isso deixei tudo pronto: 360 aulas, cada uma com plano, roteiro e atividade.\n\n'
           'Do 1º ao 5º ano. Com BNCC. Em PDF e editável.\n\nÉ só imprimir e aplicar.')
    y = 60
    for para in txt.split('\n'):
        if not para: y += 30; continue
        for l in wrap(pd, para, fe, 780): pd.text((60, y), l, font=fe, fill='#2B2B2B'); y += 56
    pd.text((840, y + 30), 'com carinho,', font=fnt('caveat', 60, '700'), fill='#8E24AA', anchor='ra')
    shadow_paste(im, p, (90, 50), rot=-2, rad=16)
    foot(im, bg='#22170F', accent='#F3E9D2', cta_bg='#F3E9D2'); out(im, 13)


# ---------------------------------------------------------------- 14 escada dos anos
def er14():
    im = new('#E8F5E9'); d = ImageDraw.Draw(im)
    d.text((60, 60), 'Do 1º ao 5º ano,', font=fnt('righteous', 76), fill='#1B5E20')
    d.text((60, 150), 'degrau por degrau', font=fnt('righteous', 76), fill='#FF6F00')
    data = [('1º', 169, '#26A69A'), ('2º', 163, '#42A5F5'), ('3º', 163, '#AB47BC'), ('4º', 161, '#EF5350'), ('5º', 161, '#FFA000')]
    bw = 180; gap = 10; base_y = CB - 10
    for k, (a, n, c) in enumerate(data):
        h = 230 + k * 110; x = 60 + k * (bw + gap)
        d.rectangle([x, base_y - h, x + bw, base_y], fill=c)
        d.text((x + bw // 2, base_y - h + 20), a, font=fnt('righteous', 80), fill='white', anchor='ma')
        d.text((x + bw // 2, base_y - h + 120), str(n), font=fnt('bebas', 72), fill='white', anchor='ma')
        d.text((x + bw // 2, base_y - h + 188), 'páginas', font=SG(26, 700), fill='white', anchor='ma')
    d.text((W - 60, 290), '= 817 páginas', font=fnt('bebas', 80), fill='#1B5E20', anchor='ra')
    d.text((W - 60, 380), 'PDF + PPTX editável', font=SG(32, 700), fill='#33691E', anchor='ra')
    foot(im, bg='#1B5E20', accent='#FFA000', cta_bg='#FFA000', subc='#C8E6C9'); out(im, 14)


# ---------------------------------------------------------------- 15 jornal
def er15():
    im = new('#F4F1EA'); d = ImageDraw.Draw(im)
    d.text((W // 2, 40), 'O Diário da Escola', font=fnt('ultra', 76), fill='#111', anchor='ma')
    d.line([(60, 150), (W - 60, 150)], fill='#111', width=4); d.line([(60, 160), (W - 60, 160)], fill='#111', width=1)
    d.text((60, 170), 'EDIÇÃO ESPECIAL', font=SG(24, 700), fill='#111'); d.text((W - 60, 170), 'CADERNO EDUCAÇÃO', font=SG(24, 700), fill='#111', anchor='ra')
    d.line([(60, 210), (W - 60, 210)], fill='#111', width=1)
    f = fnt('fraunces', 70, '900')
    y = mtext(d, 60, 235, 'Professora planeja o ano todo de Ensino Religioso em uma tarde', f, '#111', W - 120, 1.05)
    d.line([(60, y + 10), (W - 60, y + 10)], fill='#111', width=1)
    ph = capa().resize((440, 440), Image.LANCZOS).convert('L').convert('RGB')
    im.paste(ph, (60, y + 35)); d.text((60, y + 485), 'Material reúne plano, aula e atividade.', font=fnt('fraunces', 24, '400'), fill='#444')
    fb = fnt('fraunces', 30, '400'); tx = 530
    body = ('São 360 aulas do 1º ao 5º ano, 72 por ano, divididas em trimestres. Cada aula tem plano, roteiro e folha do aluno '
            'para colorir. As 32 habilidades da BNCC estão cobertas. O material vem em PDF e em arquivo editável.')
    mtext(d, tx, y + 35, body, fb, '#222', W - 60 - tx, 1.3)
    foot(im, bg='#111', accent='#C62828', cta_bg='#C62828', cta_fg='white', subc='#BBBBBB'); out(im, 15)


# ---------------------------------------------------------------- 16 segunda-feira
def er16():
    im = new('#FF5CA8'); d = ImageDraw.Draw(im)
    random.seed(9)
    for _ in range(40):
        x, y, r = random.randint(0, W), random.randint(0, CB), random.randint(10, 40)
        d.ellipse([x - r, y - r, x + r, y + r], fill='#FF7EBB')
    fb = fnt('bagel', 92)
    d.text((W // 2, 70), 'Segunda-feira.', font=fb, fill='white', anchor='ma')
    d.text((W // 2, 180), 'Ensino Religioso.', font=fb, fill='#FFF35C', anchor='ma')
    d.text((W // 2, 290), 'E o plano?', font=fb, fill='#2A0A3A', anchor='ma')
    face = cell(10, 4, 8).resize((380, 380), Image.LANCZOS)
    c = Image.new('RGB', (420, 420), 'white'); c.paste(face, (20, 20))
    m = Image.new('L', c.size, 0); ImageDraw.Draw(m).ellipse([0, 0, 419, 419], fill=255); c = c.convert('RGBA'); c.putalpha(m)
    shadow_paste(im, c, (W // 2 - 210, 420), rad=14)
    d = ImageDraw.Draw(im)
    d.text((W // 2, 880), 'Relaxa: as 360 aulas estão prontas.', font=SG(40, 700), fill='white', anchor='ma')
    d.text((W // 2, 940), 'Plano + aula + atividade, do 1º ao 5º ano.', font=SG(34, 600), fill='#2A0A3A', anchor='ma')
    foot(im, bg='#2A0A3A', accent='#FFF35C', cta_bg='#FFF35C'); out(im, 16)


# ---------------------------------------------------------------- 17 capa com raios
def er17():
    im = new('#FF8F00'); d = ImageDraw.Draw(im); cx, cy = W // 2, 560
    for i in range(36):
        a0 = 2 * math.pi * i / 36; a1 = a0 + math.pi / 36
        d.polygon([(cx, cy), (cx + 1600 * math.cos(a0), cy + 1600 * math.sin(a0)), (cx + 1600 * math.cos(a1), cy + 1600 * math.sin(a1))], fill='#FFA726')
    d.text((W // 2, 40), 'NOVO NA LOJA', font=fnt('bowlby', 60), fill='#3E1F00', anchor='ma')
    cp = framed(capa(), 720, border=12, col='white', radius=30)
    shadow_paste(im, cp, ((W - cp.width) // 2, 150), rad=20)
    d = ImageDraw.Draw(im)
    pill(d, W // 2, 935, '360 aulas · 817 páginas · BNCC', SG(36, 700), '#3E1F00', 'white', padx=40, h=76)
    foot(im, bg='#3E1F00', accent='#FFFFFF', cta_bg='#FFFFFF'); out(im, 17)


# ---------------------------------------------------------------- 18 trimestres
def er18():
    im = new('#FFFFFF'); d = ImageDraw.Draw(im)
    d.text((W // 2, 60), 'Cada ano, 3 trimestres', font=fnt('shrik', 70), fill='#222', anchor='ma')
    d.text((W // 2, 150), 'tudo em sequência:', font=SG(38, 600), fill='#555', anchor='ma')
    tri = [('1º', '#009688'), ('2º', '#F57C00'), ('3º', '#D81B60')]
    items = ['Página de abertura', 'Roteiro de 24 aulas', 'Planos + folhas', 'Para o professor', 'Revisão', 'Avaliação + bilhete']
    cw = 300; gx = (W - 3 * cw - 2 * 30) // 2
    for k, (t, c) in enumerate(tri):
        x = gx + k * (cw + 30)
        d.rounded_rectangle([x, 240, x + cw, CB - 20], 30, fill=c)
        d.text((x + cw // 2, 265), t, font=fnt('shrik', 90), fill='white', anchor='ma')
        d.text((x + cw // 2, 380), 'TRIMESTRE', font=SG(28, 700), fill='white', anchor='ma')
        y = 450
        for it in items:
            check(d, x + 20, y + 6, 30, col='white', w=7)
            for l in wrap(d, it, SG(31, 700), cw - 80): d.text((x + 62, y), l, font=SG(31, 700), fill='white'); y += 38
            y += 34
    foot(im, bg='#222', accent='#F57C00', cta_bg='#F57C00', cta_fg='white'); out(im, 18)


# ---------------------------------------------------------------- 19 códigos BNCC
def er19():
    im = new('#0D1B2A'); d = ImageDraw.Draw(im)
    d.text((60, 60), '32 habilidades.', font=fnt('dmserif', 88), fill='white')
    d.text((60, 160), 'Nenhuma fica de fora.', font=fnt('dmserif', 88), fill='#7FDBFF')
    codes = []
    for a, n in [(1, 6), (2, 7), (3, 6), (4, 7), (5, 7)]:
        codes += ['EF%02dER%02d' % (a, i) for i in range(1, n + 1)]
    cols = {1: '#26A69A', 2: '#42A5F5', 3: '#AB47BC', 4: '#EF5350', 5: '#FFA000'}
    f = JB(30, 800); x, y = 60, 300
    for c in codes:
        w = tw(d, c, f) + 36
        if x + w > W - 60: x = 60; y += 74
        d.rounded_rectangle([x, y, x + w, y + 58], 14, fill=cols[int(c[2:4])])
        d.text((x + 18, y + 29), c, font=f, fill='white', anchor='lm'); x += w + 14
    y += 100
    d.text((60, y), 'Uma tabela BNCC no início de cada ano.', font=SG(34, 600), fill='#B0C4DE')
    foot(im, bg='#06101A', accent='#7FDBFF', cta_bg='#7FDBFF', subc='#B0C4DE'); out(im, 19)


# ---------------------------------------------------------------- 20 histórias
def er20():
    im = vgrad('#0B1A40', '#2B1055'); d = ImageDraw.Draw(im)
    random.seed(5)
    for _ in range(140):
        x, y, r = random.randint(0, W), random.randint(0, 600), random.choice([1, 1, 2, 3])
        d.ellipse([x - r, y - r, x + r, y + r], fill='#FFF8DC')
    d.text((W // 2, 60), 'Histórias que encantam', font=fnt('yeseva', 72), fill='#FFE9A8', anchor='ma')
    d.text((W // 2, 150), 'e ensinam respeito', font=fnt('yeseva', 72), fill='white', anchor='ma')
    il = fig(41)
    m = Image.new('L', il.size, 0); ImageDraw.Draw(m).ellipse([20, 20, 880, 880], fill=255)
    il = il.resize((560, 560), Image.LANCZOS); m = m.resize((560, 560)); il = il.convert('RGBA'); il.putalpha(m)
    shadow_paste(im, il, ((W - 560) // 2, 260), rad=24, alpha=160)
    d = ImageDraw.Draw(im)
    names = ['Moisés', 'Noé', 'Sidarta', 'Rama e Sita', 'Anansi', 'Tupã', 'Griôs']
    f = fnt('caveat', 44, '700'); x = 60; y = 850; row = []
    tot = sum(tw(d, n, f) + 50 for n in names) - 10
    # duas linhas centralizadas
    l1, l2 = names[:4], names[4:]
    for k, ln in enumerate([l1, l2]):
        wtot = sum(tw(d, n, f) + 50 for n in ln) - 14; x = (W - wtot) // 2; yy = 850 + k * 66
        for n in ln:
            w = tw(d, n, f) + 36; d.rounded_rectangle([x, yy, x + w, yy + 56], 28, outline='#FFE9A8', width=3)
            d.text((x + w / 2, yy + 28), n, font=f, fill='#FFE9A8', anchor='mm'); x += w + 14
    foot(im, bg='#08102A', accent='#FFE9A8', cta_bg='#FFE9A8', subc='#C9C2F0'); out(im, 20)


if __name__ == '__main__':
    import os; os.makedirs(OUTD, exist_ok=True)
    which = sys.argv[1:] or [str(i) for i in range(1, 21)]
    for w in which: globals()['er%02d' % int(w)]()
