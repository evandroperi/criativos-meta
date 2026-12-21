import sys
sys.path.insert(0, '/home/claude/er')
from er import *
from er3 import pers, cutout_white, bubble

PD = '/home/claude/er/pdf/'
def pg(name, w):
    im = Image.open(PD + name + '.jpg').convert('RGB')
    im = im.crop((50, 50, im.width - 50, im.height - 50))
    im = im.resize((w, int(im.height * w / im.width)), Image.LANCZOS)
    b = Image.new('RGB', (im.width + 4, im.height + 4), '#C9C9C9'); b.paste(im, (2, 2)); return b


def tag(d, x, y, text, bg, fg='white', f=None):
    f = f or SG(30, 800); w = tw(d, text, f) + 44
    d.rounded_rectangle([x, y, x + w, y + 58], 29, fill=bg); d.text((x + w / 2, y + 29), text, font=f, fill=fg, anchor='mm'); return w


def head(d, l1, l2, c1, c2, f, y=40, x=None):
    if x is None:
        d.text((W // 2, y), l1, font=f, fill=c1, anchor='ma'); d.text((W // 2, y + int(f.size * 1.05)), l2, font=f, fill=c2, anchor='ma')
    else:
        d.text((x, y), l1, font=f, fill=c1); d.text((x, y + int(f.size * 1.05)), l2, font=f, fill=c2)


# 36 professora aponta para o plano de aula real
def er36():
    im = new('#0E7C7B'); d = ImageDraw.Draw(im)
    head(d, 'Ensino Religioso:', 'o plano de cada aula pronto', '#FFE66D', 'white', fnt('fraunces', 64, '900'))
    p = pg('a3_007', 520); shadow_paste(im, p, (50, 230), rot=-2, rad=16)
    pr = pers('aponta', h=760); paste_rgba(im, pr, (W - pr.width - 10, CB - 760))
    d = ImageDraw.Draw(im)
    tag(d, 620, 240, '72 planos por ano', '#FFE66D', '#0E4E4D')
    foot(im, bg='#064E4D', accent='#FFE66D', cta_bg='#FFE66D', subc='#A8E6E2'); out(im, 36)


# 37 estressada -> plano + atividade prontos
def er37():
    im = new('#1D1A4F'); d = ImageDraw.Draw(im)
    d.text((60, 40), 'Domingo, 22h,', font=fnt('bebas', 92), fill='#FF6B6B')
    d.text((60, 130), 'planejando', font=fnt('bebas', 72), fill='white'); d.text((60, 205), 'Ensino Religioso?', font=fnt('bebas', 72), fill='white')
    pr = pers('estresse', w=400)
    c = Image.new('RGBA', (pr.width + 30, pr.height + 30), (0, 0, 0, 0)); ImageDraw.Draw(c).rounded_rectangle([0, 0, c.width - 1, c.height - 1], 30, fill='white')
    c.alpha_composite(pr, (15, 15)); shadow_paste(im, c, (W - c.width - 50, 40), rot=4, rad=12)
    d = ImageDraw.Draw(im)
    d.text((60, 470), 'Pare. Já está pronto:', font=fnt('caveat', 62, '700'), fill='#FFE66D')
    a = pg('a3_007', 440); b = pg('a3_008', 440)
    shadow_paste(im, a, (60, 560), rot=-3, rad=14); shadow_paste(im, b, (560, 560), rot=3, rad=14)
    d = ImageDraw.Draw(im)
    tag(d, 90, 545, 'PLANO DA AULA', '#7B61FF'); tag(d, 600, 545, 'ATIVIDADE', '#FF6B6B')
    foot(im, bg='#100E2E', accent='#FF6B6B', cta_bg='#FF6B6B', cta_fg='white', subc='#C9C4F2'); out(im, 37)


# 38 aliviada + 5 capas
def er38():
    im = new('#EDE4FF'); d = ImageDraw.Draw(im)
    head(d, 'Ensino Religioso', 'do 1º ao 5º ano. Pronto.', '#3B1F7A', '#E0457B', fnt('dmserif', 70), x=60, y=40)
    xs = [60, 150, 240, 330, 420]
    for k in range(5):
        c = pg('capa_%d' % (k + 1), 320); shadow_paste(im, c, (xs[k], 300 + k * 60), rot=6 - k * 3, rad=12)
    pr = pers('alivio', h=860); paste_rgba(im, pr, (W - pr.width - 40, CB - 860))
    foot(im, bg='#3B1F7A', accent='#FF6B9A', cta_bg='#FF6B9A', cta_fg='white', subc='#D9CCFF'); out(im, 38)


# 39 tirinha corrigida
def er39():
    im = new('#FFF3C4'); d = ImageDraw.Draw(im)
    f = fnt('bowlby', 30)
    def frame(x0, y0, x1, y1, cap, capbg):
        d.rectangle([x0, y0, x1, y1], fill='white', outline='#111', width=8)
        w_ = tw(d, cap, f) + 40; d.rectangle([x0, y0, x0 + w_, y0 + 60], fill=capbg, outline='#111', width=6)
        d.text((x0 + 20, y0 + 30), cap, font=f, fill='#111', anchor='lm')
    # quadro 1
    frame(50, 40, W - 50, 480, '1. DOMINGO À NOITE…', '#FF8A80')
    s = pers('estresse', h=400); paste_rgba(im, s, (W - 70 - s.width, 70)); d = ImageDraw.Draw(im)
    bubble(d, 80, 150, 330, 'E a aula de Ensino Religioso?!', SG(32, 800), tail='none')
    # quadro 2
    frame(50, 510, 525, CB - 10, '2. ACHEI!', '#80D8FF')
    p = pg('a3_007', 200); shadow_paste(im, p, (75, 740), rot=-4, rad=8)
    a = pers('aponta', h=430); paste_rgba(im, a, (515 - a.width, CB - 20 - 430)); d = ImageDraw.Draw(im)
    bubble(d, 75, 590, 230, 'O plano de cada aula!', SG(26, 800), tail='none')
    # quadro 3
    frame(555, 510, W - 50, CB - 10, '3. SEGUNDA:', '#B9F6CA')
    p = pg('a3_008', 200); shadow_paste(im, p, (580, 740), rot=4, rad=8)
    b = pers('alivio', h=430); paste_rgba(im, b, (W - 65 - b.width, CB - 20 - 430)); d = ImageDraw.Draw(im)
    bubble(d, 580, 590, 230, 'Só imprimir e aplicar', SG(26, 800), tail='none')
    foot(im, bg='#111', accent='#FFD60A', cta_bg='#FFD60A'); out(im, 39)


# 40 aponta para página dupla aula + atividade
def er40():
    im = new('#FFF7EC'); d = ImageDraw.Draw(im)
    head(d, '2 aulas por semana.', 'Cada uma assim:', '#3D2C8D', '#E85D75', fnt('abril', 68), x=60, y=40)
    a = pg('a3_024', 330); b = pg('a3_026', 330)
    shadow_paste(im, a, (60, 260), rad=12); shadow_paste(im, b, (410, 260), rad=12)
    d = ImageDraw.Draw(im)
    tag(d, 80, 245, 'PLANO', '#3D2C8D'); tag(d, 430, 245, 'ATIVIDADE', '#E85D75')
    d.text((60, 790), '72 aulas no ano · do 1º ao 5º', font=SG(34, 800), fill='#3D2C8D')
    d.text((60, 840), 'Ensino Religioso com BNCC', font=SG(34, 800), fill='#E85D75')
    pr = pers('aponta', h=800); paste_rgba(im, pr, (W - pr.width + 30, CB - 800))
    foot(im, bg='#3D2C8D', accent='#E85D75', cta_bg='#E85D75', cta_fg='white', subc='#CFC6F5'); out(im, 40)


# 41 crianças + folha do aluno
def er41():
    im = vgrad('#FFF8E1', '#FFE0B2'); d = ImageDraw.Draw(im)
    head(d, 'Ensino Religioso', 'que as crianças amam', '#BF360C', '#4A148C', fnt('shrik', 70))
    p = pg('a3_008', 500); shadow_paste(im, p, (50, 250), rot=-3, rad=14)
    k = cutout_white(fig(3)); k = k.resize((int(k.width * 430 / k.height), 430), Image.LANCZOS)
    paste_rgba(im, k, (W - k.width - 30, 330)); d = ImageDraw.Draw(im)
    mtext(d, 815, 820, 'Folha do aluno em todas as 360 aulas', SG(34, 800), '#4A148C', 420, 1.2, 'center')
    foot(im, bg='#4A148C', accent='#FF9800', cta_bg='#FF9800', subc='#E1BEE7'); out(im, 41)


# 42 o que seus alunos vão fazer: 3 atividades reais
def er42():
    im = new('#2E7D32'); d = ImageDraw.Draw(im)
    head(d, 'Atividades de Ensino Religioso', 'prontas para imprimir', 'white', '#FFE66D', fnt('bagel', 58))
    for name, x, r in [('a3_010', 50, -6), ('a3_027', 380, 0), ('a3_031', 710, 6)]:
        p = pg(name, 300); shadow_paste(im, p, (x + 10, 220 + (0 if r == 0 else 25)), rot=r, rad=12)
    cp = capa().crop((0, 380, 1080, 1080)).resize((760, 493), Image.LANCZOS)
    m = Image.new('L', cp.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, cp.width - 1, cp.height - 1], 30, fill=255)
    cp = cp.convert('RGBA'); cp.putalpha(m)
    # crianças embaixo, sem cobrir as folhas demais
    paste_rgba(im, cp.crop((0, 0, 760, 290)), ((W - 760) // 2, CB - 300))
    foot(im, bg='#1B4D1F', accent='#FFD60A', cta_bg='#FFD60A', subc='#C8E6C9'); out(im, 42)


# 43 5º ano: contadora + certificado
def er43():
    im = vgrad('#102A43', '#243B55'); d = ImageDraw.Draw(im)
    head(d, 'No 5º ano, a turma termina', 'com certificado', 'white', '#FFE9A8', fnt('yeseva', 62))
    c = pg('capa_5', 430); shadow_paste(im, c, (60, 250), rot=-4, rad=16)
    ce = pg('c5-160', 430); shadow_paste(im, ce, (560, 280), rot=4, rad=16)
    d = ImageDraw.Draw(im)
    tag(d, 120, 880, '161 páginas', '#FFE9A8', '#102A43'); tag(d, 620, 900, 'Certificado incluso', '#FF6B9A')
    foot(im, bg='#0A1A2B', accent='#FFE9A8', cta_bg='#FFE9A8', subc='#B8C7DA'); out(im, 43)


# 44 817 páginas com as 5 capas reais
def er44():
    im = new('#FFE66D'); d = ImageDraw.Draw(im)
    d.text((60, 30), '817', font=fnt('abril', 230), fill='#17324D')
    d.text((60, 290), 'páginas de Ensino', font=fnt('dmserif', 56), fill='#17324D')
    d.text((60, 355), 'Religioso que eu não fiz', font=fnt('dmserif', 56), fill='#D7263D')
    pages = [169, 163, 163, 161, 161]
    for k in range(5):
        c = pg('capa_%d' % (k + 1), 190); x = 60 + (k % 3) * 205; y = 460 + (k // 3) * 300
        if k >= 3: x += 100
        shadow_paste(im, c, (x, y), rad=8)
    d = ImageDraw.Draw(im)
    pr = pers('alivio', h=820); paste_rgba(im, pr, (W - pr.width - 30, CB - 820))
    foot(im, bg='#17324D', accent='#D7263D', cta_bg='#D7263D', cta_fg='white', subc='#BFD3E6'); out(im, 44)


# 45 BNCC + plano anual com crianças
def er45():
    im = new('#E3F2FD'); d = ImageDraw.Draw(im)
    head(d, 'Ensino Religioso com', 'BNCC em cada aula', '#0D47A1', '#E65100', fnt('righteous', 66))
    a = pg('a3_002', 380); b = pg('a3_003', 380)
    shadow_paste(im, a, (80, 215), rot=-3, rad=12); shadow_paste(im, b, (620, 215), rot=3, rad=12)
    k = capa_kids = cutout_white(Image.open(PD + 'capa_3.jpg').crop((260, 380, 820, 1060)))
    k = k.resize((int(k.width * 290 / k.height), 290), Image.LANCZOS)
    paste_rgba(im, k, ((W - k.width) // 2, CB - 290)); d = ImageDraw.Draw(im)
    tag(d, 70, 960, '32 habilidades', '#0D47A1'); tag(d, 770, 960, 'Plano anual', '#E65100')
    foot(im, bg='#0D47A1', accent='#FFB300', cta_bg='#FFB300', subc='#BBDEFB'); out(im, 45)


if __name__ == '__main__':
    which = sys.argv[1:] or [str(i) for i in range(36, 46)]
    for w in which: globals()['er%02d' % int(w)]()
