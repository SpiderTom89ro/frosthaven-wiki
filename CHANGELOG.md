# Changelog

All notable changes to this plugin. Versions follow [Semantic Versioning](https://semver.org/). Raise the version in `.claude-plugin/plugin.json` with every release, otherwise installed copies do not update.

## [0.7.0] – 2026-12-29
### Added
- Skill **`fh-scenario-flowchart`** with `scripts/tracker_link.js`: after a scenario is won, unlocked or locked, builds a share link for the storyline tracker from the wiki state, puts screenshot and link on the Scenarios page and archives the previous ones; missing facts are asked once and written into the wiki (`fh-scenario-profile`, `fh-wiki-basics`, `data-model.md`).
- Image type **Annals scene**: a generated scene for a chronicle chapter without a scenario, event or construction scene, or for a second key moment of a chapter (`schema.md`, `image-catalog.md`, `fh-img-basics`).
- Annals entry: properties **Depicted in** and **Gallery image**, sections Images and Description (property block), link to the chronicle chapter; second view "Gallery" in the Annals query.
- Type **Open question** (❓, checkbox = answered) with Concerns and Answer, query "Open questions" with a widget below Annals; embedded on NPC, faction and, new, location pages instead of a checklist (`schema.md`, `data-model.md`, `schema-mapping.md`, `fh-npc-profile`, `fh-faction-profile`, `fh-location-profile`, `fh-session-log`, `fh-space-setup`).
- Event pages: card front and **censored card back** at the top (whole card; everything the group did not read is inked over), script `fh-event-profile/scripts/censor_event_back.py`; property **Drawn at** (outpost phase or scenario; reverse Includes events, now also on Scenario and Outpost Phase); sections **Context** and **Sources** (`fh-event-profile`, `fh-scenario-profile`, `fh-outpost-phase-profile`, `schema.md`, `data-model.md`, `schema-mapping.md`).
- Scenario conditions: properties **Needs** (Scenario) and **Built** (Workshop) with boat, sled and climbing gear. A scenario stays locked until everything it needs is built and is unlocked as soon as the building is recorded; further kinds of conditions are never named. `tracker_link.js` checks status against Needs, passes what is built to the tracker, and looks up needs without spoilers with `--needs` (`fh-scenario-profile`, `fh-building-profile`, `fh-outpost-phase-profile`, `fh-session-log`, `fh-scenario-flowchart`, `schema.md`, `schema-mapping.md`).

### Changed
- `fh-space-setup`: the scenario flowchart is a section on the Scenarios page, no longer a separate page.
- `anytype-ops.md`: column width can be set when inserting a column, not afterwards.
- `fh-week-profile`: the sections pre-printed on the calendar sheet are listed in the skill (Week 5, 10, 20, 25, 30, 40, 80); `data-model.md` drops the outdated week example.
- `fh-chronicle`: one chronicle chapter = one Annals entry with the same title and the same 1–3 images; no text twice; layout for several images; the source line starts with a link to the Annals entry.
- `schema.md`, `data-model.md`, `fh-space-setup`: Annals description moves to the header (one to three sentences); outdated column list of the query "Images" removed.
- `fh-session-log`: every new chronicle chapter gets at least one image.
- `fh-img-scenario-scene`: state the size of distant creatures and small objects as a share of the picture or against a body part.
- `fh-img-gallery-race`, `image-catalog.md`: creature races whose sexes are unknown (e.g. Lurker) show two individuals, one a little smaller, instead of a man and a woman.
- `fh-img-gallery-npc`: if race or appearance is unknown, ask the user once for a likeness in an existing picture before hiding the face.
- `style-guide.md`: describe pose and overlap of every figure, because the "identity only" label does not stop the model from copying reference poses; one edit if it still does.
- `fh-session-log`: the plan lists every touched object without a Gallery image, default "do"; the go-ahead covers generated images; the final check re-reads every Gallery image in the table.
- `fh-img-gallery-location`: a place already shown in a scene is derived from that scene.
- `consistency.md`, `fh-img-place`, `fh-img-scenario-scene`, `fh-img-reference`: the Origin of every generated image links the input images that were really sent, numbered like "Image n" in the prompt; the final check looks for input images and prompt; replaced references are noted with the path of the old file.
- Week counting: outpost phase n ends week n−1 and begins week n, and calendar sections read there belong to the new week; its title is "Outpost phase <n>"; season and year count from Week 0, so Week 20 is summer of year 2 (`fh-outpost-phase-profile`, `fh-week-profile`, `schema.md`).
- `anytype-api.md`: "this object" placeholder stays empty in the app; property list of embedded query blocks; checkbox of the layout `todo`; the title of the column "Name".
- Open questions about the world are searched for in everything read or played and proposed in the plan before any is created or ticked; the questions to the user are now called "Questions for you"; rules for good questions, Concerns also takes events (`fh-session-log`, `plan-template.md`, `schema.md`, `fh-scenario-profile`, `fh-event-profile`).
- Type **Monster**: icon 🧟 instead of 👹 (`schema.md`, `data-model.md`). Existing spaces keep their icon unless the user wants the change.
- Races, NPCs and characters show their Gallery image as the first block of the page, like factions and locations; monsters added to the same list (`data-model.md`, `fh-npc-profile`, `fh-race-profile`, `fh-character-profile`, `fh-img-gallery-npc`, `fh-img-gallery-race`, `fh-img-gallery-character`).
- `anytype-api.md`: `replace_text` can change plain text next to a mention.
- `fh-npc-profile`: a figure from the story that is shown in an image of the Annals or the chronicle is an NPC, even without a name and even if its monster type has its own page.
- Scenario pages: new section **Road event** after Starting situation; the scenario goal is no longer stated; road and boat events also update the scenario page; the session intake asks for a missing road event (`fh-scenario-profile`, `schema.md`, `fh-event-profile`, `fh-session-log`).
- Event: Happens in moves to the header (`schema.md`).
- `fh-source-import`: event card Sources hold the censored back instead of a back cropped to the chosen option, which could show the branch that did not happen.
- Section Book Sources show only the section that was read, cut out of the page as a PNG, never the whole page; a branch that did not happen is inked over; script `fh-source-import/scripts/cut_section.py` (`fh-source-import`, `fh-wiki-basics`).

### Migration
- Turn every item of the old "Open questions" checklists into an Open question object with Concerns, replace the checklist by the embedded query, then change the templates of NPC, Faction and Location.
- Add the section Road event after Starting situation to the Scenario template and to existing scenario pages, and delete paragraphs that state the scenario goal.
- Events: add Drawn at to the type and Includes events to Scenario and Outpost Phase, fill both directions, move Happens in to the header, and add the card row and the sections Context and Sources to the Event template and to existing event pages. Replace cropped card backs on event card Sources by censored ones.
- Scenarios and buildings: add Needs to the Scenario type and Built to the Building type, look up Needs for every scenario that is unlocked but not played, fill Built on the Workshop, and set scenarios whose needs are not built yet to locked.

## [0.6.1] – 2026-12-19
### Changed
- `consistency.md`: unnamed extras never get the faces of race reference images; faces, ages and builds vary.
- `fh-img-gallery-faction`: known named members stand at the centre; background is the faction's own seat; builds, clothing and body language show its self-image and attitude.

## [0.6.0] – 2026-12-19
### Added
- Image types **Outpost event** and **Construction scene**: generated scenes of a resolved outpost event and of a building under construction, made with the pipeline of `fh-img-scenario-scene`; side by side in one row at the top of the outpost phase page, two columns in the chronicle (`schema.md`, `image-catalog.md`, `fh-img-basics`, `data-model.md`, `fh-outpost-phase-profile`, `fh-chronicle`).
- `anytype-ops.md`: `delete_block` with `recursive`, `move_block` with `after`, several images side by side at the top of a page.
- Combat scenes: variant **Action** in `style-guide.md` asks for brutal, chaotic, mid-motion fighting with some blood; `fh-img-scenario-scene` adds clear sides, relative sizes, exhausted characters at the edge, weapons before any purchase, a check of sides and combat energy, and how to replace a scene.
- `style-guide.md`: section **1a. Painting technique** – a fixed text against comic ink outlines; style is set by text only, input images are for identity only.
- `fh-img-scenario-scene`: always 16:9; highlights at the table, chest with recognisable content, a wooden sign "<Player>, we miss you" for absent players, perspective-correct scale; regenerate instead of editing; the scene also goes into the chronicle chapter as a two-column row (`fh-chronicle`).
- `anytype-ops.md`: text next to an image in two columns, `add` for relations, `id` for `delete_block` and `replace_text`.
- **Consistency for generated images:** new reference `fh-img-basics/references/consistency.md` (week and season, region, cast list, state at week N, layer model race + faction + personal + items, view per pose, base clothing under Body items, up to 14 input images, Created with); `fh-img-basics` points to it.
- Image skill **`fh-img-reference`** with `scripts/split_sheet.py`: generated reference images per PA type (views, sheets, no larger objects, flat light-grey background), Image objects with **View**, captioned chapter "Reference images".
- New type **Monster** (👹) with the profile skill `fh-monster-profile`: one page per monster type the group has fought, artwork as top and gallery image, Prompt Attributes, no widget (`schema.md`, `data-model.md`, `schema-mapping.md`).
- Location: select **Region** (The Northern Coast · The Southern Part). Image: select **View**, relation **Created with** ↔ **Used in images**, Image types **Reference image** and **Scenario scene**. Prompt Attributes: **Short version**, **Scope**, **Valid from**, target types Player and Monster (`schema.md`, `schema-mapping.md`).
- Image skill **`fh-img-scenario-scene`**: one generated scene per played scenario with all characters who fought, monsters and NPCs of the moment, built from Prompt Attributes and reference images; top image of the scenario page, the sticker stays the Gallery image (`image-catalog.md`, `fh-img-basics`, `fh-scenario-profile`, `data-model.md`, `schema.md`).
- Equipment history: items that leave a character stay in the Equipment section and in Carried by on the item with "given away in Week m"; the properties hold only current owners (`fh-character-profile`, `fh-item-profile`, `fh-outpost-phase-profile`, `fh-session-log`, `schema.md`).
- `anytype-ops.md`: images in columns with captions, setting selects and relations, searching for empty properties.
- Image: select **Image type** (11 options from Scenario illustration to Player photo) and checkbox **AI generated**, relation **Used in** with a matching section "Used in" between "What it shows" and "Origin"; query "Images" shows both columns (`schema.md`, `schema-mapping.md`, `fh-img-place`).
- Query "Images" with six table tabs by Image type (`schema.md`, `data-model.md`).
- `anytype-ops.md`: column order (one key per op), building a tab from scratch, `IN` filters for select options.

### Changed
- Gallery skills (character, NPC, faction, race, location) and `fh-img-cover` follow `consistency.md`: layer model, reference images as input images, weather by region and season, Created with / Time / Location. The character gallery image uses the reference images of character and player instead of a hand-made sheet; the Buddy variant keeps sunshine but the ground follows the season.
- Building upgrades: the old Prompt Attributes text goes into History, Valid from is set to the upgrade week, new reference images (`fh-building-profile`). Location pages set **Region** (`fh-location-profile`). Scenario pages list monster types in Mentions (`fh-scenario-profile`).
- `image-catalog.md`: sections Scenario scenes and Reference images, row Monster; README lists `fh-img-scenario-scene`, `fh-img-reference` and `fh-monster-profile`.
- `style-guide.md`: weather by season and region (Northern Coast winter / summer, Southern Part) instead of a blizzard in every image; reference images have no weather.
- `fh-prompt-attributes`: layer model instead of copying the race text; Short version, Scope, Valid from; History keeps the old text word for word; players (head and face only) and monsters; reference images are always generated.
- `fh-img-basics`: best model at 2K, several input images as file paths, Created with on every generated image.
- `fh-admin-page`: tabs Players and Monsters, columns Short version and Scope, consistency rules on the page "Image generation".
- Items now get an Image object (Item illustration) for their Gallery image; their Prompt Attributes use it as Reference image (`fh-item-profile`, `fh-img-gallery-item`, `image-catalog.md`, `fh-prompt-attributes`).
- Building and item pages show the **full card** (the file of their card Source) as the top block; the cut-out art stays the Gallery image only. After a building upgrade the top block switches to the card of the new level (`data-model.md`, `fh-img-place`, `image-catalog.md`, `fh-img-gallery-building`, `fh-img-gallery-item`, `fh-building-profile`, `fh-item-profile`).
- `fh-session-log`: calendar instructions in sections and cards read are now collected (section, target week, origin, Source), written into the target week and checked at the end; new rows in Touched objects, report and plan template.
- `fh-week-profile`: "Future weeks" now explains how to compute the target week, season and year, and how to add or remove a calendar entry without duplicates.
- Chronicle layout rule in `fh-chronicle`: paragraphs beside or below the scene image, image column width from a fill ratio, double tile for short chapters, alternating image sides, never filler text; `fh-img-scenario-scene` refers to it; Anytype recipes in `anytype-ops.md` (column width not settable via API).

### Fixed
- `data-model.md` no longer says that items have no Image objects.

## [0.5.0] – 2026-12-18
### Added
- New type **Outpost Phase** (🏘️) with the profile skill `fh-outpost-phase-profile`: the five steps of a week's outpost phase move from the week page into their own object, listed in a query widget below Scenarios. New relation pairs Happens in ↔ Includes outpost phase and Contains play sessions ↔ Contains outpost phases; schema, data model and Anytype keys updated.
- Cover motif "Outpost phases" in `cover-prompts.md`.
- New type **Item** (🗡️) with the profile skill `fh-item-profile`: every item the group knows, with Item No., Equipment slot, Known since ↔ New items (week), Carried by ↔ Equipment (character), Unlocked by (building, scenario, event) and the item card as Source; sections Description · Origin · Carried by · Sources. Listed in a query widget (gallery and table) below Characters. Schema, data model and Anytype keys updated; Book option "Item Card".
- Image skill `fh-img-gallery-item` with `scripts/make_template.py` and `scripts/cut_item.py`: cuts the item art out of the card by comparing it with a blank parchment template, centred on #EAEAEA like building images. Cover motif "Items" in `cover-prompts.md`; Item row in `image-catalog.md`.
- `fh-item-profile`: section "Starting supply" – the purchasable starting supply (items 120–128, Rule Book "Creating a Character") is created from Week 0 with the Rule Book as a shared Source. `fh-img-gallery-item`: shop cards (120+) get their own template and `scripts/cut_item_shop.py` (larger box, mask over the price coin).
- Items query: one gallery tab per equipment slot plus a Table tab. Equipment slot, price and copies of items come from `Lurkars/gloomhavensecretariat` (`data/fh/items.json`); the card symbol is only a check (`fh-item-profile`, `fh-source-import`, `data-model.md`, `schema.md`).
- `anytype-api.md`: `type` goes in the envelope of `create-object`; `insert_blocks` needs block ids from the outline; new select options on objects via `create_missing_options`.
- `anytype-api.md`: `create-widget` can place a widget with `after` / `before`; overviews without their own text are query widgets.
- Repository skill `.claude/skills/fh-plugin-release/` for maintainers: checks version and CHANGELOG, then commits, tags and pushes a release. Not shipped with the plugin.
- Week pages start with a **Calendar entries** section (Section · Origin; pre-printed entries have the origin "Campaign start"). New Week status `upcoming` for future weeks that exist only for their calendar entries; the "Calendar" query gets the tabs "Played weeks" and "Upcoming weeks".
- New reference `fh-backend-anytype/references/anytype-ops.md`: tested call examples, so the long op schemas need not be fetched.
- Scenario pages get a **Chest** section after Highlights at the table: what the treasure chest held and who opened it (`fh-scenario-profile`, `schema.md`). Chest contents are looked up via the treasure number in `Lurkars/gloomhavensecretariat`.
- `fh-item-profile`: items found as a **blueprint** (Unlocked by the scenario, Carried by empty until crafted).
- **Prompt Attributes for items**: new target type Item; the look comes from the card art, the Reference image is the file of the item's Gallery image (items have no Image objects); created together with the item. New tab "Items" in the Prompt Attributes query and on the page "Image generation" (`fh-prompt-attributes`, `fh-item-profile`, `fh-admin-page`, `schema.md`, `data-model.md`).
- **Image**: new header properties **Location** (where the image takes place; building images → Frosthaven, scenario images → the scenario's location) and **Time** (week of the scene). The "Images" query shows Name · Depicts · Location · Time · File (`schema.md`, `schema-mapping.md`).
- `anytype-ops.md`: how to reorder the columns of a view.
### Changed
- `fh-img-gallery-item`: note that the cut-out scripts need `scipy`, `numpy` and `Pillow`.
- `fh-wiki-basics`: load the backend skill without its references; read them only when a step needs them (saves tokens).
- `fh-week-profile`: section order Calendar entries · Outpost phase · Resources & values · Scenarios this week; rules for counting weeks and for creating future weeks. Schema and data model updated.
- `fh-week-profile`, `fh-session-log`, `fh-event-profile`, `fh-wiki-basics`: route outpost phase content to `fh-outpost-phase-profile`; the week template keeps only a mention of its outpost phase.
- `fh-building-profile`, `fh-session-log`, `fh-character-profile`, `fh-source-import`, `fh-img-basics`, `fh-wiki-basics`: add items when a building makes them available, or when they are bought, crafted, brewed or found; the character's Equipment section mirrors the Equipment property; item cards as Sources.

## [0.4.0] – 2026-12-17
First public release.

### Changed
- Renamed from `frosthaven-anytype-wiki` to `frosthaven-wiki`.
- Split into a tool-neutral core (`skills/`) and one backend skill per wiki tool (`backend-skills/`). `fh-wiki-basics` now picks the backend named in the project instructions.
- Anytype specifics moved to `backend-skills/fh-backend-anytype/`: `references/anytype-api.md` and the new `references/schema-mapping.md` with all keys and layouts. `schema.md` and `data-model.md` no longer contain API keys.
- "Galeriebild" is now called "Gallery image" in the plugin; default file name prefixes are English. Existing spaces keep their own names.

### Added
- Placeholder folders for planned backends: Notion, Obsidian (with Bases), Capacities.
- `marketplace.json`, `LICENSE` (MIT), this changelog, installation and fan notice in the README.

## [0.3.0]
- Anytype-only version, used privately: core wiki skills, profile skills for every type, session log, chronicle, source import, administration page and image skills.
