"""Thumbnail from plan.json "thumb" block -> <plan dir>/thumbnail.jpg (1280x720)

"thumb": {"left_label": "1960", "left_big": "6.0", "right_label": "2023", "right_big": "0.72",
          "middle": "BABIES PER WOMAN", "banner": "WAS IT FEMINISM?", "who": "jiwoo", "expr": "sad"}
Without left_big it makes a single-stat layout using right_label / right_big / banner.
"""
import json, os, sys
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
plan = os.path.abspath(sys.argv[1]); os.environ.pop("PLAN", None)
import doc_video as V

P = json.load(open(plan, encoding="utf-8")); th = P["thumb"]
W, H = 1920, 1080
def fit(im, z=1.1, dy=.08):
    im = im.convert("RGB").resize((int(W * z), int(H * z))); return im.crop((0, int(H * dy), W, int(H * dy) + H))
new = ImageEnhance.Color(ImageEnhance.Brightness(fit(V.bg_street(swing=True)).filter(ImageFilter.GaussianBlur(2))).enhance(.75)).enhance(.7)

def put(fr, txt, size, x, y, fill, stroke=10):
    im = V.text_img(txt, V.SANS, size, fill=fill, stroke=stroke, sc=(0, 0, 0))
    if im.width > W * .46 and size > 60: return put(fr, txt, size - 12, x, y, fill, stroke)
    fr.alpha_composite(im, (x - im.width // 2, y)); return im

if th.get("left_big"):
    old = V.sepia(fit(V.bg_street(swing=True, tower=False))).filter(ImageFilter.GaussianBlur(2))
    old = Image.blend(ImageEnhance.Brightness(old).enhance(1.9), Image.new("RGB", (W, H), (255, 170, 80)), .18)
    crack = [(1010, 0), (960, 150), (1030, 290), (930, 450), (1010, 600), (900, 780), (980, 920), (920, H)]
    m = Image.new("L", (W, H)); ImageDraw.Draw(m).polygon(crack + [(W, H), (W, 0)], fill=255)
    fr = Image.composite(new, old, m).convert("RGBA")
else:
    fr = new.convert("RGBA"); crack = None

b = V.bust_sprite(th.get("who", "jiwoo"), th.get("expr", "sad")); b = b.resize((int(b.width * 1.05), int(b.height * 1.05)))
fr.alpha_composite(b, (W - b.width + 300, H - b.height + 230))
if crack:
    cl = Image.new("RGBA", (W, H)); ImageDraw.Draw(cl).line(crack, fill=(255, 255, 255, 255), width=14, joint="curve")
    fr = Image.alpha_composite(Image.alpha_composite(fr, cl.filter(ImageFilter.GaussianBlur(14))), cl)
    put(fr, th.get("left_label", ""), 80, 470, 70, (255, 230, 180)); put(fr, th["left_big"], 300, 520, 150, (255, 214, 74), 14)
    put(fr, th.get("right_label", ""), 80, 1450, 70, (200, 220, 255)); put(fr, th["right_big"], 300, 1400, 150, (255, 60, 60), 14)
    if th.get("middle"): put(fr, th["middle"], 44, W // 2, 500, (255, 255, 255), 6)
else:
    put(fr, th.get("right_label", ""), 76, 560, 80, (255, 214, 74)); put(fr, th["right_big"], 330, 560, 170, (255, 255, 255), 14)
txt = V.text_img(th["banner"], V.SANS, 120, fill=(255, 255, 255), stroke=5, sc=(0, 0, 0))
if txt.width > W - 200: txt = txt.resize((W - 200, int(txt.height * (W - 200) / txt.width)))
pad = 40; bw, bh = txt.width + pad * 2, txt.height + 50; bx, by = (W - bw) // 2, H - bh - 70
fr.alpha_composite(Image.new("RGBA", (bw, bh), (205, 25, 35, 255)), (bx, by)); fr.alpha_composite(txt, (bx + pad, by + 22))
out = os.path.join(os.path.dirname(plan), "thumbnail.jpg")
fr.convert("RGB").resize((1280, 720), Image.LANCZOS).save(out, quality=93); print("thumbnail:", out)
