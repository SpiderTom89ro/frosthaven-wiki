---
name: fh-img-reference
description: Create the generated reference images of a Prompt Attributes object in a Frosthaven campaign wiki - views per type (race, NPC, character, player, monster, building, item), one sheet per call, cutting, Image objects with the View property, and the captioned chapter "Reference images". Use when a PA gets its first reference images, when they are redone, or when another image skill finds them missing.
---

# Reference images

Load `fh-img-basics` first (it loads `fh-wiki-basics`), and `fh-prompt-attributes`. Names below are concepts; use the names in the space.

Reference images are the input images of every later picture of an object (`fh-img-basics/references/consistency.md`, section 5). They are **always generated**, never artwork, card art or photos. Artwork, cards, mats and photos are only the source; when official art exists, stay very close to it.

## 1. Views per type
| PA type | Views | Sheets |
|---|---|---|
| Race | Man front · Man back · Woman front · Woman back (View: Full body front / back) | one sheet per person, front and back, halved |
| NPC | Full body front · side · back, Head front · side | one sheet front / right side / back, cut in thirds; heads cut from the full-body images |
| Character | as NPC, plus **Base clothing** front · side · back | two sheets: game clothing, then the same figure in tight beige trousers and long-sleeved shirt (edit of the first sheet) |
| Player | Full body front · side · back | one sheet from the player's photo, in classic campaign clothing; only head and face come from the photo |
| Monster | Full body front · side · back | one sheet |
| Building | Whole | one image: realistic concept art, three-quarter view from above, on a snow island; no people, no animals. Not from the comic-like building illustration; from the PA text and the card |
| Item | Head 2 (front, side) · Body 3 (front, side, back) · Legs 2 · other slots 1 (Whole) | one sheet per item |
| Faction, Location | none (factions only by their members; locations keep their location image) | – |

- At most **three figures per sheet.** Ask for 2K, 16:9.
- Characters, NPCs and players stay consistent with their race's reference images (pass them as input).

## 2. Prompt rules for every sheet
- Background **flat light grey**, nothing else (buildings: the snow island on light grey). No weather, no time of day.
- Figures standing upright, full body visible, arms slightly away from the body, **both hands fully in frame** (no cut-off hands or feet).
- **No larger objects** on persons and monsters: no staff, stick, weapon, bow, quiver, lantern, shield, animal companion. Close-fitting small parts (belt pouches, a shoulder bag) are fine. Weapons and gear come later by text and item references.
- Same figure, same scale and same lighting in all views of one sheet; gaps between the figures so they can be cut.
- Style: the base style of `style-guide.md`, without the weather line.
- Input image: the source (artwork cut-out, mat, photo, race reference) in full size as a local path.

## 3. Cutting
`scripts/split_sheet.py <sheet> <out_prefix> [head_fraction] [--nohead] [--names …] [--head …]` cuts in the empty gaps, removes divider lines and pieces of the neighbouring figure, and cuts the heads from the front and side figure. Two-figure sheets: `--names front,back`. Use the view names and file names of the project folder (e.g. `--names vorne,Seite,hinten --head Kopf`). Look at every cut image; hands, horns, tails and feet must be complete.

Keep the raw sheet and the prompt next to the images (raw and prompt subfolders of the project folder).

## 4. Into the wiki
- One **Image object** per view: name "Image – <object> (Reference <view>)", Image type **Reference image**, **AI generated** checked, **View** set, **Depicts** the object, **Reference image for** ↔ the PA, **Created with** → the PA, **Used in** → the PA ("Reference image"), File = the cut image. Origin: model, size, input images (link the Image object, or give the file path if there is none) and prompt.
- On the PA: **Reference image** lists all of them; chapter **"Reference images"**: one row of columns, each column holds the image and below it a centred caption with the view. Fixed order: Full body front · side · back · Head front · side; a second row Base clothing front · side · back. Races: Man front · Man back · Woman front · Woman back. Items: front · side · back.
- History line on the PA: date, "reference images created / redone", model and size.

## 5. Redoing reference images
- Keep the Image objects. Swap only their File, the image block, View if it changed, and the Origin text; move the old files to the discarded folder.
- In the PA chapter, replace the image blocks (same order, same captions).
- Images that were made from the old references are not changed automatically. On their pages, add the path of the old file in the discarded folder behind the link, because the link now shows the new image.

## 6. Check
- Every Reference image object has View set; search "Image type = Reference image and View empty" returns nothing.
- PA: Reference image count = number of views of its type; chapter order and captions as in section 4.
