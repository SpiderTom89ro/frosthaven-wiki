---
name: fh-img-plan
description: Plan and run image creation for a Frosthaven campaign wiki - find every missing space icon, cover, Gallery image and portrait, show an overview for approval, then create and place the approved images. Use after fh-space-setup, when new objects need pictures, or whenever the user asks for images.
---

# Plan and run image creation

Load `fh-wiki-basics` and `fh-img-basics` first.

## When
- **After a new space was set up** (`fh-space-setup` hands over here): ask the user whether images can be created in this environment (an image generation tool is connected). If not, offer only the download-based images.
- On request: "make pictures", "the new NPCs need images", "redo the cover of …". A request for a single image may skip the overview: go straight to the matching skill.

## 1. Check the environment
- Section 1 of `fh-img-basics`: generation tool, editing tool, shell for post-processing, project folder.
- Note which image kinds are possible.

## 2. Find what is missing
Go through `references/image-catalog.md` of `fh-img-basics`:
- **Space icon:** a file `Space_Icon.png` in the generated-images folder.
- **Covers:** one per entry in `cover-prompts.md`; done when its file exists.
- **Gallery images:** every object of the listed types with an empty Gallery image property. Make sure you find all of them (backend skill; in Anytype search per type, `list-objects` may miss objects).
- **Portraits:** classes and characters whose icon is still an emoji.
- Apply the spoiler rules: skip locked/sealed classes, unknown races, scenarios and buildings the group has not unlocked. List them as skipped with the reason.
- Note what needs the user: player photos (and consent) for character pictures.
- **Prompt Attributes:** list objects on "Deviating images (to do)" lists as candidates for regeneration.

## 3. Show the overview
One table, grouped by image kind:

| # | Image kind | Object | How (generate / download) | Source | Size | Skill | Note |
|---|---|---|---|---|---|---|---|

Below it: counts per kind, what is skipped and why, what the user must provide, and which steps end on the manual task list (covers, space icon).
Ask: all, a selection (by number or kind), or none. **Create nothing before the user agrees.**

## 4. Run
- Order: downloads first (stickers, cards, mats, icons), then generated images in this order: races → NPCs → factions → locations → covers; character pictures last (they need photos). Single pictures before group pictures, so later images can use the Prompt Attributes and reference images of earlier ones (`fh-img-basics`, section 3).
- For each item: the image kind's skill → `fh-img-place`.
- Re-read objects before changing them (the space may be edited elsewhere).
- If an item fails twice, skip it and keep going; report it at the end.
- With many items, send a short progress note now and then; show a few early results so the user can redirect the style early.

## 5. Report
- Created and placed: one line per image (object, kind, file).
- Skipped or failed, with the reason.
- **Manual task list** (covers, space icon) as a table: Object · What · File · How.
- Offer to adjust `style-guide.md` if the user wants a different look.
