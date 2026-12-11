import sys, math, subprocess, os
sys.path.insert(0, "/home/claude/geo_ads")
from gen_geo import *

VW, VH, FPS, DUR = 1080, 1920, 30, 31.5
SC = [0, 5.0, 12.2, 17.5, 22.15, 25.95, DUR]   # inícios das cenas (pausas da narração)

def ease(x): x = max(0, min(1, x)); return x*x*(3 - 2*x)
def pop(x):  # 0..1 com leve rebote
    x = max(0, min(1, x)); return 1 - (1 - x)**3 + 0.08*math.sin(x*math.pi)

def base(c1, c2, seed=1):
    img = bg(VW, VH, c1, c2, seed=seed); logo(img, VW/2 - 110, 70, 220, plate=True); return img

def heading(img, lines, y, size=104, hb=YEL):
    d = ImageDraw.Draw(img); return title_block(d, lines, VW/2, y, 980, size, anchor="ma", hibg=hb)

def bottom(img, text="Combo Geometria 1º ao 5º Ano"):
    d = ImageDraw.Draw(img)
    d.rectangle([0, 1690, VW, VH], fill=NAVY)
    d.text((VW/2, 1712), text, font=lil(fit_text(d, text, lil, 980, 62)), fill=WHITE, anchor="ma")
    chips_row(d, VW/2, 1800, 28, maxw=1010)

def layer(w=VW, h=VH): return Image.new("RGBA", (w, h), (0, 0, 0, 0))

def comp_scaled(img, L, s, cx, cy, alpha=1.0):
    if s <= 0.01: return
    Ls = L.resize((max(1, int(L.width*s)), max(1, int(L.height*s))), Image.BILINEAR) if abs(s-1) > 0.003 else L
    if alpha < 1: a = Ls.getchannel("A").point(lambda v: int(v*alpha)); Ls = Ls.copy(); Ls.putalpha(a)
    x, y = int(cx - Ls.width/2), int(cy - Ls.height/2)
    img.paste(Ls, (x, y), Ls) if (x < 0 or y < 0) else img.alpha_composite(Ls, (x, y))

# ---------- cena 1: gancho ----------
S1a = base((255, 228, 0), (255, 240, 150), seed=4)
S1b = S1a.copy()
heading(S1a, ["Professora,", "*olha isso!*"], 330, 130, hb=WHITE)
heading(S1b, ["Geometria do", "ano todo *pronta!*"], 330, 116, hb=WHITE)
for im in (S1a, S1b): bottom(im)
P1 = []
for nm, ang in (("k4_32", 7), ("k4_06", -7), ("k3_36", 0)):
    L = layer(800, 1040); put(L, nm, 140, 90, 520, angle=ang, radius=10); P1.append(L)
P1POS = [(290, 1190), (790, 1190), (540, 1150)]

def f1(t):
    img = (S1a if t < 1.95 else S1b).copy()
    for i, L in enumerate(P1):
        k = pop((t - 0.05 - i*0.25)/0.45)
        comp_scaled(img, L, 0.2 + 0.8*k if k > 0 else 0, *P1POS[i], alpha=min(1, k*2) if k > 0 else 0)
    seal_t = t - 3.0
    if seal_t > 0:
        Ls = layer(400, 400); seal(Ls, 200, 200, 150, "210", "ATIVIDADES", rot=-12)
        comp_scaled(img, Ls, 0.4 + 0.6*pop(seal_t/0.4), 880, 760)
    return img

