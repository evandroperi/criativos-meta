from vlib import *
from v1 import cover, bottom_pages, s_bonus, s_cta, COLS
import sys

def clock(r, t, col=WHITE):
    c = Image.new("RGBA", (2 * r + 20, 2 * r + 20), (0, 0, 0, 0)); d = ImageDraw.Draw(c); o = 10
    d.ellipse([o, o, o + 2 * r, o + 2 * r], fill=col, outline=INK, width=14)
    for k in range(12):
        a = k * math.pi / 6; x0 = o + r + math.cos(a) * r * 0.8; y0 = o + r + math.sin(a) * r * 0.8
        x1 = o + r + math.cos(a) * r * 0.92; y1 = o + r + math.sin(a) * r * 0.92; d.line([(x0, y0), (x1, y1)], fill=INK, width=8)
    a1 = t * 6; a2 = t * 0.5
    d.line([(o + r, o + r), (o + r + math.sin(a1) * r * 0.75, o + r - math.cos(a1) * r * 0.75)], fill=RED, width=10)
    d.line([(o + r, o + r), (o + r + math.sin(a2) * r * 0.5, o + r - math.cos(a2) * r * 0.5)], fill=INK, width=16)
    d.ellipse([o + r - 14, o + r - 14, o + r + 14, o + r + 14], fill=INK)
    return c

def s_horas(t, D):
    im = bgc((60, 60, 80), t)
    for k, (pi, x, y, a) in enumerate([(3, 200, 900, -15), (21, 850, 880, 12), (37, 300, 1100, 8), (45, 780, 1120, -9), (15, 540, 1000, 3)]):
        put(im, pg(pi, 300), x, y + (1 - ease((t - 0.15 * k) / 0.5)) * 1000, 1, a + 3 * math.sin(t * 2 + k))
    put(im, clock(170, t), W / 2, 560, back(t / 0.4))
    put(im, timg("QUANTAS HORAS", F("lilita", 110), YEL, 10, INK), W / 2, 300, back((t - 0.2) / 0.4))
    return im

def s_corrigindo(t, D):
    im = bgc((245, 240, 235), t)
    for k, (pi, x, y, a) in enumerate([(5, 280, 700, -6), (17, 800, 720, 5), (29, 540, 820, -2)]):
        put(im, pg(pi, 440), x, y, 1, a)
    d = ImageDraw.Draw(im)
    rng = np.random.default_rng(4)
    nmarks = int(14 * ease(t / (D * 0.9)))
    for j in range(nmarks):
        x = int(rng.integers(150, 950)); y = int(rng.integers(450, 1050))
        if j % 2: d.line([(x - 26, y - 26), (x + 26, y + 26)], fill=RED, width=10); d.line([(x - 26, y + 26), (x + 26, y - 26)], fill=RED, width=10)
        else: d.line([(x - 26, y), (x - 6, y + 22), (x + 30, y - 26)], fill=RED, width=10)
    put(im, timg("FOLHA POR FOLHA?", F("lilita", 100), RED, 10, WHITE), W / 2, 320, back(t / 0.4))
    return im

def s_acabou(t, D):
    im = bgc(GREEN, t)
    put(im, timg("ISSO ACABOU!", F("lilita", 140), YEL, 10, INK), W / 2, 330, back(t / 0.4), 3 * math.sin(t * 7) * (1 - ease(t / 1.2)))
    put(im, cover(520), W / 2, 760, back((t - 0.3) / 0.5), -3)
    return im

def s_312b(t, D):
    im = bgc(CREAM, t)
    n = int(312 * ease(t / 1.2))
    put(im, timg(str(n), F("lilita", 300), RED, 14, WHITE), W / 2, 430, back(t / 0.4))
    put(im, timg("ATIVIDADES NOVAS", F("lilita", 90), INK), W / 2, 630, back((t - 0.4) / 0.4))
    for k in range(5):
        put(im, pimg(f"{k+1}º ANO", F("lilita", 48), COLS[k], WHITE), 150 + k * 195, 800, back((t - 1.6 - k * 0.25) / 0.35))
    bottom_pages(im, t, [8, 26, 44], 1100)
    return im

def s_aluno(t, D):
    im = bgc((230, 242, 255), t)
    put(im, pg(23, 580), W / 2, 830 + (1 - ease(t / 0.5)) * 1200, 1, -2)
    put(im, pimg("FOLHA DO ALUNO", F("lilita", 64), BLUE, WHITE), W / 2, 320, back((t - 0.4) / 0.4))
    return im

def s_prof(t, D):
    im = bgc((255, 236, 236), t)
    put(im, pg(22, 580), W / 2 + (1 - ease(t / 0.5)) * 1100, 840, 1, 2)
    put(im, pimg("FOLHA DO PROFESSOR", F("lilita", 64), RED, WHITE), W / 2, 320, back((t - 0.4) / 0.4))
    put(im, pimg("respostas em vermelho", F("lilita", 46), YEL, INK), W / 2, 990, back((t - 1.8) / 0.4))
    return im

