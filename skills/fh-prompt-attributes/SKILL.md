---
name: fh-prompt-attributes
description: Create and maintain the Prompt Attributes of a Frosthaven campaign wiki - the fixed English look description of a race, faction, NPC, character, location, building or item that every generated image copies word for word, so things look the same across all images. Use before generating an image that shows such an object, when new appearance information turns up, and when images no longer match.
---

# Prompt Attributes

Load `fh-wiki-basics` first; for image work also `fh-img-basics`. Type, properties and template: `fh-wiki-basics/references/schema.md` (section "Prompt Attributes"). Names below are concepts; use the names in the space.

## What they are
- One **Prompt Attributes** object per described object (race, faction, NPC, character, location, building, item), named "Prompt Attributes – <object name>".
- **attributes_for_prompt**: one English paragraph, about 60 words at most. Image prompts copy it **word for word**; it is never paraphrased in a prompt.
- **Prompt attributes for** → the object (exactly one); its reverse **Has prompt attributes** on the object. Set both.
- **Prompt attributes for type**: the object's type (select). Must match the target; views filter by it.
- **Reference image** → the approved Image object that shows the look best; its reverse **Reference image for** on the Image object. Set both; when the reference image changes, remove the old reverse link.
- **Items** have no Image objects: their Reference image is the file of the item's **Gallery image** (no reverse link on a file).

## When to create
- **Not in advance.** Prompt Attributes are created when the object first appears on a generated image (portrait, group picture, cover, location picture) – before the prompt is written. Exceptions: player characters, whose look is fixed by the character mat; create theirs whenever useful. Items, whose look is fixed by the card art: create theirs together with the item (`fh-item-profile`).
- **Only named things.** Unnamed extras in a group picture get none; they wear only their faction's markers.
- Look for existing ones first (search the type, or "Has prompt attributes" on the object). Never create a second one for the same object.

## Writing attributes_for_prompt
Order of content:
- **Person (NPC, character):** race block · build and apparent age · face (hair, beard, eyes, scars, skin) · clothing and colours · trademarks and gear.
- **Race:** build, skin or fur, horns, eyes, typical clothing; written so it can be the race block of its NPCs.
- **Faction:** shared colours, clothing, symbols, banners, weapons; what makes members recognisable as one group.
- **Location:** terrain, buildings or structures, scale, typical weather and light.
- **Building:** always from the **building card or sticker of its current level** (see `fh-img-gallery-building`): shape, materials, roof, signs of its use. After an upgrade, update it from the new card.
- **Character:** from the front of the character mat; nothing added.
- **Item:** from the card art as the gallery image shows it: shape, material, colours, notable details; not the drawing style of the card, no game mechanics.

Rules:
- **Inheritance:** an NPC's paragraph starts with its race's look (shortened if needed) and uses its faction's markers in the clothing. If the race or faction has Prompt Attributes, use them.
- **Spoiler rules** of `fh-wiki-basics` apply: only what the group has seen or read.
- **Freely chosen details are fixed.** What the wiki does not say (hair colour, a scar, cloak colour) may be chosen for the first image; once that image is approved, it is part of the paragraph and stays.
- Race unknown: write "race hidden (hood, shadow)" instead of choosing one.

## Page content (template)
- **Description for prompt:** the property block shows attributes_for_prompt; edit there or in the table.
- **Origin:** what comes from the wiki and which Sources (linked), what was chosen freely for the first image.
- **History:** one line per change: date, change, reason (section, upgrade, user request).
- **Deviating images (to do):** images that were not made from the current attributes and may contradict them (mention of the Image object). They wait for a new image or a decision by the user.
- **Deviating images (kept):** images that deviate but are kept on purpose, with a short reason.

## Lifecycle
1. **First image:** write the paragraph (above) and show it with the image prompt. After the user approves the image: create the object (or update it), set Reference image, History "created".
2. **New appearance information** (a section, a card, an upgrade, the user): update the paragraph, add a History line. Then put every Image object of that object that no longer matches into **Deviating images (to do)** and tell the user. Do not regenerate without being asked.
3. **User decides:** regenerate (the image leaves the to-do list; maybe new Reference image) or keep (moves to **Deviating images (kept)** with the reason).
4. Profile skills (NPC, race, faction, location, building) that learn something about an object's look call step 2.

## Check
- Re-read the object, the target and the reference image: both directions of both relations set, type select matches the target type, paragraph English and within about 60 words.
- The page "Image generation" (under the administration page) lists all Prompt Attributes by type; it needs no update per object.
