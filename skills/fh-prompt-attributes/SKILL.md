---
name: fh-prompt-attributes
description: Create and maintain the Prompt Attributes of a Frosthaven campaign wiki - the fixed English look description (paragraph, short version, scope, reference images) of a race, faction, NPC, character, player, monster, location, building or item that every generated image copies word for word, so things look the same across all images. Use before generating an image that shows such an object, when new appearance information turns up, and when images no longer match.
---

# Prompt Attributes

Load `fh-wiki-basics` first; for image work also `fh-img-basics`. Type, properties and template: `fh-wiki-basics/references/schema.md` (section "Prompt Attributes"). Names below are concepts; use the names in the space.

## What they are
- One **Prompt Attributes** object per described object (race, faction, NPC, character, player, monster, location, building, item), named "Prompt Attributes – <object name>" with the object's name as it is in the space (characters by their character name).
- **attributes_for_prompt**: one English paragraph, about 60 words at most. Image prompts copy it **word for word**; it is never paraphrased in a prompt.
- **Short version**: one English sentence, about 25 words, with only what makes the object recognisable. It is the layer that races, factions and items add to a figure (`fh-img-basics/references/consistency.md`, section 4).
- **Scope** (Spielraum): what may vary between images (skin tone range, horn count, fur colour, hair length) and what never appears. Required for races, locations and players; optional otherwise.
- **Valid from** → the week from which the current text applies. Empty = from the start.
- **Used in images**: reverse of **Created with** on every Image object that was made with this PA.
- **Prompt attributes for** → the object (exactly one); its reverse **Has prompt attributes** on the object. Set both.
- **Prompt attributes for type**: the object's type (select). Must match the target; views filter by it.
- **Reference image** → the approved Image object that shows the look best; its reverse **Reference image for** on the Image object. Set both; when the reference image changes, remove the old reverse link.
- **Reference images** are generated per view (`fh-img-reference`); Reference image lists all of them, in the order of the chapter "Reference images". Artwork, cards and photos are only sources, never the Reference image.

## When to create
- **Not in advance.** Prompt Attributes are created when the object first appears on a generated image (portrait, group picture, cover, location picture) – before the prompt is written. Exceptions: player characters, whose look is fixed by the character mat; create theirs whenever useful. Items, whose look is fixed by the card art: create theirs together with the item (`fh-item-profile`). Monsters: together with the monster (`fh-monster-profile`). Players: when the player's photo is in the wiki and the player agreed.
- **Only named things.** Unnamed extras in a group picture get none; they wear only their faction's markers.
- Look for existing ones first (search the type, or "Has prompt attributes" on the object). Never create a second one for the same object.

## Writing attributes_for_prompt
Order of content:
- **Person (NPC, character):** build and apparent age · face (hair, beard, eyes, scars, skin) · clothing and colours · trademarks and gear. Only what is personal; race and faction come as their own layers.
- **Player:** only head and face from the photo (face shape, hair, beard, eyes, typical expression). Clothing goes into the Scope (classic campaign clothing), never weapons.
- **Monster:** from its monster artwork: build, fur or skin, horns, colours, typical gear and pose; race and faction as their own layers where the monster belongs to one.
- **Race:** build, skin or fur, horns, eyes, typical clothing; written so it can be the race block of its NPCs.
- **Faction:** shared colours, clothing, symbols, banners, weapons; what makes members recognisable as one group.
- **Location:** terrain, buildings or structures, scale, typical weather and light.
- **Building:** always from the **building card or sticker of its current level** (see `fh-img-gallery-building`): shape, materials, roof, signs of its use. After an upgrade, update it from the new card.
- **Character:** from the front of the character mat; nothing added.
- **Item:** from the card art as the gallery image shows it: shape, material, colours, notable details; not the drawing style of the card, no game mechanics.

Rules:
- **Layer model instead of copying:** an NPC's, character's or monster's paragraph does not repeat its race or faction. When an image is made, race Short version + faction Short version + personal paragraph + items of week N are put together (`consistency.md`, section 4). Write the race and faction Short versions so they fit in front of any member.
- **Spoiler rules** of `fh-wiki-basics` apply: only what the group has seen or read.
- **Freely chosen details are fixed.** What the wiki does not say (hair colour, a scar, cloak colour) may be chosen for the first image; once that image is approved, it is part of the paragraph and stays.
- Race unknown: write "race hidden (hood, shadow)" instead of choosing one.

## Page content (template)
- **Description for prompt:** the property block shows attributes_for_prompt; H3 **Short version** and H3 **Scope** below it with their property blocks.
- **Reference images:** one row of image columns, each with a centred caption naming the view (`fh-img-reference`, section 4).
- **Origin:** what comes from the wiki and which Sources (linked), what was chosen freely for the first image.
- **History:** one line per change: date, change, reason (section, upgrade, user request). When the paragraph or the Short version changes, the line keeps the **old text word for word** ("Old text: „…“"), so images of earlier weeks can use it; set **Valid from** to the week of the change.
- **Deviating images (to do):** images that were not made from the current attributes and may contradict them (mention of the Image object). They wait for a new image or a decision by the user.
- **Deviating images (kept):** images that deviate but are kept on purpose, with a short reason.

## Lifecycle
1. **First image:** write paragraph, Short version and Scope (above) and show them with the image prompt. Create the reference images (`fh-img-reference`). History "created".
2. **New appearance information** (a section, a card, an upgrade, the user): update the paragraph, add a History line. Then put every Image object of that object that no longer matches into **Deviating images (to do)** and tell the user. Do not regenerate without being asked.
3. **User decides:** regenerate (the image leaves the to-do list; maybe new Reference image) or keep (moves to **Deviating images (kept)** with the reason).
4. Profile skills (NPC, race, faction, location, building) that learn something about an object's look call step 2.

## Check
- Re-read the object, the target and the reference images: both directions of both relations set, type select matches the target type, paragraph English and within about 60 words, Short version filled, every reference image has its View and a caption in the chapter.
- The page "Image generation" (under the administration page) lists all Prompt Attributes by type; it needs no update per object.
