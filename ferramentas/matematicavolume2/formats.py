from lib import *
import sys

QD = {
 "M01": ("MATEMÁTICA", "1º AO 5º ANO", "312 ATIVIDADES NOVAS", GAB[0]),
 "M02": ("A CONTA", "DO ANO TODO", "60+60+64+64+64 = 312", GAB[7]),
 "M03": ("MATEMÁTICA", "VOLUME 2", "312 ATIVIDADES + GABARITO", GAB[2]),
 "M04": ("CORRIJA", "EM MINUTOS", "GABARITO EM VERMELHO", GAB[1]),
 "M05": ("ALUNO +", "PROFESSOR", "2 VERSÕES DE CADA FOLHA", GAB[3]),
 "M06": ("126 CÓDIGOS", "DA BNCC", "NO GABARITO DE CADA FOLHA", GAB[20]),
 "M07": ("5 CADERNOS", "1 POR ANO", "312 ATIVIDADES NOVAS", GAB[12]),
 "M08": ("MATEMÁTICA", "VOLUME 2", "PDF + POWERPOINT EDITÁVEL", GAB[9]),
 "M09": ("312", "ATIVIDADES", "MATEMÁTICA 1º AO 5º · VOL. 2", GAB[5]),
 "M10": ("CHEGOU O", "VOLUME 2", "MATEMÁTICA 1º AO 5º ANO", GAB[11]),
 "M11": ("NOVIDADE:", "VOLUME 2", "MATEMÁTICA 1º AO 5º ANO", GAB[15]),
 "M12": ("7 × 8 = ?", "MATEMÁTICA", "312 ATIVIDADES COM GABARITO", GAB[13]),
 "M13": ("MATEMÁTICA", "PRONTA", "312 ATIVIDADES + BNCC", GAB[19]),
 "M14": ("1º AO 5º", "MATEMÁTICA", "312 ATIVIDADES NOVAS", GAB[18]),
 "M15": ("TEM SIM!", "MATEMÁTICA", "VOLUME 2 · 1º AO 5º ANO", GAB[16]),
 "M16": ("DO 1º", "AO 5º ANO", "MATEMÁTICA VOLUME 2", GAB[6]),
 "M17": ("MATEMÁTICA", "VOLUME 2", "312 ATIVIDADES NOVAS", GAB[23]),
 "M18": ("NOVO", "VOLUME 2", "COMBO MATEMÁTICA 1º AO 5º", GAB[4]),
 "M19": ("MATEMÁTICA", "DO ANO TODO", "312 ATIVIDADES NOVAS", GAB[8]),
 "M20": ("312", "ATIVIDADES", "MATEMÁTICA 1º AO 5º · VOL. 2", GAB[24]),
}
BANDS = [BLUE, GREEN, RED, PURPLE, (230, 110, 20)]

def stories(code):
    W, H = 1080, 1920
    img = grad(W, H, (190, 225, 255), (255, 236, 150))
    f = Image.open(f"{OUT}/{code}_feed_4x5.png").convert("RGBA").resize((900, 1125), Image.LANCZOS)
    card = Image.new("RGBA", (940, 1165), (255, 255, 255, 255)); card.alpha_composite(f, (20, 20)); card = round_corners(card, 36)
    shadow_paste(img, card, (70, 250), blur=24, off=(0, 16), alpha=110)
    pill(img, (W // 2, 1520), "312 atividades novas com gabarito", F("lilita", 50), YEL, INK)
    img.convert("RGB").save(f"{OUT}/{code}_stories_9x16.png")

def reels(code):
    W, H = 1080, 1920
    img = Image.new("RGBA", (W, H), (255, 255, 255, 255))
    f = Image.open(f"{OUT}/{code}_feed_4x5.png").convert("RGBA")
    h = 1000; w = int(1080 * h / 1350)
    f = f.resize((w, h), Image.LANCZOS)
    x = (W - 140 - w) // 2 + 10
    # folha real por baixo da legenda
    p = sheet(QD[code][3], 860); p = p.crop((0, 0, 860, 700))
    shadow_paste(img, p, ((W - 860) // 2, 1250), blur=14, alpha=90)
    shadow_paste(img, round_corners(f, 28), (x, 250), blur=18, off=(0, 10), alpha=90)
    img.convert("RGB").save(f"{OUT}/{code}_reels_9x16.png")

def quad(code, idx):
    W = H = 1080
    l1, l2, bot, pi = QD[code]
    band = BANDS[idx % len(BANDS)]
    img = Image.new("RGBA", (W, H), (255, 255, 255, 255)); d = ImageDraw.Draw(img)
    p = page(pi); cr = p.crop((0, 120, p.width, 120 + int(p.width * 560 / 1080)))
    cr = cr.resize((W, 560), Image.LANCZOS); img.paste(cr, (0, 345))
    d.rectangle([0, 0, W, 345], fill=band)
    text(d, (W // 2, 105), l1, fit(l1, "lilita", W - 70, 150), WHITE, "mm")
    text(d, (W // 2, 255), l2, fit(l2, "lilita", W - 70, 150), YEL, "mm")
    d.rectangle([0, 905, W, H], fill=YEL)
    text(d, (40, 992), bot, fit(bot, "lilita", 760, 70), INK, "lm")
    l = logo(190); img.alpha_composite(l, (W - l.width - 30, 992 - l.height // 2))
    img.convert("RGB").save(f"{OUT}/{code}_quadrado_1x1.png")

if __name__ == "__main__":
    codes = sys.argv[1:] or list(QD)
    for i, c in enumerate(sorted(QD)):
        if c in codes: stories(c); reels(c); quad(c, i)
