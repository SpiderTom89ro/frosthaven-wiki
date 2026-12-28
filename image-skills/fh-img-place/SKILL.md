---
name: fh-img-place
description: Upload a finished image to the Frosthaven campaign wiki and put it in the right place - Gallery image property, Image object with Depicts, top block where the data model wants it, object icon for portraits - or put it on the manual task list for covers and the space icon. Use after any fh-img-* skill has produced a file, or when the user supplies an image to attach.
---

# Place an image

Load `fh-wiki-basics`, the backend skill and `fh-img-basics` first. How to upload and set files, icons and blocks in the wiki tool: the backend skill (Anytype: `fh-backend-anytype`, section 8). Where each kind goes: `fh-img-basics/references/image-catalog.md`.

## Input
- The final file (exact target size, checked) in the project folder.
- The target object and the image kind (space icon, cover, Gallery image, portrait).
- The prompt or origin (repo path) of the image.

## 1. Before writing
- Re-read the target object and use the backend's conflict check on every change.
- If the target already has an image of this kind (Gallery image filled, icon is an image, top block is an image): replace it only if the user asked for a replacement. Move the old local file to the discarded folder.
- Upload the file as the backend skill describes (in Anytype: with its path on the user's computer, derived from the project folder).

## 2. By kind

### Gallery image
1. Set the hidden **Gallery image** property to the uploaded file (replace, do not add a second file).
2. **Image object** (type Image), if the target type has "Depicted in":
   - Name "<Image prefix used in the space> – <object name>" (e.g. "Image – Satha").
   - **Depicts** → the object; on the object **Depicted in** → the Image object (add, keep existing values). Check both directions.
   - **File** → the uploaded file.
   - **Image type** → the matching option (`schema.md`, Image).
   - **AI generated** → checked if an fh-img skill generated the image, else unchecked.
   - **Used in** (property and section): every object that shows this file (top block, Gallery image) and every Prompt Attributes that uses it as Reference image. When the image is placed somewhere else later, add it there too.
   - Content: the image first, then "What it shows" (one or two sentences), "Used in" and "Origin" (repo path, or "generated" plus the input images and the full prompt, `consistency.md`, section 6).
   - If an Image object for this object already exists and is replaced, update it instead of creating a second one.
3. **Top of the page:** only for the types listed under "Images on pages" in `data-model.md`. The image is the first content block; replace an existing first image block, never add a second one. **Buildings and items** are the exception: their first block shows the full card (the file of their card Source), not the Gallery image (`data-model.md`, Images on pages).

### Portrait
- Set the object's icon to the uploaded file (backend skill). Look at an object that already has an image icon if the exact call is unclear.
- For a class icon: also set it on every character of that class whose icon is still an emoji. Never overwrite a character's existing image icon without asking.

### Cover
- **Do not change the object.** Never add the image as a block.
- If the backend skill says Claude can set covers, set it. Otherwise (Anytype) add a line to the manual task list: object (linked or named), "Cover", file path, "open the object → add cover → upload".

### Space icon
- If the backend cannot set the space icon (Anytype cannot), add a line to the manual task list: "Space icon", file path, "space settings → icon → upload".

## 3. Check
- Re-read the object: property set, Image object linked both ways, top block correct, icon shown.
- Generated image: "Origin" holds the input images and the full prompt, not only the model or a file path.
- **Gallery image in gallery views:** check every query and collection of the target type that has a gallery view: its card image must come from the Gallery image. In Anytype: the Gallery image property must be in the view's own dataview property list, and the gallery's cover (`cover_property`) must be the Gallery image, with `cover_fit` on. Fix it with `update_view` (add the property as a hidden column, set `cover_property`). A property on the type alone is not enough; otherwise the app offers only "Object cover".
- Report what was placed where, and pass the manual task list on to the user (or to `fh-img-plan`).
