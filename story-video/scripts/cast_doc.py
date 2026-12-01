"""Original cast for 'Did Feminism Kill Korea's Birth Rate?' - Detailed Animation2 style.
Every character is a generic, original design (no real people's likenesses).
bust(d, cx, base, spec, t, talk) draws a chest-up realistic-toon at 2x supersampling."""
import math
from PIL import Image, ImageDraw, ImageFont, ImageFilter

SS = 2
OUT = "#1a1410"


def sh(hex_, k=0.75):
    h = hex_.lstrip("#"); r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    return (int(r * k), int(g * k), int(b * k * 0.95))


def P(d, pts, fill, w=5):
    d.polygon([(x * SS, y * SS) for x, y in pts], fill=fill, outline=OUT, width=w * SS)


def E(d, box, fill, w=5):
    d.ellipse([v * SS for v in box], fill=fill, outline=OUT, width=w * SS)


def L(d, pts, w=4, fill=OUT):
    d.line([(x * SS, y * SS) for x, y in pts], fill=fill, width=w * SS, joint="curve")


CAST = {
    "jiwoo":   dict(name="JI-WOO", role="Seoul office worker, 32", skin="#f1c9a0", hair="#1e1612", style="bob",
                    top="#4a5f8a", collar="#e8e0d0", acc=None, sex="f"),
    "minjun":  dict(name="MIN-JUN", role="Seoul engineer, 34", skin="#e8bf94", hair="#14100c", style="short",
                    top="#2f3a48", collar="#ffffff", acc="tie", sex="m"),
    "pr":      dict(name="THE PR MAN", role="1920s publicist (generic)", skin="#f0caa4", hair="#3a2a1a", style="slick",
                    top="#3b3428", collar="#f2ead8", acc="bowtie", sex="m", tone="sepia"),
    "marcher": dict(name="1929 MARCHER", role="flapper in cloche hat", skin="#f4d0ae", hair="#5a3a22", style="cloche",
                    top="#8a3a4a", collar="#e9d6b8", acc="pearls", sex="f", tone="sepia"),
    "econ":    dict(name="THE ECONOMIST", role="professor (generic)", skin="#e2b58c", hair="#8a8a8a", style="short",
                    top="#6b4a36", collar="#efe6d6", acc="glasses", sex="f2"),
    "student": dict(name="IRANIAN STUDENT", role="1990s university student", skin="#d9a87e", hair="#14100c", style="hijab",
                    top="#3e5a52", collar="#2a3d38", acc=None, sex="f"),
}


