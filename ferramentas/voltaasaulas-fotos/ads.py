from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageFilter
F = '/home/claude/fonts/'; U = '/mnt/user-data/uploads/'
W, H = 1080, 1350
PUR = (157, 0, 255); YEL = (255, 214, 60); PINK = (232, 60, 130); DARK = (40, 16, 70); GRN = (30, 150, 90)
def LIL(s): return ImageFont.truetype(F + 'LilitaOne-Regular.ttf', s)
def NUN(s, w=900):
    f = ImageFont.truetype(F + 'Nunito.ttf', s); f.set_variation_by_axes([w]); return f
logo = Image.open('/home/claude/brand/logo.png').convert('RGBA'); logo.thumbnail((170, 86))
def photo(fn): return ImageOps.exif_transpose(Image.open(U + fn)).convert('RGB')
def cover(im, w, h, fy=0.5):
    s = max(w / im.width, h / im.height); im = im.resize((round(im.width * s) + 1, round(im.height * s) + 1), Image.LANCZOS)
    x = (im.width - w) // 2; y = int((im.height - h) * fy); return im.crop((x, y, x + w, y + h))
def badge(im, pos='tr'):
    d = ImageDraw.Draw(im); pw, ph = logo.width + 26, logo.height + 18
    x = W - pw - 26 if pos[1] == 'r' else 26; y = 26 if pos[0] == 't' else H - ph - 26
    d.rounded_rectangle([x, y, x + pw, y + ph], radius=20, fill='white'); im.paste(logo, (x + 13, y + 9), logo)
