import sys
sys.path.insert(0, '/home/claude/er')
from er import *

P = '/home/claude/er/pers/'
def pers(n, h=None, w=None):
    im = Image.open(P + n + '_c.png').convert('RGBA')
    if h: im = im.resize((int(im.width * h / im.height), h), Image.LANCZOS)
    elif w: im = im.resize((w, int(im.height * w / im.width)), Image.LANCZOS)
    return im


def cutout_white(img, thresh=40):
    """figura colorida com fundo branco -> recorte"""
    import numpy as np
    w, h = img.size; m = img.convert('RGB').copy()
    for pt in [(2, 2), (w - 3, 2), (2, h - 3), (w - 3, h - 3), (w // 2, 2), (2, h // 2), (w - 3, h // 2), (w // 2, h - 3)]:
        if sum(m.getpixel(pt)) > 700: ImageDraw.floodfill(m, pt, (255, 0, 255), thresh=thresh)
    a = np.array(m); mask = ~((a[..., 0] == 255) & (a[..., 1] == 0) & (a[..., 2] == 255))
    o = Image.fromarray(np.dstack([np.array(img.convert('RGB')), (mask * 255).astype('uint8')]), 'RGBA')
    return o.crop(o.getbbox())


def bubble(d, x, y, w, text, f, bg='white', fg='#111', tail='down', tx=None, lh=None, pad=26, outline='#111'):
    lines = wrap(d, text, f, w - 2 * pad); lh = lh or int(f.size * 1.15); h = len(lines) * lh + 2 * pad
    d.rounded_rectangle([x, y, x + w, y + h], 34, fill=bg, outline=outline, width=5)
    tx = tx if tx is not None else x + w // 2
    if tail == 'down':
        d.polygon([(tx - 22, y + h - 4), (tx + 22, y + h - 4), (tx + 4, y + h + 44)], fill=bg)
        d.line([(tx - 22, y + h - 2), (tx + 4, y + h + 44), (tx + 22, y + h - 2)], fill=outline, width=5)
    yy = y + pad
    for l in lines: d.text((x + w / 2, yy), l, font=f, fill=fg, anchor='ma'); yy += lh
    return y + h


# 36 professora apontando para a lista
def er36():
    im = new('#0E7C7B'); d = ImageDraw.Draw(im)
    d.text((60, 60), 'Professora,', font=fnt('fraunces', 80, '900'), fill='#FFE66D')
    d.text((60, 155), 'olha o que', font=fnt('fraunces', 80, '900'), fill='white')
    d.text((60, 250), 'eu achei:', font=fnt('fraunces', 80, '900'), fill='white')
    items = [('360', 'aulas prontas'), ('72', 'aulas por ano'), ('817', 'páginas'), ('32', 'habilidades BNCC')]
    y = 400
    for n, t in items:
        d.rounded_rectangle([60, y, 600, y + 135], 28, fill='white')
        d.text((90, y + 67), n, font=fnt('fraunces', 76, '900'), fill='#0E7C7B', anchor='lm')
        d.text((90 + tw(d, n, fnt('fraunces', 76, '900')) + 24, y + 67), t, font=SG(32, 700), fill='#17324D', anchor='lm')
        y += 160
    pr = pers('aponta', h=CB - 60).transpose(Image.FLIP_LEFT_RIGHT) if False else pers('aponta', h=CB - 90)
    # ela aponta para a esquerda, então fica à direita
    paste_rgba(im, pr, (W - pr.width - 20, 90))
    foot(im, bg='#064E4D', accent='#FFE66D', cta_bg='#FFE66D', subc='#A8E6E2'); out(im, 36)


# 37 professora estressada
def er37():
    im = new('#1D1A4F'); d = ImageDraw.Draw(im)
    d.text((W // 2, 50), 'Domingo, 22h.', font=fnt('bebas', 100), fill='#FF6B6B', anchor='ma')
    d.text((W // 2, 150), 'Planejando Ensino Religioso de novo?', font=fnt('bebas', 64), fill='white', anchor='ma')
    pr = pers('estresse', w=660)
    c = Image.new('RGBA', (pr.width + 40, pr.height + 40), (0, 0, 0, 0)); cd = ImageDraw.Draw(c)
    cd.rounded_rectangle([0, 0, c.width - 1, c.height - 1], 40, fill='white'); c.alpha_composite(pr, (20, 20))
    shadow_paste(im, c, ((W - c.width) // 2, 250), rad=16)
    d = ImageDraw.Draw(im)
    d.text((W // 2, 1010), 'Não precisa mais: as 360 aulas já vêm prontas.', font=SG(38, 700), fill='#FFE66D', anchor='ma')
    foot(im, bg='#100E2E', accent='#FF6B6B', cta_bg='#FF6B6B', cta_fg='white', subc='#C9C4F2'); out(im, 37)


# 38 professora aliviada
def er38():
    im = new('#EDE4FF'); d = ImageDraw.Draw(im)
    pr = pers('alivio', h=CB - 80); paste_rgba(im, pr, (W - pr.width - 50, 80)); d = ImageDraw.Draw(im)
    y = mtext(d, 60, 70, 'Essa é a cara de quem já tem o ano todo planejado', fnt('dmserif', 74), '#3B1F7A', 620, 1.08)
    y += 30
    for t, c in [('Plano de cada aula', '#7B61FF'), ('Roteiro da aula', '#FF6B9A'), ('Folha do aluno', '#00B894'),
                 ('BNCC indicada', '#FFA41B'), ('PDF + editável', '#3B1F7A')]:
        d.rounded_rectangle([60, y, 560, y + 80], 40, fill=c); check(d, 88, y + 22, 34, col='white', w=7)
        d.text((140, y + 40), t, font=SG(36, 700), fill='white', anchor='lm'); y += 98
    foot(im, bg='#3B1F7A', accent='#FF6B9A', cta_bg='#FF6B9A', cta_fg='white', subc='#D9CCFF'); out(im, 38)


# 39 tirinha em 3 quadros
def er39():
    im = new('#FFF3C4'); d = ImageDraw.Draw(im)
    def panel(x0, y0, x1, y1, img, cap, capbg):
        d.rectangle([x0, y0, x1, y1], fill='white', outline='#111', width=8)
        iw, ih = x1 - x0 - 30, y1 - y0 - 100
        r = min(iw / img.width, ih / img.height); pi = img.resize((int(img.width * r), int(img.height * r)), Image.LANCZOS)
        paste_rgba(im, pi, (x0 + (x1 - x0 - pi.width) // 2, y1 - 12 - pi.height))
        f = fnt('bowlby', 34); w_ = tw(d, cap, f) + 40
        d.rectangle([x0, y0, x0 + w_, y0 + 64], fill=capbg, outline='#111', width=6)
        d.text((x0 + 20, y0 + 32), cap, font=f, fill='#111', anchor='lm')
    panel(50, 40, W - 50, 520, pers('estresse'), 'ANTES: SEM PLANO', '#FF8A80')
    panel(50, 550, 525, CB - 10, pers('aponta'), 'ACHEI!', '#80D8FF')
    panel(555, 550, W - 50, CB - 10, pers('alivio'), 'AGORA:', '#B9F6CA')
    d = ImageDraw.Draw(im)
    bubble(d, 300, 640, 210, '360 aulas prontas!', SG(28, 800), tail='down', tx=360)
    bubble(d, 760, 640, 260, 'Só imprimir e aplicar', SG(28, 800), tail='down', tx=840)
    foot(im, bg='#111', accent='#FFD60A', cta_bg='#FFD60A'); out(im, 39)


# 40 professora apontando para a agenda
def er40():
    im = new('#FFF7EC'); d = ImageDraw.Draw(im)
    d.text((60, 50), '2 aulas por semana.', font=fnt('abril', 70), fill='#3D2C8D')
    d.text((60, 140), 'Todas prontas.', font=fnt('abril', 70), fill='#E85D75')
    days = ['SEG', 'TER', 'QUA', 'QUI', 'SEX']; cw = 120; g = 10; gx = 60; top = 290
    for k, dd in enumerate(days):
        x = gx + k * (cw + g)
        d.rounded_rectangle([x, top, x + cw, top + 60], 14, fill='#3D2C8D'); d.text((x + cw / 2, top + 30), dd, font=SG(28, 800), fill='white', anchor='mm')
        for r in range(5):
            y = top + 75 + r * 140; er = (k == 1 and r == 1) or (k == 3 and r == 3)
            d.rounded_rectangle([x, y, x + cw, y + 125], 14, fill='#E85D75' if er else '#F1E6D6')
            if er:
                d.text((x + cw / 2, y + 30), 'ENSINO', font=SG(20, 800), fill='white', anchor='ma')
                d.text((x + cw / 2, y + 56), 'RELIG.', font=SG(20, 800), fill='white', anchor='ma')
                check(d, x + cw / 2 - 16, y + 84, 30, col='white', w=6)
    pr = pers('aponta', h=900); paste_rgba(im, pr, (W - pr.width - 30, CB - 900))
    foot(im, bg='#3D2C8D', accent='#E85D75', cta_bg='#E85D75', cta_fg='white', subc='#CFC6F5'); out(im, 40)


# 41 roda de crianças
def er41():
    im = vgrad('#FFF8E1', '#FFE0B2'); d = ImageDraw.Draw(im)
    d.text((W // 2, 50), 'Na sala,', font=fnt('shrik', 84), fill='#BF360C', anchor='ma')
    d.text((W // 2, 150), 'todo mundo cabe.', font=fnt('shrik', 84), fill='#4A148C', anchor='ma')
    k = cutout_white(fig(3)); k = k.resize((int(k.width * 640 / k.height), 640), Image.LANCZOS)
    paste_rgba(im, k, ((W - k.width) // 2, 280)); d = ImageDraw.Draw(im)
    mtext(d, W // 2, 950, 'Aulas que ensinam respeito a todas as crenças e a quem não tem religião.', SG(34, 700), '#4A148C', W - 160, 1.2, 'center')
    foot(im, bg='#4A148C', accent='#FF9800', cta_bg='#FF9800', subc='#E1BEE7'); out(im, 41)


# 42 crianças da capa falando
def er42():
    im = new('#2E7D32'); d = ImageDraw.Draw(im)
    cp = capa().crop((0, 360, 1080, 1080)); im.paste(cp, (0, CB + 30 - cp.height))
    d = ImageDraw.Draw(im)
    d.text((W // 2, 40), 'O que a turma acha da aula:', font=fnt('bagel', 58), fill='white', anchor='ma')
    f = SG(30, 800)
    # cabeças em x ~ 150, 380, 690, 940 ; topo das cabeças ~ y (CB+30-720)+380
    top = CB + 30 - 720
    bubble(d, 40, 150, 250, 'Tem história!', f, tail='down', tx=150)
    bubble(d, 300, 260, 260, 'Tem desenho para colorir!', f, tail='down', tx=390)
    bubble(d, 560, 150, 260, 'Aprendi a respeitar!', f, tail='down', tx=690)
    bubble(d, 830, 260, 220, 'Eu amo essa aula!', f, tail='down', tx=930)
    foot(im, bg='#1B4D1F', accent='#FFD60A', cta_bg='#FFD60A', subc='#C8E6C9'); out(im, 42)


# 43 contadora de histórias
def er43():
    im = vgrad('#102A43', '#243B55'); d = ImageDraw.Draw(im)
    random.seed(8)
    for _ in range(120):
        x, y, r = random.randint(0, W), random.randint(0, 520), random.choice([1, 1, 2, 3]); d.ellipse([x - r, y - r, x + r, y + r], fill='#FFF8DC')
    d.text((W // 2, 50), 'Era uma vez…', font=fnt('caveat', 110, '700'), fill='#FFE9A8', anchor='ma')
    d.text((W // 2, 190), 'histórias de muitas tradições', font=fnt('yeseva', 54), fill='white', anchor='ma')
    il = framed(fig(41), 620, border=14, col='#FFE9A8', radius=40)
    shadow_paste(im, il, ((W - il.width) // 2, 290), rad=22, alpha=150)
    d = ImageDraw.Draw(im)
    d.text((W // 2, 1000), 'Moisés · Noé · Sidarta · Rama e Sita · Anansi', font=SG(34, 700), fill='#FFE9A8', anchor='ma')
    foot(im, bg='#0A1A2B', accent='#FFE9A8', cta_bg='#FFE9A8', subc='#B8C7DA'); out(im, 43)


# 44 professora + pilha de 817 páginas
def er44():
    im = new('#FFE66D'); d = ImageDraw.Draw(im)
    d.text((60, 50), '817', font=fnt('abril', 260), fill='#17324D')
    d.text((60, 330), 'páginas que eu', font=fnt('dmserif', 62), fill='#17324D')
    d.text((60, 405), 'não precisei fazer', font=fnt('dmserif', 62), fill='#D7263D')
    cols = ['#26A69A', '#42A5F5', '#AB47BC', '#EF5350', '#FFA000']
    y = CB - 20
    for k in range(5):
        for j in range(8):
            yy = y - (k * 8 + j) * 14
            d.rounded_rectangle([80 + (j % 2) * 6, yy - 12, 520 + (j % 2) * 6, yy], 4, fill='white' if j else cols[k], outline='#17324D', width=2)
        d.text((550, y - k * 112 - 56), '%dº ano' % (k + 1), font=SG(28, 800), fill='#17324D', anchor='lm')
    pr = pers('alivio', h=880); paste_rgba(im, pr, (W - pr.width - 40, CB - 880))
    foot(im, bg='#17324D', accent='#D7263D', cta_bg='#D7263D', cta_fg='white', subc='#BFD3E6'); out(im, 44)


# 45 grupo diverso
def er45():
    im = new('#E3F2FD'); d = ImageDraw.Draw(im)
    d.text((W // 2, 50), 'Respeito se aprende', font=fnt('righteous', 76), fill='#0D47A1', anchor='ma')
    d.text((W // 2, 140), 'desde cedo', font=fnt('righteous', 76), fill='#E65100', anchor='ma')
    k = cutout_white(fig(36)); k = k.resize((int(k.width * 620 / k.height), 620), Image.LANCZOS)
    paste_rgba(im, k, ((W - k.width) // 2, 250)); d = ImageDraw.Draw(im)
    x = 60
    for t, c in [('1º ao 5º ano', '#0D47A1'), ('72 aulas/ano', '#E65100'), ('BNCC', '#2E7D32')]:
        w = tw(d, t, SG(32, 800)) + 60; d.rounded_rectangle([x, 920, x + w, 990], 35, fill=c)
        d.text((x + w / 2, 955), t, font=SG(32, 800), fill='white', anchor='mm'); x += w + 20
    foot(im, bg='#0D47A1', accent='#FFB300', cta_bg='#FFB300', subc='#BBDEFB'); out(im, 45)


if __name__ == '__main__':
    which = sys.argv[1:] or [str(i) for i in range(36, 46)]
    for w in which: globals()['er%02d' % int(w)]()
