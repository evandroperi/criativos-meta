import sys
from base import *

def stopwatch(img, cx, cy, r, txt):
    d = ImageDraw.Draw(img)
    rrect(img, (cx - 40, cy - r - 70, cx + 40, cy - r + 10), 14, '#2B2B2B')
    rrect(img, (cx - 70, cy - r - 95, cx + 70, cy - r - 55), 18, '#3A3A3A')
    lay = Image.new('RGBA', img.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).ellipse([cx - r, cy - r + 24, cx + r, cy + r + 24], fill=(0, 0, 0, 120))
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(24)))
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=rgba('#2B2B2B'))
    d.ellipse([cx - r + 26, cy - r + 26, cx + r - 26, cy + r - 26], fill=rgba('#ffffff'))
    for i in range(60):
        a = math.radians(i * 6 - 90); L = 30 if i % 5 == 0 else 14
        ri = r - 40
        d.line([cx + ri * math.cos(a), cy + ri * math.sin(a), cx + (ri - L) * math.cos(a), cy + (ri - L) * math.sin(a)], fill=rgba('#2B2B2B'), width=5 if i % 5 == 0 else 2)
    # red arc of 50 min
    d.pieslice([cx - r + 70, cy - r + 70, cx + r - 70, cy + r - 70], -90, -90 + 300, fill=rgba('#FF5A1F', 70))
    d.text((cx, cy - 10), txt, font=font('bu', int(r * 0.48)), fill=rgba('#14123A'), anchor='mm')
    d.text((cx, cy + r * 0.36), 'MINUTOS', font=font('bb', int(r * 0.2)), fill=rgba('#FF5A1F'), anchor='mm')

