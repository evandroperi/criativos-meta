import cv2, numpy as np, subprocess, os, sys
from PIL import Image, ImageDraw, ImageFont, ImageOps
W, H, FPS = 1080, 1920, 30
F = '/home/claude/fonts/'; U = '/mnt/user-data/uploads/'
P4 = '/home/claude/va_fotos/p4/'
OUT = '/home/claude/va_video/sc/'; os.makedirs(OUT, exist_ok=True)
def LIL(s): return ImageFont.truetype(F + 'LilitaOne-Regular.ttf', s)
def NUN(s, w=900):
    f = ImageFont.truetype(F + 'Nunito.ttf', s); f.set_variation_by_axes([w]); return f
PUR = (157, 0, 255); YEL = (255, 214, 60); PINK = (232, 60, 130); DARK = (40, 16, 70)

logo = Image.open('/home/claude/brand/logo.png').convert('RGBA'); logo.thumbnail((190, 96))
def base_layer():
    L = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    pw, ph = logo.width + 28, logo.height + 20
    d.rounded_rectangle([W - pw - 30, 40, W - 30, 40 + ph], radius=22, fill=(255, 255, 255, 240))
    L.alpha_composite(logo, (W - pw - 30 + 14, 50))
    return L

def wrap(d, t, font, maxw):
    out = []
    for para in t.split('\n'):
        cur = ''
        for w in para.split():
            s = (cur + ' ' + w).strip()
            if d.textlength(s, font=font) <= maxw: cur = s
            else: out.append(cur); cur = w
        out.append(cur)
    return out

def banner(L, y, text, size=86, bg=PUR, fg='white', hl=None):
    """faixa arredondada centrada com texto grande; hl = palavra destacada em amarelo"""
    d = ImageDraw.Draw(L); f = LIL(size)
    lines = wrap(d, text, f, 900); lh = int(size * 1.12)
    bh = lh * len(lines) + 56
    d.rounded_rectangle([50, y, W - 50, y + bh], radius=40, fill=bg + (238,))
    yy = y + 28
    for ln in lines:
        w = d.textlength(ln, font=f); x = (W - w) / 2
        for word in ln.split(' '):
            col = YEL if hl and word.strip('!?.,').upper() in hl else fg
            d.text((x, yy), word, font=f, fill=col); x += d.textlength(word + ' ', font=f)
        yy += lh
    return y + bh

def pill(L, y, text, size=46, bg=YEL, fg=DARK):
    d = ImageDraw.Draw(L); f = NUN(size, 900)
    w = d.textlength(text, font=f) + 70; h = int(size * 1.7)
    d.rounded_rectangle([(W - w) / 2, y, (W + w) / 2, y + h], radius=h // 2, fill=bg + (255,))
    d.text((W / 2, y + h / 2 + 2), text, font=f, fill=fg, anchor='mm'); return y + h

def to_np(L): return np.array(L)  # RGBA

def comp(frame, layer, a):
    if a <= 0: return frame
    al = (layer[:, :, 3:4].astype(np.uint16) * int(a * 255)) // 255
    return ((frame.astype(np.uint16) * (255 - al) + layer[:, :, :3].astype(np.uint16) * al) // 255).astype(np.uint8)

def writer(name):
    return subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS),
                             '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', OUT + name + '.tmp.mp4'],
                            stdin=subprocess.PIPE)
def close(p, name):
    p.stdin.close(); assert p.wait() == 0; os.replace(OUT + name + '.tmp.mp4', OUT + name + '.mp4')

def cover(img, w=W, h=H):
    s = max(w / img.shape[1], h / img.shape[0]); r = cv2.resize(img, (round(img.shape[1] * s) + 1, round(img.shape[0] * s) + 1), interpolation=cv2.INTER_AREA)
    y = (r.shape[0] - h) // 2; x = (r.shape[1] - w) // 2; return r[y:y + h, x:x + w]

def load_photo(fn):
    im = ImageOps.exif_transpose(Image.open(U + fn)).convert('RGB'); return np.array(im)

def kb_frames(img, n, z0=1.0, z1=1.12, fx=0.5, fy=0.5):
    base = cover(img, int(W * 1.15), int(H * 1.15))
    bh, bw = base.shape[:2]
    for i in range(n):
        t = i / max(1, n - 1); z = z0 + (z1 - z0) * (t * t * (3 - 2 * t))
        cw, ch = W / z / 1.15 * 1.15, H / z
        cw = bw / 1.15 / z; ch = bh / 1.15 / z
        cx = bw * fx + (bw / 2 - bw * fx) * 0; cy = bh * fy
        x0 = min(max(cx - cw / 2, 0), bw - cw); y0 = min(max(cy - ch / 2, 0), bh - ch)
        M = np.float32([[W / cw, 0, -x0 * W / cw], [0, H / ch, -y0 * H / ch]])
        yield cv2.warpAffine(base, M, (W, H), flags=cv2.INTER_LINEAR)

