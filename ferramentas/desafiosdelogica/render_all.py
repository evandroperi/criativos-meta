import sys; sys.path.insert(0, "/home/claude/dl")
from creatives import *

REEL_PG = {'C01':'pinte','C02':'sudoku9','C03':'maze','C04':'x01','C05':'lab_n1','C06':'det_n1','C07':'piramide','C08':'pal_raw','C09':'pir_n3','C10':'quemequem','C11':'cam_raw','C12':'charadas','C13':'magico','C14':'quemequem','C15':'bonus3','C16':'gab_sud','C17':'magico','C18':'caminho','C19':'cert','C20':'detetive'}
CHIPS = [("481 DESAFIOS", RED), ("5 NÍVEIS", PURPLE), ("GABARITO", GREEN), ("BNCC", (40, 150, 240))]

def chips_row(d, cx, y, size, items=CHIPS, maxw=1000):
    f = nun(size, "Black"); ws = [d.textlength(t, font=f) + size*1.3 + size*1.05 for t, c in items]
    gap = size*0.5; total = sum(ws) + gap*(len(ws)-1)
    while total > maxw: size -= 1; f = nun(size, "Black"); ws = [d.textlength(t, font=f) + size*1.3 + size*1.05 for t, c in items]; gap = size*0.5; total = sum(ws) + gap*(len(ws)-1)
    x = cx - total/2
    for (t, c), w in zip(items, ws):
        chip(d, x, y, t, size, c); x += w + gap
    return size*1.75

def kicker(d, x, y, text, size, fill=INK, color=WHITE, anchor="la"):
    f = nun(size, "Black"); tw = d.textlength(text, font=f)
    if anchor == "ma": x -= (tw + size*1.6)/2
    d.rounded_rectangle([x, y, x + tw + size*1.6, y + size*1.8], size*0.9, fill=fill)
    d.text((x + size*0.8, y + size*0.9), text, font=f, fill=color, anchor="lm")

def feed(s):
    W, H = 1080, 1350
    img = bg(W, H, s["bg"][0], s["bg"][1], seed=hash(s["id"]) % 99)
    d = ImageDraw.Draw(img)
    logo(img, 64, 56, 150)
    kicker(d, W - 64, 62, s["kicker"], 26, anchor="la") if False else None
    f = nun(26, "Black"); tw = d.textlength(s["kicker"], font=f)
    kicker(d, W - 64 - tw - 26*1.6, 64, s["kicker"], 26)
    hb = WHITE if s["bg"][0] == YEL else YEL
    y = title_block(d, s["title"], W/2, 170, 960, 96, anchor="ma", hibg=hb)
    if s.get("sub"):
        ss = fit_text(d, s["sub"], lambda z: nun(z, "Bold"), 940, 34)
        d.text((W/2, y + 8), s["sub"], font=nun(ss, "Bold"), fill=(60, 56, 80), anchor="ma"); y += ss + 26
    box = (60, y + 20, W - 60, 1170)
    s["vis"](img, box)
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([0, 1196, W, H], 0, fill=WHITE + (235,))
    chips_row(d, W/2, 1240, 30, maxw=980)
    return img.convert("RGB")

def stories(s):
    W, H = 1080, 1920
    img = bg(W, H, (176, 160, 252), (255, 226, 120), seed=hash(s["id"]) % 77)
    d = ImageDraw.Draw(img)
    card = (54, 250, W - 54, 1560)
    shadow(img, card, radius=44, blur=30, alpha=90)
    d = ImageDraw.Draw(img)
    d.rounded_rectangle(card, 44, fill=WHITE)
    logo(img, 100, 290, 150, plate=False)
    f = nun(26, "Black"); tw = d.textlength(s["kicker"], font=f)
    kicker(d, W - 100 - tw - 26*1.6, 300, s["kicker"], 26)
    y = title_block(d, s["title"], W/2, 420, 900, 104, anchor="ma")
    if s.get("sub"):
        ss = fit_text(d, s["sub"], lambda z: nun(z, "Bold"), 900, 36)
        d.text((W/2, y + 8), s["sub"], font=nun(ss, "Bold"), fill=(60, 56, 80), anchor="ma"); y += ss + 30
    box = (90, y + 20, W - 90, 1420)
    s["vis"](img, box)
    d = ImageDraw.Draw(img)
    chips_row(d, W/2, 1450, 28, maxw=900)
    # pill below card
    pf = lil(52); pt = s["pill"]; pw = d.textlength(pt, font=pf) + 90
    while pw > 960: pf = lil(pf.size - 2); pw = d.textlength(pt, font=pf) + 90
    shadow(img, (W/2 - pw/2, 1590, W/2 + pw/2, 1670), radius=40, blur=12, off=(0, 6), alpha=70)
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([W/2 - pw/2, 1590, W/2 + pw/2, 1670], 40, fill=YEL)
    d.text((W/2, 1630), pt, font=pf, fill=INK, anchor="mm")
    return img.convert("RGB")

def reels(s):
    W, H = 1080, 1920
    img = bg(W, H, (255, 255, 255), s["bg"][1] if s["bg"][0] != WHITE else (240, 236, 255), dots=False)
    d = ImageDraw.Draw(img)
    logo(img, 60, 285, 140, plate=False)
    kicker(d, 230, 300, s["kicker"], 24)
    y = title_block(d, s["title"], 60, 390, 840, 92, anchor="la")
    if s.get("sub"):
        ss = fit_text(d, s["sub"], lambda z: nun(z, "Bold"), 840, 32)
        d.text((60, y + 6), s["sub"], font=nun(ss, "Bold"), fill=(60, 56, 80)); y += ss + 24
    box = (40, y + 10, W - 150, 1250)
    s["vis"](img, box)
    d = ImageDraw.Draw(img)
    # lower part (covered by caption): decorative strip + chips
    chips_row(d, (W - 140)/2, 1290, 28, maxw=880)
    pg = page(REEL_PG.get(s["id"], "sudoku9"))
    w = 860; paste_page(img, pg, (W - 140 - w)/2 + 20, 1380, w, angle=2, radius=18)
    return img.convert("RGB")

def square(s):
    W = H = 1080
    img = Image.new("RGBA", (W, H), WHITE + (255,))
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 330], fill=PURPLE)
    l1, l2 = s["sq"]
    s1 = fit_text(d, l1, lil, 1000, 150); d.text((W/2, 30), l1, font=lil(s1), fill=WHITE, anchor="ma")
    s2 = fit_text(d, l2, lil, 1000, 120); d.text((W/2, 50 + s1*0.98), l2, font=lil(s2), fill=YEL, anchor="ma")
    box = (30, 350, W - 30, 860)
    if s["sqvis"]: s["sqvis"](img, box)
    else:
        sub = Image.new("RGBA", (W, H), (0, 0, 0, 0)); img.alpha_composite(bg(W, 530, s["bg"][0], s["bg"][1], dots=False), (0, 340))
        s["vis"](img, box)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 880, W, H], fill=YEL)
    d.text((40, 980), "481 DESAFIOS", font=lil(96), fill=INK, anchor="lm")
    logo(img, W - 30, 920, 230, plate=False, anchor="ra")
    return img.convert("RGB")

if __name__ == "__main__":
    only = sys.argv[1:]
    for s in S:
        if only and s["id"] not in only: continue
        for fn, nm in [(feed, "feed_4x5"), (stories, "stories_9x16"), (reels, "reels_9x16"), (square, "quadrado_1x1")]:
            fn(s).save(OUT + f"{s['id']}_{nm}.png")
        print(s["id"], "ok")
