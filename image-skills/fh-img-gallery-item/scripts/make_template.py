"""Build a blank parchment template from many Frosthaven item card fronts.

Usage: python make_template.py <output.png> <card.png> [<card.png> ...]
Only cards of the most common size (391x600 in worldhaven) are used.
"""
import sys
from collections import Counter
import numpy as np
from PIL import Image

out, files = sys.argv[1], sys.argv[2:]
size = Counter(Image.open(f).size for f in files).most_common(1)[0][0]
A = np.stack([np.asarray(Image.open(f).convert("RGB")).astype(float)
              for f in files if Image.open(f).size == size])
# start: per pixel the value at the 80th brightness percentile (parchment is light)
idx = np.argsort(A.sum(-1), axis=0)[int(0.8 * len(A))]
t = np.take_along_axis(A, idx[None, ..., None].repeat(3, -1), 0)[0]
# refine: mean of the cards close to the current value
for _ in range(4):
    w = (np.sqrt(((A - t) ** 2).sum(-1)) < 30)[..., None]
    c = w.sum(0)
    t = np.where(c > 2, (A * w).sum(0) / np.maximum(c, 1), t)
Image.fromarray(t.astype(np.uint8)).save(out)
print(f"template from {len(A)} cards of size {size}")
