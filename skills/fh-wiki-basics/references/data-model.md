# Data model

Names here describe concepts. In an existing space, use the names that exist there. How each concept is built in a specific wiki tool (keys, layouts, link syntax, views) is in its backend skill, e.g. `fh-backend-anytype`.

## Types
| Type | Icon | Default template | Profile skill |
|---|---|---|---|
| Scenario | ⚔️ | Profile Scenario | fh-scenario-profile |
| Event | ⚡ | Profile Event | fh-event-profile |
| Building | 🛖 | Profile Building | fh-building-profile |
| Week | 📅 | Profile Week | fh-week-profile |
| Outpost Phase | 🏘️ | Profile Outpost Phase | fh-outpost-phase-profile |
| NPC | 🧑 | Profile NPC | fh-npc-profile |
| Faction | 🛡️ | Profile Faction | fh-faction-profile |
| Location | 📍 | Profile Location | fh-location-profile |
| Race | 🧌 | Profile Race | fh-race-profile |
| Class | 🧙 | Profile Class | fh-class-profile |
| Character | 🧝 | Profile Character | fh-character-profile |
| Item | 🗡️ | Profile Item | fh-item-profile |
| Monster | 🧟 | Profile Monster | fh-monster-profile |
| Player | 👤 | Profile Player | fh-character-profile |
| Play Session | 🎲 | Profile Play Session | fh-session-log |
| Source | 📚 | Profile Source | fh-source-import |
| Annals entry | 📜 | Profile Annals entry | fh-chronicle (section 7) |
| Open question | ❓ | Profile Open question | – (see `schema.md`) |
| Image | 🖼️ | Profile Image | fh-img-place |
| Prompt Attributes | 🖌️ | Profile Prompt Attributes | fh-prompt-attributes |

- **Week** means the campaign calendar week in the game world, never real time. A week starts when the week counter goes up by one at the beginning of the outpost phase (passage of time) and lasts until the next outpost phase begins. **Week status:** `done` = finished, because the next week has started · `current` = the running week (only one at a time) · `upcoming` = a future week, created only because a calendar entry points to it.
- **Calendar entries** are the sections to read at the start of a week. Each week page lists them first, with their origin: "Campaign start" for the entries pre-printed on the calendar sheet, otherwise the object that added them (scenario, event, building) and the section that said so. Weeks count on: a season has 10 weeks, a year 20 (Week 10 = winter, year 1; details in `fh-week-profile`).
- **Outpost Phase** is the outpost phase at the start of a week (passage of time, outpost event, building operations, downtime, construction), recorded as its own object and linked to its week. The week keeps resources, values and its scenarios. Week 0 (prologue) has no outpost phase.
- **Item** is one item the group knows (in the supply or owned). Copies of the same item are one object; who carries it is a relation. Items get a Gallery image and an Image object (Item illustration) for the cut-out art.
- There is no type for book sections. Sections that were read are **Source** objects, e.g. "Section Book – 9.1".
- Every query has the icon of its type. Every new page gets its type icon (the templates contain it).
- **Image icons are the exception:** classes use their class symbol, characters use a portrait. Never overwrite them. NPCs and races always use the type emoji; their images go only into Gallery image and Image objects.

## Naming and numbers
- Play sessions: "Play Session 1", "Play Session 2" … (in the wiki language), no leading zeros, no date in the title. Number in **Session No.** (number), date in **Date**.
- Scenarios: "0 – Howling in the Snow", "4 – Heart of Ice (Intro B)", no leading zeros. Number in **Scenario No.** (number; 4B is stored as 4).
- Buildings: number in **Building No.** (number).
- Events: number in **Event No.** (text, e.g. SO-05).
- Items: English name from the card, no number in the title. Number in **Item No.** (number; 001 is stored as 1).
- Annals entries: the title of their chronicle chapter, a short narrative title of what happened (e.g. "Frosthaven burns"), no number, no game terms. Number in **Annals No.** (number), in steps of 10 so later entries fit in between.
- Do not use one shared "Number" property across types.
- Prompt Attributes: "Prompt Attributes – <object name>" (in the wiki language, e.g. "Prompt Attribute – Satha").
- Sources: "<Component> – <Label> (<Page>)", e.g. "Character Mat – Quatryl Blinkblade (Front)". Local file name "FH <Component> - <Label> (<Page>).png", ASCII only.

## Relations
Cause and effect use fixed verb pairs with both directions. Long, descriptive names are intended. No mixed-purpose fields; some causal fields may point to several target types.

| Forward | Reverse |
|---|---|
| Unlocks (between Scenario, Event, Building, Class; also → Item) | Unlocked by |
| Locks | Locked by |
| Mentions (scenario, event, building → NPC, faction, location, race) | Mentioned in |
| Plays (player → character) | Played by |
| Contains scenarios (play session → scenario) | Contains play sessions |
| Contains week (play session → week) | Contains play sessions |
| Contains outpost phases (play session → outpost phase) | Contains play sessions |
| Participants (play session → player) | Participates in |
| Fights in (character → scenario) | Fought by |
| Takes place in (scenario → location) | Setting of |
| Stays in (NPC → location) | Hosts NPCs |
| Based in (faction → location) | Hosts factions |
| Comes from (race → location) | Home of |
| Reveals (play session → event) | Revealed on |
| Drawn at (event → scenario, outpost phase) | Includes events |
| Supports (source → object) | Supported by |
| Located in | Contains locations |
| Belongs to faction | Contains NPCs / Contains characters |
| Belongs to race | Contains NPCs / Contains characters / Contains classes |
| Belongs to class | Contains characters |
| Carried by (item → character) | Equipment |
| Depicts (image → scenario, event, building, item, NPC, faction, location, race, character, player, monster, annals entry) | Depicted in |
| Concerns (annals entry → scenario, event, building, NPC, faction, location, character) | In the annals |
| Prompt attributes for (prompt attributes → race, faction, NPC, character, player, monster, location, building, item; exactly one) | Has prompt attributes |
| Reference image (prompt attributes → generated reference images) | Reference image for |
| Created with (image → every prompt attributes used) | Used in images |

