---
name: fh-img-gallery-character
description: Create the 1600×900 Gallery image of a player's Frosthaven character - the character and the player side by side, arms around each other's shoulders, laughing into the camera in sunshine, painted in the game's style from the reference images of the character and the player - and place it. Use when a character page has no Gallery image.
---

# Gallery image: character

Load `fh-wiki-basics` and `fh-img-basics` first.

## 1. Collect
Follow `fh-img-basics/references/consistency.md`. Week N = the current week unless the user names one; Location = Frosthaven (or where the user wants the picture), its Region and the season of week N choose the ground and weather.
- **Character:** its Prompt Attributes (personal paragraph; race and faction Short version by the layer model) and its items in week N (Equipment section with weeks, item Short versions). No PA or no reference images yet: create them first (`fh-prompt-attributes`, `fh-img-reference`).
- **Player:** the Player object and its Prompt Attributes with reference images (made from the player's photo).
  - No photo and no PA: ask the user for a photo (a clear front or three-quarter photo of head and shoulders).
  - **Consent:** use a photo only if the player agreed to appear in the wiki picture. If the project instructions do not already confirm it, ask the user. Without that confirmation, stop for this character.
  - Never search the web for a player's photo. Store the photo in the project folder only.
- **Look at the character's references:** does the character have visible arms and a clear face with readable features? Some classes do not (e.g. the Geminate). Note the result; it decides the scene in step 3.

## 2. Input images
Several input images, as file paths (`consistency.md`, section 5); no hand-made reference sheet:
1. The character, **Full body front** (or **Head front** for a tight shot). With a Body item in week N: **Base clothing front** instead, and the prompt says the beige clothing is completely covered by the item.
2. The player, **Full body front** of the player's PA (only head and face count; clothing from the prompt).
3. Items with a striking shape the character carries in week N (cloak, shield); small items by text.
Name each input in the prompt by number and content.

## 3. Prompt
Built from `style-guide.md` with the **Buddy** variant. The weather, light and mood lines are replaced by the ones below; base style, palette and negative line stay.
- **Task:** "Use the input images only to know what the two people and the items look like. Paint one new, single scene; do not repaint or copy the input images."
- **Scene:** the two stand side by side, close together, each with one arm around the other's shoulders. Both laugh and look straight into the camera. Heads and upper bodies, both at the same scale, eye lines level. 16:9, faces in the upper half.
- **Free arms:** none, one or both wave a greeting with the free arm. Choose one option per image (vary it across the party) unless the user sets it.
- **Character:** built by the layer model (`consistency.md`, section 4), PA texts word for word, with its items of week N (small items always visible: amulet at the neck, potions at the belt).
- **Character without arms or without a clear face:** do not mention laughing, waving or an arm around the shoulder for the character. Describe it standing close beside the player, as on its reference images. The player may still put an arm around it, laugh and wave.
- **Player:** recognisable (same face, hair, beard, glasses if worn), head and face from the player's PA. Dressed in typical Frosthaven clothing: cold-weather survival gear, layered furs, worn leather. Leave out headphones, headsets, caps and any other headwear from the photo, and all modern clothing.
- **Background:** the Location (default the outpost walls and roofs of Frosthaven) **in sunshine**, blue sky, softly out of focus. Ground and snow follow the weather row of its Region and the season of week N (`style-guide.md`, section 3); only the sunshine replaces the weather of that row. Only places the group knows (spoiler rules).
- **Mood:** cheerful and warm, friends after a won fight.
- Negative line, plus: "no collage, no split image, no seam in the middle".

## 4. Check
Two people; both recognisable; same scale; the pose as described (arms around shoulders, laughing into the camera — except where step 3 says not to mention it for the character); no headphones or headwear on the player; sunny background with the ground of the season and region; one continuous painting with no seam; no text.
- Regenerate at most twice. Show the result to the user before placing, since it shows a real person.
- Without a tool that takes input images: tell the user; generating the player from a text description alone is not used.
- Post-process to exactly 1600×900 and save as `Character_<name>_Gallery.png` (or the prefix the project folder uses), in the folder the project instructions name.

## 5. Place
- `fh-img-place`, kind Gallery image (Image object "Depicts" the character and the player; first block of the character page; Created with, Time and Location as in `consistency.md`, section 6). The character's icon is set by `fh-img-portrait-class-icon`, not here.
