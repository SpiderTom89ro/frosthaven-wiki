---
name: fh-img-gallery-race
description: Generate the 1600×900 Gallery image of a Frosthaven race showing two of its people, a man and a woman (the woman about half a head shorter) or, for creature races whose sexes are unknown, two individuals of slightly different size, heads and upper bodies, from the sources and general appearance descriptions, and place it. Use when a race page has no Gallery image.
---

# Gallery image: race

Load `fh-wiki-basics` and `fh-img-basics` first.

## Spoiler check
- Only races the group knows. Never a sealed race.

## 1. Collect the description
- The race page, its Sources, the backs of character mats of that race, known NPCs and characters of the race.
- If needed, general published descriptions of the race's appearance from the internet (appearance only: build, skin, horns, fur, eyes, typical clothing; no plot).
- The race block of the prompt is the race's **attributes_for_prompt**, copied word for word, within its **Scope** (`fh-img-basics/references/consistency.md`, section 4). If the race has no Prompt Attributes yet, write them now from the points above (`skills/fh-prompt-attributes`) and save them after the image is approved.
- **Input images:** the race's reference images **Man front** and **Woman front** (View Full body front), if they exist.

## 2. Prompt
- Base style + variant **Portrait** with two people: "Two <race> side by side, a man and a woman, the woman about half a head shorter than the man, heads and upper bodies, three-quarter view, <race block>, clothing and gear typical of their people."
- **Every race:** one man and one woman; the woman about half a head shorter.
- **Exception, creature races whose sexes are unknown (e.g. Lurker):** two individuals, one a little smaller than the other; they may be two known kinds of the race. Input images: the Full body front references of those monsters. Replace "a man and a woman …" in the prompt accordingly.
- Do not stress masculine or feminine features. Many races show little visible difference between the sexes (e.g. Harrower); the race's look from the sources comes first. What matters is two clearly separate people; the height difference is enough to tell them apart.
- Background softly out of focus: the race's home region if known, otherwise the outpost; weather by its region and the season of the current week (`style-guide.md`, section 3). Palette, composition 16:9 with both faces in the upper half; negative line.

## 3. Create
- Generate, check (exactly two people, the woman about half a head shorter – for the exception: one a little smaller –, heads and upper bodies visible, race traits right, matching the Prompt Attributes and not distorted by gender features, no text), regenerate at most twice.
- Post-process to exactly 1600×900.
- Save as `Race_<name>_Gallery.png` (or the prefix the project folder uses).

## 4. Place
- `fh-img-place`, kind Gallery image (Image object "Depicts" the race; first block of the race page; Created with, Time and Location as in `consistency.md`, section 6).