def bust(d, cx, base, spec, t=0.0, talk=False, expr="neutral", blink=False):
    bob = 0
    y = base + bob
    skin, hair, top = spec["skin"], spec["hair"], spec["top"]
    # shoulders / torso
    P(d, [(cx - 190, y), (cx - 160, y - 150), (cx - 60, y - 190), (cx + 60, y - 190), (cx + 160, y - 150), (cx + 190, y)], top)
    P(d, [(cx + 60, y - 190), (cx + 160, y - 150), (cx + 190, y), (cx + 90, y)], sh(top), 0)
    if spec["style"] != "hijab":
        P(d, [(cx - 42, y - 192), (cx + 42, y - 192), (cx, y - 120)], spec["collar"], 4)
    P(d, [(cx - 34, y - 230), (cx + 34, y - 230), (cx + 30, y - 185), (cx - 30, y - 185)], skin, 4)       # neck
    P(d, [(cx - 34, y - 214), (cx + 34, y - 214), (cx + 30, y - 196), (cx - 30, y - 196)], sh(skin), 0)
    if spec["acc"] == "tie":
        P(d, [(cx - 12, y - 186), (cx + 12, y - 186), (cx + 16, y - 80), (cx, y - 64), (cx - 16, y - 80)], "#8a2a2e", 4)
    if spec["acc"] == "bowtie":
        P(d, [(cx - 30, y - 200), (cx, y - 188), (cx - 30, y - 176)], "#5a1e22", 4); P(d, [(cx + 30, y - 200), (cx, y - 188), (cx + 30, y - 176)], "#5a1e22", 4)
    if spec["acc"] == "pearls":
        for k in range(9):
            a = math.pi * (0.15 + 0.7 * k / 8); E(d, (cx + math.cos(a) * 48 - 6, y - 196 + math.sin(a) * 34 - 6, cx + math.cos(a) * 48 + 6, y - 196 + math.sin(a) * 34 + 6), "#f4eee0", 2)
    # head
    hx, hy = cx, y - 330
    if spec["style"] == "hijab":
        P(d, [(hx - 112, hy - 20), (hx - 100, hy - 110), (hx, hy - 150), (hx + 100, hy - 110), (hx + 112, hy - 20),
              (hx + 120, hy + 110), (hx + 70, hy + 150), (hx - 70, hy + 150), (hx - 120, hy + 110)], top)
    elif spec["style"] in ("bob",):
        P(d, [(hx - 108, hy - 40), (hx - 92, hy - 120), (hx, hy - 150), (hx + 92, hy - 120), (hx + 108, hy - 40), (hx + 104, hy + 70), (hx - 104, hy + 70)], hair)
    E(d, (hx - 88, hy - 115, hx + 88, hy + 105), skin)
    d.chord([(hx - 88) * SS, (hy - 115) * SS, (hx + 88) * SS, (hy + 105) * SS], 300, 60, fill=sh(skin))   # cheek shade right
    E(d, (hx - 104, hy - 20, hx - 80, hy + 26), skin, 4); E(d, (hx + 80, hy - 20, hx + 104, hy + 26), skin, 4)  # ears
    if spec["style"] == "hijab":
        P(d, [(hx - 92, hy - 40), (hx - 70, hy - 118), (hx, hy - 132), (hx + 70, hy - 118), (hx + 92, hy - 40), (hx + 60, hy - 86), (hx - 60, hy - 86)], top, 4)
    # hair styles
    if spec["style"] == "bob":
        P(d, [(hx - 96, hy - 30), (hx - 80, hy - 112), (hx, hy - 138), (hx + 80, hy - 112), (hx + 96, hy - 30), (hx + 40, hy - 78), (hx - 30, hy - 86)], hair)
        L(d, [(hx - 50, hy - 116), (hx - 10, hy - 96)], 4, sh(hair, 1.6))
    elif spec["style"] == "short":
        P(d, [(hx - 92, hy - 20), (hx - 86, hy - 100), (hx - 30, hy - 136), (hx + 50, hy - 132), (hx + 92, hy - 90), (hx + 90, hy - 30), (hx + 60, hy - 84), (hx - 20, hy - 92), (hx - 70, hy - 60)], hair)
    elif spec["style"] == "slick":
        P(d, [(hx - 92, hy - 30), (hx - 80, hy - 110), (hx, hy - 136), (hx + 84, hy - 112), (hx + 92, hy - 40), (hx + 70, hy - 90), (hx - 70, hy - 96)], hair)
        L(d, [(hx - 60, hy - 112), (hx + 60, hy - 104)], 3, sh(hair, 1.7))
        L(d, [(hx - 34, hy + 52), (hx - 8, hy + 46), (hx + 8, hy + 46), (hx + 34, hy + 52)], 6, hair)           # moustache
    elif spec["style"] == "cloche":
        P(d, [(hx - 60, hy + 20), (hx - 92, hy + 50), (hx - 96, hy - 20), (hx - 70, hy - 50)], hair, 4)
        P(d, [(hx - 112, hy - 34), (hx - 96, hy - 112), (hx, hy - 150), (hx + 96, hy - 112), (hx + 112, hy - 34), (hx + 60, hy - 50), (hx - 60, hy - 50)], "#5a4a6a")
        P(d, [(hx - 104, hy - 52), (hx + 104, hy - 52), (hx + 100, hy - 70), (hx - 100, hy - 70)], "#b3262e", 3)
    # face
    ey = hy - 8
    for s in (-1, 1):
        ex = hx + s * 36
        if expr == "sad":
            L(d, [(ex - 22, ey - 28 - s * 6), (ex + 22, ey - 28 + s * 6)], 5)
        else:
            L(d, [(ex - 22, ey - 30), (ex + 22, ey - 32 + (6 if expr == "angry" else 0) * s)], 5)
        if blink:
            L(d, [(ex - 13, ey + 2), (ex + 13, ey + 2)], 5)
        else:
            E(d, (ex - 13, ey - 12, ex + 13, ey + 12), "#ffffff", 3)
            E(d, (ex - 7, ey - 7, ex + 7, ey + 7), OUT, 1)
            d.ellipse([(ex - 3) * SS, (ey - 5) * SS, (ex + 1) * SS, (ey - 1) * SS], fill="white")
        if spec["acc"] == "glasses":
            d.ellipse([(ex - 28) * SS, (ey - 22) * SS, (ex + 28) * SS, (ey + 22) * SS], outline=OUT, width=4 * SS)
    if spec["acc"] == "glasses":
        L(d, [(hx - 8, ey), (hx + 8, ey)], 4)
    L(d, [(hx + 4, ey + 6), (hx + 12, ey + 40), (hx - 2, ey + 44)], 4)                                         # nose
    my = ey + 70
    if talk:
        E(d, (hx - 20, my - 10, hx + 20, my + 14), "#5a1e22", 4)
    elif expr == "smile":
        d.arc([(hx - 30) * SS, (my - 26) * SS, (hx + 30) * SS, (my + 12) * SS], 20, 160, fill=OUT, width=6 * SS)
    elif expr == "sad":
        d.arc([(hx - 22) * SS, (my - 2) * SS, (hx + 22) * SS, (my + 22) * SS], 200, 340, fill=OUT, width=5 * SS)
    else:
        d.arc([(hx - 24) * SS, (my - 20) * SS, (hx + 24) * SS, (my + 8) * SS], 20, 160, fill=OUT, width=5 * SS)


