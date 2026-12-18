---
name: fh-img-gallery-building
description: Create the 1600×900 Gallery image of a Frosthaven outpost building from its worldhaven building card - cut out the building artwork, centre it on a flat light grey background (#EAEAEA) - and place it. Use when a building page has no Gallery image or the building was upgraded.
---

# Gallery image: building

Load `fh-wiki-basics` and `fh-img-basics` first.

## Spoiler check
- Only buildings the group has unlocked or built. Use the card of the **current level**; do not show higher levels.

## 1. Get the card
- Look in the download folder for building cards first; otherwise get it from worldhaven (Frosthaven building cards), by the route in the project instructions or in `fh-source-import`.

## 2. Cut out the building
- Crop the artwork area of the card (the illustration of the building), leaving out frame, title, numbers, costs and rule text.
- If text or frame parts still overlap the art: remove them with the editing tool ("remove the text and card frame, repaint the covered areas in the same style").
- **Cut out with transparency, not as a rectangle:** treat the parchment and banner colours connected to the crop edge as background, keep the largest parts, fill holes. A rectangle would carry card background, banner edges and lines onto the canvas.
- Check every cut-out on the grey canvas and remove banner remnants (e.g. teal specks next to smoke or roofs).
- **Several upgrade pictures instead of one building** (e.g. Workshop: Boat, Sled, Climbing Gear): cut out each one and place them side by side at the same scale, vertically centred, with a small gap. The group counts as the subject in section 3; the 90 % width limit applies.

## 3. Build the image
- Keep the cut-out art itself unchanged; it fills about 80 % of the height, centred.
- **Background:** a flat, plain canvas of 1600×900 in light neutral grey **#EAEAEA** (HSV 0/0/91 %, RGB 234/234/234), the same as for scenario stickers. No painted extension, no blur, no texture, no editing or generation tool.
- Scale the cut-out with `LANCZOS` to about 80 % of the height (at most 90 % of the width) and paste it centred.
- Check the result: exactly 1600×900, real PNG, building complete and centred.

```python
from PIL import Image

def building_on_grey(src, dst, w=1600, h=900, height_share=0.8, width_share=0.9):
    im = Image.open(src).convert("RGBA")
    f = min(h * height_share / im.height, w * width_share / im.width)
    fg = im.resize((round(im.width * f), round(im.height * f)), Image.LANCZOS)
    bg = Image.new("RGBA", (w, h), (234, 234, 234, 255))
    bg.alpha_composite(fg, ((w - fg.width) // 2, (h - fg.height) // 2))
    bg.convert("RGB").save(dst, "PNG")
```
- Save as `Building_<no>_<name>_Gallery.png` (or the prefix the project folder uses). On an upgrade, the old file goes to the discarded folder.

## 4. Prompt Attributes
- The card (or sticker) of the current level is the **basis of the building's look**. Write or update its Prompt Attributes from the cut-out art (`skills/fh-prompt-attributes`): shape, materials, roof, signs of its use. Reference image: this Image object.
- After an upgrade: update the paragraph from the new card, add a History line, and put generated images showing the old look (covers, outpost scenes) on "Deviating images (to do)".
- Generated images that show the building (covers, outpost scenes) use this paragraph word for word.

## 5. Place
- Origin text for the Image object: repo path of the card, "building art cut out, unchanged, centred on a flat #EAEAEA canvas, 80 % of the height".
- `fh-img-place`, kind Gallery image (Image object "Depicts" the building; the first block of the building page shows the full building card, not this image).
