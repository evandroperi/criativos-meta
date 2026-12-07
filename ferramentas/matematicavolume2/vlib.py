import sys, os, math, subprocess
sys.path.insert(0, "/home/claude/mv2ads")
from lib import *
W, H, FPS = 1080, 1920, 30
VD = "/home/claude/mv2ads/vid"

def ease(t): t = max(0, min(1, t)); return 1 - (1 - t) ** 3
def back(t):
    t = max(0, min(1, t)); c1 = 1.70158; c3 = c1 + 1; return 1 + c3 * (t - 1) ** 3 + c1 * (t - 1) ** 2

_pc = {}
def pg(i, w, frame=True):
    k = (i, w)
    if k not in _pc:
        s = sheet(i, w); pad = 30
        c = Image.new("RGBA", (s.width + 2 * pad, s.height + 2 * pad), (0, 0, 0, 0))
        sh = Image.new("RGBA", c.size, (0, 0, 0, 0))
        ImageDraw.Draw(sh).rectangle([pad + 8, pad + 14, pad + s.width + 8, pad + s.height + 14], fill=(0, 0, 0, 100))
        c.alpha_composite(sh.filter(ImageFilter.GaussianBlur(12))); c.alpha_composite(s, (pad, pad)); _pc[k] = c
    return _pc[k]

def put(img, src, cx, cy, scale=1, angle=0, alpha=1):
    if scale <= 0.01 or alpha <= 0: return
    s = src
    if abs(scale - 1) > 1e-3: s = s.resize((max(1, int(s.width * scale)), max(1, int(s.height * scale))), Image.BILINEAR)
    if angle: s = s.rotate(angle, resample=Image.BILINEAR, expand=True)
    if alpha < 1:
        s = s.copy(); s.putalpha(s.getchannel("A").point(lambda v: int(v * alpha)))
    img.alpha_composite(s, (int(cx - s.width / 2), int(cy - s.height / 2)))

_tx = {}
def timg(s, f, fill, stroke=0, sf=INK):
    k = (s, f.path, f.size, fill, stroke, sf)
    if k not in _tx:
        d = ImageDraw.Draw(Image.new("RGBA", (1, 1))); b = d.textbbox((0, 0), s, font=f, stroke_width=stroke)
        im = Image.new("RGBA", (b[2] - b[0] + 20, b[3] - b[1] + 20), (0, 0, 0, 0))
        ImageDraw.Draw(im).text((10 - b[0], 10 - b[1]), s, font=f, fill=fill, stroke_width=stroke, stroke_fill=sf); _tx[k] = im
    return _tx[k]

