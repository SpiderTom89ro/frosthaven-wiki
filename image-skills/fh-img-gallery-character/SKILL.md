---
name: fh-img-gallery-character
description: Create the 1600×900 Gallery image of a player's Frosthaven character - the character and the player side by side, arms around each other's shoulders, laughing into the camera in a sunny Frosthaven winter setting, painted in the game's style from the character mat and a photo of the player - and place it. Use when a character page has no Gallery image.
---

# Gallery image: character

Load `fh-wiki-basics` and `fh-img-basics` first.

## 1. Collect
- **Character:** the artwork of the class's character mat (front), as in `fh-img-gallery-class` step 1. If the class Gallery image exists, use its file.
- **Player:** look in the space first (the Player object: Gallery image, Depicted in, icon) and in the project folder.
  - No photo: ask the user for one (a clear front or three-quarter photo of head and shoulders).
  - **Consent:** use a photo only if the player agreed to appear in the wiki picture. If the project instructions do not already confirm it, ask the user. Without that confirmation, stop for this character.
  - Never search the web for a player's photo. Store the photo in the project folder only.
- **Look at the character art:** does the character have visible arms and a clear face with readable features? Some classes do not (e.g. the Geminate). Note the result; it decides the scene in step 3.

## 2. Reference sheet (input image)
The editing tool takes **one** input image, so both references go on one sheet. The sheet only shows who the two people are; the scene comes from the prompt.
- PIL, 1600×900: character left, player right, each in its half.
- Crop the mat to the character; leave out the copyright line and any other text.
- Scale both so that the heads are of similar size and clearly readable.
- Save the sheet in the check folder and look at it before the edit call.
- **Keep the sheet small:** about 480×240, JPEG, no flat single-colour areas (around 15 KB as base64). The edit tool takes only a URL or a data URI (no local path), so the sheet is passed inline; long data URIs break easily and the call fails with a base64 error. If it fails, rebuild the data URI and try again.

## 3. Prompt
Built from `style-guide.md` with the **Buddy** variant. The weather, light and mood lines are replaced by the ones below; base style, palette and negative line stay.
- **Task:** "Use the reference sheet only to know what the two people look like. Paint one new, single scene; do not repaint or copy the sheet."
- **Scene:** the two stand side by side, close together, each with one arm around the other's shoulders. Both laugh and look straight into the camera. Heads and upper bodies, both at the same scale, eye lines level. 16:9, faces in the upper half.
- **Free arms:** none, one or both wave a greeting with the free arm. Choose one option per image (vary it across the party) unless the user sets it.
- **Character:** exactly as on the mat: same face, clothing, gear and colours, in the same style. Use the character's **attributes_for_prompt** word for word for this; if it has none, write them from the mat first (`skills/fh-prompt-attributes`).
- **Character without arms or without a clear face:** do not mention laughing, waving or an arm around the shoulder for the character. Describe it standing close beside the player, as on the mat. The player may still put an arm around it, laugh and wave.
- **Player:** recognisable (same face, hair, beard, glasses if worn). Dressed in typical Frosthaven clothing: cold-weather survival gear, layered furs, worn leather. Leave out headphones, headsets, caps and any other headwear from the photo, and all modern clothing.
- **Background:** a typical Frosthaven winter setting **in sunshine**: blue sky, bright sunlight on the snow, e.g. the outpost walls and snowy roofs, softly out of focus. Only places the group knows (spoiler rules).
- **Mood:** cheerful and warm, friends after a won fight.
- Negative line, plus: "no collage, no split image, no seam in the middle".

## 4. Check
Two people; both recognisable; same scale; the pose as described (arms around shoulders, laughing into the camera — except where step 3 says not to mention it for the character); no headphones or headwear on the player; sunny winter background; one continuous painting with no seam; no text.
- Regenerate at most twice. Show the result to the user before placing, since it shows a real person.
- Without an editing tool: tell the user; generating the player from a text description alone is not used.
- Post-process to exactly 1600×900 and save as `Character_<name>_Gallery.png` (or the prefix the project folder uses), in the folder the project instructions name.

## 5. Place
- `fh-img-place`, kind Gallery image (Image object "Depicts" the character and the player). The character's icon is set by `fh-img-portrait-class-icon`, not here.