def vid_frames(fn, start, n):
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', str(start), '-i', U + fn, '-frames:v', str(n), '-vf', f'scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}',
                          '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
    last = None
    for i in range(n):
        b = p.stdout.read(W * H * 3)
        if len(b) < W * H * 3: break
        last = np.frombuffer(b, np.uint8).reshape(H, W, 3); yield last
    else:
        p.wait(); return
    while i < n:  # congela no último quadro se faltar
        i += 1; yield last

def scene(name, frames, layers, n):
    """layers: lista (np_layer, t_in_frames)"""
    p = writer(name)
    for i, fr in enumerate(frames):
        if i >= n: break
        f = fr
        for lay, tin in layers:
            a = min(1, max(0, (i - tin) / 6))
            f = comp(f, lay, a)
        p.stdin.write(np.ascontiguousarray(f).tobytes())
    close(p, name)

BASE = base_layer()
def L(*fns):
    lay = BASE.copy()
    for fn in fns: fn(lay)
    return to_np(lay)
def LN(*fns):  # camada sem logo
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    for fn in fns: fn(lay)
    return to_np(lay)

def s01():  # gancho com o vídeo real
    n = 8 * FPS - 4
    l0 = L(lambda l: pill(l, 70, 'COMBO VOLTA ÀS AULAS', 44, PUR, 'white'))
    l1 = LN(lambda l: banner(l, 1240, 'Imagina a sua sala PRONTA no primeiro dia de aula?', 84, hl={'PRONTA'}))
    l2 = LN(lambda l: pill(l, 1600, 'Murais gigantes em folha A4 comum', 48))
    scene('s01', vid_frames('4c7a1fee-IMG_3255.mov', 0, n), [(l0, -6), (l1, 4), (l2, 120)], n)

def photo_scene(name, fn, sec, txt, sub, hl=None, z=(1.0, 1.1), fy=0.45, y=1280):
    n = int(sec * FPS)
    l1 = L(lambda l: banner(l, y, txt, 82, hl=hl))
    l2 = LN(lambda l: pill(l, y - 110, sub, 44, YEL))
    scene(name, kb_frames(load_photo(fn), n, *z, fy=fy), [(l1, 3), (l2, 18)], n)

def s06():  # segundo vídeo real
    n = int(6.5 * FPS)
    l1 = L(lambda l: banner(l, 1300, 'Silabário simples e complexo em tamanho GIGANTE', 82, hl={'GIGANTE'}))
    scene('s06', vid_frames('55895fb8-IMG_3259.mov', 0, n), [(l1, 4)], n)

def page_img(k):
    return np.array(Image.open(P4 + '%02d.jpg' % k).convert('RGB'))

