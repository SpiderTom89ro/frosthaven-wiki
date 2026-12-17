---
name: fh-img-portrait-class-icon
description: Create the 1024×1024 portrait icon of a Frosthaven class from its worldhaven class icon and set it as the icon of the class and of its characters. Use when a class or character still has an emoji icon.
---

# Portrait: class icon

Load `fh-wiki-basics` and `fh-img-basics` first.

## Spoiler check
- Only starting classes and classes the group has unlocked.

## 1. Get the class icon
- Look in the download folder for class icons first (e.g. `fh-<class>-bw-icon.png` in the class icons folder).
- Otherwise get it from worldhaven (Frosthaven class icons), by the route in the project instructions or in `fh-source-import`.

## 2. Fit to the square
- 1024×1024 PNG, the symbol centred and filling about 90 % of the square (wide symbols lose their outer corners in the round crop; accepted for better readability).
- Keep the original symbol unchanged (no repainting). Keep the background transparent unless the space's other class icons use a filled background; then match them.
- Upscale small icons with a high-quality filter; if the result is blurry, say so.
- Save as `Class_<name>_Portrait.png` (or the prefix the project folder uses).

## 3. Place
- `fh-img-place`, kind portrait: icon of the class, and icon of every character of that class whose icon is still an emoji.
