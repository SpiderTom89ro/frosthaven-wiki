---
name: fh-img-gallery-class
description: Create the 1600×900 Gallery image of a Frosthaven class by cropping the artwork of its worldhaven character mat (front) to head and upper body, and place it. Use when a class page has no Gallery image.
---

# Gallery image: class

Load `fh-wiki-basics` and `fh-img-basics` first.

## Spoiler check
- Only starting classes and classes the group has unlocked. Never a sealed class, not even its mat.

## 1. Get the mat
- Look in the download folder first: the class artwork in the class folder (e.g. `Class_<class>.png`, the figure without the mat's text) is the preferred source; otherwise the mat in Sources/character mats.
- Otherwise worldhaven `images/character-mats/frosthaven/fh-<class>.png` (front), by the route in the project instructions or in `fh-source-import`. If the mat is not yet a Source object, `fh-source-import` can record it.

## 2. Crop
- Find the character artwork on the mat (it shares the mat with text, icons and numbers; stage the file and look at it).
- Crop a 16:9 area so that **head and upper body** of the figure are visible, face in the upper half. Leave out text, icons and the mat's frame.
- If 16:9 at that crop cuts into text or the figure is too narrow: crop tighter in height, then extend left and right with the editing tool ("extend the background to a 16:9 frame in the same painted style; no new figures, no text").
- Without an editing tool: crop 16:9 at the full width of the class artwork, head and upper body, face in the upper half. Use `pad_blur` only if the figure does not fit that way; a small figure on a blurred frame does not match the other class gallery images.
- Scale to exactly 1600×900; check that no text from the mat is left.
- Save as `Class_<name>_Gallery.png` (or the prefix the project folder uses).

## 3. Place
- `fh-img-place`, kind Gallery image (Gallery image property and first block of the class page; classes have no "Depicted in", so an Image object only if the space already keeps them for classes).