# ---------- cena 2: o que cada ano aprende ----------
S2 = base((255, 255, 255), (232, 240, 255), seed=5)
y = heading(S2, ["O que cada ano", "*aprende*"], 320, 110)
d = ImageDraw.Draw(S2); d.text((VW/2, y + 10), "42 atividades por ano · habilidades da BNCC", font=nun(40, "Bold"), fill=(50, 46, 70), anchor="ma")
bottom(S2)
ROWS = []
rb = (50, y + 90, VW - 50, 1660); rh = (rb[3] - rb[1])/5
for i in range(5):
    L = layer(VW, int(rh) + 30)
    v_years_row = YEARS[i]
    # desenha só a linha i reaproveitando v_years numa caixa de uma linha
    tmp = layer(VW, int(rh*5) + 30)
    v_years(tmp, (50, 10, VW - 50, 10 + rh*5))
    L.alpha_composite(tmp.crop((0, int(i*rh), VW, int(i*rh) + int(rh) + 30)))
    ROWS.append(L)

def f2(t):
    img = S2.copy(); lt = t - SC[1]
    for i, L in enumerate(ROWS):
        k = ease((lt - 0.3 - i*1.15)/0.45)
        if k <= 0: continue
        x = int((1 - k)*-VW*0.6)
        Lk = L if k >= 1 else L.copy()
        if k < 1: Lk.putalpha(L.getchannel("A").point(lambda v: int(v*k)))
        img.alpha_composite(Lk, (max(0, x), int(rb[1] + i*rh) - 10)) if x >= 0 else img.paste(Lk, (x, int(rb[1] + i*rh) - 10), Lk)
    return img

# ---------- cena 3: atividade x gabarito ----------
S3 = base((255, 226, 230), (255, 248, 246), seed=6)
heading(S3, ["Com gabarito", "*colorido*"], 320, 116); bottom(S3)
CR3 = (0, 0.0, 1, 0.66)
pw3 = 900; A3 = pg("a4_06"); G3 = pg("k4_06")
def cropres(p, cr, w):
    c = p.crop((int(cr[0]*p.width), int(cr[1]*p.height), int(cr[2]*p.width), int(cr[3]*p.height)))
    return c.resize((w, int(c.height*w/c.width)), Image.LANCZOS)
A3c, G3c = cropres(A3, CR3, pw3), cropres(G3, CR3, pw3)
X3, Y3 = (VW - pw3)//2, 700
def f3(t):
    img = S3.copy(); lt = t - SC[2]
    shadow(img, (X3, Y3, X3 + pw3, Y3 + A3c.height), radius=18, blur=20, alpha=90)
    img.paste(A3c, (X3, Y3))
    k = ease((lt - 0.9)/1.3)
    if k > 0:
        wx = int(pw3*k); img.paste(G3c.crop((0, 0, wx, G3c.height)), (X3, Y3))
        dd = ImageDraw.Draw(img)
        if k < 1: dd.rectangle([X3 + wx - 4, Y3, X3 + wx + 4, Y3 + G3c.height], fill=YEL)
    dd = ImageDraw.Draw(img)
    tag(dd, VW/2, Y3 - 82, "GABARITO" if k > 0.5 else "ATIVIDADE", 46, GRED if k > 0.5 else (90, 96, 120), anchor="ma")
    if lt > 2.4:
        kk = ease((lt - 2.4)/0.4); hh = int(G3c.height*0.14)
        dd.rounded_rectangle([X3 - 8, Y3 - 8, X3 + pw3 + 8, Y3 + hh], 16, outline=GRED, width=int(9*kk) + 1)
        if kk > 0.5: tag(dd, VW/2, Y3 + G3c.height + 26, "CÓDIGO DA BNCC NO TOPO", 46, GRED, anchor="ma")
    return img

# ---------- cena 4: guia do professor ----------
S4 = base((214, 244, 232), (248, 253, 250), seed=7)
heading(S4, ["Guia do professor", "*passo a passo*"], 320, 108); bottom(S4)
G4 = layer(VW, 1100); v_guide(G4, (40, 20, VW - 40, 1080))
def f4(t):
    img = S4.copy(); lt = t - SC[3]
    s = 1.0 + 0.18*ease(lt/(SC[4] - SC[3]))
    k = pop(lt/0.4)
    comp_scaled(img, G4, s*(0.6 + 0.4*k), VW/2 + 120*(s - 1)/0.18*ease(lt/4), 1140)
    if lt > 1.2:
        dd = ImageDraw.Draw(img); tag(dd, VW/2, 1580, "COMO EXPLICAR · ERROS COMUNS", 42, TEAL, anchor="ma")
    return img