def sepia(img):
    from PIL import ImageChops, ImageOps
    g = ImageOps.autocontrast(img.convert("L"), cutoff=1).convert("RGB")
    return ImageChops.multiply(g, Image.new("RGB", img.size, (236, 206, 160)))


if __name__ == "__main__":
    W, H = 2400, 1580
    big = Image.new("RGB", (W * SS, H * SS), "#211a16"); d = ImageDraw.Draw(big)
    FB = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"; FS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    d.text((60 * SS, 40 * SS), "CAST — Did Feminism Kill Korea's Birth Rate?", font=ImageFont.truetype(FB, 54 * SS), fill="#efe4cc")
    d.text((60 * SS, 112 * SS), "All characters are original, generic designs. Real people are only named in narration, never drawn.",
           font=ImageFont.truetype(FS, 26 * SS), fill="#a89a80")
    keys = list(CAST)
    for i, k in enumerate(keys):
        col, row = i % 3, i // 3
        cx, base = 400 + col * 800, 740 + row * 680
        d.rectangle([(cx - 360) * SS, (base - 560) * SS, (cx + 360) * SS, (base + 10) * SS], fill="#2c241e", outline="#4a3e34", width=3 * SS)
        bust(d, cx, base, CAST[k], talk=(i % 2 == 1), expr="sad" if k == "jiwoo" else "neutral")
        d.text(((cx - 340) * SS, (base + 24) * SS), CAST[k]["name"], font=ImageFont.truetype(FB, 32 * SS), fill="#efe4cc")
        d.text(((cx - 340) * SS, (base + 66) * SS), CAST[k]["role"], font=ImageFont.truetype(FS, 24 * SS), fill="#a89a80")
    img = big.resize((W, H), Image.LANCZOS)
    # sepia panels for 1920s characters
    for i, k in enumerate(keys):
        if CAST[k].get("tone") == "sepia":
            col, row = i % 3, i // 3; cx, base = 400 + col * 800, 740 + row * 680
            box = (cx - 360, base - 560, cx + 360, base + 10)
            img.paste(sepia(img.crop(box)), box[:2])
    img.save("cast_doc.png")