def pimg(s, f, bg, fg, padx=34, pady=18):
    k = ("p", s, f.path, f.size, bg, fg)
    if k not in _tx:
        tmp = Image.new("RGBA", (10, 10)); _tx[k] = None
        d = ImageDraw.Draw(tmp); l, t, r, b = d.textbbox((0, 0), s, font=f, anchor="lt")
        w = r - l + 2 * padx; h = b - t + 2 * pady
        im = Image.new("RGBA", (w + 12, h + 14), (0, 0, 0, 0)); dd = ImageDraw.Draw(im)
        dd.rounded_rectangle([5, 9, w + 5, h + 9], h // 2, fill=(0, 0, 0, 70))
        dd.rounded_rectangle([0, 0, w, h], h // 2, fill=bg); dd.text((padx - l, pady - t), s, font=f, fill=fg, anchor="lt"); _tx[k] = im
    return _tx[k]

LOGO = None
def vlogo(img):
    global LOGO
    if LOGO is None:
        l = logo(150); b = Image.new("RGBA", (l.width + 28, l.height + 20), (0, 0, 0, 0))
        ImageDraw.Draw(b).rounded_rectangle([0, 0, b.width - 1, b.height - 1], 22, fill=(255, 255, 255, 245)); b.alpha_composite(l, (14, 10)); LOGO = b
    img.alpha_composite(LOGO, (W - LOGO.width - 30, 140))

def bgc(col, t=0, dots=True):
    im = Image.new("RGBA", (W, H), col + (255,))
    if dots:
        d = ImageDraw.Draw(im); c = tuple(max(0, v - 16) for v in col)
        o = (t * 24) % 90
        for y in range(0, H + 90, 90):
            for x in range(-90, W + 90, 90): d.ellipse([x + o - 6, y - 6, x + o + 6, y + 6], fill=c)
    return im

KEY = {"312", "126", "NOVAS", "GABARITO", "BNCC", "VOLUME", "2", "EDITÁVEL", "BÔNUS", "PRONTA", "VERMELHO", "MATEMÁTICA", "DETALHES", "ACABOU", "HORAS"}
def caption(img, text, t, D, y=1150):
    """legenda em blocos de até 3 palavras, uma palavra destacada por vez"""
    words = text.split(); n = len(words)
    if n == 0: return
    wts = [max(2, len(w)) for w in words]; tot = sum(wts); span = D * 0.95
    acc = 0; cur = n - 1
    for i, w in enumerate(wts):
        acc += w
        if t < span * acc / tot: cur = i; break
    g0 = (cur // 3) * 3; grp = words[g0:g0 + 3]
    f = F("lilita", 84)
    d = ImageDraw.Draw(img)
    lens = [d.textlength(w, font=f) for w in grp]; sp = 44; tw = sum(lens) + sp * (len(grp) - 1)
    if tw > W - 80:
        f = F("lilita", int(84 * (W - 80) / tw)); lens = [d.textlength(w, font=f) for w in grp]; tw = sum(lens) + sp * (len(grp) - 1)
    x = (W - tw) / 2
    for j, w in enumerate(grp):
        idx = g0 + j
        clean = w.strip(",.!?:;").upper()
        col = YEL if (clean in KEY or idx == cur) else WHITE
        sc = 1.12 if idx == cur else 1.0
        im = timg(w, f, col, 9, INK)
        put(img, im, x + lens[j] / 2, y, sc)
        x += lens[j] + sp

def render_scene(fn, D, path, text):
    n = int(round(D * FPS))
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", path + ".tmp.mp4"], stdin=subprocess.PIPE)
    for i in range(n):
        t = i / FPS
        im = fn(t, D)
        if text: caption(im, text, t, D)
        vlogo(im)
        p.stdin.write(im.convert("RGB").tobytes())
    p.stdin.close(); p.wait()
    if p.returncode == 0: os.replace(path + ".tmp.mp4", path)

def build(name, scenes, voice, music, outname, only=None, stills=None):
    os.makedirs(f"{VD}/{name}", exist_ok=True)
    files = []
    for k, (t0, t1, fn, text) in enumerate(scenes):
        D = t1 - t0; path = f"{VD}/{name}/sc{k:02d}.mp4"; files.append(path)
        if stills is not None:
            if k in stills or not stills:
                for frac in (0.15, 0.6, 0.95):
                    t = D * frac; im = fn(t, D); caption(im, text, t, D) if text else None; vlogo(im)
                    im.convert("RGB").resize((360, 640)).save(f"{VD}/{name}/still_{k:02d}_{int(frac*100)}.jpg")
            continue
        if only is not None and k not in only and os.path.exists(path): continue
        render_scene(fn, D, path, text)
    if stills is not None: return
    with open(f"{VD}/{name}/list.txt", "w") as f:
        for p in files: f.write(f"file '{p}'\n")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", f"{VD}/{name}/list.txt", "-c", "copy", f"{VD}/{name}/mudo.mp4"], check=True)
    total = scenes[-1][1]
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{VD}/{name}/mudo.mp4", "-i", voice, "-i", music,
                    "-filter_complex", f"[1:a]adelay=0|0,aresample=48000,pan=stereo|c0=c0|c1=c0,loudnorm=I=-14:TP=-1.5[v];[2:a]aresample=48000,volume=0.16,atrim=0:{total}[m];[v][m]amix=inputs=2:duration=longest:normalize=0,atrim=0:{total}[a]",
                    "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", outname], check=True)
