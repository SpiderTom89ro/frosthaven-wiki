---
name: fh-img-scenario-scene
description: Generate the Scenario scene of a played Frosthaven scenario - one 1600×900 painting of all characters who fought in it at one moment from the Scenario Book and the sections read, built from the Prompt Attributes and reference images of everyone visible - and place it as the top image of the scenario page. Use after a scenario was won or lost, or when a scenario page has no scene yet.
---

# Scenario scene

Load `fh-img-basics` first (it loads `fh-wiki-basics`), and read `fh-img-basics/references/consistency.md`. Names below are concepts; use the names in the space.

One scene per scenario. It is the **top image** of the scenario page; the scenario sticker stays its **Gallery image** (`fh-img-gallery-scenario`).

## Spoiler check
- Only scenarios with status won or lost (or running, if the user asks: then only what has happened so far).
- The moment comes only from Scenario Book parts the group has seen and from **sections read** in this scenario. Nothing from rooms behind unopened doors, no later sections.

## 1. Choose the moment
- Read the scenario page (Course, Ending, Highlights at the table) and the Sources of the sections read.
- Propose **one** moment that reads well as a single picture: usually the climax or a highlight the group remembers. Give it in one or two sentences with the source it comes from (Scenario Book page or section).
- The moment fixes the **Location** (where it happens; one of Takes place in) and the **Time** (the week of the scenario, Happens in). The Location is required.

## 2. Cast list
Follow `consistency.md`, sections 2–4, for week N = the scenario's week:
- **Characters:** every character in Fought by. All of them are visible.
- **Monsters and NPCs:** those of the moment, from Mentions (monster types and named opponents). Several figures of one monster type are fine; say how many.
- **Items:** what each character carried in week N (Equipment section with weeks).
- **Place:** the Location's Prompt Attributes (background line) and Region (weather row).
- **Show the cast list, the moment and the prompt** to the user before generating.

## 3. Input images
Up to 14 (`consistency.md`, section 5):
1. One reference per character, view by pose (side for fighting sideways, back for a group facing an enemy, front towards the viewer); **Base clothing** for a character with a Body item in week N.
2. Monsters and NPCs of the moment (one reference each).
3. Items with a striking shape (shield, cloak, bow).
4. The Location's image (its Gallery image; locations have no reference images) as the last input.
Name every input in the prompt by number and content.

## 4. Prompt
- `style-guide.md` frame with the variant **Action** (or **Still life / scene** for a calm moment such as an arrival or a parley).
- Focus: the moment, each character in its pose, built by the layer model; monsters and NPCs; "exactly N characters" plus the monster count.
- Background and weather: the Location's attributes_for_prompt; the weather row of its Region and season.
- Composition 16:9, all characters' faces readable, nobody cut off at the edges; negative line plus "no character lineup, no collage".

## 5. Create
- Generate at 2K 16:9, check against every PA in the cast list (faces, colours, gear, item count, monster look), the head count and the weather. Regenerate at most twice.
- Post-process to exactly 1600×900. Save as `Scenario_<no>_<name>_Scene.png` (or the prefix the project folder uses) in the scenarios folder.

## 6. Place
- Upload; **Image object** "<Image prefix> – <scenario title> (Scene)": Image type **Scenario scene**, AI generated, **Depicts** → the scenario and every character (and named NPC) visible, **Location**, **Time**, **Created with** → every PA used, **Supported by** → the Sources the moment comes from. Content: image, "What it shows" (the moment in one sentence), "Used in", "Origin" (cast list and final prompt).
- **Top of the scenario page:** the scene as the first block (replace the sticker block there if there is one). The hidden Gallery image stays the sticker.
- Used in: "@scenario – top image". Check Depicted in on every depicted object.
