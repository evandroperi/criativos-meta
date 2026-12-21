import sys
sys.path.insert(0, '/home/claude/er')
from er import *


def bubble_text(d, x, y, lines, f, fill, lh):
    for l in lines: d.text((x, y), l, font=f, fill=fill); y += lh
    return y


# 21 caixinha de perguntas do Instagram
def er21():
    im = vgrad('#F58529', '#DD2A7B'); d = ImageDraw.Draw(im)
    d.text((W // 2, 70), 'Vocês me perguntaram…', font=fnt('righteous', 64), fill='white', anchor='ma')
    d.rounded_rectangle([110, 190, W - 110, 520], 40, fill='white')
    d.rounded_rectangle([110, 190, W - 110, 290], 40, fill='#1B1035'); d.rectangle([110, 250, W - 110, 290], fill='#1B1035')
    d.text((W // 2, 240), 'Faça uma pergunta', font=SG(36, 700), fill='white', anchor='mm')
    mtext(d, W // 2, 330, 'Tem plano de aula de Ensino Religioso pronto para o ano todo?', SG(46, 700), '#222', W - 300, 1.15, 'center')
    f = SG(44, 700)
    d.text((W // 2, 590), 'TEM SIM! Do 1º ao 5º ano:', font=fnt('bowlby', 50), fill='white', anchor='ma')
    items = ['72 aulas por ano', 'plano + aula + atividade em cada uma', 'as 32 habilidades da BNCC', 'PDF + arquivo editável']
    y = 690
    for t in items:
        d.rounded_rectangle([120, y, W - 120, y + 76], 38, fill=(255, 255, 255, 60) if False else '#FFE3EF')
        check(d, 150, y + 20, 34, col='#DD2A7B', w=8); d.text((205, y + 38), t, font=SG(36, 700), fill='#4A0D2E', anchor='lm'); y += 92
    foot(im, bg='#3A0A2A', accent='#F58529', cta_bg='#F58529', cta_fg='white', subc='#F8C9DD'); out(im, 21)


# 22 app de notas
def er22():
    im = new('#FFFDF5'); d = ImageDraw.Draw(im)
    d.text((60, 40), '‹ Notas', font=SG(36, 600), fill='#E0A800')
    d.text((60, 120), 'Planejamento 2027', font=SG(72, 800), fill='#111')
    d.text((60, 215), 'Ensino Religioso · 1º ao 5º ano', font=SG(36, 500), fill='#888')
    items = ['Plano anual dos 3 trimestres', 'Plano de cada aula', 'Roteiro da aula', 'Folha do aluno para colorir',
             'Habilidades da BNCC', 'Revisão do trimestre', 'Avaliação + bilhete à família', 'Certificado do 5º ano']
    y = 300
    for t in items:
        d.ellipse([60, y, 112, y + 52], fill='#E0A800'); check(d, 72, y + 12, 28, col='white', w=6)
        d.text((140, y + 26), t, font=SG(40, 600), fill='#333', anchor='lm')
        y += 82
    d.text((60, y + 10), 'Tudo feito. Veio tudo pronto. 🙌'.replace(' 🙌', ''), font=fnt('caveat', 60, '700'), fill='#D32F2F')
    foot(im, bg='#2B2410', accent='#E0A800', cta_bg='#E0A800', subc='#E8DDB5'); out(im, 22)


# 23 pesquisa no google
def er23():
    im = new('#FFFFFF'); d = ImageDraw.Draw(im)
    gx = W // 2; fg = fnt('righteous', 110)
    cols = ['#4285F4', '#EA4335', '#FBBC05', '#4285F4', '#34A853', '#EA4335']
    word = 'Busca'; x = gx - tw(d, word, fg) / 2
    for ch, c in zip(word, cols): d.text((x, 60), ch, font=fg, fill=c); x += tw(d, ch, fg)
    d.rounded_rectangle([70, 230, W - 70, 330], 50, fill='white', outline='#DADCE0', width=3)
    d.ellipse([105, 262, 141, 298], outline='#9AA0A6', width=5); d.line([(136, 293), (152, 309)], fill='#9AA0A6', width=6)
    d.text((180, 280), 'plano de aula ensino religioso pronto', font=SG(34, 500), fill='#202124', anchor='lm')
    d.text((70, 370), 'Aproximadamente 1 resultado que resolve tudo', font=SG(28, 400), fill='#70757A')
    d.rounded_rectangle([70, 420, W - 70, CB - 10], 24, outline='#DADCE0', width=3)
    d.text((110, 450), 'atividadesanosiniciais.com.br', font=SG(28, 400), fill='#202124')
    mtext(d, 110, 495, 'Plano, Aula e Atividades — Ensino Religioso 1º ao 5º Ano', SG(42, 700), '#1A0DAB', W - 220, 1.15)
    y = 620
    for t in ['360 aulas, cada uma com plano, roteiro e atividade', '72 aulas por ano · 2 por semana', '32 habilidades BNCC · 817 páginas',
              'PDF + PPTX editável']:
        d.ellipse([110, y + 14, 124, y + 28], fill='#34A853'); d.text((145, y), t, font=SG(34, 500), fill='#4D5156'); y += 58
    cp = framed(capa(), 220, radius=16); paste_rgba(im, cp, (W - 70 - 30 - 220, CB - 10 - 30 - 220))
    foot(im, bg='#202124', accent='#4285F4', cta_bg='#4285F4', cta_fg='white', subc='#BDC1C6'); out(im, 23)


# 24 anatomia de uma aula
def er24():
    im = new('#EAF4FF'); d = ImageDraw.Draw(im)
    d.text((W // 2, 50), 'O que tem em', font=fnt('bowlby', 60), fill='#0D3B66', anchor='ma')
    d.text((W // 2, 125), 'CADA UMA das 360 aulas', font=fnt('bowlby', 60), fill='#F95738', anchor='ma')
    left = [('Objetivo', '#0D3B66'), ('Passo a passo', '#0D3B66'), ('Avaliação', '#0D3B66'),
            ('Recursos', '#0D3B66'), ('Dica', '#0D3B66'), ('Observações', '#0D3B66')]
    d.rounded_rectangle([60, 240, 520, CB - 10], 30, fill='white', outline='#0D3B66', width=5)
    d.text((290, 265), 'PLANO DA AULA', font=SG(36, 800), fill='#0D3B66', anchor='ma')
    y = 340
    for t, c in left:
        d.rounded_rectangle([95, y, 485, y + 74], 18, fill='#D6E9FF'); d.text((125, y + 37), t, font=SG(34, 700), fill=c, anchor='lm'); y += 92
    
    d.rounded_rectangle([560, 240, W - 60, CB - 10], 30, fill='white', outline='#F95738', width=5)
    d.text((790, 265), 'FOLHA DO ALUNO', font=SG(36, 800), fill='#F95738', anchor='ma')
    c = cell(33, 5, 10).resize((360, 360), Image.LANCZOS); im.paste(c, (610, 340)); d = ImageDraw.Draw(im)
    d.ellipse([505, 520, 575, 590], fill='#F95738'); d.text((540, 553), '+', font=fnt('bowlby', 54), fill='white', anchor='mm')
    mtext(d, 790, 730, 'atividade numerada para colorir e registrar', SG(30, 600), '#555', 380, 1.2, 'center')
    foot(im, bg='#0D3B66', accent='#F95738', cta_bg='#F95738', cta_fg='white', subc='#B8D7F5'); out(im, 24)


# 25 calculadora
def er25():
    im = new('#000000'); d = ImageDraw.Draw(im)
    d.text((W - 70, 70), '72 aulas × 5 anos', font=SG(56, 400), fill='#A5A5A5', anchor='ra')
    d.text((W - 70, 150), '360', font=SG(230, 300), fill='white', anchor='ra')
    d.text((W - 70, 420), 'aulas prontas, com plano e atividade', font=SG(36, 500), fill='#FF9F0A', anchor='ra')
    keys = [['AC', '+/−', '%', '÷'], ['7', '8', '9', '×'], ['4', '5', '6', '−'], ['1', '2', '3', '+']]
    s = 190; g = 30; gx = (W - 4 * s - 3 * g) // 2; y = 500
    for r, row in enumerate(keys):
        for c, k in enumerate(row):
            x = gx + c * (s + g); col = '#FF9F0A' if c == 3 else ('#A5A5A5' if r == 0 else '#333333')
            if k == '×': col = '#FFFFFF'
            d.ellipse([x, y, x + s - 10, y + s - 10 - 60], fill=col) if False else d.rounded_rectangle([x, y, x + s, y + 120], 60, fill=col)
            d.text((x + s / 2, y + 60), k, font=SG(56, 500), fill='#FF9F0A' if k == '×' else ('black' if r == 0 else 'white'), anchor='mm')
        y += 140
    foot(im, bg='#1C1C1E', accent='#FF9F0A', cta_bg='#FF9F0A', cta_fg='black', subc='#A5A5A5'); out(im, 25)


# 26 agenda da semana
def er26():
    im = new('#FFF7EC'); d = ImageDraw.Draw(im)
    d.text((60, 50), 'Sua semana com', font=fnt('dmserif', 80), fill='#3D2C8D')
    d.text((60, 140), 'Ensino Religioso resolvido', font=fnt('dmserif', 80), fill='#E85D75')
    days = ['SEG', 'TER', 'QUA', 'QUI', 'SEX']; cw = 178; g = 12; gx = (W - 5 * cw - 4 * g) // 2; top = 290
    for k, dd in enumerate(days):
        x = gx + k * (cw + g)
        d.rounded_rectangle([x, top, x + cw, top + 70], 18, fill='#3D2C8D'); d.text((x + cw / 2, top + 35), dd, font=SG(34, 800), fill='white', anchor='mm')
        for r in range(4):
            y = top + 90 + r * 165; er = (k == 1 and r == 1) or (k == 3 and r == 2)
            d.rounded_rectangle([x, y, x + cw, y + 150], 18, fill='#E85D75' if er else '#F1E6D6')
            if er:
                d.text((x + cw / 2, y + 30), 'ENSINO', font=SG(26, 800), fill='white', anchor='ma')
                d.text((x + cw / 2, y + 62), 'RELIGIOSO', font=SG(26, 800), fill='white', anchor='ma')
                d.rounded_rectangle([x + 22, y + 100, x + cw - 22, y + 136], 18, fill='white')
                d.text((x + cw / 2, y + 118), 'PRONTA ✓'.replace(' ✓', ''), font=SG(24, 800), fill='#E85D75', anchor='mm')
    d.text((W // 2, CB - 40), '2 aulas por semana · 72 no ano · tudo planejado', font=SG(32, 700), fill='#3D2C8D', anchor='mm')
    foot(im, bg='#3D2C8D', accent='#E85D75', cta_bg='#E85D75', cta_fg='white', subc='#CFC6F5'); out(im, 26)


# 27 antes x depois
def er27():
    im = new('#FFFFFF'); d = ImageDraw.Draw(im); mid = CB // 2 + 10
    d.rectangle([0, 0, W, mid], fill='#5B5B6B'); d.rectangle([0, mid, W, CB + 30], fill='#00B37E')
    d.text((60, 50), 'ANTES', font=fnt('bebas', 90), fill='#D0D0D8')
    for i, t in enumerate(['Domingo à noite procurando atividade', 'Plano feito às pressas', 'BNCC? Depois eu vejo']):
        d.text((60, 160 + i * 75), '✗  ' + t if False else '× ' + t, font=SG(40, 600), fill='white')
    d.text((60, mid + 62), 'DEPOIS', font=fnt('bebas', 90), fill='#0B3D2E')
    for i, t in enumerate(['Plano + aula + atividade prontos', '72 aulas do ano organizadas', 'As 32 habilidades BNCC cobertas']):
        y = mid + 172 + i * 75; check(d, 60, y + 4, 36, col='white', w=8); d.text((115, y), t, font=SG(40, 700), fill='white')
    pill(d, W // 2, mid, 'ENSINO RELIGIOSO 1º AO 5º ANO', SG(34, 800), '#FFD60A', '#1B1035', padx=40, h=80)
    foot(im, bg='#0B3D2E', accent='#FFD60A', cta_bg='#FFD60A', subc='#B5EBD5'); out(im, 27)


# 28 notificações na tela de bloqueio
def er28():
    im = vgrad('#1E3C72', '#6A3093'); d = ImageDraw.Draw(im)
    d.text((W // 2, 50), 'segunda-feira', font=SG(40, 500), fill='#E0E0FF', anchor='ma')
    d.text((W // 2, 100), '7:15', font=SG(200, 300), fill='white', anchor='ma')
    nots = [('Ensino Religioso', 'Aula de hoje: plano e roteiro prontos'), ('Ensino Religioso', 'Folha do aluno pronta para imprimir'),
            ('Ensino Religioso', 'Habilidade BNCC já indicada no plano'), ('Ensino Religioso', 'Avaliação do trimestre pronta')]
    y = 400; lg = B.LOGO.copy(); lg.thumbnail((70, 70))
    for a, b in nots:
        card = Image.new('RGBA', (W - 120, 140), (255, 255, 255, 215)); m = Image.new('L', card.size, 0)
        ImageDraw.Draw(m).rounded_rectangle([0, 0, card.width - 1, card.height - 1], 32, fill=255); card.putalpha(m)
        cd = ImageDraw.Draw(card); card.alpha_composite(lg, (25, 35))
        cd.text((120, 30), a, font=SG(32, 800), fill='#111'); cd.text((card.width - 30, 32), 'agora', font=SG(26, 500), fill='#666', anchor='ra')
        cd.text((120, 80), b, font=SG(32, 500), fill='#222')
        paste_rgba(im, card, (60, y)); y += 160
    foot(im, bg='#14183A', accent='#B388FF', cta_bg='#B388FF', subc='#CFC6F5'); out(im, 28)


# 29 grupo de whatsapp
def er29():
    im = new('#ECE5DD'); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W, 130], fill='#075E54'); d.ellipse([40, 25, 120, 105], fill='#FFE082')
    d.text((80, 65), '★', font=SG(44, 700), fill='#075E54', anchor='mm') if False else d.text((80, 65), 'PE', font=SG(36, 800), fill='#075E54', anchor='mm')
    d.text((145, 30), 'Professoras da Escola', font=SG(38, 700), fill='white'); d.text((145, 80), 'Bia, Carla, Dani, você', font=SG(26, 400), fill='#C8E6C9')
    msgs = [('Bia', '#E91E63', 'Gente, quem vai pegar Ensino Religioso esse ano? 😅'), ('Carla', '#3F51B5', 'Eu, e não tenho NADA planejado'),
            (None, None, 'Relaxa, achei um material com as 72 aulas do ano prontas'), (None, None, 'Plano, roteiro e folha do aluno de cada aula. Com BNCC'),
            ('Dani', '#009688', 'Do 1º ao 5º?'), (None, None, 'Sim! E vem editável também'), ('Bia', '#E91E63', 'Manda o link no grupo!!')]
    y = 165; f = SG(34, 500)
    for who, c, t in msgs:
        t = t.replace(' 😅', '')
        lines = wrap(d, t, f, 640); h = len(lines) * 44 + (78 if who else 38)
        w = max([tw(d, l, f) for l in lines] + ([tw(d, who, SG(28, 800))] if who else [])) + 60
        x = 50 if who else W - 50 - w
        d.rounded_rectangle([x, y, x + w, y + h], 22, fill='white' if who else '#DCF8C6')
        yy = y + 18
        if who: d.text((x + 30, yy), who, font=SG(28, 800), fill=c); yy += 40
        for l in lines: d.text((x + 30, yy), l, font=f, fill='#111'); yy += 44
        y += h + 16
    foot(im, bg='#075E54', accent='#25D366', cta_bg='#25D366', cta_fg='white', subc='#C8E6C9'); out(im, 29)


# 30 o que vem em cada ano (escada vertical)
def er30():
    im = new('#FDF6E3'); d = ImageDraw.Draw(im)
    d.text((W // 2, 50), 'Em cada ano você recebe', font=fnt('shrik', 64), fill='#6D2E46', anchor='ma')
    steps = [('Capa + tabela BNCC', '#26A69A'), ('Plano anual dos 3 trimestres', '#42A5F5'), ('72 planos de aula', '#7E57C2'),
             ('72 aulas com folha do aluno', '#EC407A'), ('Textos para o professor', '#FF7043'), ('Revisões e avaliações', '#FFA726'),
             ('Bilhete para a família', '#8D6E63'), ('Certificado (5º ano)', '#26A69A')]
    y = 160; hgt = 98
    for k, (t, c) in enumerate(steps):
        d.rounded_rectangle([60, y, W - 60, y + hgt - 14], 22, fill=c)
        d.ellipse([80, y + 12, 140, y + 72], fill='white'); d.text((110, y + 42), str(k + 1), font=fnt('shrik', 40), fill=c, anchor='mm')
        d.text((170, y + 42), t, font=SG(40, 700), fill='white', anchor='lm'); y += hgt
    foot(im, bg='#6D2E46', accent='#FFA726', cta_bg='#FFA726', subc='#F3D3DC'); out(im, 30)


# 31 pasta de arquivos
def er31():
    im = new('#F3F4F6'); d = ImageDraw.Draw(im)
    d.rounded_rectangle([50, 40, W - 50, CB - 10], 24, fill='white', outline='#D1D5DB', width=3)
    d.rounded_rectangle([50, 40, W - 50, 130], 24, fill='#E5E7EB'); d.rectangle([50, 100, W - 50, 130], fill='#E5E7EB')
    for i, c in enumerate(['#FF5F57', '#FEBC2E', '#28C840']): d.ellipse([85 + i * 40, 72, 109 + i * 40, 96], fill=c)
    d.text((W // 2, 84), 'Ensino Religioso', font=SG(32, 700), fill='#374151', anchor='mm')
    d.text((90, 160), 'Nome', font=SG(26, 700), fill='#6B7280'); d.text((W - 90, 160), 'Páginas', font=SG(26, 700), fill='#6B7280', anchor='ra')
    pages = [169, 163, 163, 161, 161]; y = 210
    for a, n in zip(range(1, 6), pages):
        for ext, col, lab in [('pdf', '#E53935', 'PDF'), ('pptx', '#D2691E', 'PPT')]:
            d.rounded_rectangle([90, y, 150, y + 66], 10, fill=col); d.text((120, y + 33), lab, font=SG(20, 800), fill='white', anchor='mm')
            nm = 'Ensino_Religioso_%dano%s' % (a, '.pdf' if ext == 'pdf' else '_EDITAVEL.pptx')
            d.text((175, y + 33), nm, font=JB(30, 600), fill='#111827', anchor='lm')
            d.text((W - 90, y + 33), str(n), font=SG(30, 600), fill='#6B7280', anchor='rm'); y += 80
    d.line([(90, y + 5), (W - 90, y + 5)], fill='#E5E7EB', width=2)
    d.text((90, y + 25), '10 arquivos', font=SG(30, 700), fill='#374151'); d.text((W - 90, y + 25), '817 páginas', font=SG(30, 800), fill='#111827', anchor='ra')
    foot(im, bg='#111827', accent='#28C840', cta_bg='#28C840', cta_fg='white', subc='#9CA3AF'); out(im, 31)


# 32 fórmula do trimestre
def er32():
    im = new('#0F4C5C'); d = ImageDraw.Draw(im)
    d.text((W // 2, 60), '1 TRIMESTRE =', font=fnt('bowlby', 76), fill='#FFD166', anchor='ma')
    parts = [('Abertura', '#EF476F'), ('24 aulas prontas', '#06D6A0'), ('Revisão', '#118AB2'), ('Avaliação + bilhete', '#FFD166')]
    y = 200
    for k, (t, c) in enumerate(parts):
        d.rounded_rectangle([140, y, W - 140, y + 120], 60, fill=c)
        d.text((W // 2, y + 60), t, font=fnt('bowlby', 52), fill='#0F4C5C', anchor='mm'); y += 120
        if k < 3: d.text((W // 2, y + 12), '+', font=fnt('bowlby', 56), fill='white', anchor='ma'); y += 80
    d.text((W // 2, y + 25), '× 3 trimestres × 5 anos', font=fnt('bowlby', 50), fill='white', anchor='ma')
    foot(im, bg='#082F3A', accent='#FFD166', cta_bg='#FFD166', subc='#A9D6E0'); out(im, 32)


# 33 números do material (painel)
def er33():
    im = new('#FFF0F5'); d = ImageDraw.Draw(im)
    d.text((W // 2, 50), 'O material em números', font=fnt('fraunces', 76, '900'), fill='#5C1A3B', anchor='ma')
    tiles = [('817', 'páginas', '#5C1A3B', 'white'), ('360', 'aulas prontas', '#FF6B9A', 'white'), ('72', 'aulas por ano', '#FFD23F', '#5C1A3B'),
             ('32', 'habilidades BNCC', '#3BCEAC', '#0A3D33'), ('15', 'trimestres', '#7B61FF', 'white'), ('5', 'anos', '#FF8C42', 'white')]
    tw_, th = 465, 270; gx = (W - 2 * tw_ - 30) // 2; gy = 175
    for i, (n, t, bg, fg) in enumerate(tiles):
        r, c = divmod(i, 2); x = gx + c * (tw_ + 30); y = gy + r * (th + 25)
        d.rounded_rectangle([x, y, x + tw_, y + th], 34, fill=bg)
        d.text((x + 40, y + 20), n, font=fnt('fraunces', 150, '900'), fill=fg)
        d.text((x + 42, y + th - 60), t, font=SG(36, 700), fill=fg)
    foot(im, bg='#5C1A3B', accent='#FF6B9A', cta_bg='#FF6B9A', cta_fg='white', subc='#F6C9D8'); out(im, 33)


# 34 bilhete adesivo na impressora (só imprimir)
def er34():
    im = new('#DFF3E4'); d = ImageDraw.Draw(im)
    d.text((W // 2, 60), 'Seu trabalho agora:', font=fnt('marker', 70), fill='#1F4E3D', anchor='ma')
    steps = [('1', 'Abrir o plano da aula', '#2D6A4F'), ('2', 'Imprimir a folha do aluno', '#40916C'), ('3', 'Dar a aula', '#52B788')]
    y = 210
    for n, t, c in steps:
        d.rounded_rectangle([90, y, W - 90, y + 170], 40, fill=c)
        d.ellipse([125, y + 30, 235, y + 140], fill='white'); d.text((180, y + 85), n, font=fnt('marker', 70), fill=c, anchor='mm')
        d.text((270, y + 85), t, font=fitfont(d, t, lambda z: fnt('marker', z), W - 90 - 270 - 30, 54), fill='white', anchor='lm'); y += 200
    d.text((W // 2, y + 20), 'O resto já está feito: 360 aulas, 817 páginas.', font=SG(36, 700), fill='#1F4E3D', anchor='ma')
    foot(im, bg='#1F4E3D', accent='#FFD60A', cta_bg='#FFD60A', subc='#B7E4C7'); out(im, 34)


# 35 rodízio dos anos: 1 ano numa página por cor
def er35():
    im = new('#1B1035'); d = ImageDraw.Draw(im)
    d.text((W // 2, 50), 'Escolha o ano.', font=fnt('abril', 90), fill='white', anchor='ma')
    d.text((W // 2, 160), 'Todos já estão prontos.', font=fnt('abril', 70), fill='#FFD60A', anchor='ma')
    data = [('1º', 169, '#26A69A'), ('2º', 163, '#42A5F5'), ('3º', 163, '#AB47BC'), ('4º', 161, '#EF5350'), ('5º', 161, '#FFA000')]
    y = 290
    for a, n, c in data:
        d.rounded_rectangle([90, y, W - 90, y + 135], 30, fill=c)
        d.text((130, y + 67), a + ' ANO', font=fnt('abril', 66), fill='white', anchor='lm')
        d.text((W - 130, y + 50), '%d páginas' % n, font=SG(36, 800), fill='white', anchor='rm')
        d.text((W - 130, y + 95), '72 aulas · PDF + editável', font=SG(26, 600), fill='white', anchor='rm'); y += 152
    foot(im, bg='#0D0720', accent='#FFD60A', cta_bg='#FFD60A', subc='#D9C6F2'); out(im, 35)


if __name__ == '__main__':
    which = sys.argv[1:] or [str(i) for i in range(21, 36)]
    for w in which: globals()['er%02d' % int(w)]()