def s08():  # folheando as páginas reais
    pages = [2, 4, 9, 11, 15, 16, 19, 22, 24, 28, 30, 33, 35, 38, 40, 44, 45, 46, 49, 50, 54, 56]
    kits = {2: 'KIT 1 · SALA PRONTA', 19: 'KIT 2 · ALFABETIZAÇÃO', 33: 'KIT 3 · MATEMÁTICA', 49: 'KIT 4 · ORGANIZAÇÃO', 54: 'KIT 5 · PRIMEIRA SEMANA'}
    per = 15; n = per * len(pages)
    bg = np.zeros((H, W, 3), np.uint8); bg[:] = (245, 236, 252)
    top = L(lambda l: banner(l, 170, 'Folheie: 5 kits completos', 80, PUR))
    p = writer('s08'); cur = None
    for j, k in enumerate(pages):
        if k in kits: cur = kits[k]
        lab = LN(lambda l: pill(l, 1720, cur, 50, YEL))
        pg = page_img(k)  # 1080x1528
        pg = cv2.resize(pg, (930, 1316), interpolation=cv2.INTER_AREA)
        for i in range(per):
            fr = bg.copy()
            t = min(1, i / 5); sc = 0.92 + 0.08 * (1 - (1 - t) ** 3)
            w2, h2 = int(930 * sc), int(1316 * sc)
            im = cv2.resize(pg, (w2, h2), interpolation=cv2.INTER_LINEAR)
            x = min((W - w2) // 2 + int((1 - t) * 160), W - w2 - 12); y = 390 + (1316 - h2) // 2
            cv2.rectangle(fr, (x + 10, y + 16), (x + w2 + 10, y + h2 + 16), (210, 190, 225), -1)
            fr[y:y + h2, x:x + w2] = im
            fr = comp(fr, top, 1); fr = comp(fr, lab, 1)
            p.stdin.write(fr.tobytes())
    close(p, 's08')

def card_bg(c1, c2):
    g = np.linspace(0, 1, H)[:, None, None]
    return (np.array(c1)[None, None] * (1 - g) + np.array(c2)[None, None] * g).astype(np.uint8) * np.ones((1, W, 1), np.uint8)

def s09():  # números
    n = 6 * FPS; bg = card_bg((120, 0, 220), (232, 60, 130))
    items = [('747', 'páginas', 330), ('5', 'kits completos', 830), ('17', 'murais gigantes', 1330)]
    lays = []
    for k, (num, lab, y) in enumerate(items):
        def fn(l, num=num, lab=lab, y=y):
            d = ImageDraw.Draw(l)
            d.text((W / 2, y + 120), num, font=LIL(260), fill=YEL, anchor='mm', stroke_width=8, stroke_fill=DARK)
            d.text((W / 2, y + 330), lab, font=LIL(96), fill='white', anchor='mm')
        lays.append((LN(fn), 8 + k * 30))
    lays.insert(0, (L(), -6))
    scene('s09', (bg for _ in range(n)), lays, n)

def s10():  # bônus / garantia
    n = 6 * FPS; bg = card_bg((255, 214, 60), (255, 160, 60))
    def fn(l):
        d = ImageDraw.Draw(l)
        y = banner(l, 420, 'PDF em alta resolução', 90, PUR)
        y = banner(l, y + 50, '+ editáveis em PowerPoint', 90, PINK)
        y = banner(l, y + 50, 'Atualização garantida até 2030', 90, (30, 140, 90))
        d.text((W / 2, y + 150), 'Imprime quantas vezes quiser', font=LIL(70), fill=DARK, anchor='mm')
    scene('s10', (bg for _ in range(n)), [(L(), -6), (LN(fn), 6)], n)

def s11():  # final
    n = 6 * FPS; bg = card_bg((120, 0, 220), (70, 0, 160))
    big = logo.copy(); big = Image.open('/home/claude/brand/logo.png').convert('RGBA'); big.thumbnail((520, 270))
    def fn(l):
        d = ImageDraw.Draw(l)
        d.rounded_rectangle([(W - big.width) / 2 - 40, 260, (W + big.width) / 2 + 40, 300 + big.height + 40], radius=40, fill=(255, 255, 255, 255))
        l.alpha_composite(big, ((W - big.width) // 2, 300))
        d.text((W / 2, 820), 'COMBO', font=LIL(150), fill='white', anchor='mm')
        d.text((W / 2, 980), 'VOLTA ÀS AULAS', font=LIL(130), fill=YEL, anchor='mm', stroke_width=6, stroke_fill=DARK)
        d.text((W / 2, 1140), 'Sua sala pronta antes do 1º dia', font=NUN(54, 900), fill='white', anchor='mm')
        d.rounded_rectangle([110, 1340, W - 110, 1500], radius=80, fill=YEL + (255,))
        d.text((W / 2, 1420), 'Toque em VER DETALHES', font=LIL(78), fill=DARK, anchor='mm')
        d.text((W / 2, 1600), 'e veja a amostra completa', font=NUN(52, 800), fill='white', anchor='mm')
    scene('s11', (bg for _ in range(n)), [(LN(fn), 0)], n)

SC = {
 's01': s01,
 's02': lambda: photo_scene('s02', '45985bf9-image.jpg', 5, 'Imprima, recorte e encaixe as folhas', 'FOTO REAL · MURAL BEM-VINDOS', fy=0.35),
 's03': lambda: photo_scene('s03', 'd3bc9734-image.jpg', 5, 'Combinados da Turma em tamanho GIGANTE', 'FOTO REAL', hl={'GIGANTE'}, fy=0.45, y=1380),
 's04': lambda: photo_scene('s04', '413b43c4-image.jpg', 5, 'Números por extenso\nde 1 a 100', '16 FOLHAS A4 · FOTO REAL', fy=0.35, y=1360),
 's05': lambda: photo_scene('s05', 'fc814094-image.jpg', 5, 'Tudo nítido, colorido e em alta definição', 'NADA PIXELADO', fy=0.5, y=1300),
 's06': s06,
 's08': s08, 's09': s09, 's10': s10, 's11': s11,
}
if __name__ == '__main__':
    for k in (sys.argv[1:] or SC): SC[k]()
