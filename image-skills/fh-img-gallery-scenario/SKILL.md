---
name: fh-img-gallery-scenario
description: Create the 1600×900 Gallery image of a Frosthaven scenario from its worldhaven scenario sticker, centred on a flat light grey background (#EAEAEA), and place it. Use when a scenario page has no Gallery image.
---

# Gallery image: scenario

Load `fh-wiki-basics` and `fh-img-basics` first.

## Spoiler check
- Only scenarios the group has unlocked (status unlocked, running, won, lost). Locked scenarios get no image.

## 1. Get the sticker
- Look in the project folder's download folder for scenario stickers first (subfolders included).
- Otherwise get it from the worldhaven repository (scenario / location stickers of Frosthaven, named by scenario number), by the download route in the project instructions or in `fh-source-import`. Store it with the type prefix in the download folder.

## 2. Build the image
- Stickers are small and often round or irregular with transparency. Keep the sticker art itself unchanged; it fills about 80 % of the height, centred.
- **Background:** a flat, plain canvas of 1600×900 in light neutral grey **#EAEAEA** (HSV 0/0/91 %, RGB 234/234/234). No painted extension, no blur, no texture, no editing or generation tool.
- Scale the sticker with `LANCZOS` to about 80 % of the height (at most 90 % of the width) and paste it centred, keeping its transparency.
- Check the result: exactly 1600×900, real PNG, sticker complete and centred.

```python
from PIL import Image

def sticker_on_grey(src, dst, w=1600, h=900, height_share=0.8, width_share=0.9):
    im = Image.open(src).convert("RGBA")
    f = min(h * height_share / im.height, w * width_share / im.width)
    fg = im.resize((round(im.width * f), round(im.height * f)), Image.LANCZOS)
    bg = Image.new("RGBA", (w, h), (234, 234, 234, 255))
    bg.alpha_composite(fg, ((w - fg.width) // 2, (h - fg.height) // 2))
    bg.convert("RGB").save(dst, "PNG")
```
- Save as `Scenario_<no>_<name>_Gallery.png` (or the prefix the project folder uses).

## 3. Place
- Origin text for the Image object: repo path of the sticker, "sticker unchanged, centred on a flat #EAEAEA canvas, 80 % of the height".
- `fh-img-place`, kind Gallery image (Image object "Depicts" the scenario; first block of the scenario page).