def c06():
    img = diag_bg('#FF7A00', '#FF8F1F', 120, 24)
    img = noise(img, 6, 6)
    logo(img, 40, 36, 190)
    text(img, (W - 50, 60), 'AULA PRONTA', font('kbi', 96), '#ffffff', anchor='ra', shadow='#7a2a00', sh_blur=6)
    text(img, (W - 50, 168), 'DO APITO AO FIM', font('kbi', 70), '#14123A', anchor='ra')
    stopwatch(img, 300, 560, 230, '50')
    z = framed(page('24', 420), 10)
    paste(img, rot(z, -4), (560, 300), shadow=True, sh_blur=26)
    lines = [('Aquecimento', '#14123A'), ('Explicação', '#14123A'), ('Atividade principal', '#14123A'), ('Volta à calma', '#14123A'), ('Avaliação rápida', '#14123A')]
    y = 840
    for i, (t, c) in enumerate(lines):
        rrect(img, (60, y, 520, y + 52), 26, '#ffffff', shadow=True, sh_off=(0, 4), sh_blur=6, sh_a=60)
        ImageDraw.Draw(img).text((90, y + 26), f'{i+1}', font=font('bu', 30), fill=rgba('#FF5A1F'), anchor='lm')
        ImageDraw.Draw(img).text((135, y + 27), t, font=font('bx', 36), fill=rgba(c), anchor='lm')
        y += 60
    ch = char(4, 470); paste(img, ch, (W - ch.width - 20, 690), shadow=True)
    name_bar(img, 1150, '#14123A')
    cta(img, W // 2, 1250, size=38, bg='#ffffff')
    save(img, 6)

def c07():
    img = bg_wood()
    logo(img, 40, 36, 190)
    text(img, (W - 50, 56), 'TUDO O QUE VEM', font('kbi', 80), '#14123A', anchor='ra')
    text(img, (W - 50, 142), 'NO MATERIAL', font('kbi', 80), '#D7263D', anchor='ra')
    rrect(img, (50, 280, 760, 1110), 30, '#ffffff', shadow=True, sh_blur=30, sh_a=130)
    ImageDraw.Draw(img).rectangle([50, 280, 760, 300], fill=rgba('#D7263D'))
    items = ['Planejamento anual de 40 semanas', '80 aulas prontas e ilustradas', '80 fichas com gabarito', 'Códigos e habilidades da BNCC',
             'Quadras com medidas oficiais', 'Brincadeiras, danças e lutas', '1º e 2º ano em letra bastão', 'PDF + versão 100% editável']
    y = 330; d = ImageDraw.Draw(img)
    for it in items:
        d.rounded_rectangle([85, y, 135, y + 50], 12, fill=rgba('#2FBF71'))
        d.line([97, y + 26, 108, y + 38, 125, y + 14], fill=rgba('#ffffff'), width=7, joint='curve')
        d.text((155, y + 25), it, font=font('bx', 42), fill=rgba('#14123A'), anchor='lm')
        y += 96
    ch = char(3, 760); paste(img, ch, (W - ch.width + 40, 400), shadow=True)
    tag(img, 470, 1075, '+ BÔNUS AVALIAÇÃO', '#FFD23F', '#14123A', font('bb', 40), ang=-3)
    name_bar(img, 1150, '#14123A')
    cta(img, W // 2, 1250, size=38)
    save(img, 7)

def jersey(img, cx, cy, w, color, num, label):
    lay = Image.new('RGBA', (w + 40, int(w * 1.1) + 40), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    o = 20; s = w
    pts = [(o + s * .28, o), (o + s * .40, o + s * .06), (o + s * .60, o + s * .06), (o + s * .72, o), (o + s, o + s * .18), (o + s * .88, o + s * .42),
           (o + s * .78, o + s * .36), (o + s * .78, o + s * 1.05), (o + s * .22, o + s * 1.05), (o + s * .22, o + s * .36), (o + s * .12, o + s * .42), (o, o + s * .18)]
    d.polygon(pts, fill=rgba(color))
    d.line(pts + [pts[0]], fill=rgba('#ffffff'), width=6)
    d.text((o + s * .5, o + s * .26), label, font=font('bb', int(s * .1)), fill=rgba('#ffffff'), anchor='mm')
    d.text((o + s * .5, o + s * .66), num, font=font('kbi', int(s * .5)), fill=rgba('#ffffff'), anchor='mm', stroke_width=4, stroke_fill=rgba('#14123A'))
    paste(img, lay, (cx - lay.width // 2, cy - lay.height // 2), shadow=True, sh_blur=20)

def c08():
    img = bg_night('#0A1A12', '#0F3B26', '#21D07A')
    speed(img, (120, 255, 180, 26), 14, 4)
    logo(img, W - 40, 36, 190, anchor='rt')
    text(img, (56, 60), 'HABILIDADES', font('kbi', 92), '#ffffff')
    text(img, (56, 160), 'DA BNCC', font('kbi', 92), '#21D07A')
    jersey(img, 300, 560, 420, '#21A35A', '27', 'HABILIDADES')
    text(img, (580, 380), 'Cada aula traz', font('bs', 46), '#ffffff')
    text(img, (580, 430), 'o CÓDIGO e a', font('bx', 52), '#21D07A')
    text(img, (580, 488), 'DESCRIÇÃO', font('bx', 52), '#21D07A')
    text(img, (580, 546), 'completa.', font('bs', 46), '#ffffff')
    tag(img, 580, 630, 'EF12EF01 a EF12EF12', '#ffffff', '#0F3B26', font('bu', 30), r=12)
    tag(img, 580, 700, 'EF35EF01 a EF35EF15', '#ffffff', '#0F3B26', font('bu', 30), r=12)
    z = framed(page_zoom('34', (0.0, 0.0, 1.0, 0.42), 620), 10)
    paste(img, rot(z, 3), (380, 790), shadow=True)
    ch = char(2, 440); paste(img, ch, (20, 830), shadow=True)
    name_bar(img, 1150, '#21D07A', '#0A1A12', '#ffffff')
    cta(img, W // 2, 1250, size=38)
    save(img, 8)

def bubble(img, box, txt_lines, fnt, fill='#ffffff', fg='#14123A', tail=None, colors=None):
    x0, y0, x1, y1 = box
    rrect(img, box, 40, fill, shadow=True, sh_blur=18, sh_a=90)
    d = ImageDraw.Draw(img)
    if tail: d.polygon(tail, fill=rgba(fill))
    y = y0 + 30
    for i, t in enumerate(txt_lines):
        d.text(((x0 + x1) // 2, y), t, font=fnt, fill=rgba((colors or {}).get(i, fg)), anchor='ma'); y += int(fnt.size * 1.12)

def c09():
    img = bg_grass()
    logo(img, 40, 36, 190)
    text(img, (W - 50, 56), '1º E 2º ANO EM', font('kbi', 76), '#ffffff', anchor='ra', shadow='#0b3d17', sh_blur=6)
    text(img, (W - 50, 140), 'LETRA BASTÃO', font('kbi', 112), '#FFE14D', anchor='ra', shadow='#0b3d17', sh_blur=6)
    text(img, (W - 50, 272), 'Fichas que a criança consegue ler sozinha', font('bs', 42), '#ffffff', anchor='ra')
    z = framed(page('28', 520), 12)
    paste(img, rot(z, -4), (60, 360), shadow=True, sh_blur=30)
    ch = char(4, 560); paste(img, ch, (W - ch.width + 10, 420), shadow=True)
    tag(img, 640, 960, 'COM GABARITO', '#14123A', '#ffffff', font('bb', 40))
    tag(img, 640, 1040, '+ CADERNO 3º AO 5º', '#FFE14D', '#14123A', font('bb', 40))
    name_bar(img, 1150, '#0F4A21', '#ffffff', '#FFE14D')
    cta(img, W // 2, 1250, size=38)
    save(img, 9)

def c10():
    img = diag_bg('#E8202A', '#D81B24', 90, -30)
    img = noise(img, 6, 10)
    halftone(img, (0, 0, W, 140), (255, 255, 255, 45), 28, 9, 'y')
    logo(img, 40, 30, 180)
    text(img, (56, 150), 'PROF., EDUCAÇÃO FÍSICA', font('kbi', 70), '#ffffff', shadow='#5a0006', sh_blur=6)
    text(img, (56, 228), 'NÃO É SÓ', font('kbi', 70), '#ffffff', shadow='#5a0006', sh_blur=6)
    text(img, (56, 300), '"ROLA A BOLA"', font('kbi', 110), '#FFE14D', shadow='#5a0006', sh_blur=6)
    cats = [('BRINCADEIRAS', '19'), ('GINÁSTICA', '22'), ('DANÇAS', '38'), ('LUTAS', '39'), ('ATLETISMO', '15'), ('ESPORTES', '07')]
    x0, y0, cw, chh = 56, 460, 310, 260
    for i, (lab, pg) in enumerate(cats):
        x = x0 + (i % 3) * (cw + 20); y = y0 + (i // 3) * (chh + 20)
        rrect(img, (x, y, x + cw, y + chh), 22, '#ffffff', shadow=True, sh_blur=14, sh_a=100)
        z = page_zoom(pg, (0.05, 0.08, 0.95, 0.50), cw - 20)
        z = z.crop((0, 0, z.width, chh - 78))
        img.alpha_composite(z, (x + 10, y + 10))
        ImageDraw.Draw(img).text((x + cw // 2, y + chh - 36), lab, font=font('bb', 40), fill=rgba('#D81B24'), anchor='mm')
    text(img, (56, 1020), 'Brincadeiras indígenas e africanas, capoeira,', font('bs', 40), '#ffffff')
    text(img, (56, 1066), 'danças populares e muito mais — tudo ilustrado.', font('bs', 40), '#ffffff')
    name_bar(img, 1150, '#14123A')
    cta(img, W // 2, 1250, size=38)
    save(img, 10)

if __name__ == '__main__':
    for n in (sys.argv[1:] or ['06', '07', '08', '09', '10']):
        globals()['c' + n]()
