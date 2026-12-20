import math, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H = 1080, 1350
D = '/home/claude/m69/'
OUT = D + 'out/'
F = D + 'f/'
C = dict(orq='#C84BE0', orqd='#6E1A93', ink='#1B1035', yel='#FFD60A', mint='#2EE59D',
         coral='#FF5A5F', sky='#3DA5FF', paper='#FBF8F1', grid='#D9E3F0', red='#E53935',
         pen=(28, 60, 170), white='#FFFFFF', lav='#F3E3FA')
NAME = 'MATEMÁTICA 6º AO 9º ANO'
SUB = '483 páginas · BNCC · Gabarito · PDF + editável'
YEARS = [('6º', '121', C['sky']), ('7º', '121', C['mint']), ('8º', '121', C['yel']), ('9º', '120', C['coral'])]
TOPICS = {
    '6º': ['Números naturais', 'Operações e expressões', 'Múltiplos e divisores', 'Frações',
           'Decimais e porcentagem', 'Ângulos e polígonos', 'Perímetro, área e volume', 'Estatística e probabilidade'],
    '7º': ['Números inteiros', 'Números racionais', 'Equações do 1º grau', 'Razão e proporção',
           'Porcentagem', 'Ângulos e triângulos', 'Circunferência e área', 'Estatística'],
    '8º': ['Potências e raízes', 'Notação científica', 'Expressões algébricas', 'Sistemas de equações',
           'Juros e porcentagem', 'Congruência de triângulos', 'Área e volume', 'Probabilidade'],
    '9º': ['Números reais', 'Radicais', 'Equação do 2º grau', 'Funções', 'Semelhança',
           'Teorema de Pitágoras', 'Volume', 'Estatística'],
}
SECTIONS = [('ENTENDA', 'explicação + exemplo'), ('ABERTURA', 'a matemática do dia a dia'),
            ('MAPA MENTAL', 'o conteúdo num olhar'), ('EXPLORANDO', 'exemplos resolvidos'),
            ('PRATICANDO', '3 níveis de dificuldade'), ('PROBLEMAS', 'situações-problema'),
            ('ESTILO SAEB', 'múltipla escolha'), ('JOGO', 'jogo pronto para a sala'),
            ('REVISÃO', 'autoavaliação'), ('AVALIAÇÃO', 'prova de 10 pontos'),
            ('ADAPTADA', 'versão para inclusão')]


def AB(s): return ImageFont.truetype(F + 'ArchivoBlack-Regular.ttf', s)
def RM(s): return ImageFont.truetype(F + 'RubikMonoOne-Regular.ttf', s)
def KA(s, b=True): return ImageFont.truetype(F + ('Kalam-Bold.ttf' if b else 'Kalam-Regular.ttf'), s)


def _var(path, s, w):
    f = ImageFont.truetype(path, s)
    try: f.set_variation_by_axes([w])
    except Exception: pass
    return f


def SG(s, w=700): return _var(F + 'SpaceGrotesk[wght].ttf', s, w)
def JB(s, w=800): return _var(F + 'JetBrainsMono[wght].ttf', s, w)


_pc = {}
def page(n):
    if n not in _pc: _pc[n] = Image.open(D + 'am/%02d.jpg' % n).convert('RGB')
    return _pc[n]
def sheet(n): return page(n).crop((118, 179, 962, 1484))
def capa(): return Image.open(D + 'capa.png').convert('RGB')
def teen(): return Image.open(D + 'teen.png').convert('RGBA')
LOGO = Image.open('/home/claude/brand/logo.png').convert('RGBA')


def new(bg=C['paper']): return Image.new('RGB', (W, H), bg)


def gridbg(im, step=40, col=C['grid'], box=None, major=0):
    d = ImageDraw.Draw(im); x0, y0, x1, y1 = box or (0, 0, im.width, im.height)
    for i, x in enumerate(range(x0, x1 + 1, step)):
        d.line([(x, y0), (x, y1)], fill=col, width=2 if (major and i % major == 0) else 1)
    for i, y in enumerate(range(y0, y1 + 1, step)):
        d.line([(x0, y), (x1, y)], fill=col, width=2 if (major and i % major == 0) else 1)


def vgrad(c1, c2, w=W, h=H):
    c1 = Image.new('RGB', (1, 1), c1).getpixel((0, 0)); c2 = Image.new('RGB', (1, 1), c2).getpixel((0, 0))
    g = Image.new('RGB', (1, 256))
    for y in range(256):
        t = y / 255; g.putpixel((0, y), tuple(int(c1[k] + (c2[k] - c1[k]) * t) for k in range(3)))
    return g.resize((w, h), Image.BILINEAR)


def tw(d, t, f): return d.textlength(t, font=f)


def ctext(d, cx, y, t, f, fill, anchor='ma'):
    d.text((cx, y), t, font=f, fill=fill, anchor=anchor)


def wrap(d, text, f, maxw):
    out = []
    for para in text.split('\n'):
        line = ''
        for w_ in para.split(' '):
            t = (line + ' ' + w_).strip()
            if tw(d, t, f) <= maxw: line = t
            else:
                if line: out.append(line)
                line = w_
        out.append(line)
    return out


def mtext(d, x, y, text, f, fill, maxw, lh=1.12, align='left'):
    lines = wrap(d, text, f, maxw)
    for ln in lines:
        if align == 'center': d.text((x, y), ln, font=f, fill=fill, anchor='ma')
        else: d.text((x, y), ln, font=f, fill=fill)
        y += int(f.size * lh)
    return y


