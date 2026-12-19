import sys
from base import *

def c01():
    img = bg_track()
    speed(img, (255, 255, 255, 30), 14, 3)
    logo(img, 40, 36, 190)
    text(img, (52, 120), '263', font('kbi', 340), '#ffffff', shadow='#3a0d05', sh_off=(8, 14), sh_blur=6)
    text(img, (62, 500), 'PÁGINAS DE', font('kbi', 74), '#ffffff', shadow='#3a0d05', sh_blur=6)
    text(img, (58, 572), 'EDUCAÇÃO', font('kbi', 104), '#FFD23F', shadow='#3a0d05', sh_blur=6)
    text(img, (58, 680), 'FÍSICA', font('kbi', 104), '#FFD23F', shadow='#3a0d05', sh_blur=6)
    tag(img, 62, 812, '1º AO 5º ANO', '#14123A', '#ffffff', font('bb', 44))
    ch = char(1, 780); paste(img, ch, (W - ch.width + 10, 330), shadow=True, sh_off=(14, 20), sh_blur=20)
    p1 = framed(page('03', 250), 8); p2 = framed(page('24', 250), 8); p3 = framed(page('51', 250), 8)
    paste(img, rot(p1, 6), (430, 880), shadow=True)
    paste(img, rot(p2, -3), (620, 900), shadow=True)
    paste(img, rot(p3, -8), (810, 880), shadow=True)
    tag(img, 62, 905, '1º–2º ANO: 122 p.', '#ffffff', '#14123A', font('bb', 40))
    tag(img, 62, 985, '3º–5º ANO: 141 p.', '#ffffff', '#14123A', font('bb', 40))
    tag(img, 62, 1065, '+ BÔNUS: 42 p.', '#FFD23F', '#14123A', font('bb', 40))
    cta(img, W // 2, 1235, size=44)
    save(img, 1)

def scoreboard(img, box):
    x0, y0, x1, y1 = box
    rrect(img, box, 34, '#101010', outline='#FF8A00', width=10, shadow=True, sh_blur=30, sh_a=160)
    d = ImageDraw.Draw(img)
    # LED dots texture
    for yy in range(y0 + 20, y1 - 10, 12):
        for xx in range(x0 + 20, x1 - 10, 12):
            d.point((xx, yy), fill=(40, 40, 40, 255))

def c02():
    img = bg_night('#07091F', '#1A1150', '#7B2CFF')
    speed(img, (160, 120, 255, 35), 16, 5)
    logo(img, W - 40, 36, 190, anchor='rt')
    text(img, (60, 70), 'QUEM GANHA', font('kbi', 92), '#ffffff')
    text(img, (60, 165), 'ESSE JOGO?', font('kbi', 92), '#FFD23F')
    box = (50, 300, W - 50, 700)
    scoreboard(img, box)
    d = ImageDraw.Draw(img)
    fl = font('bu', 40)
    d.text((290, 360), 'AULA PRONTA', font=fl, fill=rgba('#FFB020'), anchor='mm')
    d.text((790, 360), 'IMPROVISO', font=fl, fill=rgba('#FFB020'), anchor='mm')
    fd = font('bu', 210)
    for (x, t, c) in ((290, '40', '#FF3B30'), (790, '0', '#FF3B30')):
        lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(lay).text((x, 545), t, font=fd, fill=rgba(c), anchor='mm')
        img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(14)))
        d.text((x, 545), t, font=fd, fill=rgba('#FF5A4E'), anchor='mm')
    d.text((540, 545), 'x', font=font('bu', 90), fill=rgba('#777777'), anchor='mm')
    y = 760
    for ln in ['40 aulas prontas por caderno,', 'de 50 minutos, com diagrama,', 'passo a passo e inclusão.']:
        text(img, (60, y), ln, font('bs', 52), '#ffffff'); y += 62
    tag(img, 60, 975, 'PLANO + AULA + FICHA + GABARITO', '#7B2CFF', '#ffffff', font('bb', 38))
    name_bar(img, 1100, '#ffffff', '#14123A', '#7B2CFF')
    ch = char(3, 600); paste(img, ch, (W - ch.width - 10, 720), shadow=True)
    cta(img, 400, 1220, size=42)
    save(img, 2)

