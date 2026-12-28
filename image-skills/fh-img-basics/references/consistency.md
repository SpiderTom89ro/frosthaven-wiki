# Consistency: the same look in every image

Read this before writing the prompt of **any** generated image that shows named figures, items, buildings or a place: gallery images, covers, scenario scenes, reference images. It turns the wiki into one fixed cast list for the image. The image skills only add what is specific to their kind.

## 1. Time and place first
1. **Week of the image.** The week the scene happens (for a scenario scene the week the scenario was played; for a gallery image of a character the current week unless the user names one). Set it as **Time** on the Image object.
2. **Season.** From the week: weeks 1–10 of a year are summer, 11–20 winter (the week's Season property). Week 0 counts as summer.
3. **Place and region.** The **Location** of the image; its **Region** property (default The Northern Coast if empty). Season and region choose the weather row in `style-guide.md` (section 3). Reference images have no week, no place and no weather.

## 2. Cast list
List everything named that will be visible, before writing the prompt:
- persons (characters, NPCs, players), monsters, buildings, the place, and items worn or held by persons.
- For each: its **Prompt Attributes** (PA). Missing PA: write it first (`fh-prompt-attributes`) and show it with the prompt.
- Unnamed extras get no PA; they wear only the markers of their faction (faction **Short version**). Never give them the faces of race reference images: those show examples of the race, not persons. Vary faces, ages and builds so that no face repeats in the picture or across pictures.
- **Show the cast list** to the user with the prompt: one line per entry with the text used, the reference images chosen and their view.

## 3. State at week N
The look of a thing can change over time. Use the state that was valid in week N:
- **PA text:** a PA with **Valid from** later than week N is too new. Take the old wording from its **History** (lines carry the old text word for word) that was valid in week N.
- **Equipment of a character:** the items it owned in week N: bought (or found) in week ≤ N and not given away before week N (section "Equipment" of the character page, columns bought in week / given away in week).
- **Buildings:** the level the building had in week N ("Upgrade history" with weeks); its PA text of that level.
- No state for week N known: use the current state and say so.

## 4. Building a figure (layer model)
A person or monster in the prompt is put together from layers, each copied word for word:
1. **Race:** the race PA **Short version** (if the race is known and visible).
2. **Faction:** the faction PA **Short version** (colours, markers), if the figure belongs to one and shows it.
3. **Personal:** the figure's own PA paragraph (attributes_for_prompt). It describes only what is personal; it does not repeat race or faction.
4. **Equipment at week N:** for each item it carries, the item PA **Short version**. Small items always appear (amulet at the neck, potions at the belt).
5. **Scope:** the PA's **Scope** (Spielraum) says what may vary (skin tone range, horn count, fur colour). Pick within it once per figure and keep it.

Players: only head and face come from their PA; clothing follows the Scope (classic Frosthaven clothing).

## 5. Reference images
Every PA has generated reference images in its chapter "Reference images", each with the select **View** (Ansicht): Full body front · Full body side · Full body back · Head front · Head side · Base clothing front · Base clothing side · Base clothing back · Whole (buildings, items with one view).

**Pick one view per figure, matching its pose and framing:**

| Planned depiction | View |
|---|---|
| Close-up, portrait, face towards the viewer | Head front |
| Close-up in profile | Head side |
| Medium or full shot towards the viewer | Full body front |
| In profile, running or fighting sideways | Full body side |
| From behind (e.g. the group facing an enemy) | Full body back |
| Item on a figure | the item view that fits the figure's pose |

- **Body items (coat, armour):** if a character carries an item of slot Body in week N, use **Base clothing** (same direction) instead of Full body. The prompt then says: "The tight beige clothing in image N only shows build and proportions; it is not visible in the result, it is completely covered by <item>." Without a Body item, the Frosthaven clothing is the reference. Helmets and other slots do not change the choice.
- **Races** have Man / Woman front and back; use them only for figures without their own PA.

**How many and in which order:**
- The image tool takes up to **14 input images** per call (`image_urls`; local files are scaled down to 1536 px). At most **4 person references** (characters, NPCs, players); the rest (monsters, items, buildings, place) up to 10.
- Name every input image in the prompt by number and content: "Image 1: Marty, full body, side. Image 2: Amulet of Life, front."
- Priority if there are too many: figures in focus first, then items with a striking shape (shield, coat, bow), then monsters, then the place. Small items (amulets, potions) may go by text only.
- A tool without several input images: paste the chosen references side by side on one flat light-grey sheet (6–8 cut-outs at most, each labelled in the prompt by position) and pass the sheet as the one input image.
- Pass references in full size as local file paths, not as data URIs.

## 6. Record what was used
- **Created with** (Erstellt mit) on the Image object → every PA used; the reverse **Used in images** is on the PA.
- **Time** and **Location** on the Image object.
- The cast list and the final prompt (code block) in the section "Origin" of the Image object.
- **Input images:** directly before the prompt, an H3 "Input images" with a numbered list: one link per image sent, to its Image object. The number equals "Image n" in the prompt. Add a note where needed (style reference, crop). Sent without images: "None, text only."
- **Edits:** list the input images of an editing step separately; call the earlier result "previous version of this image".
- List only what was really sent in the call. If that is unknown, say so; never reconstruct it from the cast list.
- Check the result against every PA in the cast list (face, colours, gear, shape, count). A mismatch is a reason to regenerate (`fh-img-basics`, section 4).
