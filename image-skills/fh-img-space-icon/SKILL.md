---
name: fh-img-space-icon
description: Generate the icon of the Frosthaven campaign space (1024×1024 emblem) and hand it to the user to set in the app. Use when the space has no icon or the user wants a new one.
---

# Space icon

Load `fh-wiki-basics` and `fh-img-basics` first.

## Target
- 1024×1024 PNG, variant **Emblem** from `style-guide.md`.
- Must stay readable as a tiny round icon in the sidebar: one central symbol, strong silhouette, high contrast, no fine detail at the edges.

## 1. Motif
Default, unless the user wants something else:
> A single large stylised snowflake made of frost-rimed iron, with a small walled outpost silhouette at its centre, glowing ember light in the outpost windows, on a plain dark slate-blue background with drifting snow.

Ask the user if the space already has an icon they like; replace it only on request.

## 2. Create
- Build the prompt from `style-guide.md` (base style, Emblem variant, palette, composition 1:1 with the symbol filling about 70 % and centred, negative line).
- Generate, check (no text, symbol centred, readable when shrunk to 64 px), regenerate at most twice.
- Post-process to exactly 1024×1024 (`fit` in `fh-img-basics`).
- Save as `Space_Icon.png` in the generated-images folder, with `Space_Icon.png.prompt.txt`.

## 3. Place
- `fh-img-place`, kind space icon: goes on the manual task list, unless the backend skill says Claude can set it (Anytype cannot).
