import sys, math, subprocess
sys.path.insert(0, "/home/claude/dl")
from PIL import Image, ImageDraw, ImageFont
import numpy as np
import engine as E

F = "/home/claude/fonts/"
def cf(sz): return ImageFont.truetype(F + "ComicNeue-Bold.ttf", int(sz))
def cfi(sz): return ImageFont.truetype(F + "ComicNeue-BoldItalic.ttf", int(sz))
def bang(sz): return ImageFont.truetype(F + "Bangers-Regular.ttf", int(sz))
INK = (17, 17, 17); CREAM = (245, 240, 226); YEL = (255, 214, 0); BLUE = (20, 70, 170); RED = (220, 40, 50)
W, VH = 1080, 1920
PX, PW, PH = 30, 1020, 760
PY = [580, 1376, 2172, 2968]
HPAGE = 5624
FPS = 30; DUR = 30.5

def crop(src, pw, ph, fx, fy):
    im = Image.open(src).convert("RGB"); sc = max(pw / im.width, ph / im.height)
    im = im.resize((math.ceil(im.width * sc), math.ceil(im.height * sc)), Image.LANCZOS)
    cx = int((im.width - pw) * fx); cy = int((im.height - ph) * fy)
    return im.crop((cx, cy, cx + pw, cy + ph))

page = Image.new("RGB", (W, HPAGE), CREAM)
d = ImageDraw.Draw(page)

def caption(x, y, text, sz=34):
    f = cfi(sz); tw = d.textlength(text, font=f)
    d.rectangle([x, y, x + tw + 32, y + sz + 22], fill=YEL, outline=INK, width=4)
    d.text((x + 16, y + 9), text, font=f, fill=INK)

