# -*- coding: utf-8 -*-
"""Contact sheets of sample pins for eyeballing (writes to reports/logs/pinsheets)."""
import os
import sys
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pinterest_lib as L

out_dir = os.path.join(L.ROOT, "reports", "logs", "pinsheets")
os.makedirs(out_dir, exist_ok=True)
es = L.eligible()
by = {}
for e in es:
    by.setdefault(e["type"], []).append(e)


def pick(t, n, step=None):
    xs = by[t]
    step = step or max(1, len(xs) // n)
    return xs[::step][:n]


sample = (pick("song", 9) + pick("artist", 6) + pick("otd", 6) + pick("genre", 3)
          + pick("year", 2) + pick("trending", 2) + pick("tool", 2) + pick("data", 1) + pick("list", 1))
if "--long" in sys.argv:
    sample = sorted(es, key=lambda e: -len(L.page_info(e["path"])["h1"]))[:12]
per, sc = 4, 0.55
for i in range(0, len(sample), per):
    grp = sample[i:i + per]
    sheet = Image.new("RGB", (int(1000 * sc) * per, int(1500 * sc)), (128, 128, 128))
    for j, e in enumerate(grp):
        im = Image.open(os.path.join(L.PINS_DIR, L.pin_name(e))).resize((int(1000 * sc), int(1500 * sc)))
        sheet.paste(im, (j * int(1000 * sc), 0))
    p = os.path.join(out_dir, f"sheet{i // per:02d}.png")
    sheet.save(p)
    print(p, [L.pin_name(e) for e in grp])
