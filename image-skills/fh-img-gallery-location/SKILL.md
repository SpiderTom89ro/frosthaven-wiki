---
name: fh-img-gallery-location
description: Generate the 1600×900 Gallery image of a Frosthaven location (landscape, no people in focus) from what the wiki and its sources say, and place it. Use when a location page has no Gallery image.
---

# Gallery image: location

Load `fh-wiki-basics` and `fh-img-basics` first.

## Spoiler check
- Only locations the group has visited or read about. Describe only what the group has seen or read.

## 1. Collect the description
- The location page (description, dangers and features), its Sources, the scenarios set there (Setting of) and their read sections, the parent location (Located in).
- Pick concrete visual details: terrain, buildings or ruins, ice and water, vegetation, scale, typical light.
- **Prompt Attributes** (`skills/fh-prompt-attributes`): read those of the location. Missing ones are written now, from what this step collected, and saved after the image is approved.
- **Region and season:** the location's Region and the season of the current week choose the weather (`fh-img-basics/references/consistency.md`, section 1; `style-guide.md`, section 3).

## 2. Prompt
- If a scene already shows this place, edit that scene instead of generating anew: remove all figures, weapons, effects and blood; keep camera, architecture, light and colours.
- Base style + variant **Landscape**: the place itself, no people, or only tiny figures for scale without focus.
- The location's attributes_for_prompt word for word as the core of the background line; weather from the row of its region and season, details from the collected description; palette; composition 16:9, landmark centred; negative line.

## 3. Create
- Generate, check (no people in focus, matches the Prompt Attributes, no text), regenerate at most twice.
- Post-process to exactly 1600×900.
- Save as `Location_<name>_Gallery.png` (or the prefix the project folder uses).

## 4. Place
- `fh-img-place`, kind Gallery image (Image object "Depicts" the location; first block of the location page; Location = the location itself, Time, Created with).
