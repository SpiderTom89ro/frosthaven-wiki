---
name: fh-img-gallery-npc
description: Generate the 1600×900 Gallery image of a Frosthaven NPC - one person, head and upper body - from the wiki, its sources and general descriptions, and place it. Use when an NPC page has no Gallery image.
---

# Gallery image: NPC

Load `fh-wiki-basics` and `fh-img-basics` first.

## Spoiler check
- Only what the group has seen or read about the NPC. No later fate, no hidden allegiance in the picture (no telling symbols, no wounds the group has not seen).

## 1. Collect the description
- The NPC page (appearance, role, what we know), its Sources, its faction and race, where it stays.
- If the NPC is a known figure of the game world, general published descriptions of their appearance may be added (appearance only).
- Race or appearance unknown: ask the user once whether the NPC looks like someone in an existing picture (e.g. a figure in the faction's image). If so, crop that figure as input image and write its look into the Prompt Attributes. Only without an answer hide it (hood, shadow, helmet) instead of choosing one.
- **Consistency:** follow `fh-img-basics/references/consistency.md` (week, location and region, cast list, layer model). Prompt Attributes (`skills/fh-prompt-attributes`) of the NPC, its race and its faction; missing ones are written now, from what this step collected, and saved after the image is approved. The NPC's paragraph holds only what is personal; race and faction come in as their Short versions.
- **Input images:** the NPC's reference image **Head front** or **Full body front** (by framing); none yet: the race's reference image of the matching sex, and create the NPC's references after approval (`fh-img-reference`).

## 2. Prompt
- Base style + variant **Portrait**: one person, head and upper body, three-quarter view, expression that fits the role and the relationship to the group.
- The figure by the layer model, PA texts **word for word**; nothing in the prompt may contradict them. Background softly out of focus: where the NPC is usually met; weather by its region and the season of the week. Palette, composition 16:9 with the face in the upper half; negative line.

## 3. Create
- Generate, check (exactly one person, head and upper body, matches the Prompt Attributes, no text), regenerate at most twice.
- Post-process to exactly 1600×900.
- Save as `NPC_<name>_Gallery.png` (or the prefix the project folder uses).

## 4. Place
- `fh-img-place`, kind Gallery image (Image object "Depicts" the NPC; first block of the NPC page; Created with, Time and Location as in `consistency.md`, section 6). The NPC's icon stays the type emoji; never set the portrait as icon.
