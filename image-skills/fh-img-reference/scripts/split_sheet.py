"""Cut a reference sheet with up to three figures side by side into single images.

Usage:
  python split_sheet.py <sheet.png> <out_prefix> [head_fraction] [--nohead]
                        [--names front,side,back] [--head head]

- Finds the two cuts in the empty gaps near 1/3 and 2/3 of the width (never through a figure).
- Removes thin divider lines and stray pieces of the neighbouring figure (connected components).
- Writes <out_prefix>_<name>.png per figure (at least 907 px wide, background kept), and
  <out_prefix>_<head>_<name>.png head crops for the first two figures (front, side), cut from
  the top `head_fraction` (default 0.2) of the figure's height. --nohead skips the head crops.
- A sheet with two figures (race: front/back): pass --names front,back; the cuts use halves.
Needs numpy, Pillow and opencv-python.
"""
import sys
import numpy as np
from PIL import Image
import cv2

names = ["front", "side", "back"]
head = "head"
nohead = False
args = []
argv = sys.argv[1:]
i = 0
while i < len(argv):
    o = argv[i]
    if o == "--names":
        names = argv[i + 1].split(","); i += 2; continue
    if o == "--head":
        head = argv[i + 1]; i += 2; continue
    if o == "--nohead":
        nohead = True; i += 1; continue
    args.append(o); i += 1
raw, pre = args[0], args[1]
HF = float(args[2]) if len(args) > 2 else 0.2
n = len(names)

im = Image.open(raw).convert("RGB")
a = np.asarray(im).astype(int)
H, W, _ = a.shape
corners = [a[:20, :20], a[:20, -20:], a[-20:, :20], a[-20:, -20:]]
bg = np.median(np.concatenate([c.reshape(-1, 3) for c in corners]), axis=0)
d = np.abs(a - bg).sum(axis=2) > 40

# ignore thin vertical divider lines (columns dark over almost the whole height)
colfrac = d.mean(axis=0)
for x in np.where(colfrac > 0.95)[0]:
    if colfrac[max(0, x - 8)] < 0.95 or colfrac[min(W - 1, x + 8)] < 0.95:
        a[:, x] = bg
        d[:, x] = False

# cut in the emptiest column near each k/n of the width
cnt = d.sum(axis=0).astype(float)
cuts = []
for k in range(1, n):
    c = W * k // n
    lo, hi = max(0, c - 300), min(W, c + 300)
    seg = cnt[lo:hi]
    idx = np.where(seg <= seg.min() + 2)[0]
    cuts.append(int(idx[np.argmin(np.abs(idx + lo - c))] + lo))
edges = [0] + cuts + [W]

OUT_W = 907
for i, name in enumerate(names):
    x0, x1 = edges[i], edges[i + 1]
    m = d[:, x0:x1].copy()
    mm = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
    nl, lab, stats, _ = cv2.connectedComponentsWithStats(mm, connectivity=8)
    if nl > 1:
        big = stats[1:, cv2.CC_STAT_AREA].max()
        keep = np.zeros(nl, bool)
        for j in range(1, nl):
            x, y, w, h, area = stats[j]
            divider = w < 12 and h > 0.7 * H
            edge = x == 0 or x + w == m.shape[1]
            if divider:
                continue
            if area >= 0.15 * big or (not edge and area >= 30):
                keep[j] = True
        km = keep[lab]
        dil = cv2.dilate(km.astype(np.uint8), np.ones((7, 7), np.uint8)).astype(bool)
        strip = a[:, x0:x1].copy()
        strip[~dil] = bg
        a[:, x0:x1] = strip
        m = km
        d[:, x0:x1] = km
    cols = np.where(m.sum(axis=0) > 0)[0]
    fx0, fx1 = x0 + cols[0], x0 + cols[-1] + 1
    fw = fx1 - fx0
    cw = max(OUT_W, fw + 40)
    canvas = np.ones((H, cw, 3)) * bg
    off = (cw - fw) // 2
    canvas[:, off:off + fw] = a[:, fx0:fx1]
    out = canvas.astype("uint8")
    Image.fromarray(out).save(f"{pre}_{name}.png")
    print(name, "cut", x0, x1, "figure", fx0, fx1, "width", cw)
    if nohead or i >= 2 or (n == 2 and i == 1):
        continue
    dd = np.abs(out.astype(int) - bg).sum(axis=2) > 40
    rows = np.where(dd.sum(axis=1) > 3)[0]
    top, bot = rows[0], rows[-1]
    hh = int((bot - top) * HF)
    c2 = np.where(dd[top:top + hh].sum(axis=0) > 2)[0]
    bx0, bx1 = c2[0], c2[-1]
    s = int(max(bx1 - bx0, hh) * 1.12)
    cx = (bx0 + bx1) // 2
    y0 = max(0, top - int(s * 0.05))
    xa = max(0, cx - s // 2)
    xb = min(out.shape[1], xa + s)
    xa = max(0, xb - s)
    Image.fromarray(out[y0:y0 + s, xa:xb]).save(f"{pre}_{head}_{name}.png")