def c03():
    img = bg_court('#1565C0', style='none')
    logo(img, 40, 36, 190)
    text(img, (W - 50, 60), 'QUADRAS COM', font('kbi', 80), '#ffffff', anchor='ra', shadow='#001a40', sh_blur=6)
    text(img, (W - 50, 145), 'MEDIDAS OFICIAIS', font('kbi', 92), '#FFD23F', anchor='ra', shadow='#001a40', sh_blur=6)
    text(img, (W - 50, 262), 'desenhadas e explicadas para a criança entender', font('bs', 40), '#ffffff', anchor='ra')
    z = framed(page_zoom('03', (0.03, 0.05, 0.97, 0.37), 820), 12)
    paste(img, rot(z, -2), (150, 330), shadow=True, sh_blur=30)
    badges = [('FIFA', '#FF3B30'), ('FIVB', '#FF9500'), ('FIBA', '#34C759'), ('IHF', '#AF52DE'), ('BWF', '#00B8D9'), ('ITTF', '#FF2D87')]
    x = 460
    for i, (b, c) in enumerate(badges):
        r = tag(img, x, 790 + (i // 3) * 80, b, c, '#ffffff', font('bu', 38), padx=18, r=14, ang=(-3 if i % 2 else 3))
        x = r[2] + 12 if i != 2 else 460
    text(img, (462, 970), 'Futsal • Vôlei • Basquete', font('bx', 40), '#ffffff')
    text(img, (462, 1018), 'Handebol • Futebol e mais', font('bx', 40), '#ffffff')
    ch = char(2, 470); paste(img, ch, (-20, 640), shadow=True)
    name_bar(img, 1110, '#0B2C5C')
    cta(img, W // 2, 1222, size=42)
    save(img, 3)

def clipboard(img, box, pg):
    x0, y0, x1, y1 = box
    rrect(img, box, 30, '#8B5A2B', shadow=True, sh_blur=30, sh_a=150)
    rrect(img, (x0 + 8, y0 + 8, x1 - 8, y1 - 8), 26, '#A06A35')
    w = x1 - x0 - 70
    p = page(pg, w)
    if p.height > y1 - y0 - 110: p = p.crop((0, 0, p.width, y1 - y0 - 110))
    paste(img, p, (x0 + 35, y0 + 80), shadow=True, sh_blur=8, sh_a=80)
    cx = (x0 + x1) // 2
    rrect(img, (cx - 130, y0 - 30, cx + 130, y0 + 70), 22, '#C9CED6', outline='#8C939D', width=4, shadow=True, sh_blur=10)
    rrect(img, (cx - 60, y0 - 50, cx + 60, y0 + 0), 20, '#AEB5BF', outline='#8C939D', width=4)

def c04():
    img = bg_chalk()
    d = ImageDraw.Draw(img); fx = font('kbold', 64); cc = (255, 255, 255, 70)
    for (x, y, t) in ((700, 470, 'X'), (930, 420, 'O'), (690, 760, 'O'), (40, 1080, 'X'), (980, 1000, 'X')):
        d.text((x, y), t, font=fx, fill=cc)
    d.line([720, 540, 820, 500, 900, 470], fill=cc, width=5, joint='curve'); d.line([900, 470, 870, 462], fill=cc, width=5); d.line([900, 470, 880, 494], fill=cc, width=5)
    logo(img, W - 40, 36, 190, anchor='rt')
    text(img, (56, 60), '40 SEMANAS', font('kbi', 120), '#ffffff')
    text(img, (60, 200), 'JÁ PLANEJADAS', font('kbi', 84), '#9EF01A')
    text(img, (62, 305), 'Do 1º ao 4º bimestre: é só seguir.', font('bs', 46), '#E8F5E9')
    clipboard(img, (60, 420, 640, 1080), '18')
    ch = char(3, 700); paste(img, ch, (W - ch.width + 20, 400), shadow=True)
    tag(img, 660, 1000, '1 AULA + 1 FICHA', '#9EF01A', '#0E3226', font('bb', 42))
    tag(img, 660, 1066, 'POR SEMANA', '#ffffff', '#0E3226', font('bb', 42))
    name_bar(img, 1130, '#0A241B', '#ffffff', '#9EF01A')
    cta(img, W // 2, 1235, size=40, bg='#9EF01A')
    save(img, 4)

def c05():
    img = bg_night('#120326', '#2A0B4F', '#FFB800')
    speed(img, (255, 200, 80, 30), 14, 9)
    logo(img, 40, 36, 190)
    text(img, (W // 2, 120), 'BÔNUS', font('bu', 150), '#FFC93C', anchor='ma', shadow='#000000', sh_blur=12)
    text(img, (W // 2, 290), 'AVALIAÇÃO E REGISTRO', font('kbi', 74), '#ffffff', anchor='ma')
    text(img, (W // 2, 378), '42 páginas para acompanhar cada aluno', font('bs', 44), '#FFE7A8', anchor='ma')
    # podium
    cols = [('2', 120, 300, 250, '52', 'TESTES'), ('1', 390, 300, 330, '51', 'RUBRICAS'), ('3', 660, 300, 200, '56', 'CERTIFICADOS')]
    base_y = 1090
    d = ImageDraw.Draw(img)
    for n, x, w, h, pg, lab in cols:
        top = base_y - h
        p = framed(page(pg, 210), 8)
        paste(img, rot(p, {'1': 0, '2': 4, '3': -4}[n]), (x + (w - 226) // 2, top - p.height + 40), shadow=True)
        rrect(img, (x, top, x + w, base_y), 16, {'1': '#FFC93C', '2': '#D9DEE8', '3': '#E39B5B'}[n], shadow=True)
        d.text((x + w // 2, top + 60), n, font=font('bu', 90), fill=rgba('#2A0B4F'), anchor='mm')
        d.text((x + w // 2, top + 140), lab, font=font('bb', 40 if len(lab) < 10 else 36), fill=rgba('#2A0B4F'), anchor='mm')
    name_bar(img, 1110, '#FFC93C', '#2A0B4F', '#7B2CFF')
    cta(img, W // 2, 1222, size=42, bg='#ffffff')
    save(img, 5)

if __name__ == '__main__':
    for n in (sys.argv[1:] or ['01', '02', '03', '04', '05']):
        globals()['c' + n]()