def shadow_paste(im, obj, xy, rad=18, off=(10, 14), alpha=120, rot=0):
    obj = obj.convert('RGBA')
    if rot: obj = obj.rotate(rot, expand=True, resample=Image.BICUBIC)
    sh = Image.new('RGBA', (obj.width + rad * 4, obj.height + rad * 4), (0, 0, 0, 0))
    m = obj.split()[3].point(lambda v: alpha if v > 0 else 0)
    sh.paste((0, 0, 0, 255), (rad * 2, rad * 2), m)
    sh = sh.filter(ImageFilter.GaussianBlur(rad))
    base = im.convert('RGBA')
    base.alpha_composite(sh, (int(xy[0] - rad * 2 + off[0]), int(xy[1] - rad * 2 + off[1])))
    base.alpha_composite(obj, (int(xy[0]), int(xy[1])))
    im.paste(base.convert('RGB'))
    return obj.size


def framed(img, w, border=0, col='white', radius=0):
    r = w / img.width; im = img.resize((w, int(img.height * r)), Image.LANCZOS)
    if border:
        b = Image.new('RGB', (im.width + 2 * border, im.height + 2 * border), col); b.paste(im, (border, border)); im = b
    if radius:
        m = Image.new('L', im.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, im.width - 1, im.height - 1], radius, fill=255)
        im = im.convert('RGBA'); im.putalpha(m)
    return im


def pill(d, cx, cy, text, f, bg, fg, padx=40, h=None, r=None, outline=None, ow=4):
    w = tw(d, text, f); h = h or int(f.size * 1.75); r = h // 2 if r is None else r
    d.rounded_rectangle([cx - w / 2 - padx, cy - h / 2, cx + w / 2 + padx, cy + h / 2], r, fill=bg,
                        outline=outline, width=ow if outline else 0)
    d.text((cx, cy), text, font=f, fill=fg, anchor='mm')
    return w + 2 * padx


def chip(d, x, y, text, f, bg, fg, padx=18, h=None, r=12):
    w = tw(d, text, f); h = h or int(f.size * 1.6)
    d.rounded_rectangle([x, y, x + w + 2 * padx, y + h], r, fill=bg)
    d.text((x + padx, y + h / 2), text, font=f, fill=fg, anchor='lm')
    return w + 2 * padx


def logo_badge(im, pos='tr', m=24, s=118):
    lg = LOGO.copy(); lg.thumbnail((s, s), Image.LANCZOS)
    bw, bh = lg.width + 24, lg.height + 24
    x = W - bw - m if 'r' in pos else m
    y = m if 't' in pos else H - bh - m
    b = Image.new('RGBA', (bw, bh), (0, 0, 0, 0)); ImageDraw.Draw(b).rounded_rectangle([0, 0, bw - 1, bh - 1], 26, fill='white')
    b.alpha_composite(lg, (12, 12))
    shadow_paste(im, b, (x, y), rad=10, off=(4, 6), alpha=70)


FH = 230          # altura do rodapé
CB = H - FH - 30  # limite de baixo do conteúdo


def namebar(im, bg=C['ink'], fg='white', sub=SUB, subc='#D9C6F2', cta_bg=C['yel'], cta_fg=C['ink'], accent=C['orq'], **k):
    d = ImageDraw.Draw(im); y0 = H - FH
    d.rectangle([0, y0, W, H], fill=bg)
    if accent: d.rectangle([0, y0, W, y0 + 10], fill=accent)
    lg = LOGO.copy(); lg.thumbnail((140, 140), Image.LANCZOS)
    b = Image.new('RGBA', (lg.width + 24, lg.height + 24), (0, 0, 0, 0))
    ImageDraw.Draw(b).rounded_rectangle([0, 0, b.width - 1, b.height - 1], 24, fill='white'); b.alpha_composite(lg, (12, 12))
    im.paste(b, (50, y0 + (FH - b.height) // 2 + 4), b)
    x = 250; d = ImageDraw.Draw(im)
    d.text((x, y0 + 34), NAME, font=AB(46), fill=fg)
    d.text((x, y0 + 98), sub, font=SG(26, 600), fill=subc)
    f = AB(26); w = tw(d, 'VER DETALHES  →', f)
    d.rounded_rectangle([x, y0 + 146, x + w + 64, y0 + 204], 29, fill=cta_bg)
    d.text((x + 32, y0 + 175), 'VER DETALHES  →', font=f, fill=cta_fg, anchor='lm')


def footbar(im, y0=None, bg=C['ink'], **k): namebar(im, bg=bg, **{a: v for a, v in k.items() if a in ('fg', 'sub', 'subc', 'cta_bg', 'cta_fg')})


def cta(im, y, bg=C['yel'], fg=C['ink'], txt='VER DETALHES  →'):
    d = ImageDraw.Draw(im); pill(d, W / 2, y, txt, AB(30), bg, fg, padx=46, h=64)


def circle(d, cx, cy, rx, ry, col=C['red'], w=6, seed=0):
    random.seed(seed)
    for k in range(2):
        pts = []
        for t in range(0, 380, 6):
            a = math.radians(t + random.uniform(-2, 2)); jr = 1 + random.uniform(-.04, .04)
            pts.append((cx + rx * jr * math.cos(a) + k * 3, cy + ry * jr * math.sin(a) - k * 2))
        d.line(pts, fill=col, width=w - 2 * k, joint='curve')


def check(d, x, y, s=34, col=C['mint'], w=8):
    d.line([(x, y + s * .55), (x + s * .38, y + s * .9), (x + s, y + s * .1)], fill=col, width=w, joint='curve')


def save(im, i, pos='tr', logo=False):
    if logo: logo_badge(im, pos)
    im.convert('RGB').save(OUT + 'MT%02d.jpg' % i, quality=92)