def s_codigo(t, D):
    im = bgc(CREAM, t)
    pi = 42; p = page(pi)
    put(im, pg(pi, 580), W / 2, 860, 1, 0)
    # lupa no cabeçalho
    if t > 0.6:
        a = back((t - 0.6) / 0.5)
        zoom = p.crop((10, 10, 470, 150)); R = 210
        z = zoom.resize((int(zoom.width * 2.0), int(zoom.height * 2.0)), Image.LANCZOS)
        circ = Image.new("RGBA", (2 * R, 2 * R), (255, 255, 255, 255)); circ.paste(z, (-10, (2 * R - z.height) // 2))
        m = Image.new("L", (2 * R, 2 * R), 0); ImageDraw.Draw(m).ellipse([0, 0, 2 * R - 1, 2 * R - 1], fill=255); circ.putalpha(m)
        ImageDraw.Draw(circ).ellipse([0, 0, 2 * R - 1, 2 * R - 1], outline=INK, width=22)
        put(im, circ, 400, 640, a)
    n = int(126 * ease((t - 3.8) / 1.0)) if t > 3.8 else 0
    put(im, timg("BNCC" if t < 3.8 else f"{n} CÓDIGOS", F("lilita", 110), RED, 10, WHITE), W / 2, 320, back(t / 0.4))
    return im

TOP = ["reta numérica", "material dourado", "lojinha", "relógios", "termômetros", "plano cartesiano", "gráficos", "roletas"]
def s_montagem(t, D):
    im = bgc(PURPLE, t)
    allp = [4, 10, 8, 2, 6, 14, 20, 18, 12, 16, 24, 30, 28, 32, 26, 34]
    seg = D / len(TOP)
    j = min(len(TOP) - 1, int(t / seg)); lt = t - j * seg
    put(im, pg(allp[(j * 2) % len(allp)], 420), 300, 800, 1, -5)
    put(im, pg(allp[(j * 2 + 1) % len(allp)], 420), 780, 830, 1, 5)
    put(im, pimg(TOP[j], F("lilita", 80), YEL, INK), W / 2, 330, back(lt / 0.3))
    for k in range(j):
        pass
    return im

def s_edit(t, D):
    im = bgc((235, 235, 240), t)
    # janela de editor
    win = Image.new("RGBA", (900, 860), (0, 0, 0, 0)); wd = ImageDraw.Draw(win)
    wd.rounded_rectangle([0, 0, 899, 859], 24, fill=WHITE, outline=(200, 200, 210), width=3)
    wd.rounded_rectangle([0, 0, 899, 70], 24, fill=(200, 70, 40)); wd.rectangle([0, 40, 899, 70], fill=(200, 70, 40))
    text(wd, (40, 35), "PowerPoint", F("nun", 32, "ExtraBold"), WHITE, "lm")
    for k, c in enumerate([(255, 95, 87), (255, 189, 46), (39, 201, 63)]): wd.ellipse([800 + k * 30, 25, 820 + k * 30, 45], fill=c)
    s = sheet(43, 520); win.alpha_composite(s, (190, 100))
    typed = "ESCOLA MUNICIPAL SÃO JOSÉ"[: int(len("ESCOLA MUNICIPAL SÃO JOSÉ") * ease((t - 1.0) / 2.0))] if t > 1.0 else ""
    wd = ImageDraw.Draw(win)
    sc = 520 / page(43).width
    yy = 100 + int(14 * sc * 1.0) + 8
    wd.rectangle([190 + 60, yy, 190 + 470, yy + 26], fill=(255, 250, 200))
    text(wd, (190 + 64, yy + 13), typed + ("|" if int(t * 3) % 2 else ""), F("nun", 20, "Bold"), (20, 60, 160), "lm")
    put(im, win, W / 2, 760, back(t / 0.4))
    put(im, pimg("100% EDITÁVEL", F("lilita", 80), (200, 70, 40), WHITE), W / 2, 300, back((t - 0.2) / 0.4))
    return im

SC = [
 (0.0, 4.6, s_horas, "Quantas horas você já perdeu procurando atividade de matemática que siga a BNCC?"),
 (4.6, 8.1, s_corrigindo, "E depois ainda corrigindo tudo, folha por folha?"),
 (8.1, 11.4, s_acabou, "Com o Combo Matemática Volume 2, isso acabou."),
 (11.4, 15.9, s_312b, "São 312 atividades novas, do 1º ao 5º ano."),
 (15.9, 19.3, s_aluno, "Cada folha tem a versão do aluno, limpa para imprimir,"),
 (19.3, 22.95, s_prof, "e a versão do professor, com todas as respostas em vermelho."),
 (22.95, 30.0, s_codigo, "Em cada gabarito está o código e o texto da habilidade da BNCC: são os 126 códigos de Matemática."),
 (30.0, 38.3, s_montagem, "Tem reta numérica, material dourado, lojinha, relógios, termômetros, plano cartesiano, gráficos e roletas."),
 (38.3, 43.5, s_edit, "Quer mudar um número ou colocar o cabeçalho da sua escola? É só editar no PowerPoint."),
 (43.5, 49.0, s_bonus, "E de bônus: o Mapa da BNCC e Avaliações Diagnósticas do 1º ao 5º ano."),
 (49.0, 54.5, s_cta, "Toque em ver detalhes e conheça o Combo Matemática Volume 2!"),
]

if __name__ == "__main__":
    if sys.argv[1:] == ["stills"]: build("v2", SC, f"{VD}/v2.wav", f"{VD}/m2.wav", "", stills=[])
    else: build("v2", SC, f"{VD}/v2.wav", f"{VD}/m2.wav", f"{VD}/matematica_vol2_video2_gabarito.mp4")
