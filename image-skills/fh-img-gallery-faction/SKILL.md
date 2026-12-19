---
name: fh-img-gallery-faction
description: Generate the 1600×900 Gallery image of a Frosthaven faction showing several members as one group, from the wiki and its sources, and place it. Use when a faction page has no Gallery image.
---

# Gallery image: faction

Load `fh-wiki-basics` and `fh-img-basics` first.

## Spoiler check
- Only factions the group has met. Show only members, races, colours and symbols the group knows.

## 1. Collect the description
- The faction page (self-image, leaders, attitude), its Sources, its known NPCs and their races, where it is based.
- Pick shared visual markers: clothing, colours, banners, weapons, the setting they are usually met in.
- Named members the group knows (leader, scouts, envoys) appear in the picture, at its centre, before any unnamed member.
- The party's own faction: the players' characters may appear, as they look on their character mats.
- **Consistency:** follow `fh-img-basics/references/consistency.md` (cast list, layer model, state at week N). Prompt Attributes (`skills/fh-prompt-attributes`) of the faction and of every **named** member who will be visible (NPCs, characters) and their races. Missing ones are written now, from what this step collected, and saved after the image is approved. Unnamed members get none.
- **Input images:** the reference image of every visible named member, view by pose (at most 4 persons, `consistency.md`, section 5), so they are recognisable.

## 2. Prompt
- Base style + variant **Group**: three to six members, clearly one group through shared markers; leaders slightly in front.
- The faction's Short version for the shared markers, each named member by the layer model, PA texts **word for word**; unnamed members only wear the markers.
- Background: the faction's own seat (e.g. its hall in its home city), not where the party met them, unless the user names a place. Builds, clothing and body language show the faction's self-image and attitude from its page (e.g. well-fed, arrogant, greedy merchants in an opulent room). Weather by its region and the season of the week, palette, composition 16:9 with faces in the upper half; negative line.
- **Head count:** state the exact total and rule out extras ("exactly N people in total, no extra figure, no child"). Describe a size difference (e.g. a small Quatryl) by naming that figure from its input image ("the hooded figure from image 2, shorter than the others"), not with "very small … in front" alone, which can add a new figure.
- **With input images:** ask for a "close group shot from the knees up", the members "in a loose, overlapping cluster", and add "do not line them up like cut-out figures" and "no character lineup" to the negative line. Otherwise the model copies the references as a stiff row of figures.

## 3. Create
- Generate, check (exact head count, one continuous scene and no row of cut-out figures, readable as a group, named members match their Prompt Attributes, no text), regenerate at most twice.
- Post-process to exactly 1600×900.
- Save as `Faction_<name>_Gallery.png` (or the prefix the project folder uses).

## 4. Place
- `fh-img-place`, kind Gallery image (Image object "Depicts" the faction; first block of the faction page; Created with, Time and Location as in `consistency.md`, section 6).