# ---------- cena 5: editável ----------
S5 = base((255, 232, 205), (255, 249, 240), seed=8)
heading(S5, ["Tudo editável no", "*PowerPoint*"], 320, 108); bottom(S5)
T5 = layer(VW, 1150); v_tablet("a4_03", "edite tudo no PowerPoint", crop=(0, 0.02, 1, 0.56))(T5, (40, 20, VW - 40, 1130))
def f5(t):
    img = S5.copy(); lt = t - SC[4]
    comp_scaled(img, T5, (0.7 + 0.3*pop(lt/0.4))*(1 + 0.05*ease(lt/3.8)), VW/2, 1110)
    return img

# ---------- cena 6: final ----------
S6 = base((214, 232, 255), (246, 250, 255), seed=9)
C6 = layer(VW, 900); v_fan(["a1_01", "a4_01", "a5_01"], tilt=6)(C6, (60, 40, VW - 60, 880))
dd = ImageDraw.Draw(S6)
def f6(t):
    img = S6.copy(); lt = t - SC[5]
    comp_scaled(img, C6, 0.6 + 0.4*pop(lt/0.45), VW/2, 760)
    d = ImageDraw.Draw(img)
    d.text((VW/2, 1230), "COMBO GEOMETRIA", font=lil(fit_text(d, "COMBO GEOMETRIA", lil, 980, 122)), fill=NAVY, anchor="ma")
    d.text((VW/2, 1370), "1º AO 5º ANO", font=lil(96), fill=(40, 110, 225), anchor="ma")
    chips_row(d, VW/2, 1500, 30, maxw=1010)
    if lt > 1.2:
        p = 1 + 0.05*math.sin((lt - 1.2)*2*math.pi/1.1); bw, bh = 600*p, 130*p
        d.rounded_rectangle([VW/2 - bw/2, 1650 - bh/2, VW/2 + bw/2, 1650 + bh/2], int(bh/2), fill=(30, 170, 80), outline=WHITE, width=6)
        d.text((VW/2, 1652), "VER DETALHES", font=lil(int(70*p)), fill=WHITE, anchor="mm")
    return img

FN = [f1, f2, f3, f4, f5, f6]
def frame(t):
    i = max(k for k in range(6) if SC[k] <= t)
    img = FN[i](t)
    # transição: flash branco curto nos cortes
    for c in SC[1:6]:
        if 0 <= t - c < 0.12:
            a = int(160*(1 - (t - c)/0.12)); ov = Image.new("RGBA", (VW, VH), (255, 255, 255, a)); img.alpha_composite(ov)
    return img.convert("RGB")

if __name__ == "__main__":
    if sys.argv[1] == "still":
        for t in map(float, sys.argv[2:]): frame(t).save(f"v1_{t:05.1f}.jpg", quality=90)
    else:
        n = int(DUR*FPS)
        p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{VW}x{VH}", "-r", str(FPS), "-i", "-",
                              "-i", "n1.wav", "-filter_complex", f"[1:a]apad,atrim=0:{DUR},afade=t=out:st={DUR-0.5}:d=0.5,loudnorm=I=-15:TP=-1.5[a]",
                              "-map", "0:v", "-map", "[a]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p",
                              "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", "-t", str(DUR), "GEOV01_tmp.mp4"], stdin=subprocess.PIPE)
        for i in range(n): p.stdin.write(frame(i/FPS).tobytes())
        p.stdin.close(); p.wait()
        if p.returncode == 0: os.replace("GEOV01_tmp.mp4", "GEOV01_geometria_o_que_cada_ano_aprende.mp4"); print("done")