- **Mentions** lists every NPC, faction, location and race the group meets or hears of in a scenario, event or building, not only the first time. For scenarios, every location in Takes place in is also in Mentions.
- **Takes place in** names only the concrete location(s) where the scenario is played, never their parent locations (the hierarchy lives in Located in).

Other links without a fixed reverse: Played by (class → player, intentionally one-sided).

Week links:
- "Happens in" for scenarios, events and buildings (for buildings: the week it was built; starting buildings → Week 0). Reverse on the week: "Includes scenarios", "Includes events", "Includes buildings".
- "Happens in" also for annals entries. Reverse on the week: "Includes annals entries".
- "Happens in" also for outpost phases. Reverse on the week: "Includes outpost phase".
- "Known since" for items: the week the item became available or was found (starting supply → Week 0). Reverse on the week: "New items".
- "Contains week" for play sessions. Reverse on the week: "Contains play sessions".
- "Includes sections" on the week: the Source objects of the sections read that week (one-sided; sources have no week property).

## Templates and properties
The full list of properties per type (format, area, targets, reverse, select options) and the sections of every template are in `schema.md`.

## Images on pages
- Pages with an image (classes, scenarios, locations, factions, races, NPCs, characters, monsters, buildings, items, home page) show it at the very top of the content and also in the hidden property **Gallery image** (files). Gallery views take their card image from it.
- **Exception, scenarios:** once won or lost, the top block shows the **Scenario scene** (`fh-img-scenario-scene`); the sticker stays the Gallery image.
- **Exception, outpost phases:** if the phase has scenes, the top block is one row with them side by side, in step order (Outpost event, then Construction scene); no image inside the step sections.
- **Exception, buildings and items:** the top block shows the **full card** (the same file as the File of the building's or item's card Source); the cut-out art goes only into Gallery image. After a building upgrade, swap the top block to the card of the new level.
- **Exception, events:** the top block is one row with the card front and the censored card back (`fh-event-profile`); events have no Gallery image.
- **Exception, annals entries:** the images of the chronicle chapter stand in the section "Images" with captions; Gallery image is the file of the first one.
- Play sessions get no image.
- Player pages show the player's photo as the first block and in an Image object (Depicts ↔ Depicted in); there is no Gallery image property on players.
- **Covers** of pages, queries and collections are never added as a content block. Whether Claude can set them or the user sets them in the app is in the backend skill.
- Which image kind goes on which type, sizes and how to create them: `image-skills/fh-img-basics/references/image-catalog.md`.
- **Monster** is one monster type the group has fought (not a single figure); named opponents are NPCs. Monsters link to the scenarios they appear in (Mentions ↔ Mentioned in).
- **Prompt Attributes** hold the fixed look of races, factions, NPCs, characters, players, monsters, locations, buildings and items for generated images: paragraph, Short version, Scope, Valid from and generated reference images per view. Images are put together from them in layers (race + faction + personal + items of the week, `fh-img-basics/references/consistency.md`). They are working objects for image generation, not wiki content; the page "Image generation" under the administration page lists them (`fh-prompt-attributes`).

## Key pages and views
- **Home page** (❄️) for the campaign.
- **Annals** (📜): query over Annals entry with two views, table "Timeline" and gallery "Gallery" (large cards, cover Gallery image), both sorted by Annals No. One entry per chapter of the narrative chronicle below, with the same title and images. One object can appear in several entries (met, changed sides, died …). Change it only when the user explicitly asks.
- **Narrative chronicle:** prose with one collapsible H2 per week and H3 chapters. Below each chapter a grey source line, e.g. "↳ Annals · Scenario 2 · Section Book 27.1, 6.1".
- **Scenarios** and **Locations:** normal pages with collapsible sections at the top and an embedded query below. The Scenarios page holds the **scenario flowchart** as a screenshot with a tracker link (`fh-scenario-flowchart`).
- **Administration** (⚙️): snapshot of the space structure with the subpages Templates (📋) and Data model (🗄️), built by `fh-admin-page`. Its widget is the last one in the sidebar.
- **Relationship networks** (🕸️): collection with graph tabs All · Power structure (NPCs, factions, characters) · Locations (locations, NPCs, characters) · Peoples and classes.
- Queries for NPCs, characters, locations, classes and factions: tab 1 "Gallery", tab 2 "Table", any kanban tabs after. Type pages always show a table.
- **Calendar:** a query over Week, sorted by Week No., with tab 1 "Played weeks" (status not upcoming) and tab 2 "Upcoming weeks".
- **Outpost phases:** a query over Outpost Phase (table sorted by Week No.), shown as a widget directly below Scenarios. An overview without its own text is a query in the sidebar, not a page with an embedded query.
- **Items:** a query over Item with one gallery tab per equipment slot (Head · Body · One Hand · Two Hands · Legs · Small Item; card image from Gallery image, sorted by Item No.) and a last tab "Table" with all items, shown as a widget directly below Characters (widget on the Table tab).
- **Images:** a query over Image with six table tabs by Image type (Scenes · Figures · Locations · Game material · Reference images · All); columns and filters in schema.md.
- Sorting: play sessions by Session No., scenarios and the flowchart by Scenario No., buildings by Building No., items by Item No., outpost phases by Week No. The play session calendar uses "Date".