# header
page_rgba = page.convert("RGBA")
E.logo(page_rgba, W // 2 - 110, 110, 220, plate=True)
page = page_rgba.convert("RGB"); d = ImageDraw.Draw(page)
for i, (t, c) in enumerate([("A PROFESSORA QUE", INK), ("TRAVOU NA GEOMETRIA", RED)]):
    d.text((W // 2, 300 + i * 118), t, font=bang(112), fill=c, anchor="ma")

arts = [("/home/claude/hq/art/e1.png", 0.8, 0.3), ("/home/claude/hq/art/e2.png", 0.5, 0.2), ("/home/claude/hq/art/e3.png", 0.5, 0.2)]
caps = ["SEGUNDA-FEIRA. AULA DE GEOMETRIA.", "NA SALA DOS PROFESSORES.", "NA AULA SEGUINTE.", "O SEGREDO: O GUIA DO PROFESSOR"]
for i, (src, fx, fy) in enumerate(arts):
    page.paste(crop(src, PW, PH, fx, fy), (PX, PY[i]))
# panel 4: real page
y4 = PY[3]
d.rectangle([PX, y4, PX + PW, y4 + PH], fill="white")
pg = Image.open("/home/claude/geo_ads/raw/gu_07.png").convert("RGB")
fr = (0.03, 0.07, 0.97, 0.42)
cr = pg.crop((int(fr[0] * pg.width), int(fr[1] * pg.height), int(fr[2] * pg.width), int(fr[3] * pg.height)))
pw = PW - 40; ph = int(cr.height * pw / cr.width)
cr = cr.resize((pw, ph), Image.LANCZOS)
px4 = PX + (PW - pw) // 2; py4 = y4 + 80
page.paste(cr, (px4, py4))
# location of "(GUD ÉFTER-NUN)" on the page: page coords (~0.825, 0.595)
ex = px4 + (0.50 - fr[0]) / (fr[2] - fr[0]) * pw
ey = py4 + (0.335 - fr[1]) / (fr[3] - fr[1]) * ph
for i in range(4):
    d.rectangle([PX, PY[i], PX + PW, PY[i] + PH], outline=INK, width=7)
    caption(PX + 18, PY[i] + 18, caps[i])

# end card
yE = 3764
capa = Image.open("/home/claude/geo_ads/vid/capa.png").convert("RGB").resize((860, 860), Image.LANCZOS)
page_rgba = page.convert("RGBA")
E.shadow(page_rgba, (110, yE + 60, 970, yE + 920), radius=30, blur=26)
page_rgba.alpha_composite(E.rounded(capa, 30), (110, yE + 60))
page = page_rgba.convert("RGB"); d = ImageDraw.Draw(page)
d.text((W // 2, yE + 960), "COMBO GEOMETRIA", font=bang(118), fill=BLUE, anchor="ma")
d.text((W // 2, yE + 1080), "1º ao 5º ano · gabarito colorido", font=cf(46), fill=INK, anchor="ma")
d.text((W // 2, yE + 1136), "com BNCC · guia do professor", font=cf(46), fill=INK, anchor="ma")
BTN = (W // 2, yE + 1290)

# ---------- balloons as layers
S = 2
def balloon(lines, tail, size=40, sub=None, think=False):
    """returns (RGBA image, top-left offset relative to balloon center)"""
    f = cf(size * S); fs = cfi(size * 0.62 * S)
    tmp = ImageDraw.Draw(Image.new("L", (1, 1)))
    ws = [tmp.textlength(l, font=f) for l in lines]; lh = f.size * 1.08
    h = lh * len(lines); w = max(ws)
    if sub: w = max(w, tmp.textlength(sub, font=fs)); h += fs.size * 1.3
    rx, ry = w / 2 * 1.32 + 16 * S, h / 2 * 1.45 + 14 * S
    tx, ty = tail[0] * S, tail[1] * S  # relative to center
    pad = 40 * S
    x0 = min(-rx * 1.25, tx) - pad; x1 = max(rx * 1.25, tx) + pad
    y0 = min(-ry * 1.25, ty) - pad; y1 = max(ry * 1.25, ty) + pad
    L = Image.new("RGBA", (int(x1 - x0), int(y1 - y0)), (0, 0, 0, 0)); g = ImageDraw.Draw(L)
    CX, CY = -x0, -y0; tx += CX; ty += CY
    lw = 5 * S
    if think:
        for col, sh in ((INK, 0), ("white", lw)):
            for k in range(14):
                a = 2 * math.pi * k / 14
                px, py = CX + rx * 0.86 * math.cos(a), CY + ry * 0.86 * math.sin(a)
                r = min(rx, ry) * 0.34 - sh
                g.ellipse([px - r, py - r, px + r, py + r], fill=col)
        g.ellipse([CX - rx * 0.88, CY - ry * 0.88, CX + rx * 0.88, CY + ry * 0.88], fill="white")
        for t, r in ((0.55, 15), (0.8, 9)):
            px = CX + (tx - CX) * t; py = CY + (ty - CY) * t
            g.ellipse([px - r * S, py - r * S, px + r * S, py + r * S], fill="white", outline=INK, width=4 * S)
    else:
        ang = math.atan2(ty - CY, tx - CX); pa = ang + math.pi / 2; bw = 28 * S
        bx, by = CX + rx * 0.7 * math.cos(ang), CY + ry * 0.7 * math.sin(ang)
        g.polygon([(bx + bw * math.cos(pa), by + bw * math.sin(pa)), (tx, ty), (bx - bw * math.cos(pa), by - bw * math.sin(pa))], fill=INK)
        g.ellipse([CX - rx, CY - ry, CX + rx, CY + ry], fill=INK)
        g.polygon([(bx + (bw - lw * 1.6) * math.cos(pa), by + (bw - lw * 1.6) * math.sin(pa)),
                   (tx - lw * 1.8 * math.cos(ang), ty - lw * 1.8 * math.sin(ang)),
                   (bx - (bw - lw * 1.6) * math.cos(pa), by - (bw - lw * 1.6) * math.sin(pa))], fill="white")
        g.ellipse([CX - rx + lw, CY - ry + lw, CX + rx - lw, CY + ry - lw], fill="white")
    y = CY - h / 2
    for l in lines:
        g.text((CX, y), l, font=f, fill=INK, anchor="ma"); y += lh
    if sub: g.text((CX, y + fs.size * 0.25), sub, font=fs, fill=(90, 90, 90), anchor="ma")
    L = L.resize((L.width // S, L.height // S), Image.LANCZOS)
    return L, (x0 / S, y0 / S)

# (t_in, panel, cx, cy, lines, tail_abs_local, size, sub, think)
B = [
    (3.9, 0, 730, 165, ["PROFE, O QUE É", "UM ÂNGULO RETO?"], (920, 420), 36, None, False),
    (6.4, 0, 690, 400, ["SOCORRO!"], (470, 200), 34, None, True),
    (7.6, 0, 200, 330, ["COMO EU EXPLICO", "ISSO FÁCIL?.."], (390, 200), 30, None, True),
    (10.5, 1, 780, 600, ["ESSE GUIA EXPLICA", "CADA CONTEÚDO", "PASSO A PASSO!"], (770, 330), 32, None, False),
    (16.2, 1, 215, 620, ["E COM GABARITO", "E BNCC?!"], (270, 360), 32, None, False),
    (22.4, 2, 430, 140, ["É O CANTO", "DO CADERNO!"], (640, 110), 38, None, False),
    (23.0, 2, 330, 640, ["ÂNGULO RETO!!"], (110, 480), 32, None, False),
]
layers = []
for t, p, cx, cy, lines, tl, sz, sub, th in B:
    L, off = balloon(lines, (tl[0] - cx, tl[1] - cy), sz, sub, th)
    layers.append((t, L, PX + cx + off[0], PY[p] + cy + off[1], PX + cx, PY[p] + cy))

def ease(x): x = max(0, min(1, x)); return x * x * (3 - 2 * x)
KEY = [(0, 0), (9.4, 0), (10.0, 796), (18.9, 796), (19.5, 1592), (23.9, 1592), (24.4, 2388), (25.7, 2388), (26.4, 3704), (99, 3704)]
def cam(t):
    for (t0, y0), (t1, y1) in zip(KEY, KEY[1:]):
        if t0 <= t <= t1:
            return y0 + (y1 - y0) * ease((t - t0) / (t1 - t0)) if t1 > t0 else y1
    return KEY[-1][1]

def frame(t):
    cy = int(round(cam(t)))
    img = page.crop((0, cy, W, cy + VH)).convert("RGBA")
    for t0, L, lx, ly, ccx, ccy in layers:
        if t < t0: continue
        k = min(1, (t - t0) / 0.22)
        s = 0.55 + 0.45 * (1 - (1 - k) ** 3) + 0.06 * math.sin(k * math.pi)
        if abs(s - 1) > 0.005:
            Ls = L.resize((max(1, int(L.width * s)), max(1, int(L.height * s))), Image.BILINEAR)
            x = ccx + (lx - ccx) * s; y = ccy + (ly - ccy) * s
        else:
            Ls, x, y = L, lx, ly
        if y - cy > VH or y + Ls.height - cy < 0: continue
        img.alpha_composite(Ls, (int(x), int(y - cy))) if int(y - cy) >= 0 else img.paste(Ls, (int(x), int(y - cy)), Ls)
    dd = ImageDraw.Draw(img)
    if t >= 24.7:
        k = ease((t - 24.7) / 0.6)
        dd.arc([ex - 150, ey - cy - 120, ex + 150, ey - cy + 110], -90, -90 + 360 * k, fill=RED, width=8)
    if t >= 26.4:
        pulse = 1 + 0.05 * math.sin((t - 26.4) * 2 * math.pi / 1.1)
        bw, bh = 560 * pulse, 120 * pulse
        bx, by = BTN[0], BTN[1] - cy
        dd.rounded_rectangle([bx - bw / 2, by - bh / 2, bx + bw / 2, by + bh / 2], int(bh / 2), fill=(30, 170, 80), outline=INK, width=5)
        dd.text((bx, by), "VER DETALHES", font=bang(int(70 * pulse)), fill="white", anchor="mm")
    return img.convert("RGB")

if __name__ == "__main__":
    if sys.argv[1] == "still":
        for t in map(float, sys.argv[2:]):
            frame(t).save(f"st_{t:05.1f}.jpg", quality=90)
    else:
        n = int(DUR * FPS)
        p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{VH}", "-r", str(FPS), "-i", "-",
                              "-i", "n2.wav", "-filter_complex", "[1:a]apad,atrim=0:30.5,afade=t=out:st=30.0:d=0.5,loudnorm=I=-15:TP=-1.5[a]",
                              "-map", "0:v", "-map", "[a]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p",
                              "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", "-t", str(DUR), "GEOV02_tmp.mp4"], stdin=subprocess.PIPE)
        for i in range(n):
            p.stdin.write(frame(i / FPS).tobytes())
        p.stdin.close(); p.wait()
        if p.returncode == 0:
            import os; os.replace("GEOV02_tmp.mp4", "GEOV02_geometria_quadrinhos.mp4"); print("done")
