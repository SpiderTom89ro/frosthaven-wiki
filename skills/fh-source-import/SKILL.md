---
name: fh-source-import
description: Get Frosthaven source material (Scenario Book, Section Book, event cards, character mats, building cards, item cards) from the worldhaven repository or local files and record it as Source objects in the campaign wiki, linked to the objects it supports. Use whenever a section is read or a page or card backs wiki content.
---

# Import a source

Load `fh-wiki-basics` first.

## 1. Get the material
- Origin: the public GitHub repo **`any2cards/worldhaven`** (scenario book, section book, event cards, character mats `images/character-mats/frosthaven/fh-<class>.png` and `fh-<class>-back.png`, building cards, item cards `images/items/frosthaven/<range>/fh-<NNN>-<name>.png` (e.g. range `001-025`), class icons, world map). Item data (equipment slot, price, number of copies) is not in worldhaven: use `data/fh/items.json` of the public repo **`Lurkars/gloomhavensecretariat`** (field `slot`: head · body · legs · onehand · twohand · small; also `cost` and `count`).
- Use the user's local project folder if they have one connected (e.g. a `Sources/` folder with one subfolder per game component: `Scenario Book/`, `Section Book/`, `Character Mats/`, `Events/`). Check first whether the file is already there, including subfolders. Follow the folder names in the project instructions if they define their own.
- If direct downloads fail, a sparse clone in the cloud workspace works: `git clone --depth 1 --filter=blob:none --sparse <repo>`, then `git sparse-checkout set <folder>`. Copy the needed files to the user's folder (e.g. with `device_commit_files`), or follow the route in the project instructions.
- Extract PDF text with `pdftotext`; look at page images when layout matters.

## 2. Spoiler check
- Section Book pages hold several sections. Use **only the sections the group read**. Summarise nothing else from the page. The File holds **only the section itself**, cut out of the page as a PNG (one image per section), never the whole page. If the section has alternative branches, ink over the one that did not happen; its condition stays readable (style as in `fh-event-profile`, Censored card back). A cut-out section needs no Spoiler note.
- Event cards: only the branch that happened. The File holds the front and the censored back (`fh-event-profile`, Censored card back), never a back that is only cropped to the chosen option: it can still show the branch that did not happen.
- Item cards: only items the group knows; never the card back.
- Character mat backs carry race lore: fine for known races.
- If the file shows unread material, set the Spoiler note and add the ⚠️ callout.

### Cut-out section
How: `scripts/cut_section.py` (needs `Pillow`, `numpy`, `scipy` and the poppler tools `pdftoppm`, `pdftotext`).
1. `--list` shows where the section headings are on the page. Coordinates are PDF points (page 630×810); `--page` is the page of the PDF file.
2. Cut with `--box x0,y0,x1,y1`: from just above the blue heading bar to just above the next one; sideways to the thin divider line or the page margin. The copyright line at the bottom stays out.
3. Alternative branch that did not happen: one `--hide x0,y0,x1,y1` below its condition.
4. Look at the result: whole text, map and boxes of the section visible, nothing of a neighbouring section, no hidden letter at the edges of the ink. Never tell the user what neighbouring sections or hidden text say.

## 3. Source object
- **Name:** "<Component> – <Label> (<Page>)", e.g. "Section Book – 172.3", "Scenario Book – 2 (p. 12)", "Character Mat – Quatryl Blinkblade (Front)". Item cards: "Item Card – <NNN> <Name>" (e.g. "Item Card – 001 Spyglass"), Page "Front", one Source per item.
- **Local file name:** "FH <Component> - <Label> (<Page>).png", ASCII only (no umlauts). Section Book: "FH Section Book - <x.y> <Title>.png". Use the English labels Front/Back for the page, e.g. "FH Character Mat - Quatryl Blinkblade (Front).png".
- **Properties:** Book (select: Scenario Book · Section Book · Rule Book · Event Card · Building Card · Item Card · Character Mat; new options only with the user's approval), Page, File (uploaded as the backend skill describes), Supports, Spoiler note. Sections read are listed on the week under "Includes sections".
- Create it without the default template (in Anytype: `template: none`) and send the blocks:
  1. ⚠️ spoiler callout, only if needed
  2. **## Summary:** what the source says, in your own words, only the read parts
  3. **## Supports:** links to the objects it backs
  4. **## Original page:** book/card, page, repo path; for the Section Book also "only section <x.y> cut out"
  5. **## Files:** the embedded PDF or image (Section Book: the cut-out PNG)

## 4. Link it
- On every supported object: add the Source under **Supported by** and link it in the object's "Sources" or "Sections read" section.
- Check both directions (Supports ↔ Supported by).
