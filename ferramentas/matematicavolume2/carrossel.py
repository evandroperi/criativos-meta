from lib import *
from c3 import ANOS, wrap
W = H = 1080
CO = f"{D}/out/carrossel"; os.makedirs(CO, exist_ok=True)
COLS = [RED, ORANGE, GREEN2, BLUE, PURPLE]

def base(bg=(255, 255, 255)):
    return Image.new("RGBA", (W, H), bg + (255,))

def footer(img, n, total=10, color=GREEN):
    d = ImageDraw.Draw(img)
    d.rectangle([0, H - 70, W, H], fill=color)
    text(d, (40, H - 35), "COMBO MATEMÁTICA · 1º AO 5º · VOLUME 2", F("lilita", 34), WHITE, "lm")
    text(d, (W - 40, H - 35), f"{n}/{total}  ›", F("lilita", 36), YEL, "rm")

def card1():
    img = grad(W, H, (27, 67, 50), (12, 38, 28)); d = ImageDraw.Draw(img)
    c = round_corners(capa().resize((520, 520)).convert("RGBA"), 30)
    shadow_paste(img, rot(c, -4), (500, 300), blur=30, alpha=180)
    text(d, (60, 90), "CHEGOU O", F("lilita", 70), YEL)
    text(d, (60, 165), "VOLUME 2", F("lilita", 130), WHITE)
    text(d, (60, 330), "da Matemática", F("lilita", 56), WHITE)
    text(d, (60, 400), "1º ao 5º ano", F("lilita", 56), YEL)
    y = 520
    for l in ["312 atividades", "NOVAS, com", "gabarito e", "códigos BNCC"]:
        text(d, (60, y), l, F("nun", 46, "ExtraBold"), WHITE); y += 60
    pill(img, (250, 860), "ARRASTE PARA O LADO  →", F("lilita", 42), YEL, INK)
    put_logo(img, "tr", 140)
    img.convert("RGB").save(f"{CO}/C01.png")

def card_ano(k):
    ano, n, txt = ANOS[k]; c = COLS[k]
    img = base((250, 250, 252)); d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 200], fill=c)
    text(d, (50, 30), ano, F("lilita", 120), WHITE)
    text(d, (W - 300, 100), n, F("lilita", 130), YEL, "rm")
    text(d, (W - 50, 100), "ATIVIDADES", F("lilita", 40), WHITE, "rm")
    y = 222
    for l in wrap(d, txt, F("nun", 34, "Bold"), 980)[:2]:
        text(d, (54, y), l, F("nun", 34, "Bold"), INK); y += 42
    g = YEAR_GAB[k + 1][1]; a = YEAR_ALU[k + 1][1]
    s1 = rot(sheet(a, 400), -3); s2 = rot(sheet(g, 400), 3)
    shadow_paste(img, s1, (70, 320), blur=14, alpha=100); shadow_paste(img, s2, (590, 325), blur=14, alpha=100)
    pill(img, (280, 945), "folha do aluno", F("lilita", 34), BLUE, WHITE)
    pill(img, (800, 950), "gabarito + BNCC", F("lilita", 34), RED, WHITE)
    footer(img, k + 2)
    img.convert("RGB").save(f"{CO}/C{k+2:02d}.png")

