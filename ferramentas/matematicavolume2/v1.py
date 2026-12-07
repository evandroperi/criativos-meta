from vlib import *
import sys
COLS = [RED, ORANGE, GREEN2, BLUE, PURPLE]
CAPA = capa().convert("RGBA")
_cv = {}
def cover(w):
    if w not in _cv:
        c = round_corners(CAPA.resize((w, w), Image.LANCZOS), int(w * 0.05)); pad = 30
        b = Image.new("RGBA", (w + 2 * pad, w + 2 * pad), (0, 0, 0, 0)); sh = Image.new("RGBA", b.size, (0, 0, 0, 0))
        ImageDraw.Draw(sh).rounded_rectangle([pad + 8, pad + 16, pad + w + 8, pad + w + 16], 30, fill=(0, 0, 0, 120))
        b.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14))); b.alpha_composite(c, (pad, pad)); _cv[w] = b
    return _cv[w]

def bottom_pages(im, t, ids, y=1500):
    for k, pi in enumerate(ids):
        put(im, pg(pi, 330), 180 + k * 360, y + 20 * math.sin(t * 1.5 + k), 1, [-6, 3, 7][k % 3])

def s_hook(t, D):
    im = bgc(GREEN, t)
    for k, (pi, x, a) in enumerate([(9, 230, -12), (19, 540, 4), (29, 850, 12)]):
        yy = 1000 + (1 - ease((t - 0.2 * k) / 0.7)) * 1200
        put(im, pg(pi, 380), x, yy, 1, a)
    put(im, timg("PROFESSORA,", F("lilita", 120), YEL, 10, INK), W / 2, 330, back(t / 0.4))
    put(im, timg("a matemática do", F("lilita", 80), WHITE, 8, INK), W / 2, 460, back((t - 0.6) / 0.4))
    put(im, timg("ANO INTEIRO", F("lilita", 130), WHITE, 10, INK), W / 2, 580, back((t - 0.9) / 0.4))
    put(im, pimg("JÁ ESTÁ PRONTA!", F("lilita", 70), RED, WHITE), W / 2, 720, back((t - 1.8) / 0.4))
    return im

def s_chegou(t, D):
    im = bgc(YEL, t)
    put(im, timg("CHEGOU!", F("lilita", 170), RED, 12, WHITE), W / 2, 330, back(t / 0.5), 4 * math.sin(t * 7) * (1 - ease(t / 1.5)))
    put(im, cover(560), W / 2, 760, back((t - 0.3) / 0.6) * (1 + 0.02 * math.sin(t * 3)), -3)
    put(im, pimg("VOLUME 2", F("lilita", 72), GREEN, WHITE), W / 2 + 230, 1040, back((t - 1.6) / 0.4), -6)
    bottom_pages(im, t, [4, 10, 6])
    return im

def s_312(t, D):
    im = bgc(CREAM, t)
    n = int(312 * ease(t / 1.4))
    put(im, timg(str(n), F("lilita", 300), RED, 14, WHITE), W / 2, 420, back(t / 0.4))
    put(im, timg("ATIVIDADES NOVAS", F("lilita", 90), INK), W / 2, 620, back((t - 0.5) / 0.4))
    put(im, pimg("diferentes do Volume 1", F("lilita", 52), INK, YEL), W / 2, 740, back((t - 2.2) / 0.4))
    for k in range(5):
        a = back((t - 3.4 - k * 0.25) / 0.4)
        b = Image.new("RGBA", (170, 200), (0, 0, 0, 0)); bd = ImageDraw.Draw(b)
        bd.rounded_rectangle([0, 0, 169, 199], 24, fill=COLS[k]); bd.rectangle([0, 0, 24, 199], fill=tuple(max(0, c - 50) for c in COLS[k]))
        text(bd, (97, 80), f"{k+1}º", F("lilita", 70), WHITE, "mm"); text(bd, (97, 150), "ANO", F("lilita", 40), WHITE, "mm")
        put(im, b, 150 + k * 195, 940, a, [-4, 3, -2, 4, -3][k])
    bottom_pages(im, t, [24, 30, 38], 1560)
    return im

ANO_TOP = [["números até 100", "contas com dominós", "sólidos", "calendário"],
           ["material dourado", "conta armada", "dobro e metade", "relógio"],
           ["tabuadas", "multiplicação", "divisão", "frações", "dinheiro"],
           ["decimais", "divisão pela chave", "ângulos", "simetria", "área"],
           ["porcentagem", "plano cartesiano", "volume", "probabilidade"]]
NUM = [60, 60, 64, 64, 64]
def s_ano(k):
    def fn(t, D):
        c = COLS[k]; im = bgc(tuple(min(255, int(v * 0.25 + 255 * 0.75)) for v in c), t)
        d = ImageDraw.Draw(im); d.rectangle([0, 250, W, 430], fill=c)
        put(im, timg(f"{k+1}º ANO", F("lilita", 130), WHITE, 0), 300, 340, back(t / 0.4))
        put(im, timg(f"{NUM[k]} atividades", F("lilita", 64), YEL), 790, 345, back((t - 0.2) / 0.4))
        ids = [YEAR_GAB[k + 1][0], YEAR_ALU[k + 1][2], YEAR_GAB[k + 1][3]]
        seg = D / 3
        for j, pi in enumerate(ids):
            lt = t - j * seg
            if lt < -0.4 or lt > seg + 0.5: continue
            x = W / 2 + (1 - ease(lt / 0.45)) * W - ease((lt - seg) / 0.45) * W
            put(im, pg(pi, 520), x - 160, 850, 1 + 0.03 * max(0, lt) / seg, 0)
        tops = ANO_TOP[k]
        for j, s in enumerate(tops):
            a = back((t - 0.4 - j * (D * 0.8 / len(tops))) / 0.35)
            put(im, pimg(s, F("lilita", 40), WHITE, c), 880, 520 + j * 105, a)
        return im
    return fn

