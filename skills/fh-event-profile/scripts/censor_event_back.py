"""Censor a Frosthaven event card back with opaque ink areas (whole card, nothing cropped).

Usage:
  python censor_event_back.py <back.png> --lines
      list the text lines (x0,y0,x1,y1) as an aid for choosing the areas
  python censor_event_back.py <back.png> <output.png> --hide x0,y0,x1,y1 [--hide ...]

Coordinates are pixels of the source image (worldhaven: 429x600). The output is twice as large.
Text under a hidden area is removed from the image before the ink goes on; it is never blurred.
See SKILL.md, "Censored card back". Needs Pillow, numpy and scipy.
"""
import argparse
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage

SCALE, DARK = 2, 110


def light(img):
    return np.asarray(img.convert("L")).astype(float)


def text_lines(img):
    dark = light(img) < DARK
    rows, start, found = dark.sum(1) > 1, None, []
    for y, on in enumerate(list(rows) + [False]):
        if on and start is None:
            start = y
        elif not on and start is not None:
            xs = np.where(dark[start:y].any(0))[0]
            found.append((int(xs[0]), start, int(xs[-1]) + 1, y))
            start = None
    return found


def noise(shape, sigma, seed):
    n = ndimage.gaussian_filter(np.random.default_rng(seed).normal(size=shape), sigma, mode="wrap")
    return (n - n.min()) / (n.max() - n.min())


def censor(img, areas):
    img = img.convert("RGB").resize((img.width * SCALE, img.height * SCALE), Image.LANCZOS)
    a, shape = np.asarray(img).astype(float), (img.height, img.width)
    mask = Image.new("L", img.size, 0)
    draw = ImageDraw.Draw(mask)
    for box in areas:
        draw.rectangle([v * SCALE for v in box], fill=255)
    hidden = np.asarray(mask) > 0
    # 1. remove the text: rebuild every hidden pixel from the surrounding visible parchment only
    paper = (~hidden & (light(img) > 175)).astype(float)
    weight = ndimage.gaussian_filter(paper, 25) + 1e-9
    fill = np.stack([ndimage.gaussian_filter(a[..., c] * paper, 25) / weight for c in range(3)], -1)
    a = np.where(hidden[..., None], fill, a)
    # 2. ink with a ragged edge; long straight edges stay close to the given area
    soft = ndimage.gaussian_filter(hidden.astype(float), 9) + (noise(shape, 5, 5) - 0.5) * 0.45
    ink = Image.fromarray(((soft > 0.5) * 255).astype("uint8")).filter(ImageFilter.GaussianBlur(1))
    colour = np.array([38, 28, 24]) + noise(shape, 12, 8)[..., None] * 22
    m = np.asarray(ink).astype(float)[..., None] / 255
    return Image.fromarray((a * (1 - m) + colour * m).clip(0, 255).astype("uint8"))


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("source")
    p.add_argument("output", nargs="?")
    p.add_argument("--hide", action="append", default=[], metavar="x0,y0,x1,y1")
    p.add_argument("--lines", action="store_true")
    o = p.parse_args()
    card = Image.open(o.source)
    if o.lines:
        for line in text_lines(card):
            print(",".join(map(str, line)))
    elif o.output and o.hide:
        areas = [tuple(int(v) for v in h.split(",")) for h in o.hide]
        if any(len(b) != 4 or b[0] >= b[2] or b[1] >= b[3] for b in areas):
            p.error("--hide needs x0,y0,x1,y1 with x0 < x1 and y0 < y1")
        censor(card, areas).save(o.output)
    else:
        p.error("give an output file and at least one --hide area, or use --lines")
