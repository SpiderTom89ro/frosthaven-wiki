---
name: fh-img-gallery-item
description: Create the 1600×900 Gallery image of a Frosthaven item from its worldhaven item card - cut the item art out of the parchment by comparing it with a blank card template, centre it on a flat light grey background (#EAEAEA) - and place it. Use when an item page has no Gallery image.
---

# Gallery image: item

Load `fh-wiki-basics` and `fh-img-basics` first. Same look as building gallery images (`fh-img-gallery-building`): the art from the card, unchanged, on a flat #EAEAEA canvas.

## Spoiler check
- Only items the group knows (`fh-item-profile`). Use the card front; never the back.

## 1. Get the card
- Look in the download folder for item cards first; otherwise get them from worldhaven: `images/items/frosthaven/<range>/fh-<NNN>-<name>.png` (card fronts, 391×600), by the route in the project instructions or in `fh-source-import`.

## 2. Parchment template
Item art sits on a torn parchment with wood and shadow at the edges, so a colour key leaves edge remnants or cuts into the art. Instead, compare each card with a **blank parchment template**: the per-pixel background that all card fronts share.
- Build it once from many card fronts of the same size (e.g. the first 50 items plus the ones you need) with `scripts/make_template.py`: start with the per-pixel value at the 80th brightness percentile, then repeat four times: take the mean of the cards that lie within colour distance 30 of the current value.
- Keep the template with the check files (e.g. `_check/Item_Parchment_Template.png`); it serves all later items.

## 3. Cut out the item
The scripts need `scipy`, `numpy` and `Pillow`; install them first if missing.

`scripts/cut_item.py <card> <output> <template> [T] [OPEN] [KEEP]`
- Art box on the card: (4, 67, 292, 286). Mask = colour distance to the template above **T** (default 30).
- **OPEN** (default 1): one binary opening removes specks; **KEEP** (default 0.08): keep only parts larger than this share of the largest part. Then fill holes and soften the edge (Gaussian blur 0.8 on the alpha).
- Thin parts need gentler values, otherwise they vanish:
  - bow with arrow: `T=16 OPEN=0 KEEP=0.01` (a hair-thin string can still be lost)
  - scepter with hanging beads: `T=20 OPEN=0 KEEP=0.01`
- Check every result on the grey canvas: item complete, no parchment edge, no wood or shadow remnants. Adjust T, OPEN and KEEP per card if needed.

### Shop cards (items 120 and up)
Purchasable items have a gold price coin at the right edge of the parchment and a slightly different parchment, so the template and box of the crafted items (001–119) do not fit: the coin and the torn edge end up in the cut-out.
- Build a second template only from shop cards (e.g. 120–264) with `scripts/make_template.py`.
- Cut with `scripts/cut_item_shop.py <card> <output> <template> [T] [OPEN] [KEEP]`: larger art box (2, 62, 389, 292) and a round mask over the coin (centre 318/255, radius 44). Same parameters as above.
- Open shapes need a lower threshold, e.g. weighted net `T=14 OPEN=0 KEEP=0.01` (keeps the mesh and the hooks).

## 4. Build the image
- The script scales the cut-out with `LANCZOS` to 80 % of the height (at most 90 % of the width) and centres it on a flat 1600×900 canvas in **#EAEAEA**. No painted extension, no blur, no editing or generation tool.
- Check: exactly 1600×900, real PNG.
- Save as `Item_<NNN>_<Name>_Gallery.png` (or the prefix the project folder uses).

## 5. Place
- `fh-img-place`, kind Gallery image: the file in the hidden **Gallery image** property. The first block of the item page shows the full item card (the file of its card Source), not this image. Create the Image object "Image – <name>" (Image type Item illustration) with Depicts ↔ Depicted in, as in `fh-img-place`.
- Gallery views of the Items query take their card image from Gallery image.