def pill(d, cx, y, t, f, bg, fg, padx=34):
    w = d.textlength(t, font=f) + 2 * padx; h = int(f.size * 1.6)
    d.rounded_rectangle([cx - w / 2, y, cx + w / 2, y + h], radius=h // 2, fill=bg)
    d.text((cx, y + h / 2 + 2), t, font=f, fill=fg, anchor='mm'); return y + h
def shadow_paste(im, p, xy, ang=0, b=14):
    fr = Image.new('RGB', (p.width + 2 * b, p.height + 2 * b), 'white'); fr.paste(p, (b, b))
    pad = 40; L = Image.new('RGBA', (fr.width + 2 * pad, fr.height + 2 * pad), (0, 0, 0, 0))
    sh = Image.new('RGBA', L.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).rectangle([pad + 6, pad + 14, pad + fr.width + 6, pad + fr.height + 14], fill=(0, 0, 0, 120))
    L.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14))); L.paste(fr, (pad, pad))
    if ang: L = L.rotate(ang, expand=True, resample=Image.BICUBIC)
    im.paste(L, (xy[0] - L.width // 2, xy[1] - L.height // 2), L)

def a1():  # 9 folhas = 1 mural
    im = Image.new('RGB', (W, H), YEL); d = ImageDraw.Draw(im)
    d.text((W / 2, 200), '9 FOLHAS A4', font=LIL(130), fill=PUR, anchor='mm')
    d.text((W / 2, 300), '= 1 MURAL GIGANTE', font=LIL(92), fill=DARK, anchor='mm')
    p = cover(photo('45985bf9-image.jpg'), 760, 800, 0.05)
    shadow_paste(im, p, (W // 2, 780), -2)
    d = ImageDraw.Draw(im)
    d.ellipse([820, 380, 1040, 600], fill=PINK, outline='white', width=8)
    d.text((930, 465), 'FOTO', font=LIL(46), fill='white', anchor='mm'); d.text((930, 515), 'REAL', font=LIL(46), fill='white', anchor='mm')
    pill(d, W / 2, 1210, 'COMBO VOLTA ÀS AULAS · 17 murais', NUN(44), PUR, 'white')
    badge(im, 'tl'); im.save('ads/VAF01.jpg', quality=92)

def a2():  # folha A4 comum
    im = cover(photo('d3bc9734-image.jpg'), W, H, 0.05)
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    od.rectangle([0, 0, W, 400], fill=(157, 0, 255, 235)); od.rectangle([0, H - 260, W, H], fill=(40, 16, 70, 230))
    im = Image.alpha_composite(im.convert('RGBA'), ov).convert('RGB'); d = ImageDraw.Draw(im)
    d.text((W / 2, 200), 'Isso é folha A4 comum!', font=LIL(96), fill='white', anchor='mm')
    d.text((W / 2, 320), 'Impresso na sua impressora', font=NUN(58), fill=YEL, anchor='mm')
    d.text((W / 2, H - 175), 'COMBO VOLTA ÀS AULAS', font=LIL(80), fill=YEL, anchor='mm')
    d.text((W / 2, H - 85), 'Murais gigantes · alta definição', font=NUN(50), fill='white', anchor='mm')
    badge(im, 'tr' if False else 'tr'); im.save('ads/VAF02.jpg', quality=92)

def a3():  # 1 a 100
    im = Image.new('RGB', (W, H), (120, 0, 220)); d = ImageDraw.Draw(im)
    p = cover(photo('413b43c4-image.jpg'), 600, 1000, 0.15)
    shadow_paste(im, p, (720, 700), 3)
    d = ImageDraw.Draw(im)
    d.text((40, 170), 'DE', font=LIL(90), fill='white'); d.text((30, 250), '1', font=LIL(330), fill=YEL, stroke_width=8, stroke_fill=DARK)
    d.text((40, 600), 'A', font=LIL(90), fill='white'); d.text((20, 680), '100', font=LIL(200), fill=YEL, stroke_width=8, stroke_fill=DARK)
    d.text((40, 930), 'por extenso', font=LIL(64), fill='white')
    pill(d, W / 2, 1200, '16 folhas A4 · recorta, cola e pronto', NUN(42), YEL, DARK)
    d.text((40, 60), 'COMBO VOLTA ÀS AULAS', font=LIL(58), fill='white')
    badge(im, 'tr'); im.save('ads/VAF03.jpg', quality=92)

def a4():  # grade de fotos + 747
    im = Image.new('RGB', (W, H), 'white')
    fs = [('45985bf9-image.jpg', .1), ('d3bc9734-image.jpg', .2), ('fc814094-image.jpg', .3), ('413b43c4-image.jpg', .2)]
    for k, (fn, fy) in enumerate(fs):
        p = cover(photo(fn), 534, 666, fy); im.paste(p, ((k % 2) * 546, 4 + (k // 2) * 678))
    d = ImageDraw.Draw(im); cx, cy, r = W // 2, 680, 250
    d.ellipse([cx - r - 14, cy - r - 14, cx + r + 14, cy + r + 14], fill='white')
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=PUR)
    d.text((cx, cy - 40), '747', font=LIL(200), fill=YEL, anchor='mm', stroke_width=6, stroke_fill=DARK)
    d.text((cx, cy + 105), 'PÁGINAS', font=LIL(70), fill='white', anchor='mm')
    d.rounded_rectangle([60, 1150, W - 60, 1310], radius=40, fill=PUR)
    d.text((W / 2, 1205), 'COMBO VOLTA ÀS AULAS', font=LIL(74), fill='white', anchor='mm')
    d.text((W / 2, 1272), '5 kits · 17 murais gigantes · fotos reais', font=NUN(40), fill=YEL, anchor='mm')
    badge(im, 'tl'); im.save('ads/VAF04.jpg', quality=92)

if __name__ == '__main__':
    import os; os.makedirs('ads', exist_ok=True)
    a1(); a2(); a3(); a4()
    ims = [Image.open(f'ads/VAF0{i}.jpg').resize((432, 540)) for i in range(1, 5)]
    s = Image.new('RGB', (1728, 540)); [s.paste(x, (k * 432, 0)) for k, x in enumerate(ims)]; s.save('ads_prev.jpg', quality=80)

def grid4(name, num, lab, circ, numcol, band, sub, order, fys, framebg='white', numsize=200):
    im = Image.new('RGB', (W, H), framebg)
    for k, (fn, fy) in enumerate(zip(order, fys)):
        p = cover(photo(fn), 534, 666, fy); im.paste(p, ((k % 2) * 546, 4 + (k // 2) * 678))
    d = ImageDraw.Draw(im); cx, cy, r = W // 2, 680, 250
    d.ellipse([cx - r - 14, cy - r - 14, cx + r + 14, cy + r + 14], fill=framebg)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=circ)
    d.text((cx, cy - 40), num, font=LIL(numsize), fill=numcol, anchor='mm', stroke_width=6, stroke_fill=DARK)
    d.text((cx, cy + 105), lab, font=LIL(64 if len(lab) < 10 else 44), fill='white', anchor='mm')
    d.rounded_rectangle([60, 1150, W - 60, 1310], radius=40, fill=band)
    d.text((W / 2, 1205), 'COMBO VOLTA ÀS AULAS', font=LIL(74), fill='white', anchor='mm')
    d.text((W / 2, 1272), sub, font=NUN(40), fill=YEL, anchor='mm')
    badge(im, 'tl'); im.save('ads/' + name + '.jpg', quality=92)

def variacoes():
    A, B, C, D = '45985bf9-image.jpg', 'd3bc9734-image.jpg', 'fc814094-image.jpg', '413b43c4-image.jpg'
    grid4('VAF05', '17', 'MURAIS GIGANTES', PINK, YEL, PINK, '747 páginas · 5 kits · fotos reais', [B, A, D, C], [.2, .1, .2, .3], numsize=230)
    grid4('VAF06', '5', 'KITS COMPLETOS', GRN, YEL, GRN, '747 páginas · 17 murais gigantes', [C, D, A, B], [.3, .15, .05, .35], numsize=260)
    grid4('VAF07', '747', 'PÁGINAS', (255, 140, 0), 'white', (230, 110, 0), 'Sua sala pronta antes do 1º dia', [D, B, C, A], [.4, .55, .6, .5], framebg=YEL)
    grid4('VAF08', 'A4', 'FOLHA COMUM', (30, 90, 220), YEL, (30, 90, 220), 'Imprime, recorta e monta murais gigantes', [A, C, B, D], [.45, .1, .7, .6], framebg=(30, 90, 220), numsize=230)
    ims = [Image.open(f'ads/VAF0{i}.jpg').resize((432, 540)) for i in range(5, 9)]
    s = Image.new('RGB', (1728, 540)); [s.paste(x, (k * 432, 0)) for k, x in enumerate(ims)]; s.save('var_prev.jpg', quality=80)