def card7():
    img = base((255, 245, 245)); d = ImageDraw.Draw(img)
    text(d, (W // 2, 80), "O gabarito vem pronto", F("lilita", 74), INK, "mm")
    text(d, (W // 2, 160), "resposta em vermelho + código da BNCC", F("nun", 40, "ExtraBold"), RED, "mm")
    p = page(26)
    top = p.crop((0, 0, p.width, 560)).resize((980, int(560 * 980 / p.width)), Image.LANCZOS).convert("RGBA")
    shadow_paste(img, round_corners(top, 18), (50, 230), blur=16, alpha=100)
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([46, 226, 1034, 226 + int(150 * 980 / p.width) + 8], 16, outline=RED, width=8)
    text(d, (W // 2, 900), "Corrigir fica rápido, e o planejamento", F("nun", 40, "Bold"), INK, "mm")
    text(d, (W // 2, 950), "já sai com as habilidades da BNCC.", F("nun", 40, "Bold"), INK, "mm")
    footer(img, 7, color=RED)
    img.convert("RGB").save(f"{CO}/C07.png")

def card8():
    img = grad(W, H, (232, 242, 255), (255, 255, 255)); d = ImageDraw.Draw(img)
    text(d, (60, 70), "BÔNUS 1", F("lilita", 60), RED)
    text(d, (60, 140), "Guia do Professor", F("lilita", 84), INK)
    text(d, (60, 240), "com o Mapa da BNCC", F("lilita", 64), BLUE)
    text(d, (60, 330), "em que página está cada", F("nun", 40, "Bold"), INK)
    text(d, (60, 380), "um dos 126 códigos", F("nun", 40, "Bold"), INK)
    s1 = rot(sheet(52, 420), -4); s2 = rot(sheet(56, 420), 4)
    shadow_paste(img, s1, (120, 460), blur=14, alpha=110); shadow_paste(img, s2, (540, 430), blur=14, alpha=110)
    footer(img, 8, color=BLUE)
    img.convert("RGB").save(f"{CO}/C08.png")

def card9():
    img = grad(W, H, (255, 248, 225), (255, 255, 255)); d = ImageDraw.Draw(img)
    text(d, (60, 70), "BÔNUS 2", F("lilita", 60), RED)
    text(d, (60, 140), "Avaliações Diagnósticas", fit("Avaliações Diagnósticas", "lilita", 960, 84), INK)
    text(d, (60, 240), "do 1º ao 5º ano", F("lilita", 64), ORANGE)
    text(d, (60, 330), "com gabarito e ficha da turma", F("nun", 40, "Bold"), INK)
    for k, (pi, a, x, y) in enumerate([(53, -5, 60, 420), (54, 1, 370, 400), (55, 5, 680, 420)]):
        s = rot(sheet(pi, 340), a); shadow_paste(img, s, (x, y), blur=14, alpha=110)
    footer(img, 9, color=ORANGE)
    img.convert("RGB").save(f"{CO}/C09.png")

def card10():
    img = grad(W, H, (27, 67, 50), (12, 38, 28)); d = ImageDraw.Draw(img)
    text(d, (W // 2, 90), NAME1, F("lilita", 90), WHITE, "mm")
    text(d, (W // 2, 180), NAME2, F("lilita", 56), YEL, "mm")
    items = ["312 atividades NOVAS (não repetem o Volume 1)", "5 cadernos: 1 para cada ano", "Gabarito com resposta e código BNCC",
             "Os 126 códigos de Matemática", "PDF pronto + PowerPoint 100% editável", "Bônus: Mapa da BNCC e Avaliações"]
    y = 280
    for it in items:
        d.rounded_rectangle([80, y, 140, y + 60], 14, fill=YEL); d.line([(94, y + 30), (106, y + 44), (128, y + 16)], fill=INK, width=8)
        text(d, (170, y + 30), it, fit(it, "nun", 850, 44, "ExtraBold"), WHITE, "lm"); y += 92
    pill(img, (W // 2, 900), "TOQUE EM VER DETALHES", F("lilita", 56), YEL, INK)
    put_logo(img, (W // 2 - 99, 975), 170)
    img.convert("RGB").save(f"{CO}/C10.png")

if __name__ == "__main__":
    card1()
    for k in range(5): card_ano(k)
    card7(); card8(); card9(); card10()
    ims = [Image.open(f"{CO}/C{i:02d}.png").resize((360, 360)) for i in range(1, 11)]
    c = Image.new("RGB", (5 * 370 + 10, 2 * 370 + 10), (235, 235, 240))
    for i, im in enumerate(ims): c.paste(im, (10 + (i % 5) * 370, 10 + (i // 5) * 370))
    c.save(f"{D}/carrossel_previa.jpg", quality=88)
