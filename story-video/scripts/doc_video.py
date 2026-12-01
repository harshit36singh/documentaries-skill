"""Documentary: 'Did Feminism Kill Korea's Birth Rate?'  Detailed Animation2 chapters + photo/chart data shots.
python doc_video.py stills        -> stills.jpg (middle frame of every shot)
python doc_video.py               -> doc_final.mp4 (uses voices_doc/vo_XX.wav if present, else estimated timing)"""
import json, math, os, random, subprocess, sys, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops, ImageOps
import cast_doc as CD
import doc_lines

W, H, FPS, SS = 1920, 1080, 30, 2
HERE = os.path.dirname(os.path.abspath(__file__))
IMG = os.environ.get("IMG") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "img")
VDIR = os.path.join(HERE, "voices_doc")
OUTC = "#1a1410"
SERIF = (lambda p: p if os.path.exists(p) else os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts", "DejaVuSerif-Bold.ttf"))("/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf")
SANS = (lambda p: p if os.path.exists(p) else os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts", "DejaVuSans-Bold.ttf"))("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf")
SANSR = (lambda p: p if os.path.exists(p) else os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts", "DejaVuSans.ttf"))("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf")
_fc = {}
def F(p, s):
    if (p, s) not in _fc: _fc[(p, s)] = ImageFont.truetype(p, s)
    return _fc[(p, s)]
def ease(x): x = max(0., min(1., x)); return x * x * (3 - 2 * x)
def back(x):
    x = max(0., min(1., x)); c = 1.6; return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2

# ---------------- 2x drawing helpers ----------------
class Big:
    def __init__(s, col="#000000"):
        s.im = Image.new("RGB", (W * SS, H * SS), col); s.d = ImageDraw.Draw(s.im)
    def P(s, pts, fill, w=4): s.d.polygon([(x * SS, y * SS) for x, y in pts], fill=fill, outline=OUTC if w else None, width=w * SS)
    def R(s, x0, y0, x1, y1, fill, w=4): s.P([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill, w)
    def E(s, b, fill, w=4): s.d.ellipse([v * SS for v in b], fill=fill, outline=OUTC if w else None, width=w * SS)
    def L(s, pts, w=4, fill=OUTC): s.d.line([(x * SS, y * SS) for x, y in pts], fill=fill, width=int(w * SS), joint="curve")
    def T(s, xy, txt, font, fill, anchor="mm"): s.d.text((xy[0] * SS, xy[1] * SS), txt, font=F(font[0], font[1] * SS), fill=fill, anchor=anchor)
    def grad(s, top, bot, y0=0, y1=H):
        for y in range(y0, y1, 4):
            k = (y - y0) / max(1, y1 - y0); c = tuple(int(top[i] + (bot[i] - top[i]) * k) for i in range(3))
            s.d.rectangle([0, y * SS, W * SS, (y + 4) * SS], fill=c)
    def done(s): return s.im.resize((W, H), Image.LANCZOS)

def sh(c, k=.75): return CD.sh(c, k) if isinstance(c, str) else tuple(int(v * k) for v in c)

def sepia(img):
    g = ImageOps.autocontrast(img.convert("L"), cutoff=1).convert("RGB")
    return ImageChops.multiply(g, Image.new("RGB", img.size, (236, 206, 160)))

rng0 = np.random.default_rng(4)
GRAIN = Image.fromarray(np.clip(rng0.normal(128, 9, (H // 2, W // 2)), 0, 255).astype(np.uint8)).resize((W, H))
def finish_bg(img):  # bake grain once
    g = Image.merge("RGB", (GRAIN, GRAIN, GRAIN))
    return ImageChops.overlay(img.convert("RGB"), g)

yy, xx = np.mgrid[0:H, 0:W]
_r = np.sqrt(((xx - W / 2) / (W * .62)) ** 2 + ((yy - H / 2) / (H * .62)) ** 2)
VIG = Image.fromarray(np.dstack([np.full((H, W), 11, np.uint8), np.full((H, W), 8, np.uint8), np.full((H, W), 6, np.uint8),
                                 (np.clip((_r - .55) / .55, 0, 1) ** 1.6 * 200).astype(np.uint8)]), "RGBA")

# ---------------- characters (cached sprites) ----------------
_spr = {}
def bust_sprite(key, expr="neutral", blink=False, sepia_tone=False):
    k = (key, expr, blink, sepia_tone)
    if k not in _spr:
        im = Image.new("RGBA", (900 * SS, 1000 * SS)); d = ImageDraw.Draw(im)
        CD.bust(d, 450, 990, CD.CAST[key], expr=expr, blink=blink)
        im = im.resize((900, 1000), Image.LANCZOS)
        if sepia_tone:
            a = im.getchannel("A"); im = sepia(im.convert("RGB")).convert("RGBA"); im.putalpha(a)
        im = im.resize((int(900 * 1.55), int(1000 * 1.55)), Image.LANCZOS)
        _spr[k] = im
    return _spr[k]

# ---------------- backgrounds ----------------
def bg_street(swing=True, tower=True):
    b = Big(); b.grad((18, 26, 46), (38, 48, 76))
    r = random.Random(3)
    for _ in range(50):
        x, y = r.uniform(0, W), r.uniform(0, 330); b.E((x, y, x + 3, y + 3), "#d8d0b0", 0)
    if tower:
        b.P([(1180, 560), (1500, 400), (1820, 560)], "#141a2a", 3)
        b.R(1490, 260, 1510, 410, "#2a3550", 3); b.E((1468, 226, 1532, 270), "#3fd0a0", 3)
    for bx, bw, bh, col in [(40, 330, 640, "#3b4766"), (400, 300, 520, "#46527a"), (740, 360, 700, "#36425e"), (1140, 300, 480, "#4a5680")]:
        b.R(bx, H - 180 - bh, bx + bw, H - 180, col); b.R(bx + bw - 40, H - 180 - bh, bx + bw, H - 180, sh(col), 0)
        for wy in range(H - 160 - bh, H - 200, 46):
            for wx in range(bx + 24, bx + bw - 50, 44):
                b.R(wx, wy, wx + 26, wy + 26, "#f2b04a" if r.random() < .16 else "#1c2238", 2)
    b.R(0, H - 180, W, H, "#2a2a34", 3)
    cone = Image.new("RGBA", b.im.size); ImageDraw.Draw(cone).polygon([(1620 * SS, 560 * SS), (1660 * SS, 560 * SS), (1880 * SS, H * SS), (1380 * SS, H * SS)], fill=(242, 176, 74, 55))
    b.im = Image.alpha_composite(b.im.convert("RGBA"), cone).convert("RGB"); b.d = ImageDraw.Draw(b.im)
    b.R(1632, 560, 1648, H - 180, "#1e1a16", 3); b.E((1610, 530, 1670, 576), "#ffd34a", 4)
    if swing:
        b.P([(1300, 900), (1312, 900), (1362, 720), (1350, 720)], "#7a6a5a", 3); b.P([(1500, 900), (1488, 900), (1438, 720), (1450, 720)], "#7a6a5a", 3)
        b.R(1350, 712, 1450, 726, "#8a7a6a", 3)
        for sx in (1380, 1420): b.L([(sx, 726), (sx, 840)], 4)
        b.R(1370, 840, 1430, 852, "#b3262e", 3)
    return b.done()

def bg_office_night():
    b = Big("#2a2420")
    b.P([(0, 0), (W, 0), (W, H), (0, H)], "#3a302a", 0)
    b.R(260, 140, 1660, 760, "#5a4a3c", 3)
    b.R(340, 200, 1100, 640, "#101828", 4)
    r = random.Random(9)
    for bx in range(350, 1090, 70):
        bh = r.randint(120, 330); b.R(bx, 640 - bh, bx + 58, 640, "#232c44", 2)
        for wy in range(650 - bh, 630, 30):
            for wx in range(bx + 8, bx + 52, 18): b.R(wx, wy, wx + 8, wy + 12, "#f2b04a" if r.random() < .25 else "#1a2134", 0)
    b.L([(720, 200), (720, 640)], 6, "#5a4a3c"); b.L([(340, 420), (1100, 420)], 6, "#5a4a3c")
    b.R(1200, 300, 1560, 640, "#4a3e34", 3)
    for k in range(4): b.R(1220, 320 + k * 80, 1540, 380 + k * 80, ["#6a4a3a", "#3e5a72", "#7a6a4a", "#5a3a4a"][k], 2)
    b.P([(0, 0), (260, 140), (260, 760), (0, H)], "#32281f", 3); b.P([(W, 0), (1660, 140), (1660, 760), (W, H)], "#32281f", 3)
    b.P([(260, 760), (1660, 760), (W, H), (0, H)], "#241c16", 3)
    b.R(200, 820, 1720, 860, "#5a3e2a", 4)
    b.E((1560, 640, 1640, 700), "#f2b04a", 3); b.R(1594, 700, 1606, 820, "#2a1e16", 3)
    return b.done().filter(ImageFilter.GaussianBlur(5))

def bg_hall_1848():
    b = Big("#4a3424"); b.grad((70, 50, 34), (40, 28, 20))
    for x in range(120, W, 260):
        b.R(x, 140, x + 70, 820, "#6a4a30", 3); b.R(x + 50, 140, x + 70, 820, "#4e3622", 0)
    b.R(560, 180, 1360, 300, "#e8dcc0", 4)
    b.T((960, 240), "WOMEN'S RIGHTS CONVENTION", (SERIF, 46), OUTC)
    b.R(760, 360, 1160, 600, "#5a4030", 4)
    b.R(0, 820, W, H, "#3a2818", 3)
    r = random.Random(1)
    for row in range(4):
        for k in range(16):
            x = 60 + k * 120 + (row % 2) * 60; y = 760 + row * 70
            b.E((x - 34, y - 70, x + 34, y), "#1e140e", 0); b.P([(x - 60, y + 90), (x - 46, y), (x + 46, y), (x + 60, y + 90)], "#1e140e", 0)
            if r.random() < .5: b.P([(x - 44, y - 50), (x + 44, y - 50), (x + 30, y - 84), (x - 30, y - 84)], "#1e140e", 0)
    return sepia(b.done())

def bg_office_1920():
    b = Big("#3a2a1c")
    for x in range(0, W, 120): b.R(x, 0, x + 120, 760, "#5a3e28" if (x // 120) % 2 else "#4e3622", 2)
    b.R(1180, 140, 1660, 600, "#c8b896", 6)
    for k in range(3): b.L([(1180 + k * 160, 140), (1180 + k * 160, 600)], 5); b.L([(1180, 140 + k * 153), (1660, 140 + k * 153)], 5)
    b.R(0, 760, W, H, "#2a1c12", 3)
    b.R(160, 820, 1760, 870, "#5a3a22", 4)
    b.E((300, 620, 400, 700), "#f2b04a", 3); b.R(344, 700, 356, 820, "#1e140e", 3)
    return sepia(b.done()).filter(ImageFilter.GaussianBlur(4))

def bg_street_1929():
    b = Big(); b.grad((210, 200, 180), (170, 160, 140), 0, 700)
    r = random.Random(5); x = 0
    while x < W:
        w = r.randint(200, 320); h = r.randint(380, 620); col = r.choice(["#8a6a4a", "#7a5a3e", "#9a7a5a"])
        b.R(x, 700 - h, x + w, 700, col, 3)
        for wy in range(720 - h, 660, 70):
            for wx in range(x + 24, x + w - 40, 56): b.R(wx, wy, wx + 30, wy + 44, "#3a2a1c", 2)
        x += w + 10
    b.R(0, 700, W, 760, "#bfb29a", 3); b.R(0, 760, W, H, "#6a6056", 3)
    b.R(240, 260, 700, 330, "#e8dcc0", 3); b.T((470, 296), "EASTER PARADE · 1929", (SERIF, 34), OUTC)
    return b.done()

def marcher_strip():
    im = Image.new("RGBA", (2600 * SS, 420 * SS)); d = ImageDraw.Draw(im)
    def P(pts, fill, w=4): d.polygon([(x * SS, y * SS) for x, y in pts], fill=fill, outline=OUTC, width=w * SS)
    def E(b, fill, w=4): d.ellipse([v * SS for v in b], fill=fill, outline=OUTC, width=w * SS)
    r = random.Random(2)
    for k in range(12):
        x = 100 + k * 210 + r.randint(-20, 20); col = r.choice(["#7a3a4a", "#3a4a6a", "#6a5a3a", "#4a3a5a"])
        P([(x - 46, 400), (x - 34, 230), (x + 34, 230), (x + 46, 400)], col)
        E((x - 30, 150, x + 30, 220), "#f4d0ae"); P([(x - 38, 176), (x - 34, 140), (x + 34, 140), (x + 38, 176)], r.choice(["#5a4a6a", "#3a2a1c", "#7a2a2a"]))
        d.line([((x + 40) * SS, 250 * SS), ((x + 70) * SS, 200 * SS)], fill="#f4d0ae", width=12 * SS)
        d.line([((x + 70) * SS, 200 * SS), ((x + 92) * SS, 190 * SS)], fill="#f4eee0", width=6 * SS)
        d.ellipse([(x + 88) * SS, 184 * SS, (x + 100) * SS, 196 * SS], fill="#ff8a1f")
    return im.resize((2600, 420), Image.LANCZOS)

def bg_desk(props):
    b = Big("#5a3a22")
    for y in range(0, H, 34): b.L([(0, y), (W, y + 8)], 3, "#4e321d")
    im = b.done().convert("RGBA")
    for fn, xy, rot in props:
        p = fn(); p = p.rotate(rot, expand=True, resample=Image.BICUBIC); im.alpha_composite(p, xy)
    return im.convert("RGB")

def prop_paper(title, head1, head2, w=900, h=1000, red="#b3262e"):
    im = Image.new("RGBA", (w * SS, h * SS)); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, w * SS, h * SS], fill="#e8dcc0", outline=OUTC, width=5 * SS)
    d.text((w / 2 * SS, 80 * SS), title, font=F(SERIF, 60 * SS), fill=OUTC, anchor="mm")
    d.line([40 * SS, 140 * SS, (w - 40) * SS, 140 * SS], fill=OUTC, width=4 * SS)
    d.text((w / 2 * SS, 230 * SS), head1, font=F(SERIF, 70 * SS), fill=OUTC, anchor="mm")
    d.text((w / 2 * SS, 330 * SS), head2, font=F(SERIF, 70 * SS), fill=red, anchor="mm")
    for k in range(13):
        y = 430 + k * 40; d.line([60 * SS, y * SS, (w - 60 - (k % 3) * 120) * SS, y * SS], fill="#9a8e74", width=8 * SS)
    return im.resize((w, h), Image.LANCZOS)

def prop_poster():
    w, h = 620, 820; im = Image.new("RGBA", (w * SS, h * SS)); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, w * SS, h * SS], fill="#d8b98a", outline=OUTC, width=5 * SS)
    for txt, y, s, c in [("EVEN TWO", 120, 56, OUTC), ("CHILDREN ARE", 200, 48, OUTC), ("TOO MANY", 280, 64, "#b3262e")]:
        d.text((w / 2 * SS, y * SS), txt, font=F(SERIF, s * SS), fill=c, anchor="mm")
    for cx in (200, 420):
        d.ellipse([(cx - 50) * SS, 420 * SS, (cx + 50) * SS, 520 * SS], fill="#f1c9a0", outline=OUTC, width=5 * SS)
        d.rectangle([(cx - 60) * SS, 520 * SS, (cx + 60) * SS, 700 * SS], fill="#5b8fd6", outline=OUTC, width=5 * SS)
    d.text((w / 2 * SS, 770 * SS), "NATIONAL FAMILY PLANNING CAMPAIGN", font=F(SANS, 22 * SS), fill=OUTC, anchor="mm")
    return im.resize((w, h), Image.LANCZOS)

def prop_book():
    w, h = 640, 860; im = Image.new("RGBA", (w * SS, h * SS)); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, w * SS, h * SS], fill="#2e4a6a", outline=OUTC, width=6 * SS)
    d.rectangle([40 * SS, 40 * SS, (w - 40) * SS, (h - 40) * SS], outline="#d8b98a", width=4 * SS)
    for txt, y, s in [("THE", 220, 50), ("TWO-INCOME", 320, 66), ("TRAP", 420, 90)]:
        d.text((w / 2 * SS, y * SS), txt, font=F(SERIF, s * SS), fill="#efe4cc", anchor="mm")
    d.text((w / 2 * SS, 640 * SS), "2004", font=F(SERIF, 44 * SS), fill="#d8b98a", anchor="mm")
    return im.resize((w, h), Image.LANCZOS)

def prop_stamp(txt, col="#b3262e"):
    w, h = 560, 170; im = Image.new("RGBA", (w * SS, h * SS)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([6 * SS, 6 * SS, (w - 6) * SS, (h - 6) * SS], radius=18 * SS, outline=col, width=10 * SS)
    d.text((w / 2 * SS, h / 2 * SS), txt, font=F(SERIF, 84 * SS), fill=col, anchor="mm")
    return im.resize((w, h), Image.LANCZOS)

def bg_lecture():
    b = Big("#2c2a24")
    b.R(0, 0, W, 760, "#3e3a30", 0)
    b.R(160, 140, 1100, 640, "#22342a", 6)
    b.L([(240, 560), (420, 360), (600, 470), (780, 300), (980, 220)], 5, "#d8d0b0")
    b.L([(240, 580), (1000, 580)], 4, "#d8d0b0"); b.L([(240, 580), (240, 200)], 4, "#d8d0b0")
    b.R(1240, 120, 1740, 700, "#4a3424", 4)
    r = random.Random(3)
    for row in range(4):
        x = 1260
        while x < 1720:
            w = r.randint(24, 44); b.R(x, 140 + row * 140, x + w, 250 + row * 140, r.choice(["#7a3a2a", "#2e4a6a", "#6a5a2a", "#3a5a3a"]), 2); x += w + 4
    b.R(0, 760, W, H, "#241e18", 3)
    return b.done().filter(ImageFilter.GaussianBlur(5))

def bg_library():
    b = Big("#3a2a1c")
    r = random.Random(8)
    for sx in range(0, W, 480):
        b.R(sx + 20, 80, sx + 460, 780, "#4a3424", 4)
        for row in range(5):
            x = sx + 40
            while x < sx + 440:
                w = r.randint(20, 40); b.R(x, 100 + row * 134, x + w, 210 + row * 134, r.choice(["#7a3a2a", "#2e4a6a", "#6a5a2a", "#3a5a3a", "#5a2a4a"]), 2); x += w + 4
    b.R(0, 780, W, H, "#2a1c12", 3)
    return b.done().filter(ImageFilter.GaussianBlur(5))

def bg_feeds():
    b = Big("#0e0c10"); b.grad((14, 12, 18), (30, 22, 30))
    for px in (280, 1100):
        b.R(px, 70, px + 540, 1010, "#1a1a20", 8); b.R(px + 24, 120, px + 516, 960, "#2a2a34", 0)
    return b.done()

COMMENTS = [("m", "Feminism ruined everything"), ("f", "Men want maids not partners"), ("m", "They hate us now"), ("f", "Why marry into this?"),
            ("m", "Blame the 4B girls"), ("f", "Nobody helps with the kids"), ("m", "Women only want rich guys"), ("f", "My career would be over"),
            ("m", "Society is collapsing"), ("f", "Rent is impossible anyway"), ("m", "It's their fault"), ("f", "It's YOUR fault")]
def feed_strip(side):
    w = 470; im = Image.new("RGBA", (w * SS, 2600 * SS)); d = ImageDraw.Draw(im)
    y = 20; r = random.Random(side)
    for k in range(26):
        who, txt = COMMENTS[(k * 2 + side) % len(COMMENTS)]
        col = "#3e5a8a" if who == "m" else "#8a3e5a"
        d.rounded_rectangle([10 * SS, y * SS, (w - 10) * SS, (y + 84) * SS], radius=20 * SS, fill=col)
        d.ellipse([24 * SS, (y + 16) * SS, 76 * SS, (y + 68) * SS], fill="#d8c8b8")
        d.text((92 * SS, (y + 42) * SS), txt, font=F(SANS, 22 * SS), fill="white", anchor="lm")
        d.text(((w - 30) * SS, (y + 70) * SS), f"♥ {r.randint(200, 9000)}", font=F(SANSR, 16 * SS), fill="#e8e0f0", anchor="rm")
        y += 100
    return im.resize((w, 2600), Image.LANCZOS)

def bg_podium():
    b = Big("#08070a")
    cone = Image.new("RGBA", b.im.size); ImageDraw.Draw(cone).polygon([(900 * SS, 0), (1020 * SS, 0), (1300 * SS, H * SS), (620 * SS, H * SS)], fill=(255, 220, 160, 50))
    b.im = Image.alpha_composite(b.im.convert("RGBA"), cone).convert("RGB"); b.d = ImageDraw.Draw(b.im)
    b.E((900, 300, 1020, 430), "#0a0808", 0); b.P([(800, 760), (850, 470), (960, 430), (1070, 470), (1120, 760)], "#0a0808", 0)
    b.L([(960, 300), (1000, 280)], 3, "#ff8a4b")
    b.P([(780, 640), (1140, 640), (1100, 1000), (820, 1000)], "#2a1e2e", 4)
    b.L([(960, 640), (1010, 560)], 6, "#555"); b.E((996, 540, 1026, 572), "#333", 3)
    return b.done()

def bg_map():
    b = Big("#d8c49a")
    r = random.Random(4)
    for _ in range(900):
        x, y = r.uniform(0, W), r.uniform(0, H); b.E((x, y, x + 3, y + 3), "#c4ae82", 0)
    b.P([(60, 380), (300, 300), (560, 360), (640, 520), (520, 700), (300, 760), (120, 640)], "#cdb487", 3)     # Middle East blob
    b.P([(820, 200), (1300, 160), (1560, 260), (1700, 420), (1640, 640), (1360, 760), (1100, 700), (900, 520)], "#cdb487", 3)  # China blob
    b.P([(1660, 360), (1720, 340), (1760, 420), (1740, 520), (1690, 540), (1670, 460)], "#cdb487", 3)        # Korea
    b.T((360, 540), "I R A N", (SERIF, 40), "#5a4026"); b.T((1260, 460), "C H I N A", (SERIF, 40), "#7a6040")
    b.T((1800, 600), "KOREA", (SERIF, 30), "#5a4026")
    return b.done()

def bg_house():
    b = Big(); b.grad((240, 140, 90), (120, 70, 110), 0, 700)
    b.R(0, 700, W, H, "#4a5a3a", 3)
    for hx, col in [(180, "#a8705a"), (1460, "#8a8a6a")]:
        b.R(hx, 460, hx + 300, 700, col); b.P([(hx - 20, 460), (hx + 150, 340), (hx + 320, 460)], "#5a3a2a")
    b.R(700, 380, 1220, 700, "#c8a070"); b.P([(660, 380), (960, 200), (1260, 380)], "#7a3a2a")
    b.R(900, 540, 1000, 700, "#5a3a22"); b.R(760, 440, 860, 520, "#f2d07a"); b.R(1060, 440, 1160, 520, "#f2d07a")
    b.R(1300, 560, 1312, 700, "#3a2a1c"); b.R(1240, 500, 1420, 580, "#efe4cc", 4); b.T((1330, 540), "FOR SALE", (SERIF, 30), "#b3262e")
    return b.done()

def bg_black(): return Image.new("RGB", (W, H), (11, 8, 6))

_photo = {}
def photo_bg(name, dark=.6):
    if (name, dark) not in _photo:
        im = Image.open(os.path.join(IMG, name)).convert("RGB").resize((W, H)).filter(ImageFilter.GaussianBlur(4))
        _photo[(name, dark)] = Image.blend(im, Image.new("RGB", (W, H), (10, 12, 20)), dark)
    return _photo[(name, dark)]

# ---------------- overlay pieces ----------------
def text_img(txt, font, size, fill=(255, 255, 255), stroke=0, sc=(0, 0, 0)):
    f = F(font, size); bb = ImageDraw.Draw(Image.new("L", (1, 1))).textbbox((0, 0), txt, font=f, stroke_width=stroke)
    im = Image.new("RGBA", (bb[2] - bb[0] + 8, bb[3] - bb[1] + 8)); ImageDraw.Draw(im).text((4 - bb[0], 4 - bb[1]), txt, font=f, fill=fill, stroke_width=stroke, stroke_fill=sc)
    return im

def tag_img(txt, bg="#efe4cc", fg=OUTC, size=34):
    t = text_img(txt, SANS, size, fill=fg); w, h = t.width + 44, t.height + 26
    im = Image.new("RGBA", (w, h)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], radius=12, fill=bg, outline=OUTC, width=4)
    im.alpha_composite(t, (22, 13)); return im

def pop(fr, im, cx, cy, p):
    if p <= 0.02: return
    s = back(p); w, h = max(1, int(im.width * s)), max(1, int(im.height * s))
    fr.alpha_composite(im.resize((w, h), Image.BILINEAR), (int(cx - w / 2), int(cy - h / 2)))

def loc_tag(txt):
    t = text_img(txt, SANS, 22, fill=(216, 185, 138)); w, h = t.width + 30, t.height + 18
    im = Image.new("RGBA", (w, h)); d = ImageDraw.Draw(im); d.rectangle([0, 0, w - 1, h - 1], fill=(11, 8, 6, 220), outline=(216, 185, 138), width=2)
    im.alpha_composite(t, (15, 9)); return im

# ---------------- charts (pre-rendered layer, revealed left->right) ----------------
def chart_layer(title, pts, xr, yr, labels, ref=None, color=(255, 196, 70), label_fmt=None, box=(260, 260, 1660, 860), unit=""):
    big = Image.new("RGBA", (W * SS, H * SS)); d = ImageDraw.Draw(big)
    x0, y0, x1, y1 = box
    X = lambda v: (x0 + (v - xr[0]) / (xr[1] - xr[0]) * (x1 - x0)) * SS
    Y = lambda v: (y1 - (v - yr[0]) / (yr[1] - yr[0]) * (y1 - y0)) * SS
    if ref is not None:
        d.line([(X(xr[0]), Y(ref[0])), (X(xr[1]), Y(ref[0]))], fill=(255, 255, 255, 140), width=3 * SS)
        d.text((X(xr[1]) + 14 * SS, Y(ref[0])), ref[1], font=F(SANS, 26 * SS), fill=(220, 220, 220), anchor="lm")
    d.line([(X(x), Y(y)) for x, y in pts], fill=color, width=9 * SS, joint="curve")
    for x, y in pts:
        if x not in labels: continue
        d.ellipse([X(x) - 10 * SS, Y(y) - 10 * SS, X(x) + 10 * SS, Y(y) + 10 * SS], fill=color)
        lab, dy = labels[x]
        d.text((X(x), Y(y) + dy * SS), lab, font=F(SANS, 34 * SS), fill="white", anchor="mm")
        d.text((X(x), (y1 + 50) * SS), str(x), font=F(SANS, 28 * SS), fill=(200, 200, 200), anchor="mm")
    return big.resize((W, H), Image.LANCZOS), (x0, x1)

def title_bar(txt):
    sz = 58
    while True:
        im = text_img(txt, SANS, sz, fill=(255, 255, 255), stroke=3, sc=(10, 10, 14))
        if im.width <= W - 240 or sz <= 36: return im
        sz -= 2

def bars_layer(items, vmax, title=None, col=(255, 196, 70), unit=""):
    """items: [(label, value, color)] horizontal bars, returns list of per-bar images + positions"""
    out = []
    for k, (lab, v, c) in enumerate(items):
        y = 360 + k * 170
        out.append((lab, v, c or col, y))
    return out

# ---------------- subtitles ----------------
def chunks(text, n=7):
    w = text.split(); out = []
    while w:
        out.append(" ".join(w[:n])); w = w[n:]
    return out

import re
NUM = [("Two hundred and fifty-four thousand", "254,000"), ("two hundred and fifty-four thousand", "254,000"), ("zero point seven two", "0.72"), ("zero point eight", "0.80"), ("two point one", "2.1"),
       ("six and a half", "6.5"), ("one and a half", "1.5"), ("seventy-five percent", "75%"), ("twenty-five percent", "25%"), ("thirty-two percent", "32%"),
       ("a hundred and seventy", "170"), ("sixty-five", "65"), ("nine eleven", "9/11"), ("MeToo", "#MeToo"), ("four B", "4B"), ("Four B", "4B"),
       ("two thousand six", "2006"), ("two thousand five", "2005"), ("two thousand four", "2004"), ("UN", "UN")]
YEARS = {"eighteen forty-eight": "1848", "nineteen twenty-nine": "1929", "nineteen twenties": "1920s", "nineteen twenty": "1920",
         "nineteen sixty-eight": "1968", "nineteen sixties": "1960s", "nineteen sixty": "1960", "nineteen seventies": "1970s",
         "nineteen nineties": "1990s", "nineteen thirteen": "1913", "nineteen eighty-four": "1984", "nineteen eighties": "1980s",
         "twenty twenty-five": "2025", "twenty twenty-four": "2024", "twenty twenty-three": "2023", "twenty twenty-one": "2021",
         "twenty eighteen": "2018", "twenty ten": "2010"}
def display(txt):
    for a, b in sorted(YEARS.items(), key=lambda kv: -len(kv[0])): txt = txt.replace(a, b)
    for a, b in NUM: txt = txt.replace(a, b)
    return txt.replace("July, 1848", "July 1848").replace("about sixty", "about 60").replace("in nine years", "in 9 years")

_sub = {}
def sub_img(txt):
    if txt not in _sub:
        t = text_img(txt, SANS, 42, fill=(255, 255, 255), stroke=4, sc=(8, 6, 6))
        _sub[txt] = t
    return _sub[txt]

_src = {}
def src_img(txt):
    if txt not in _src: _src[txt] = text_img("Source: " + txt, SANSR, 24, fill=(200, 192, 176), stroke=2, sc=(8, 6, 6))
    return _src[txt]

# ---------------- shot definitions ----------------
L = doc_lines.LINES
SRC = doc_lines.SOURCES
S = []
def shot(kind, line=None, **k): S.append(dict(kind=kind, line=line, **k))

shot("street_counter", 1, loc="SOUTH KOREA · 1960–2023")
shot("feeds", 2)
shot("title", hold=3.2)
shot("chapter", num="I", title="Where It Began")
shot("hall", 3, slam="1848")
shot("timeline", 4, upto=3)
shot("timeline", 5, upto=5)
shot("bust", 6, who="pr", bg="office1920", sepia=True, slam="COMPANIES.")
shot("chapter", num="II", title="Torches of Freedom")
shot("bust", 7, who="pr", bg="office1920", sepia=True, tags=["AMERICAN TOBACCO CO.", "HIRES A PR MAN"])
shot("parade", 8)
shot("desk", 9, props="paper_torch")
shot("chapter", num="III", title="Who Profits?")
shot("bust", 10, who="econ", bg="lecture", tags=["CO-OPTED BY CAPITALISM?"])
shot("bust", 11, who="econ", bg="lecture", tags=["OTHER SCHOLARS: \"INACCURATE\""])
shot("desk", 12, props="rockefeller")
shot("chapter", num="IV", title="The Two-Income Trap")
shot("desk", 13, props="book")
shot("bars", 14, photo="suburbs.jpg", title="Two-income family vs one-income, a generation earlier",
     items=[("Income", 75, (90, 200, 120), "+75%"), ("Money left to spend", -25, (230, 80, 70), "−25%")])
shot("house", 15)
shot("bust", 16, who="econ", bg="lecture", tags=["CRITICS: TWO EARNERS", "ARE BETTER OFF"])
shot("photo_push", 17, photo="apartments.jpg", slam="HOUSING")
shot("chapter", num="V", title="The Sixty-Year Fall")
shot("map", 18, pin="korea", tags=["1960: SIX CHILDREN PER WOMAN"])
shot("desk", 19, props="poster")
shot("chart_korea", 20, upto=1984)
shot("chart_korea", 21, upto=2023)
shot("chapter", num="VI", title="The Case Against")
shot("feeds", 22)
shot("podium", 23, tags=["\"STRUCTURAL SEXISM", "NO LONGER EXISTS\""])
shot("fourb", 24)
shot("pattern", 25)
shot("bust", 26, who="jiwoo", bg="street", expr="sad")
shot("chapter", num="VII", title="The Other Side")
shot("slam", 27, txt="BUT…")
shot("feeds", 28, stamp="FRINGE")
shot("chart_iran", 29)
shot("bust", 30, who="student", bg="library", tags=["GIRLS' EDUCATION", "RURAL DEVELOPMENT", "FREE HEALTH CARE", "FAMILY PLANNING"])
shot("bars", 31, photo="seoul_night.jpg", title="Top causes of low birth rates (score out of 5)",
     items=[("Lack of good jobs", 3.61, None, "3.61"), ("Housing costs", 3.27, None, "3.27"), ("Childcare & education", 2.97, None, "2.97")], vmax=5)
shot("bars", 32, photo="office.jpg", title="Gender pay gap",
     items=[("South Korea", 31, (230, 80, 70), "~31%"), ("Rich-country average", 11.6, (150, 170, 200), "11.6%")], vmax=40)
shot("ucurve", 33)
shot("chapter", num="VIII", title="The Twist")
shot("chart_rebound", 34)
shot("bust", 35, who="jiwoo", bg="office", expr="smile", tags=["WOMEN 35–39:", "RECORD-HIGH BIRTHS"])
shot("montage", 36)
shot("end_street", 37)
shot("endcard", hold=5.0)

TITLE = ("DID FEMINISM KILL", "KOREA'S BIRTH RATE?")
ENDQ = "Who do you think is really responsible?"
PLAN = os.environ.get("PLAN")          # agent mode: everything comes from plan.json
if PLAN:
    P = json.load(open(PLAN, encoding="utf-8"))
    L = P["lines"]; SRC = {int(k): v for k, v in P.get("sources", {}).items()}
    HERE = os.path.dirname(os.path.abspath(PLAN))      # shots + outputs go next to plan.json
    VDIR = os.path.join(HERE, "voices")
    TITLE = (P["title_line1"].upper(), P["title_line2"].upper()); ENDQ = P.get("endcard_question", ENDQ)
    S = []
    for sh in P["shots"]: shot(**sh)

# ---------------- timing ----------------
SR = 44100
def clip_len(i):
    p = os.path.join(VDIR, f"vo_{i:02d}.wav")
    if not os.path.exists(p): return None
    with wave.open(p) as w: return w.getnframes() / w.getframerate()

for s in S:
    if s["line"]:
        c = clip_len(s["line"]); words = len(L[s["line"] - 1].split())
        s["talk"] = c if c else words / 2.55
        s["dur"] = s["talk"] + 0.55
    else:
        s["talk"] = 0; s["dur"] = s.get("hold", 2.6)
    s["src"] = SRC.get(s["line"], "")
t = 0
for s in S: s["t0"] = t; t += s["dur"]
DUR = t

# ---------------- per-shot setup (cached statics) ----------------
_bg = {}
def get_bg(key, fn):
    if key not in _bg: _bg[key] = finish_bg(fn())
    return _bg[key]

BGS = {"office1920": bg_office_1920, "lecture": bg_lecture, "street": lambda: bg_street().filter(ImageFilter.GaussianBlur(4)),
       "office": bg_office_night, "library": bg_library}
_strips = {}
def strip(name, fn):
    if name not in _strips: _strips[name] = fn()
    return _strips[name]

def camera(img, t, dur, amt=0.06, cx=.5, cy=.5):
    s = 1 + amt * ease(t / dur)
    cw, ch = W / s, H / s; x0 = (W - cw) * cx; y0 = (H - ch) * cy
    return img.resize((W, H), Image.BILINEAR, box=(x0, y0, x0 + cw, y0 + ch))

KOREA = [(1960, 6.0), (1983, 2.17), (1984, 1.93), (2018, .98), (2023, .72), (2024, .75), (2025, .80)]
_cache = {}
def cached(k, fn):
    if k not in _cache: _cache[k] = fn()
    return _cache[k]

def render(s, t, gt):
    k = s["kind"]; dur = s["dur"]; p = t / dur
    fr = None
    if k == "street_counter":
        fr = camera(get_bg("street", bg_street), t, dur).convert("RGBA")
        yf = 1960 + 63 * ease((t - .3) / (dur * .75)); yr = int(yf)
        v = float(np.interp(yf, [x for x, _ in KOREA], [y for _, y in KOREA]))
        num = text_img(f"{v:.2f}", SERIF, 220, fill=(239, 228, 204), stroke=6, sc=(11, 8, 6))
        fr.alpha_composite(num, (int(W / 2 - num.width / 2), 240))
        y_im = text_img(f"children per woman · {yr}", SANS, 44, fill=(216, 185, 138), stroke=3, sc=(11, 8, 6))
        fr.alpha_composite(y_im, (int(W / 2 - y_im.width / 2), 520))
    elif k == "feeds":
        fr = get_bg("feeds", bg_feeds).convert("RGBA")
        for i, px in enumerate((304, 1124)):
            st = strip(f"feed{i}", lambda i=i: feed_strip(i))
            off = int((t * 70 + i * 300) % 1200)
            fr.alpha_composite(st.crop((0, off, st.width, off + 840)), (px + 10, 120))
        if s.get("stamp"):
            pop(fr, cached("stamp_" + s["stamp"], lambda: prop_stamp(s["stamp"]).rotate(-12, expand=True)), W / 2, H / 2 - 60, (t - 1.0) * 3)
    elif k == "title":
        fr = bg_black().convert("RGBA")
        a = min(1, t / .5, (dur - t) / .5)
        for txt, y, sz, col in [(TITLE[0], 430, 96, (239, 228, 204)), (TITLE[1], 560, 110, (179, 38, 46))]:
            im = cached("tt" + txt, lambda txt=txt, sz=sz, col=col: text_img(txt, SERIF, sz, fill=col)); fr.alpha_composite(im, (int(W / 2 - im.width / 2), y))
        fr = Image.blend(Image.new("RGBA", (W, H), (11, 8, 6, 255)), fr, max(0, a))
    elif k == "chapter":
        fr = bg_black().convert("RGBA"); d = ImageDraw.Draw(fr)
        a = min(1, t / .4, (dur - t) / .4)
        d.ellipse([W / 2 - 42, 330, W / 2 + 42, 414], outline=(216, 185, 138), width=4)
        d.text((W / 2, 372), s["num"], font=F(SERIF, 38), fill=(216, 185, 138), anchor="mm")
        d.text((W / 2, 480), "C H A P T E R   " + " ".join(s["num"]), font=F(SERIF, 34), fill=(168, 154, 128), anchor="mm")
        d.text((W / 2, 585), s["title"], font=F(SERIF, 96), fill=(239, 228, 204), anchor="mm")
        fr = Image.blend(Image.new("RGBA", (W, H), (11, 8, 6, 255)), fr, max(0, a))
    elif k == "hall":
        fr = camera(get_bg("hall", bg_hall_1848), t, dur).convert("RGBA")
        pop(fr, cached("slam1848", lambda: text_img("1848", SERIF, 200, fill=(239, 228, 204), stroke=6, sc=(11, 8, 6))), W / 2, 470, (t - .3) * 2.5)
        fr.alpha_composite(cached("loc_sf", lambda: loc_tag("SENECA FALLS · NEW YORK")), (W - 440, 50))
    elif k == "timeline":
        fr = get_bg("map_plain", lambda: Big("#d8c49a").done()).convert("RGBA"); d = ImageDraw.Draw(fr)
        evs = [(1848, "Seneca Falls"), (1920, "US women win the vote"), (1963, "Second wave"), (1990, "Third wave"), (2017, "#MeToo")]
        X = lambda y: 200 + (y - 1840) / (2025 - 1840) * 1520
        d.line([(160, 560), (1760, 560)], fill=(90, 64, 38), width=8)
        base_n = 0 if s["upto"] == 3 else 3
        for i, (y, lab) in enumerate(evs[:s["upto"]]):
            pi = 1 if i < base_n else (t - .3 - (i - base_n) * dur / 4) * 3
            if pi <= 0: continue
            x = X(y); up = i % 2 == 0
            d.line([(x, 560), (x, 440 if up else 680)], fill=(90, 64, 38), width=5)
            d.ellipse([x - 16, 544, x + 16, 576], fill=(179, 38, 46), outline=OUTC, width=4)
            pop(fr, cached(f"tl{y}", lambda y=y, lab=lab: tag_img(f"{y} · {lab}", size=30)), x, 400 if up else 720, pi)
    elif k == "bust":
        key = s["bg"]; base = get_bg(key, BGS[key])
        if s.get("sepia") and key != "office1920": base = sepia(base)
        fr = camera(base, t, dur, .05).convert("RGBA")
        blink = (gt % 3.7) < .12
        spr = bust_sprite(s["who"], s.get("expr", "neutral"), blink, s.get("sepia", False))
        fr.alpha_composite(spr, (int(W * .66 - spr.width / 2), int(H - spr.height + 40 - 8 * ease(p) + 3 * math.sin(gt * 3))))
        for i, tg in enumerate(s.get("tags", [])):
            im = cached("tag" + tg, lambda tg=tg: tag_img(tg))
            pop(fr, im, 520, 330 + i * 110, (t - .4 - i * .5) * 3)
        if s.get("slam"):
            pop(fr, cached("slam" + s["slam"], lambda: text_img(s["slam"], SERIF, 130, fill=(239, 228, 204), stroke=6, sc=(11, 8, 6))), 560, 420, (t - dur * .55) * 3)
    elif k == "parade":
        fr = get_bg("p1929", bg_street_1929).convert("RGBA")
        st = strip("marchers", marcher_strip)
        fr.alpha_composite(st, (int(W - t * 120 - 900), 470))
        fr = sepia(fr.convert("RGB")).convert("RGBA")
        fr.alpha_composite(cached("loc_ny", lambda: loc_tag("FIFTH AVENUE · NEW YORK · 1929")), (W - 520, 50))
        pop(fr, cached("tag_tof", lambda: tag_img("\"TORCHES OF FREEDOM\"", bg="#b3262e", fg="white", size=40)), W / 2, 200, (t - 1.2) * 3)
    elif k == "desk":
        pr = s["props"]
        if pr == "paper_torch":
            base = get_bg("d_torch", lambda: sepia(bg_desk([(lambda: prop_paper("THE DAILY HERALD", "WOMEN LIGHT", "'TORCHES OF FREEDOM'"), (420, 20), -6)])))
        elif pr == "rockefeller":
            base = get_bg("d_rock", lambda: bg_desk([(lambda: prop_paper("ONLINE THEORY", "ROCKEFELLERS", "CREATED FEMINISM?", red=OUTC), (420, 20), 5)]))
        elif pr == "book":
            base = get_bg("d_book", lambda: bg_desk([(prop_book, (620, 80), -7)]))
        else:
            base = get_bg("d_poster", lambda: bg_desk([(prop_poster, (620, 90), 6)]))
        fr = camera(base, t, dur, .07, .5, .3).convert("RGBA")
        if pr == "rockefeller":
            pop(fr, cached("st_unp", lambda: prop_stamp("UNPROVEN").rotate(14, expand=True)), W / 2 + 60, 620, (t - dur * .6) * 3)
    elif k == "bars":
        fr = photo_bg(s["photo"]).convert("RGBA"); d = ImageDraw.Draw(fr)
        tb = cached("tb" + s["title"], lambda: title_bar(s["title"])); fr.alpha_composite(tb, (120, 110))
        items = s["items"]; vmax = s.get("vmax", max(abs(v) for _, v, _, _ in items) * 1.25)
        zero = 760 if any(v < 0 for _, v, _, _ in items) else 620
        for i, (lab, v, c, txt) in enumerate(items):
            y = 360 + i * 190; g = ease((t - .5 - i * .6) / 1.0)
            c = c or (255, 196, 70)
            lim = cached("bl" + lab, lambda lab=lab: text_img(lab, SANS, 40, fill=(235, 230, 220), stroke=3, sc=(8, 8, 10)))
            fr.alpha_composite(lim, (120, y - 70))
            span = (W - 420 - zero) if v >= 0 else (zero - 160)
            ln = abs(v) / vmax * span * g
            if v >= 0: d.rectangle([zero, y, zero + ln, y + 80], fill=c, outline=OUTC, width=4)
            else: d.rectangle([zero - ln, y, zero, y + 80], fill=c, outline=OUTC, width=4)
            if g > .9:
                vi = cached("bv" + txt, lambda txt=txt: text_img(txt, SANS, 50, fill="white", stroke=3, sc=(8, 8, 10)))
                fr.alpha_composite(vi, (int(zero + ln + 20) if v >= 0 else int(zero - ln - vi.width - 20), y + 10))
        d.line([(zero, 330), (zero, 360 + len(items) * 190 - 60)], fill=(220, 220, 220), width=3)
    elif k == "house":
        fr = camera(get_bg("house", bg_house), t, dur, .04).convert("RGBA")
        price = int(300 + 520 * ease((t - .4) / (dur * .7)))
        pop(fr, tag_img(f"PRICE: ${price}K", bg="#efe4cc", size=48), 960, 150, 1)
        for i, (who, x) in enumerate([("minjun", 330), ("jiwoo", 1590)]):
            spr = bust_sprite(who, "sad" if t > dur * .6 else "neutral", (gt % 3.3) < .12).resize((700, 775), Image.BILINEAR)
            fr.alpha_composite(spr, (x - 350, H - 700))
        if t > dur * .6: pop(fr, cached("st_out", lambda: prop_stamp("OUTBID").rotate(-10, expand=True)), 960, 860, (t - dur * .6) * 3)
    elif k == "photo_push":
        fr = camera(photo_bg(s["photo"], .45), t, dur, .08).convert("RGBA")
        pop(fr, cached("slam" + s["slam"], lambda: text_img(s["slam"], SERIF, 170, fill=(239, 228, 204), stroke=6, sc=(11, 8, 6))), W / 2, H / 2, (t - .4) * 2.5)
    elif k == "map":
        fr = camera(get_bg("map", bg_map), t, dur, .12, .85, .45).convert("RGBA"); d = ImageDraw.Draw(fr)
        d.ellipse([1700, 420, 1740, 460], fill=(179, 38, 46), outline=OUTC, width=4)
        for i, tg in enumerate(s["tags"]):
            pop(fr, cached("tag" + tg, lambda tg=tg: tag_img(tg)), 1200, 260 + i * 100, (t - .6) * 3)
    elif k in ("chart_korea", "chart_rebound", "chart_iran", "line"):
        if k == "line":   # generic: data=[[x,y],...], title, photo, optional ref=[y,"label"], color
            pts = [tuple(p) for p in s["data"]]; xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
            sp = (max(xs) - min(xs)) or 1
            lab = {p[0]: (f"{p[1]:g}", -50) for p in (pts if len(pts) <= 7 else [pts[0], pts[len(pts) // 2], pts[-1]])}
            lay, (x0, x1) = cached("ln" + s["title"], lambda: chart_layer("", pts, (min(xs) - sp * .04, max(xs) + sp * .06), (min(0, min(ys)), max(ys) * 1.15),
                                   lab, ref=tuple(s["ref"]) if s.get("ref") else None, color=tuple(s.get("color", (255, 196, 70)))))
            ph, ttl = s.get("photo") or "office.jpg", s["title"]
        elif k == "chart_iran":
            lay, (x0, x1) = cached("ch_iran", lambda: chart_layer("", [(1985, 6.5), (2005, 2.0), (2024, 1.45)], (1980, 2026), (0, 7.5),
                                   {1985: ("6.5", -50), 2005: ("2.0", -50), 2024: ("<1.5", -50)}, ref=(2.1, "replacement 2.1"), color=(120, 210, 170)))
            ph, ttl = "tehran.jpg", "Iran: children per woman"
        elif k == "chart_korea":
            lay, (x0, x1) = cached("ch_k", lambda: chart_layer("", KOREA, (1958, 2027), (0, 6.6),
                                   {1960: ("6.0", -50), 1984: ("1.93", -50), 2018: ("<1", -50), 2023: ("0.72", 56)}, ref=(2.1, "replacement 2.1")))
            ph, ttl = "apartments.jpg", "South Korea: children per woman"
        else:
            lay, (x0, x1) = cached("ch_r", lambda: chart_layer("", [(2021, .81), (2023, .72), (2024, .75), (2025, .80)], (2020, 2026), (0.5, 1.0),
                                   {2021: ("0.81", -50), 2023: ("0.72", 56), 2024: ("0.75", -50), 2025: ("0.80", -50)}, color=(120, 210, 170)))
            ph, ttl = "seoul_tower.jpg", "South Korea: the rebound"
        fr = photo_bg(ph).convert("RGBA")
        tb = cached("tb" + ttl, lambda: title_bar(ttl)); fr.alpha_composite(tb, (120, 100))
        if k == "chart_korea":
            stop = {1984: (1984 - 1958) / (2027 - 1958), 2023: 1.0}[s["upto"]]
            start = 0 if s["upto"] == 1984 else (1984 - 1958) / (2027 - 1958)
            frac = start + (stop - start) * ease((t - .3) / (dur * .75))
        else:
            frac = ease((t - .3) / (dur * .75))
        xc = int(x0 - 40 + (x1 - x0 + 330) * frac)
        fr.alpha_composite(lay.crop((0, 0, max(1, xc), H)), (0, 0))
    elif k == "podium":
        fr = camera(get_bg("podium", bg_podium), t, dur, .05).convert("RGBA")
        for i, tg in enumerate(s["tags"]):
            pop(fr, cached("tag" + tg, lambda tg=tg: tag_img(tg, size=40)), 440, 340 + i * 110, (t - .8 - i * .4) * 3)
        fr.alpha_composite(cached("loc_pod", lambda: loc_tag("PRESIDENTIAL CAMPAIGN · SOUTH KOREA")), (W - 560, 50))
    elif k == "fourb":
        fr = bg_black().convert("RGBA"); d = ImageDraw.Draw(fr)
        for i, w_ in enumerate(["DATING MEN", "MARRIAGE", "SEX WITH MEN", "CHILDREN"]):
            x = 280 + i * 455; pi = (t - .5 - i * .7) * 3
            if pi <= 0: continue
            card = cached("4b" + w_, lambda w_=w_: tag_img(w_, size=40)); pop(fr, card, x, 540, pi)
            if pi > 1.6:
                d.line([(x - 150, 460), (x + 150, 620)], fill=(179, 38, 46), width=14); d.line([(x + 150, 460), (x - 150, 620)], fill=(179, 38, 46), width=14)
        tl = cached("4bt", lambda: text_img("THE 4B MOVEMENT: \"FOUR NOs\"", SERIF, 72, fill=(239, 228, 204))); fr.alpha_composite(tl, (int(W / 2 - tl.width / 2), 230))
    elif k == "pattern":
        fr = photo_bg("office.jpg").convert("RGBA")
        items = [("MORE WOMEN IN COLLEGE", .3), ("MORE WOMEN AT WORK", 1.2), ("FEWER CHILDREN", 2.1)]
        for i, (txt, d0) in enumerate(items):
            col = "#b3262e" if i == 2 else "#efe4cc"; fg = "white" if i == 2 else OUTC
            pop(fr, cached("pt" + txt, lambda txt=txt, col=col, fg=fg: tag_img(txt, bg=col, fg=fg, size=50)), W / 2, 380 + i * 200, (t - d0) * 3)
        d = ImageDraw.Draw(fr)
        for i in range(2):
            if t > items[i + 1][1]:
                y = 380 + i * 200 + 60; d.line([(W / 2, y), (W / 2, y + 70)], fill=(239, 228, 204), width=8)
                d.polygon([(W / 2 - 18, y + 62), (W / 2 + 18, y + 62), (W / 2, y + 86)], fill=(239, 228, 204))
        tb = cached("tb_pat", lambda: title_bar("A pattern found around the world")); fr.alpha_composite(tb, (120, 110))
    elif k == "slam":
        fr = bg_black().convert("RGBA")
        pop(fr, cached("slam" + s["txt"], lambda: text_img(s["txt"], SERIF, 220, fill=(239, 228, 204))), W / 2, H / 2, (t - .2) * 2.5)
    elif k == "ucurve":
        fr = photo_bg("stockholm.jpg").convert("RGBA"); d = ImageDraw.Draw(fr)
        tb = cached("tb_u", lambda: title_bar("Gender equality vs fertility: the research")); fr.alpha_composite(tb, (120, 100))
        g = ease((t - .3) / (dur * .5)); N = int(40 * g)
        pts = [(320 + i * 32, 520 + 260 * math.sin(math.pi * i / 40) ** 0 * (1 - math.cos(math.pi * i / 40 * 2)) / 2 * 0 + 300 - 300 * ((i / 40 - .5) ** 2) * -1 * 0) for i in range(N)]
        pts = [(320 + i * 32, 400 + 360 * (1 - ((i / 40 - .5) * 2) ** 2)) for i in range(N + 1)]
        if len(pts) > 1: d.line(pts, fill=(255, 196, 70), width=9, joint="curve")
        if t > dur * .55:
            d.line([(960, 760), (1600, 760)], fill=(255, 120, 100), width=9)
            pop(fr, cached("u_q", lambda: text_img("?", SERIF, 160, fill=(255, 120, 100), stroke=4, sc=(0, 0, 0))), 1660, 700, (t - dur * .55) * 3)
        for txt, x in [("THEORY: FALLS, THEN RECOVERS", 620), ("SOME STUDIES: NO RECOVERY", 1280)]:
            if txt.startswith("SOME") and t < dur * .55: continue
            pop(fr, cached("u" + txt, lambda txt=txt: tag_img(txt, size=30)), x, 920, 1)
        lab = cached("u_ax", lambda: text_img("more gender equality  →", SANS, 30, fill=(220, 220, 220))); fr.alpha_composite(lab, (1200, 980))
    elif k == "montage":
        fr = camera(get_bg("street", bg_street), t, dur, .05).convert("RGBA")
        items = ["A GOVERNMENT CAMPAIGN", "COMPANIES SELLING \"FREEDOM\"", "HOUSES PRICED FOR TWO SALARIES", "JOBS THAT PUNISH PARENTS", "A GENDER WAR ONLINE"]
        for i, txt in enumerate(items):
            pop(fr, cached("mo" + txt, lambda txt=txt: tag_img(txt, size=40)), 620, 220 + i * 120, (t - .3 - i * dur / 6.5) * 3)
    elif k == "end_street":
        fr = camera(get_bg("street", bg_street), dur - t, dur, .12).convert("RGBA")
        a = ease((t - dur * .5) / 1.0)
        if a > 0:
            im = cached("endq", lambda: text_img("WHO PROFITED WHILE IT FELL?", SERIF, 84, fill=(239, 228, 204), stroke=5, sc=(11, 8, 6)))
            pop(fr, im, W / 2, 300, a)
    elif k == "endcard":
        fr = bg_black().convert("RGBA")
        for txt, y, sz, col in [(ENDQ, 440, 70, (239, 228, 204)), ("Tell us in the comments", 560, 54, (216, 185, 138)),
                                ("All sources are in the description", 680, 40, (168, 154, 128))]:
            im = cached("ec" + txt, lambda txt=txt, sz=sz, col=col: text_img(txt, SERIF, sz, fill=col)); fr.alpha_composite(im, (int(W / 2 - im.width / 2), y))
        a = min(1, t / .5, (dur - t) / 1.0); fr = Image.blend(Image.new("RGBA", (W, H), (11, 8, 6, 255)), fr, max(0, a))
    # global overlays
    if k not in ("chapter", "title", "endcard", "slam"):
        fr.alpha_composite(VIG)
    if s.get("loc") and k == "street_counter": fr.alpha_composite(cached("loc_" + s["loc"], lambda: loc_tag(s["loc"])), (W - 440, 50))
    if s["line"]:
        ch = chunks(display(L[s["line"] - 1])); tot = sum(len(c) for c in ch); acc = 0; cur = ch[-1]
        prog = min(1, t / max(.1, s["talk"])) * tot
        for c in ch:
            acc += len(c)
            if prog <= acc: cur = c; break
        if t < s["talk"] + .3:
            si = sub_img(cur); fr.alpha_composite(si, (int(W / 2 - si.width / 2), 960))
        if s["src"]:
            fr.alpha_composite(src_img(s["src"]), (40, 1036))
    return fr.convert("RGB")

# ---------------- render ----------------
def encode(i):
    s = S[i]; n = int(round(s["dur"] * FPS))
    tmp, fin = f"{HERE}/shots/s{i:03d}.tmp.mp4", f"{HERE}/shots/s{i:03d}.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    for f in range(n):
        p.stdin.write(render(s, f / FPS, s["t0"] + f / FPS).tobytes())
    p.stdin.close(); p.wait(); assert p.returncode == 0
    os.replace(tmp, fin); return i

def audio():
    n = int(DUR * SR); t = np.arange(n) / SR
    bed = (np.sin(2 * np.pi * 55 * t) + .6 * np.sin(2 * np.pi * 82.4 * t) + .4 * np.sin(2 * np.pi * 110.3 * t)) * (.6 + .4 * np.sin(2 * np.pi * .05 * t))
    pad = np.zeros(n)
    chords = [(220, 261.6, 329.6), (196, 246.9, 293.7), (174.6, 220, 261.6), (196, 233.1, 293.7)]
    bar = 6.0
    for b in range(int(DUR / bar) + 1):
        st = int(b * bar * SR); ln = min(int(bar * 1.2 * SR), n - st)
        if ln <= 0: break
        x = np.arange(ln) / SR; env = np.minimum(1, x / 1.5) * np.minimum(1, (bar * 1.2 - x) / 1.5)
        pad[st:st + ln] += sum(np.sin(2 * np.pi * f * x) for f in chords[b % 4]) / 3 * env
    mus = bed * .05 + pad * .05
    vo = np.zeros(n)
    for s in S:
        if s["line"] and os.path.exists(os.path.join(VDIR, f"vo_{s['line']:02d}.wav")):
            with wave.open(os.path.join(VDIR, f"vo_{s['line']:02d}.wav")) as w:
                a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float) / 32768; sr = w.getframerate()
            a = np.interp(np.arange(int(len(a) * SR / sr)) * sr / SR, np.arange(len(a)), a)
            st = int((s["t0"] + .15) * SR); e = min(n, st + len(a)); vo[st:e] += a[:e - st]
        if s["kind"] == "chapter":
            st = int(s["t0"] * SR); ln = int(2.0 * SR); x = np.arange(ln) / SR
            e = min(n, st + ln); mus[st:e] += (np.sin(2 * np.pi * (60 - 20 * x) * x) * np.exp(-x * 2.2) * .35)[:e - st]
    duck = np.convolve((np.abs(vo) > .01).astype(float), np.ones(SR // 4) / (SR // 4), "same")
    mix = vo + mus * (1 - .6 * np.clip(duck * 3, 0, 1))
    mix *= np.minimum(1, t / 1.5) * np.minimum(1, (DUR - t) / 2.0)
    mix /= max(1, np.abs(mix).max() / .9)
    with wave.open(f"{HERE}/doc_audio.wav", "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype(np.int16).tobytes())

if __name__ == "__main__":
    os.makedirs(f"{HERE}/shots", exist_ok=True)
    if sys.argv[1:2] == ["stills"]:
        ims = [render(s, s["dur"] * .7, s["t0"] + s["dur"] * .7).resize((480, 270)) for s in S]
        cols = 6; rows = (len(ims) + cols - 1) // cols
        sheet = Image.new("RGB", (480 * cols, 270 * rows))
        for i, im in enumerate(ims): sheet.paste(im, ((i % cols) * 480, (i // cols) * 270))
        sheet.save(f"{HERE}/stills.jpg", quality=85); print(len(S), "shots", round(DUR, 1), "s"); sys.exit()
    from multiprocessing import Pool
    todo = [i for i in range(len(S)) if not os.path.exists(f"{HERE}/shots/s{i:03d}.mp4")] if "--resume" in sys.argv else list(range(len(S)))
    with Pool(max(1, (os.cpu_count() or 2) - 1)) as pool:
        for i in pool.imap_unordered(encode, sorted(todo, key=lambda i: -S[i]["dur"])): print("shot", i, flush=True)
    with open(f"{HERE}/shots/list.txt", "w") as fh:
        for i in range(len(S)): fh.write(f"file 's{i:03d}.mp4'\n")
    audio()
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", f"{HERE}/shots/list.txt", "-c", "copy", f"{HERE}/doc_video.mp4"], check=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{HERE}/doc_video.mp4", "-i", f"{HERE}/doc_audio.wav", "-map", "0:v", "-map", "1:a",
                    "-af", "loudnorm=I=-14:TP=-1.5:LRA=9", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", f"{HERE}/doc_final.mp4"], check=True)
    print("done", round(DUR, 1))
