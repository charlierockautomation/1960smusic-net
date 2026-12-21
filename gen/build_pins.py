# -*- coding: utf-8 -*-
"""Pinterest pin images: one 1000x1500 text-only JPEG per eligible page.

Same family as gen/build_share_cards.py (brown/gold/cream, DejaVu Serif,
double gold border) in four colour variants. Text comes only from the page
(H1, meta description) and, for song/artist pages, gen/key_facts_data.py.
Writes pins/<type>-<slug>.jpg. Default builds missing pins only.

Usage: python3 gen/build_pins.py [--force] [--only <path-substring>]
"""
import os
import re
import sys
import zlib

from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pinterest_lib as L

W, H = 1000, 1500
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
# (background, accent, main text, muted text)
VARIANTS = [
    ((61, 43, 31), (205, 160, 92), (239, 227, 207), (214, 196, 168)),    # brown
    ((84, 29, 36), (214, 170, 100), (243, 232, 214), (223, 200, 176)),   # burgundy
    ((239, 227, 207), (126, 86, 36), (61, 43, 31), (92, 66, 46)),        # cream
    ((27, 56, 54), (214, 170, 100), (240, 232, 214), (200, 214, 204)),   # forest
]
MAX_BYTES = 300 * 1024


def lum(c):
    def ch(v):
        v /= 255
        return v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    return 0.2126 * ch(c[0]) + 0.7152 * ch(c[1]) + 0.0722 * ch(c[2])


def contrast(a, b):
    la, lb = sorted((lum(a), lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


for _bg, *_fg in VARIANTS:
    for _c in _fg:
        assert contrast(_bg, _c) >= 4.5, (_bg, _c, contrast(_bg, _c))


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, f, max_w):
    lines, cur = [], ""
    for word in text.split():
        t = (cur + " " + word).strip()
        if d.textlength(t, font=f) <= max_w or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def fit_block(d, text, path, sizes, max_w, max_lines):
    """Largest size whose wrap fits max_lines; else trim words with an ellipsis."""
    cap = max_lines if callable(max_lines) else (lambda s: max_lines)
    for s in sizes:
        f = font(path, s)
        lines = wrap(d, text, f, max_w)
        if len(lines) <= cap(s) and all(d.textlength(x, font=f) <= max_w for x in lines):
            return f, lines
    f = font(path, sizes[-1])
    words = text.split()
    while words:
        words.pop()
        lines = wrap(d, " ".join(words).rstrip(",;:") + "…", f, max_w)
        if len(lines) <= cap(sizes[-1]):
            return f, lines
    return f, [text[:20]]


def spaced(d, xy, text, f, fill, gap=6):
    total = sum(d.textlength(c, font=f) for c in text) + gap * (len(text) - 1)
    x = xy[0] - total / 2
    for c in text:
        d.text((x, xy[1]), c, font=f, fill=fill, anchor="lm")
        x += d.textlength(c, font=f) + gap


def clip(value, limit=46):
    v = re.split(r";| \(", value)[0].strip()
    return v if len(v) <= limit else None


def facts_for(e):
    import key_facts_data as K
    if e["type"] == "song":
        rows, want = K.SONGS.get(e["slug"], {}).get("rows", []), ["Released", "Label", "US peak"]
    elif e["type"] == "artist":
        rows, want = K.ARTISTS.get(e["slug"], {}).get("rows", []), ["Origin", "Genre", "Label"]
    else:
        return []
    got = dict(rows)
    out = []
    for label in want:
        if label in got:
            v = clip(got[label])
            if v:
                out.append((label.upper(), v))
    return out[:3]


def draw_card(e, info, out):
    bg, accent, main, muted = VARIANTS[zlib.crc32(e["slug"].encode()) % len(VARIANTS)]
    im = Image.new("RGB", (W, H), bg)
    d = ImageDraw.Draw(im)
    d.rectangle([34, 34, W - 35, H - 35], outline=accent, width=6)
    d.rectangle([52, 52, W - 53, H - 53], outline=accent, width=1)
    spaced(d, (W / 2, 175), L.KICKERS[e["type"]], font(SERIF_BOLD, 36), accent, 7)
    d.line([W / 2 - 90, 225, W / 2 + 90, 225], fill=accent, width=3)
    maxw = W - 220
    y = 300
    if e["type"] == "otd":
        month, day = L.otd_month_day(e["slug"])
        d.text((W / 2, 330), L.MONTHS[month - 1].upper(), font=font(SERIF_BOLD, 76), fill=main, anchor="mm")
        d.text((W / 2, 560), str(day), font=font(SERIF_BOLD, 330), fill=accent, anchor="mm")
        d.text((W / 2, 770), "IN 1960s MUSIC", font=font(SERIF, 42), fill=main, anchor="mm")
        y = 850
    else:
        facts_on = bool(facts_for(e))
        tf, lines = fit_block(d, info["h1"], SERIF_BOLD, [92, 84, 76, 68, 62, 56, 50, 46],
                              maxw, 4 if facts_on else 5)
        lh = int(tf.size * 1.25)
        for ln in lines:
            d.text((W / 2, y), ln, font=tf, fill=main, anchor="mm")
            y += lh
        y += 20
    d.line([300, y, W - 300, y], fill=accent, width=3)
    y += 62
    facts = facts_for(e)
    room = (1290 - y) if not facts else (1020 - y)
    sf, sub = fit_block(d, info["desc"], SERIF, [42, 38, 34, 31, 28], maxw,
                        lambda s: max(1, room // int(s * 1.4)))
    for ln in sub:
        d.text((W / 2, y), ln, font=sf, fill=muted, anchor="mm")
        y += int(sf.size * 1.4)
    if facts:
        fy = 1110
        d.line([200, fy - 50, W - 200, fy - 50], fill=accent, width=1)
        for label, val in facts:
            lab, vf = font(SERIF_BOLD, 24), font(SERIF, 32)
            while d.textlength(val, font=vf) > W - 200 and vf.size > 22:
                vf = font(SERIF, vf.size - 2)
            d.text((W / 2, fy), label, font=lab, fill=accent, anchor="mm")
            d.text((W / 2, fy + 38), val, font=vf, fill=main, anchor="mm")
            fy += 92
    d.text((W / 2, 1400), "1960smusic.net", font=font(SERIF_BOLD, 40), fill=accent, anchor="mm")
    for q in (88, 80, 70, 60):
        im.save(out, "JPEG", quality=q, optimize=True)
        if os.path.getsize(out) <= MAX_BYTES:
            break
    return out


def main():
    force = "--force" in sys.argv
    only = sys.argv[sys.argv.index("--only") + 1] if "--only" in sys.argv else None
    os.makedirs(L.PINS_DIR, exist_ok=True)
    built = 0
    for e in L.eligible():
        out = os.path.join(L.PINS_DIR, L.pin_name(e))
        if only and only not in e["path"]:
            continue
        if os.path.exists(out) and not force:
            continue
        draw_card(e, L.page_info(e["path"]), out)
        built += 1
    print(f"build_pins: {built} built, {len(os.listdir(L.PINS_DIR))} pins on disk")


if __name__ == "__main__":
    main()
