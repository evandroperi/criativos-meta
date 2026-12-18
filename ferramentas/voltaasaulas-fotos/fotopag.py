from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps
F = '/home/claude/fonts/'
U = '/mnt/user-data/uploads/'
W, H = 1080, 1528
LIL = lambda s: ImageFont.truetype(F + 'LilitaOne-Regular.ttf', s)
def NUN(s, w=900):
    ft = ImageFont.truetype(F + 'Nunito.ttf', s)
    ft.set_variation_by_axes([w]); return ft

def pill(d, x, y, t, font, bg, fg, h=56, padx=24, outline=None):
    w = d.textlength(t, font=font) + 2 * padx
    d.rounded_rectangle([x, y, x + w, y + h], radius=h // 2, fill=bg, outline=outline, width=3 if outline else 0)
    d.text((x + w / 2, y + h / 2 + 1), t, font=font, fill=fg, anchor='mm')
    return x + w

def page(photo, tag, cap1, cap2, out, ang=-1.6):
    im = Image.new('RGB', (W, H), (240, 228, 250))
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W, 206], fill=(157, 0, 255))
    d.text((40, 24), 'COMBO VOLTA ÀS AULAS', font=LIL(66), fill='white')
    x = pill(d, 40, 122, tag, NUN(28, 900), (229, 57, 53), 'white', outline='white')
    pill(d, x + 14, 122, 'FOTO REAL', NUN(28, 900), (246, 203, 65), (40, 20, 70), outline='white')
    # foto inteira, moldura branca estilo polaroid
    p = ImageOps.exif_transpose(Image.open(U + photo)).convert('RGB')
    ph = 1060; pw = round(p.width * ph / p.height)
    p = p.resize((pw, ph), Image.LANCZOS)
    b = 16
    fr = Image.new('RGB', (pw + 2 * b, ph + 2 * b), 'white'); fr.paste(p, (b, b))
    pad = 50
    lay = Image.new('RGBA', (fr.width + 2 * pad, fr.height + 2 * pad), (0, 0, 0, 0))
    sh = Image.new('RGBA', lay.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rectangle([pad + 6, pad + 14, pad + fr.width + 6, pad + fr.height + 14], fill=(60, 20, 90, 110))
    lay.alpha_composite(sh.filter(ImageFilter.GaussianBlur(16)))
    lay.paste(fr, (pad, pad))
    lay = lay.rotate(ang, expand=True, resample=Image.BICUBIC)
    cx, cy = W // 2, 250 + 560
    im.paste(lay, (cx - lay.width // 2, cy - lay.height // 2), lay)
    # selo
    d = ImageDraw.Draw(im)
    sx, sy, r = W // 2 + pw // 2 - 10, 290, 82
    d.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(246, 203, 65), outline='white', width=6)
    d.text((sx, sy - 16), 'IMPRESSO', font=NUN(22, 900), fill=(60, 20, 90), anchor='mm')
    d.text((sx, sy + 14), 'DE VERDADE', font=NUN(20, 900), fill=(60, 20, 90), anchor='mm')
    # legenda
    y0 = 1380
    d.rounded_rectangle([60, y0, W - 60, y0 + 120], radius=30, fill='white', outline=(157, 0, 255), width=4)
    d.text((W / 2, y0 + 40), cap1, font=LIL(40), fill=(157, 0, 255), anchor='mm')
    d.text((W / 2, y0 + 86), cap2, font=NUN(28, 800), fill=(70, 50, 90), anchor='mm')
    im.save(out, quality=90)

if __name__ == '__main__':
    import os; os.makedirs('fotos', exist_ok=True)
    P = [
        ('45985bf9-image.jpg', 'KIT 1 · SALA PRONTA', 'Mural Bem-vindos montado na mesa', 'Folhas A4 numeradas: é só recortar e encaixar', 'f1.jpg'),
        ('d3bc9734-image.jpg', 'KIT 1 · SALA PRONTA', 'Combinados da Turma em tamanho gigante', 'Impresso em folhas A4 comuns, nítido e colorido', 'f2.jpg'),
        ('fc814094-image.jpg', 'KIT 2 E KIT 3', 'Silabários e números por extenso', 'Murais gigantes prontos para a parede da sala', 'f3.jpg'),
        ('413b43c4-image.jpg', 'KIT 3 · MATEMÁTICA', 'Números por Extenso de 1 a 100', '16 folhas A4 com marcas de corte e de colagem', 'f4.jpg'),
    ]
    for ph, tag, c1, c2, o in P:
        page(ph, tag, c1, c2, 'fotos/' + o)
