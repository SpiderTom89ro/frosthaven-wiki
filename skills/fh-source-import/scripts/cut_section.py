"""Cut one section out of a Frosthaven Section Book page and save it as an image.

Usage:
  python cut_section.py <book.pdf> --page 7 --list
      list the section numbers printed on the page with the position of each heading
      (numbers inside "Section Links" boxes are listed too; headings start a blue bar)
  python cut_section.py <book.pdf> <output.png> --page 7 --box x0,y0,x1,y1 [--hide x0,y0,x1,y1 ...]

--page is the page of the PDF file, not the printed one (default 1). Coordinates are PDF points,
origin top left (a page is 630x810). --hide covers an area with opaque ink.
See SKILL.md, "Cut-out section". Needs Pillow, numpy and scipy, and the poppler tools
pdftoppm and pdftotext.
"""
import argparse
import os
import re
import subprocess
import tempfile
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage

DPI = 200
SCALE = DPI / 72


def sections(pdf, page):
    text = subprocess.run(["pdftotext", "-f", str(page), "-l", str(page), "-bbox", pdf, "-"],
                          check=True, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL).stdout.decode("utf-8")
    word = r'<word xMin="([\d.]+)" yMin="([\d.]+)"[^>]*>(\d+\.\d+)</word>'
    return [(n, round(float(x)), round(float(y))) for x, y, n in re.findall(word, text)]


def render(pdf, page):
    with tempfile.TemporaryDirectory() as folder:
        base = os.path.join(folder, "page")
        subprocess.run(["pdftoppm", "-f", str(page), "-l", str(page), "-r", str(DPI), "-png", "-singlefile",
                        pdf, base], check=True, stderr=subprocess.DEVNULL)
        with Image.open(base + ".png") as img:
            return img.convert("RGB")


def noise(shape, sigma, seed):
    n = ndimage.gaussian_filter(np.random.default_rng(seed).normal(size=shape), sigma, mode="wrap")
    return (n - n.min()) / (n.max() - n.min())


def ink(img, areas):
    shape, mask = (img.height, img.width), Image.new("L", img.size, 0)
    draw = ImageDraw.Draw(mask)
    for box in areas:
        draw.rectangle([v * SCALE for v in box], fill=255)
    hidden = np.asarray(mask) > 0
    # ragged edge around the area; the area itself is always fully covered
    near = ndimage.gaussian_filter(ndimage.binary_dilation(hidden, iterations=6).astype(float), 5)
    soft = near + (noise(shape, 5, 5) - 0.5) * 0.5 > 0.5
    edge = np.asarray(Image.fromarray((soft * 255).astype("uint8")).filter(ImageFilter.GaussianBlur(1)))
    m = np.where(hidden, 1.0, edge / 255.0)[..., None]
    colour = np.array([38, 28, 24]) + noise(shape, 12, 8)[..., None] * 22
    return Image.fromarray((np.asarray(img) * (1 - m) + colour * m).clip(0, 255).astype("uint8"))


def area(text):
    try:
        box = tuple(float(v) for v in text.split(","))
        if len(box) == 4 and box[0] < box[2] and box[1] < box[3]:
            return box
    except ValueError:
        pass
    raise argparse.ArgumentTypeError("needs x0,y0,x1,y1 with x0 < x1 and y0 < y1")


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("source")
    p.add_argument("output", nargs="?")
    p.add_argument("--page", type=int, default=1)
    p.add_argument("--box", type=area, metavar="x0,y0,x1,y1")
    p.add_argument("--hide", type=area, action="append", default=[], metavar="x0,y0,x1,y1")
    p.add_argument("--list", action="store_true")
    o = p.parse_args()
    if o.list:
        for number, x, y in sections(o.source, o.page):
            print(f"{number}  x={x} y={y}")
    elif o.output and o.box:
        img = render(o.source, o.page)
        if o.hide:
            img = ink(img, o.hide)
        img.crop([round(v * SCALE) for v in o.box]).save(o.output, optimize=True)
    else:
        p.error("give an output file and --box, or use --list")
