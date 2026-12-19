import sys
from base import *
from g2 import stopwatch, jersey, bubble

def c11():
    """antes x depois (diagonal)"""
    img = Image.new('RGBA', (W, H), rgba('#D9D9D9'))
    right = bg_court('#0E9F6E', style='none')
    m = Image.new('L', (W, H), 0); ImageDraw.Draw(m).polygon([(560, 0), (W, 0), (W, H), (430, H)], fill=255)
    img = Image.composite(right, noise(img, 6, 11), m)
    d = ImageDraw.Draw(img)
    d.line([(560, 0), (430, H)], fill=rgba('#ffffff'), width=14)
    logo(img, W // 2, 30, 180, anchor='ct')
    text(img, (60, 190), 'SEM', font('kbi', 90), '#6B6B6B')
    text(img, (60, 280), 'PLANO', font('kbi', 90), '#6B6B6B')
    text(img, (W - 50, 190), 'COM O', font('kbi', 90), '#ffffff', anchor='ra', shadow='#063d2a', sh_blur=6)
    text(img, (W - 50, 280), 'MATERIAL', font('kbi', 90), '#FFE14D', anchor='ra', shadow='#063d2a', sh_blur=6)
    # left: messy note
    note = Image.new('RGBA', (360, 430), rgba('#FFF6B0')); nd = ImageDraw.Draw(note)
    for i, t in enumerate(['Aula de hoje:', 'bola...?', 'queimada de', 'novo?', '???']):
        nd.text((26, 30 + i * 74), t, font=font('bs', 50), fill=rgba('#7a7a7a'))
    nd.line([20, 120, 330, 120], fill=rgba('#c0392b'), width=6); nd.line([20, 270, 330, 270], fill=rgba('#c0392b'), width=6)
    paste(img, rot(note, 6), (40, 440), shadow=True)
    pg = framed(page('41', 420), 10)
    paste(img, rot(pg, -3), (580, 420), shadow=True, sh_blur=26)
    for i, t in enumerate(['Improviso', 'Aula repetida', 'Sem registro']):
        tag(img, 50, 930 + i * 64, '✗  ' + t if False else 'X  ' + t, '#8A8A8A', '#ffffff', font('bb', 36))
    for i, t in enumerate(['Aula de 50 min', 'Diagrama da quadra', 'Avaliação pronta']):
        tag(img, W - 50, 930 + i * 64, 'OK  ' + t, '#ffffff', '#0E6B4A', font('bb', 36), anchor='r')
    name_bar(img, 1150, '#14123A')
    cta(img, W // 2, 1250, size=38)
    save(img, 11)

def c12():
    """ranking / tabela do campeonato"""
    img = bg_night('#08122B', '#0D2557', '#00B8D9')
    speed(img, (120, 220, 255, 28), 14, 12)
    logo(img, 40, 36, 190)
    text(img, (W - 50, 60), 'TABELA DO', font('kbi', 76), '#ffffff', anchor='ra')
    text(img, (W - 50, 140), 'CAMPEONATO', font('kbi', 96), '#00E0FF', anchor='ra')
    rows = [('80', 'AULAS PRONTAS', '50 min cada'), ('80', 'FICHAS DO ALUNO', 'com gabarito'), ('40', 'SEMANAS', 'planejamento anual'),
            ('27', 'HABILIDADES', 'BNCC c/ descrição'), ('10', 'QUADRAS', 'medidas oficiais'), ('42', 'PÁGINAS BÔNUS', 'avaliação e registro')]
    y = 300; d = ImageDraw.Draw(img)
    rrect(img, (50, y - 10, W - 50, y + 6 * 118 + 10), 26, '#0A1A3F', outline='#1E4C9A', width=4, shadow=True, sh_blur=24, sh_a=140)
    for i, (n, a, b) in enumerate(rows):
        yy = y + i * 118
        if i % 2 == 0: d.rectangle([54, yy, W - 54, yy + 118], fill=rgba('#0F2550'))
        d.ellipse([80, yy + 24, 150, yy + 94], fill=rgba(['#FFD23F', '#D9DEE8', '#E39B5B', '#00B8D9', '#00B8D9', '#00B8D9'][i]))
        d.text((115, yy + 60), f'{i+1}º', font=font('bb', 38), fill=rgba('#0A1A3F'), anchor='mm')
        d.text((180, yy + 38), a, font=font('kbi', 46), fill=rgba('#ffffff'), anchor='lm')
        d.text((182, yy + 86), b, font=font('bm', 34), fill=rgba('#9FC3FF'), anchor='lm')
        d.text((W - 90, yy + 60), n, font=font('bu', 76), fill=rgba('#FFD23F'), anchor='rm')
    ch = char(4, 330); paste(img, ch, (W - ch.width - 10, 1010 - 200), shadow=True) if False else None
    name_bar(img, 1060, '#00B8D9', '#08122B', '#ffffff')
    text(img, (W // 2, 1165), 'PDF + versão editável em PowerPoint', font('bs', 40), '#ffffff', anchor='ma')
    cta(img, W // 2, 1235, size=40)
    save(img, 12)

def c13():
    """editável no PowerPoint"""
    img = diag_bg('#5B2EE5', '#6538F0', 110, 20)
    img = noise(img, 5, 13)
    logo(img, W - 40, 36, 190, anchor='rt')
    text(img, (56, 70), 'PDF PRONTO', font('kbi', 86), '#ffffff')
    text(img, (56, 160), '+ VERSÃO', font('kbi', 86), '#ffffff')
    text(img, (56, 250), '100% EDITÁVEL', font('kbi', 96), '#FFD23F', shadow='#1d0a5c', sh_blur=6)
    # window
    x0, y0, x1, y1 = 60, 420, W - 60, 1090
    rrect(img, (x0, y0, x1, y1), 22, '#F3F3F7', shadow=True, sh_blur=30, sh_a=150)
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([x0, y0, x1, y0 + 64], 22, fill=rgba('#C43E1C'))
    d.rectangle([x0, y0 + 40, x1, y0 + 64], fill=rgba('#C43E1C'))
    for i, c in enumerate(('#FF5F57', '#FEBC2E', '#28C840')):
        d.ellipse([x0 + 24 + i * 34, y0 + 22, x0 + 46 + i * 34, y0 + 44], fill=rgba(c))
    d.text((x0 + 150, y0 + 33), 'Educacao_Fisica_EDITAVEL.pptx', font=font('bs', 32), fill=rgba('#ffffff'), anchor='lm')
    # thumbnails left
    for i, pg in enumerate(['24', '28', '41']):
        t = framed(page(pg, 140), 3, '#C43E1C' if i == 0 else '#dddddd', 6)
        img.alpha_composite(t, (x0 + 24, y0 + 90 + i * 200))
    p = page('24', 400)
    paste(img, p, (x0 + 230, y0 + 90), shadow=True, sh_blur=10, sh_a=70)
    # text box being edited
    bx = (x0 + 250, y0 + 140, x0 + 640, y0 + 210)
    d.rectangle(bx, outline=rgba('#2B7CFF'), width=4)
    for (px, py) in ((bx[0], bx[1]), (bx[2], bx[1]), (bx[0], bx[3]), (bx[2], bx[3])):
        d.rectangle([px - 7, py - 7, px + 7, py + 7], fill=rgba('#ffffff'), outline=rgba('#2B7CFF'), width=3)
    tag(img, x0 + 650, y0 + 120, 'Edite o texto', '#2B7CFF', '#ffffff', font('bb', 36))
    tag(img, x0 + 650, y0 + 200, 'Troque nomes', '#14123A', '#ffffff', font('bb', 36))
    tag(img, x0 + 650, y0 + 280, 'Adapte à turma', '#FFD23F', '#14123A', font('bb', 36))
    ch = char(1, 360); paste(img, ch, (W - ch.width - 20, 790), shadow=True)
    name_bar(img, 1150, '#14123A')
    cta(img, W // 2, 1250, size=38)
    save(img, 13)

def c14():
    """grade 3x3 por dentro"""
    img = bg_court('#14123A', line='#3A3580', style='key')
    logo(img, 40, 36, 190)
    text(img, (W - 50, 60), 'OLHA POR', font('kbi', 84), '#ffffff', anchor='ra')
    text(img, (W - 50, 150), 'DENTRO', font('kbi', 110), '#FF4D8D', anchor='ra')
    pgs = ['03', '07', '19', '24', '28', '40', '41', '52', '56']
    cw = 290; chh = int(cw * 1.4); x0 = (W - (cw * 3 + 30 * 2)) // 2; y0 = 300
    for i, pg in enumerate(pgs):
        p = framed(page(pg, cw - 12), 6)
        p = p.crop((0, 0, p.width, min(p.height, chh - 150)))
        x = x0 + (i % 3) * (cw + 30); y = y0 + (i // 3) * (chh - 150 + 26)
        paste(img, rot(p, [-3, 2, -2, 3, -1, 2, -3, 1, 3][i]), (x, y), shadow=True, sh_blur=12, sh_a=120)
    tag(img, W // 2, 1060, '263 PÁGINAS + 42 DE BÔNUS', '#FF4D8D', '#ffffff', font('bb', 44), anchor='c')
    name_bar(img, 1150, '#FF4D8D', '#ffffff', '#14123A')
    cta(img, W // 2, 1250, size=38)
    save(img, 14)

def c15():
    """certificados"""
    img = radial(W, H, W * 0.5, H * 0.35, 900, '#FFE27A', '#F2A900')
    img = noise(img, 5, 15)
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for a in range(0, 360, 15):
        r = math.radians(a)
        d.polygon([(W / 2, H * 0.48), (W / 2 + 1400 * math.cos(r), H * 0.48 + 1400 * math.sin(r)), (W / 2 + 1400 * math.cos(r + 0.13), H * 0.48 + 1400 * math.sin(r + 0.13))], fill=(255, 255, 255, 40))
    img.alpha_composite(lay)
    logo(img, 40, 36, 190)
    text(img, (W - 50, 60), 'BÔNUS', font('bu', 70), '#7A1F00', anchor='ra')
    text(img, (W // 2, 170), '4 CERTIFICADOS', font('kbi', 104), '#ffffff', anchor='ma', shadow='#7a3d00', sh_blur=6)
    text(img, (W // 2, 292), 'para entregar no fim do ano', font('bx', 52), '#5A1A00', anchor='ma')
    p = framed(page('56', 470), 12)
    paste(img, rot(p, -4), (300, 380), shadow=True, sh_blur=30)
    ch = char(2, 470); paste(img, ch, (-30, 610), shadow=True)
    ch = char(1, 470); paste(img, ch, (W - ch.width + 40, 560), shadow=True)
    tag(img, W // 2, 1050, 'DENTRO DO BÔNUS AVALIAÇÃO E REGISTRO', '#7A1F00', '#ffffff', font('bb', 36), anchor='c')
    name_bar(img, 1150, '#14123A')
    cta(img, W // 2, 1250, size=38, bg='#ffffff')
    save(img, 15)

def c16():
    """testes diagnósticos"""
    img = bg_court('#00897B', style='none')
    speed(img, (255, 255, 255, 30), 12, 16)
    logo(img, W - 40, 36, 190, anchor='rt')
    text(img, (56, 60), '6 TESTES', font('kbi', 116), '#ffffff', shadow='#00332e', sh_blur=6)
    text(img, (56, 190), 'DIAGNÓSTICOS', font('kbi', 82), '#FFE14D', shadow='#00332e', sh_blur=6)
    text(img, (60, 296), 'para saber em que nível cada aluno está', font('bs', 44), '#ffffff')
    p = framed(page('52', 500), 12)
    paste(img, rot(p, 3), (60, 380), shadow=True, sh_blur=28)
    items = ['Equilíbrio', 'Salto em distância', 'Arremesso', 'Corrida de 20 m', 'Saltos na corda', 'Condução']
    y = 400
    for i, t in enumerate(items):
        tag(img, 620, y, f'{i+1}. {t}', '#ffffff', '#00695C', font('bb', 38)); y += 74
    ch = char(2, 330); paste(img, ch, (W - ch.width - 30, 820), shadow=True)
    name_bar(img, 1150, '#004D40', '#ffffff', '#FFE14D')
    cta(img, W // 2, 1250, size=38)
    save(img, 16)

def c17():
    """professora fala"""
    img = radial(W, H, W * 0.3, H * 0.75, 1100, '#FFF3B0', '#FFC93C')
    img = noise(img, 5, 17)
    halftone(img, (0, 0, W, H), (255, 255, 255, 70), 30, 9, 'x')
    logo(img, 40, 36, 190)
    bubble(img, (70, 190, W - 70, 600), ['Prof., você não', 'precisa inventar', 'aula toda semana.'], font('kbi', 82), '#ffffff', '#14123A', tail=[(560, 590), (720, 590), (700, 720)], colors={2: '#E8202A'})
    ch = char(3, 640); paste(img, ch, (W - ch.width - 40, 520), shadow=True)
    y = 680
    for t in ['O ano inteiro', 'já está planejado:', 'aula, ficha e', 'gabarito prontos.']:
        text(img, (70, y), t, font('kbi', 58), '#14123A'); y += 72
    tag(img, 70, 990, '40 SEMANAS • 1º AO 5º ANO', '#14123A', '#ffffff', font('bb', 40))
    name_bar(img, 1150, '#14123A')
    cta(img, W // 2, 1250, size=38, bg='#ffffff')
    save(img, 17)

def ticket(img, box):
    x0, y0, x1, y1 = box
    lay = Image.new('RGBA', (x1 - x0, y1 - y0), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    w, h = lay.size
    d.rounded_rectangle([0, 0, w - 1, h - 1], 30, fill=rgba('#FFFDF5'))
    sx = int(w * 0.72)
    for cy in (0, h):
        d.ellipse([sx - 34, cy - 34, sx + 34, cy + 34], fill=(0, 0, 0, 0))
    for yy in range(40, h - 40, 26):
        d.line([sx, yy, sx, yy + 12], fill=rgba('#B8B0A0'), width=4)
    d.rectangle([0, 0, sx, 80], fill=rgba('#E8202A'))
    d.rounded_rectangle([0, 0, 60, 80], 30, fill=rgba('#E8202A'))
    paste(img, lay, (x0, y0), shadow=True, sh_blur=26, sh_a=150)
    return sx

def c18():
    """ingresso"""
    img = bg_night('#0B0B1E', '#1C1440', '#FF3D7F')
    d = ImageDraw.Draw(img)
    for cx in (140, 540, 940):
        lay = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(lay).polygon([(cx - 30, 0), (cx + 30, 0), (cx + 260, 700), (cx - 260, 700)], fill=(255, 255, 255, 26))
        img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(20)))
    logo(img, 40, 36, 190)
    text(img, (W - 50, 70), 'SEU INGRESSO', font('kbi', 80), '#ffffff', anchor='ra')
    text(img, (W - 50, 160), 'PARA O ANO TODO', font('kbi', 70), '#FF7AA8', anchor='ra')
    box = (60, 300, W - 60, 880)
    sx = ticket(img, box)
    d = ImageDraw.Draw(img)
    x0, y0 = box[0], box[1]
    d.text((x0 + 40, y0 + 40), 'ADMITE: PROFESSOR(A)', font=font('bu', 34), fill=rgba('#ffffff'), anchor='lm')
    d.text((x0 + 40, y0 + 140), 'EDUCAÇÃO', font=font('kbi', 80), fill=rgba('#14123A'), anchor='lm')
    d.text((x0 + 40, y0 + 230), 'FÍSICA', font=font('kbi', 80), fill=rgba('#14123A'), anchor='lm')
    d.text((x0 + 40, y0 + 320), '1º AO 5º ANO', font=font('kbi', 60), fill=rgba('#E8202A'), anchor='lm')
    rows = [('SETOR', '80 AULAS PRONTAS'), ('FILA', '80 FICHAS + GABARITO'), ('ASSENTO', 'BNCC + QUADRAS')]
    yy = y0 + 400
    for a, b in rows:
        d.text((x0 + 40, yy), a, font=font('bm', 30), fill=rgba('#8A8270'), anchor='lm')
        d.text((x0 + 190, yy), b, font=font('bx', 38), fill=rgba('#14123A'), anchor='lm'); yy += 52
    cx = x0 + sx + (box[2] - box[0] - sx) // 2
    d.text((cx, y0 + 150), 'BÔNUS', font=font('bu', 40), fill=rgba('#E8202A'), anchor='mm')
    for i, t in enumerate(['AVALIAÇÃO', 'E REGISTRO', '42 PÁG.']):
        d.text((cx, y0 + 220 + i * 50), t, font=font('bb', 36), fill=rgba('#14123A'), anchor='mm')
    for i in range(22):
        bw = [3, 6, 2, 5][i % 4]
        d.rectangle([cx - 100 + i * 9, y0 + 430, cx - 100 + i * 9 + bw, y0 + 530], fill=rgba('#14123A'))
    ch = char(4, 360); paste(img, ch, (W - ch.width - 30, 820), shadow=True)
    p = framed(page('19', 230), 8); paste(img, rot(p, 6), (70, 880), shadow=True)
    p = framed(page('41', 230), 8); paste(img, rot(p, -4), (330, 900), shadow=True)
    name_bar(img, 1150, '#FF3D7F', '#ffffff', '#14123A')
    cta(img, W // 2, 1250, size=38)
    save(img, 18)

def c19():
    """placar das turmas no ginásio"""
    img = bg_wood(21)
    logo(img, W // 2, 30, 180, anchor='ct')
    text(img, (W // 2, 170), 'DOIS CADERNOS,', font('kbi', 80), '#14123A', anchor='ma')
    text(img, (W // 2, 258), 'UM ANO INTEIRO', font('kbi', 88), '#D7263D', anchor='ma')
    from g1 import scoreboard
    box = (50, 380, W - 50, 760)
    scoreboard(img, box)
    d = ImageDraw.Draw(img)
    d.text((290, 440), '1º E 2º ANO', font=font('bu', 40), fill=rgba('#FFB020'), anchor='mm')
    d.text((790, 440), '3º AO 5º ANO', font=font('bu', 40), fill=rgba('#FFB020'), anchor='mm')
    for x, t in ((290, '122'), (790, '141')):
        lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(lay).text((x, 590), t, font=font('bu', 170), fill=rgba('#00E676'), anchor='mm')
        img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(14)))
        d.text((x, 590), t, font=font('bu', 170), fill=rgba('#6CFFAA'), anchor='mm')
    d.text((540, 700), 'PÁGINAS', font=font('bu', 34), fill=rgba('#9a9a9a'), anchor='mm')
    ch = char(1, 420); paste(img, ch, (20, 730), shadow=True)
    ch = char(2, 400); paste(img, ch, (W - ch.width - 10, 750), shadow=True)
    tag(img, W // 2, 820, 'EF12EF01–12', '#14123A', '#ffffff', font('bu', 30), anchor='c', r=12)
    tag(img, W // 2, 890, 'EF35EF01–15', '#14123A', '#ffffff', font('bu', 30), anchor='c', r=12)
    tag(img, W // 2, 960, 'BNCC COMPLETA', '#D7263D', '#ffffff', font('bb', 40), anchor='c')
    name_bar(img, 1150, '#14123A')
    cta(img, W // 2, 1250, size=38)
    save(img, 19)

def c20():
    """atletismo / chegada: tudo pronto"""
    img = bg_track(33)
    speed(img, (255, 255, 255, 35), 16, 20)
    d = ImageDraw.Draw(img)
    # checkered finish band
    for i in range(0, W, 40):
        for j in range(2):
            if (i // 40 + j) % 2 == 0: d.rectangle([i, 1060 + j * 40, i + 40, 1100 + j * 40], fill=rgba('#ffffff'))
            else: d.rectangle([i, 1060 + j * 40, i + 40, 1100 + j * 40], fill=rgba('#14123A'))
    logo(img, 40, 36, 190)
    text(img, (W - 50, 60), 'DA LARGADA', font('kbi', 86), '#ffffff', anchor='ra', shadow='#3a0d05', sh_blur=6)
    text(img, (W - 50, 155), 'À CHEGADA', font('kbi', 86), '#FFD23F', anchor='ra', shadow='#3a0d05', sh_blur=6)
    text(img, (W - 50, 262), 'o ano letivo de Ed. Física completo', font('bs', 44), '#ffffff', anchor='ra', shadow='#3a0d05', sh_blur=4)
    steps = [('PLANEJAMENTO', '18'), ('AULA PRONTA', '41'), ('FICHA', '45'), ('AVALIAÇÃO', '53')]
    for i, (lab, pg) in enumerate(steps):
        x = 50 + i * 250; y = 380 + (i % 2) * 60
        p = framed(page(pg, 220), 8)
        paste(img, rot(p, [-4, 3, -3, 4][i]), (x, y), shadow=True)
        tag(img, x + 120, y + p.height + 20, f'{i+1}. {lab}', '#14123A', '#ffffff', font('bb', 32), anchor='c')
    ch = char(4, 280); paste(img, ch, (W // 2 - ch.width // 2, 850), shadow=True)
    name_bar(img, 1160, '#14123A')
    cta(img, W // 2, 1258, size=38)
    save(img, 20)

if __name__ == '__main__':
    for n in (sys.argv[1:] or [f'{i}' for i in range(11, 21)]):
        globals()['c' + n]()