def s_aluno_prof(t, D):
    im = bgc((245, 245, 250), t)
    put(im, pg(13, 470), 290 - (1 - ease(t / 0.5)) * 700, 700, 1, -3)
    put(im, pg(12, 470), 790 + (1 - ease((t - 2.4) / 0.5)) * 700, 720, 1, 3)
    put(im, pimg("FOLHA DO ALUNO", F("lilita", 46), BLUE, WHITE), 290, 340, back((t - 0.3) / 0.4))
    put(im, pimg("FOLHA DO PROFESSOR", F("lilita", 46), RED, WHITE), 790, 340, back((t - 2.6) / 0.4))
    if t > 5.0:
        a = ease((t - 5.0) / 0.4)
        d = ImageDraw.Draw(im); x0, y0 = 590, 420
        d.rounded_rectangle([x0, y0, x0 + 400, y0 + 110], 14, outline=RED + (int(255 * a),), width=8)
        put(im, pimg("código BNCC", F("lilita", 40), YEL, INK), 790, 1020, back((t - 5.2) / 0.4))
    return im

def s_126(t, D):
    im = bgc(GREEN, t)
    n = int(126 * ease(t / 1.2))
    put(im, timg(str(n), F("lilita", 280), YEL, 12, INK), W / 2, 420, back(t / 0.4))
    put(im, timg("CÓDIGOS DA BNCC", F("lilita", 90), WHITE, 8, INK), W / 2, 610, back((t - 0.4) / 0.4))
    put(im, pimg("PDF PRONTO", F("lilita", 56), WHITE, GREEN), W / 2 - 230, 800, back((t - 2.8) / 0.4), -3)
    put(im, pimg("POWERPOINT EDITÁVEL", F("lilita", 56), YEL, INK), W / 2 + 120, 930, back((t - 3.8) / 0.4), 2)
    bottom_pages(im, t, [16, 22, 46], 1540)
    return im

def s_bonus(t, D):
    im = bgc((255, 240, 245), t)
    put(im, timg("+ 2 BÔNUS", F("lilita", 140), RED, 10, WHITE), W / 2, 330, back(t / 0.4), 3 * math.sin(t * 5) * (1 - ease(t / 1.2)))
    put(im, pg(52, 400), 300, 760, back((t - 1.2) / 0.5), -5)
    put(im, pg(54, 400), 780, 780, back((t - 3.8) / 0.5), 5)
    put(im, pimg("MAPA DA BNCC", F("lilita", 44), BLUE, WHITE), 300, 1050, back((t - 1.6) / 0.4))
    put(im, pimg("AVALIAÇÕES DIAGNÓSTICAS", F("lilita", 40), ORANGE, WHITE), 760, 1070, back((t - 4.2) / 0.4))
    return im

def s_cta(t, D):
    im = bgc(YEL, t)
    put(im, timg("COMBO MATEMÁTICA", F("lilita", 100), GREEN, 8, WHITE), W / 2, 320, back(t / 0.4))
    put(im, timg("1º AO 5º ANO · VOLUME 2", F("lilita", 64), RED, 6, WHITE), W / 2, 430, back((t - 0.2) / 0.4))
    put(im, cover(420), W / 2, 720, back((t - 0.4) / 0.5) * (1 + 0.02 * math.sin(t * 4)), -3)
    pulse = 1 + 0.05 * math.sin(max(0, t - 1) * 6)
    put(im, pimg("TOQUE EM VER DETALHES", F("lilita", 64), INK, YEL), W / 2, 1010, back((t - 1.0) / 0.4) * pulse)
    return im

SC = [
 (0.0, 3.45, s_hook, "Professora, a matemática do ano inteiro já está pronta."),
 (3.45, 7.45, s_chegou, "Chegou o Combo Matemática do 1º ao 5º ano, Volume 2!"),
 (7.45, 13.6, s_312, "São 312 atividades novas, diferentes do Volume 1, com um caderno para cada ano."),
 (13.6, 19.15, s_ano(0), "No 1º ano: números até 100, contas com dominós, sólidos e calendário."),
 (19.15, 24.75, s_ano(1), "No 2º: material dourado, conta armada, dobro e metade e relógio."),
 (24.75, 30.55, s_ano(2), "No 3º: tabuadas, multiplicação, divisão, frações e dinheiro."),
 (30.55, 36.65, s_ano(3), "No 4º: decimais, divisão pela chave, ângulos, simetria e área."),
 (36.65, 42.35, s_ano(4), "E no 5º: porcentagem, plano cartesiano, volume e probabilidade."),
 (42.35, 50.5, s_aluno_prof, "Cada atividade vem com a folha do aluno, limpa para imprimir, e a folha do professor, com a resposta em vermelho e o código da BNCC."),
 (50.5, 56.1, s_126, "São os 126 códigos de Matemática, em PDF pronto e PowerPoint editável."),
 (56.1, 62.5, s_bonus, "E ainda tem 2 bônus: o Guia do Professor com o Mapa da BNCC e as Avaliações Diagnósticas."),
 (62.5, 67.5, s_cta, "Toque em ver detalhes e veja as páginas por dentro!"),
]

if __name__ == "__main__":
    if sys.argv[1:] == ["stills"]: build("v1", SC, f"{VD}/v1.wav", f"{VD}/m1.wav", "", stills=[])
    else: build("v1", SC, f"{VD}/v1.wav", f"{VD}/m1.wav", f"{VD}/matematica_vol2_video1_ano_inteiro.mp4")
