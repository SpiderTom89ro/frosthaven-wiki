---
name: fh-img-cover
description: Generate a 2400×480 cover image for an overview page, query or collection of the Frosthaven campaign wiki from the motif list in cover-prompts.md, and hand it to the user to set as cover in the app. Use for one cover or all of them.
---

# Cover

Load `fh-wiki-basics` and `fh-img-basics` first.

## Target
- 2400×480 PNG (5:1). The wiki shows covers as a flat strip, top-aligned (Anytype: about 5:1). Main subject completely inside the upper left half (nothing of it crosses the vertical centre line). One continuous scene with a consistent background across the full width.
- The motif comes from `fh-img-basics/references/cover-prompts.md`. A cover that is not listed there: write a new motif line in the same manner, show it to the user, and after approval add it to `cover-prompts.md` (plugin change, so ask first).

## 1. Prompt
- Base style + the cover's motif (its variant from the table) + palette + composition + negative line. Composition:
  "Extremely wide, flat panoramic banner composition (about 5:1) showing one single place as one continuous scene, with the same background, horizon line, perspective and lighting across the entire width, no seam, no split, no panels, no diptych. <A continuous element from the motif, e.g. the floorboards and the back wall, a shelf, a ceiling beam, the horizon> runs unbroken through the middle of the picture. The main subject (<named from the motif>) is small and occupies roughly the first 10 to 40 percent of the width, in the upper two thirds; the rest of the width shows more of the same place: <secondary elements from the motif>."
- Always name the main subject explicitly, otherwise the model decides what goes where.
- If a named race, faction, NPC, character, monster, location, building or item is visible, follow `fh-img-basics/references/consistency.md` (cast list, layer model, reference images as input images; covers have no Image object, so the cast list goes into the prompt file). Missing Prompt Attributes are written first.
- Weather: covers of timeless overview pages use the row of the current week's season (The Northern Coast) unless the motif says otherwise.
- Do not write "left half", "right half", "on the right" or "continues to the right" in the prompt. Such words make the model build two separate pictures side by side. Give positions as percentages of the width and always name one element that crosses the middle.
- The rule itself stays: when checking, the main subject must lie completely left of the vertical centre line.
- Interiors: use a flat frontal stage view: one back wall parallel to the image plane from edge to edge, ceiling beams and floorboards running horizontally, no corners, corridors or open outdoor view. Avoid close-ups of the main subject; they tend to create a seam between a close-up left half and a room on the right.

## 2. Create
- Generate in the widest aspect ratio the tool supports. If the tool cannot go wide, generate the widest it can and crop a 5:1 band from the upper part, keeping the main subject completely in the left half.
- Check, regenerate at most twice. Also regenerate if any part of the main subject crosses the vertical centre line, or if the image looks split into a left and a right part (a seam, or a change of background, horizon, perspective or light).
- **Two check images** in the check folder for every candidate: `<name>_mitte.jpg` with a red centre line (position of the main subject) and `<name>_naht.jpg` **without** a line, plus a zoom of the middle third (the line hides a seam). Look at the seam image deliberately: do light, colour, background, horizon, floor and perspective continue across the middle?
- **Seam hint:** run `seam_check` from `fh-img-basics` (section 5) on every candidate. It does not reject anything. If it reports a light step above the threshold, tell the user in the chat in one line (cover, measured value, "possible light seam in the middle") and show the seam image, so they can decide. It only measures light and colour; structural seams (background, perspective) still need the visual check.
- **Light fallback:** if the only problem is a light or colour difference between the halves (content and perspective continue), `even_seam` from `fh-img-basics` softens it with a smooth ramp, without a hard edge. Use it only after telling the user, keep the unchanged version in the raw folder, note it in the prompt file. It helps with clear light steps; it cannot fix a structural seam and changes little on subtle ones.
- Also check that round or tall objects are not cut off at the top or bottom edge.
- Exact counts (e.g. 10 + 10 symbols) are not reliable from the generator, even after several attempts. Count when checking; if wrong, fix it in post-processing (e.g. mirror a correct half, replace symbols with a sprite cut from the same image) instead of regenerating many times. Note the fix in the prompt file. The edit tool takes local file paths (`image_url` / `image_urls`).
- Post-process to exactly 2400×480 (`fit` in `fh-img-basics`, centering slightly above the middle, e.g. `(0.5, 0.4)`).
- Save as `Cover_<object name>.png` in the generated-images folder, with `Cover_<object name>.png.prompt.txt`.

## 3. Place
- `fh-img-place`, kind cover: **no change to the page, never an image block.** The cover goes on the manual task list for the user, unless the backend skill says Claude can set it (Anytype cannot).
