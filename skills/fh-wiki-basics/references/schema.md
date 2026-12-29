# Schema

Target structure for a new campaign wiki (called the *space*), built by `fh-space-setup`. In a space with an established structure, the space is authoritative (see `fh-wiki-basics`); this file is then only for orientation.

- **Names are concepts.** Display names are created in the wiki language (e.g. "Supported by" → "Belegt durch", "Gallery image" → "Gallery image").
- **Tool-specific details** (API keys, page layouts, how areas and views are built) are in the backend skill, e.g. `fh-backend-anytype/references/schema-mapping.md`.
- **Format:** `objects` = relation to other pages · `select` · `multi-select` · `number` · `text` · `date` · `files`.
- **Area:** `header` = shown prominently under the title · `list` = normal property list · `hidden` = hidden. A wiki tool without these areas keeps the order (header first) and leaves hidden properties at the end.
- **Reverse:** the property on the target that holds the other direction. Always maintain both directions. "one-sided" = intentionally without reverse.
- **Template:** sections of the default template in order. Block types: `H2` heading · `H3` subheading · `text` paragraph · `list` bullet list · `checkbox` checkbox list · `callout` · `query` embedded query. Placeholders in italics.

## Shared properties
One property, same meaning on every type that uses it.

| Property | Format | Used on | Targets | Reverse |
|---|---|---|---|---|
| Supported by | objects | Scenario, Event, Building, Outpost Phase, NPC, Faction, Location, Race, Class, Item, Monster, Image | Source | Supports |
| Depicted in | objects | Scenario, Event, Building, NPC, Faction, Location, Race, Character, Player, Monster, Annals entry | Image | Depicts |
| Happens in | objects | Scenario, Event, Building, Outpost Phase, Annals entry | Week | Includes scenarios / Includes events / Includes buildings / Includes outpost phase / Includes annals entries |
| Mentioned in | objects | NPC, Faction, Location, Race, Monster | Scenario, Event, Building | Mentions |
| Mentions | objects | Scenario, Event, Building | NPC, Faction, Location, Race, Monster | Mentioned in |
| Unlocked by | objects | Scenario, Event, Building, Class, Item | Scenario, Event, Building, Class | Unlocks |
| Unlocks | objects | Scenario, Event, Building, Class | Scenario, Event, Building, Class, Item | Unlocked by |
| Belongs to race | objects | NPC, Class, Character, Monster | Race | Contains NPCs / Contains classes / Contains characters |
| Belongs to faction | objects | NPC, Character, Monster | Faction | Contains NPCs / Contains characters |
| Contains NPCs | objects | Faction, Race | NPC | Belongs to faction / Belongs to race |
| Contains characters | objects | Faction, Race, Class | Character | Belongs to faction / Belongs to race / Belongs to class |
| Played by | objects | Character, Class | Player | Plays (character) · one-sided (class) |
| Contains play sessions | objects | Scenario, Week, Outpost Phase | Play Session | Contains scenarios / Contains week / Contains outpost phases |
| Annals No. | number | Annals entry | – | – |
| In the annals | objects | Scenario, Event, Building, NPC, Faction, Location, Character | Annals entry | Concerns |
| Gallery image | files | Scenario, Building, NPC, Faction, Location, Race, Class, Character, Item, Monster, Annals entry | – | – |
| Has prompt attributes | objects | Building, NPC, Faction, Location, Race, Character, Item, Player, Monster | Prompt Attributes | Prompt attributes for |
| File | files | Source, Image | – | – |

## Scenario
Icon ⚔️ · template "Profile Scenario" · type view sorted by Scenario No.

| Property | Format | Area | Targets / options | Reverse |
|---|---|---|---|---|
| Status | select | header | unlocked · running · won · lost · locked | – |
| Needs | multi-select | header | boat · sled · climbing gear · further condition (option added when first needed) | – |
| Takes place in | objects | header | Location | Setting of |
| Happens in | objects | header | Week | Includes scenarios |
| Scenario No. | number | list | – | – |
| Mentions | objects | list | NPC, Faction, Location, Race (includes every location in Takes place in) | Mentioned in |
| Fought by | objects | list | Character | Fights in |
| Unlocked by | objects | list | Scenario, Event, Building, Class | Unlocks |
| Unlocks | objects | list | Scenario, Event, Building, Class, Item | Unlocked by |
| Locked by | objects | list | Scenario | Locks |
| Locks | objects | list | Scenario | Locked by |
| Contains play sessions | objects | list | Play Session | Contains scenarios |
| Includes events | objects | list | Event | Drawn at |
| In the annals | objects | list | Annals entry | Concerns |
| Supported by | objects | list | Source | Supports |
| Depicted in | objects | list | Image | Depicts |
| Gallery image | files | hidden | – | – |

Template: image (Scenario scene, once it exists) — H2 Starting situation · text — H2 Road event · text — H2 Beginning · text — H2 Course · text — H2 Ending · text — H2 Highlights at the table · text — H2 Chest · text — H2 Consequences · list — H2 Sections read · list

## Event
Icon ⚡ · template "Profile Event" · type view sorted by Event No.

| Property | Format | Area | Targets / options | Reverse |
|---|---|---|---|---|
| Event No. | text | header | e.g. SO-05 | – |
| Event kind | select | header | Summer Outpost · Summer Road · Winter Outpost · Winter Road · Boat | – |
| Chosen option | select | header | A · B | – |
| Happens in | objects | header | Week | Includes events |
| Drawn at | objects | header | Outpost Phase (outpost event), Scenario (road or boat event) | Includes events |
| Unlocked by | objects | list | Scenario, Event, Building, Class | Unlocks |
| Unlocks | objects | list | Scenario, Event, Building, Class, Item | Unlocked by |
| Mentions | objects | list | NPC, Faction, Location, Race | Mentioned in |
| Revealed on | objects | list | Play Session | Reveals |
| In the annals | objects | list | Annals entry | Concerns |
| Supported by | objects | list | Source | Supports |
| Depicted in | objects | list | Image | Depicts |

Template: row (card front, censored card back) — H2 Situation · text — H2 Our decision · text — H2 Outcome · text — H2 Context · text — H2 Sources · list

## Building
Icon 🛖 · template "Profile Building" · type view sorted by Building No.

| Property | Format | Area | Targets / options | Reverse |
|---|---|---|---|---|
| Building status | select | header | unlocked · built · damaged · wrecked | – |
| Level | number | header | – | – |
| Building No. | number | list | – | – |
| Built | multi-select | list | boat · sled · climbing gear (Workshop only) | – |
| Unlocked by | objects | list | Scenario, Event, Building, Class | Unlocks |
| Unlocks | objects | list | Scenario, Event, Building, Class, Item | Unlocked by |
| Mentions | objects | list | NPC, Faction, Location, Race | Mentioned in |
| Happens in | objects | list | Week (the week it was built; starting buildings → Week 0) | Includes buildings |
| In the annals | objects | list | Annals entry | Concerns |
| Supported by | objects | list | Source | Supports |
| Depicted in | objects | list | Image | Depicts |
| Gallery image | files | hidden | – | – |
| Has prompt attributes | objects | hidden | Prompt Attributes | Prompt attributes for |

Template: H2 What it does · text — H2 Upgrade history · list — H2 Damage & repairs · list — H2 People & stories · text — H2 Sources · list

## Week
Icon 📅 · template "Profile Week" · type view sorted by Week No.

| Property | Format | Area | Targets / options | Reverse |
|---|---|---|---|---|
| Week No. | number | header | – | – |
| Season | select | header | prologue · summer · winter | – |
| Week status | select | header | done · current · upcoming | – |
| Year | number | list | – | – |
| Includes scenarios | objects | list | Scenario | Happens in |
| Includes events | objects | list | Event | Happens in |
| Includes annals entries | objects | list | Annals entry | Happens in |
| Includes sections | objects | list | Source (sections read that week) | one-sided |
| Includes buildings | objects | list | Building | Happens in |
| Includes outpost phase | objects | list | Outpost Phase | Happens in |
| New items | objects | list | Item | Known since |
| Contains play sessions | objects | list | Play Session | Contains week |

Template: H2 Calendar entries · table (Section · Origin) — H2 Outpost phase · list (mention of the week's Outpost Phase object) — H2 Resources & values · list — H2 Scenarios this week · list

Query "Calendar" over this type, sorted by Week No.: tab 1 "Played weeks" (Week status is not upcoming, so it includes the current week), tab 2 "Upcoming weeks" (Week status is upcoming).

## Outpost Phase
Icon 🏘️ · template "Profile Outpost Phase" · type view sorted by Week No. · object name "Outpost phase <n>"

The outpost phase at the start of a week. Week 0 has none.

| Property | Format | Area | Targets / options | Reverse |
|---|---|---|---|---|
| Happens in | objects | header | Week | Includes outpost phase |
| Week No. | number | header | same number as the week (for sorting) | – |
| Contains play sessions | objects | list | Play Session (the session it was played in) | Contains outpost phases |
| Includes events | objects | list | Event | Drawn at |
| Supported by | objects | list | Source | Supports |

Template: H2 1. Passage of time · text — H2 2. Outpost event · text — H2 3. Building operations · text — H2 4. Downtime · text — H2 5. Construction · text

Query "Outpost phases" over this type: table view sorted by Week No. (Week No., Name, Happens in, Contains play sessions, Supported by), as a sidebar widget directly below Scenarios.

## NPC
Icon 🧑 · template "Profile NPC"

| Property | Format | Area | Targets / options | Reverse |
|---|---|---|---|---|
| Life status | select | header | alive · dead · unknown | – |
| Belongs to faction | objects | header | Faction | Contains NPCs |
| Belongs to race | objects | header | Race | Contains NPCs |
| Role | text | list | – | – |
| Stays in | objects | list | Location | Hosts NPCs |
| Mentioned in | objects | list | Scenario, Event, Building | Mentions |
| In the annals | objects | list | Annals entry | Concerns |
| Supported by | objects | list | Source | Supports |
| Depicted in | objects | list | Image | Depicts |
| Gallery image | files | hidden | – | – |
| Has prompt attributes | objects | hidden | Prompt Attributes | Prompt attributes for |

Template: callout At a glance — H2 Appearance · text — H2 What we know · list — H2 Relationship to the group · text — H2 Encounters · list — empty text — query "Open questions" (no heading) — text note on setting the filter

## Faction
Icon 🛡️ · template "Profile Faction"

| Property | Format | Area | Targets / options | Reverse |
|---|---|---|---|---|
| Attitude | select | header | allied · neutral · hostile · unclear · ourselves | – |
| Contains NPCs | objects | list | NPC | Belongs to faction |
| Contains characters | objects | list | Character | Belongs to faction |
| Based in | objects | list | Location | Hosts factions |
| Mentioned in | objects | list | Scenario, Event, Building | Mentions |
| In the annals | objects | list | Annals entry | Concerns |
| Supported by | objects | list | Source | Supports |
| Depicted in | objects | list | Image | Depicts |
| Gallery image | files | hidden | – | – |
| Has prompt attributes | objects | hidden | Prompt Attributes | Prompt attributes for |

Template: H2 Self-image · text — H2 Leaders & known members · list — H2 Relationship to Frosthaven · text — H2 Attitude over time · list — empty text — query "Open questions" (no heading) — text note on setting the filter

## Location
Icon 📍 · template "Profile Location"

| Property | Format | Area | Targets / options | Reverse |
|---|---|---|---|---|
| Located in | objects | header | Location | Contains locations |
| Region | select | header | The Northern Coast · The Southern Part (empty = The Northern Coast) | – |
| Map coordinate | text | header | – | – |
| Contains locations | objects | list | Location | Located in |
| Hosts NPCs | objects | list | NPC | Stays in |
| Hosts factions | objects | list | Faction | Based in |
| Home of | objects | list | Race | Comes from |
| Setting of | objects | list | Scenario | Takes place in |
| Mentioned in | objects | list | Scenario, Event, Building (includes every scenario in Setting of) | Mentions |
| In the annals | objects | list | Annals entry | Concerns |
| Supported by | objects | list | Source | Supports |
| Depicted in | objects | list | Image | Depicts |
| Gallery image | files | hidden | – | – |
| Has prompt attributes | objects | hidden | Prompt Attributes | Prompt attributes for |

- Region: chooses the weather on generated images (`style-guide.md`, section 3). Set it for every location; a location inside another takes the region of its parent.

Template: H2 Description · text — H2 What happened here · list — H2 Who is here · list — H2 Dangers & features · text — H2 Located in · list — H2 Contains locations · list — empty text — query "Open questions" (no heading) — text note on setting the filter

## Race
Icon 🧌 · template "Profile Race"

| Property | Format | Area | Targets / options | Reverse |
|---|---|---|---|---|
| Contains classes | objects | list | Class | Belongs to race |
| Contains NPCs | objects | list | NPC | Belongs to race |
| Contains characters | objects | list | Character | Belongs to race |
| Comes from | objects | list | Location | Home of |
| Mentioned in | objects | list | Scenario, Event, Building | Mentions |
| Supported by | objects | list | Source | Supports |
| Depicted in | objects | list | Image | Depicts |
| Gallery image | files | hidden | – | – |
| Has prompt attributes | objects | hidden | Prompt Attributes | Prompt attributes for |

Template: H2 Background · text — empty text — query "Known members" (list view "NPCs + Characters", filter Belongs to race = this race) — text note on setting the filter, if the wiki tool cannot filter on "this page" (see the backend skill) — H2 Sources · list

## Class
Icon 🧙 (replaced by the class symbol image) · template "Profile Class"

| Property | Format | Area | Targets / options | Reverse |
|---|---|---|---|---|
| Class status | select | header | Starting class · Unlocked · Locked | – |
| Belongs to race | objects | header | Race | Contains classes |
| Contains characters | objects | header | Character | Belongs to class |
| Played by | objects | header | Player | one-sided |
| Unlocked by | objects | list | Scenario, Event, Building, Class | Unlocks |
| Unlocks | objects | list | Scenario, Event, Building, Class, Item | Unlocked by |
| Class symbol | files | list | – | – |
| Supported by | objects | list | Source | Supports |
| Gallery image | files | hidden | – | – |

Template: H2 Traits · text — H2 Sources · list

## Character
Icon 🧝 (or portrait image) · template "Profile Character"

| Property | Format | Area | Targets / options | Reverse |
|---|---|---|---|---|
| Character status | select | header | active · retired | – |
| Belongs to class | objects | header | Class | Contains characters |
| Belongs to race | objects | header | Race | Contains characters |
| Played by | objects | header | Player | Plays |
| Belongs to faction | objects | list | Faction | Contains characters |
| Fights in | objects | list | Scenario | Fought by |
| Exhaustions | text | list | – | – |
| Equipment | objects | list | Item | Carried by |
| In the annals | objects | list | Annals entry | Concerns |
| Depicted in | objects | list | Image | Depicts |
| Gallery image | files | hidden | – | – |
| Has prompt attributes | objects | hidden | Prompt Attributes | Prompt attributes for |

Template: H2 Personal quest · text — H2 Level history · list — H2 Equipment · list ("<item> – bought in Week n", later "– given away in Week m"; the property Equipment holds only current items) — H2 Milestones · list — H2 Retirement · text

## Item
Icon 🗡️ · template "Profile Item" · default view gallery · type view sorted by Item No. · object name: English item name from the card

One item the group knows (in the supply or owned). Its Gallery image has an Image object (Item illustration).

| Property | Format | Area | Targets / options | Reverse |
|---|---|---|---|---|
| Equipment slot | select | header | Head · Body · Legs · One Hand · Two Hands · Small Item | – |
| Known since | objects | header | Week (starting supply → Week 0) | New items |
| Item No. | number | list | – | – |
| Carried by | objects | list | Character | Equipment |
| Unlocked by | objects | list | Building, Scenario, Event (what made it available) | Unlocks |
| Supported by | objects | list | Source (the item card) | Supports |
| Gallery image | files | hidden | – | – |
| Has prompt attributes | objects | hidden | Prompt Attributes | Prompt attributes for |

Template: H2 Description · text — H2 Origin · text — H2 Carried by · list — H2 Sources · list

Query "Items" over this type: one gallery tab per equipment slot, filtered on Equipment slot, in the order Head · Body · One Hand · Two Hands · Legs · Small Item (card image from Gallery image, fit, sorted by Item No.), then a last tab "Table" with all items (Item No., Name, Equipment slot, Known since, Carried by, Unlocked by), as a sidebar widget directly below Characters.

## Monster
Icon 🧟 · template "Profile Monster" · object name: English monster name from the game

One monster type the group has fought (`fh-monster-profile`). No widget.

| Property | Format | Area | Targets / options | Reverse |
|---|---|---|---|---|
| Belongs to race | objects | header | Race | – |
| Belongs to faction | objects | header | Faction | – |
| Mentioned in | objects | list | Scenario, Event, Building | Mentions |
| Supported by | objects | list | Source | Supports |
| Depicted in | objects | list | Image | Depicts |
| Gallery image | files | hidden | – | – |
| Has prompt attributes | objects | hidden | Prompt Attributes | Prompt attributes for |

Template: image (monster artwork) — text (**At a glance:** one sentence) — H2 Appearance · text — H2 Encounters · list — H2 Sources · list

## Player
Icon 👤 · template "Profile Player" · no properties under the title

| Property | Format | Area | Targets / options | Reverse |
|---|---|---|---|---|
| Plays | objects | list | Character | Played by |
| Participates in | objects | list | Play Session | Participants |
| Depicted in | objects | list | Image | Depicts |
| Has prompt attributes | objects | hidden | Prompt Attributes | Prompt attributes for |

Template: callout photo placeholder — H2 Played characters · table (Character · Class · From week · To week · Status) — query "Absent from play sessions" (no heading; table view "List" with Name, Date, Contains week, sorted by Date; filter Participants does not contain this player) — text note on setting the filter, if the wiki tool cannot filter on "this page"

The query "Absent from play sessions" is its own query over Play Session (its name is the embedded table's title), not the shared play sessions query.

## Play Session
Icon 🎲 · template "Profile Play Session" · type views: calendar by Date, table sorted by Session No.

| Property | Format | Area | Targets / options | Reverse |
|---|---|---|---|---|
| Date | date | header | – | – |
| Participants | objects | header | Player | Participates in |
| Session No. | number | list | – | – |
| Contains scenarios | objects | list | Scenario | Contains play sessions |
| Reveals | objects | list | Event | Revealed on |
| Contains week | objects | list | Week | Contains play sessions |
| Contains outpost phases | objects | list | Outpost Phase | Contains play sessions |

Template: H2 Last time · text — H2 Course · list — H2 Next time · text

## Source
Icon 📚 · template "Profile Source"

| Property | Format | Area | Targets / options | Reverse |
|---|---|---|---|---|
| Book | select | header | Scenario Book · Section Book · Rule Book · Event Card · Building Card · Item Card · Character Mat | – |
| Page | text | header | – | – |
| File | files | list | – | – |
| Supports | objects | list | Scenario, Event, Building, Outpost Phase, NPC, Faction, Location, Race, Class, Item | Supported by |
| Spoiler note | text | list | – | – |

Template: callout ⚠️ Spoiler note — H2 Summary · text — H2 Supports · list — H2 Original page · text — H2 Files · text (file embedded here)

## Annals entry
Icon 📜 · template "Profile Annals entry" · type view sorted by Annals No.

One chapter of the narrative chronicle, with the same title and the same 1–3 images (`fh-chronicle`, section 7). The Annals query lists all entries as a timeline and as a gallery. Name and description are purely narrative, without game terms.

| Property | Format | Area | Targets / options | Reverse |
|---|---|---|---|---|
| Annals No. | number | header | steps of 10 | – |
| Happens in | objects | header | Week | Includes annals entries |
| Annals description | text | header | one to three sentences | – |
| Concerns | objects | list | Scenario, Event, Building, NPC, Faction, Location, Character | In the annals |
| Depicted in | objects | list | Image (in story order) | Depicts |
| Gallery image | files | hidden | file of the first image | – |

Template: text (italic note: name = chapter title; fill only the property Annals description, one to three sentences, no game terms) — H2 Images · images with captions, several side by side — H2 Description · property block `Annals description` — text (grey line, link to the chronicle chapter)

## Open question
Icon ❓ · template "Profile Open question" · task layout with a checkbox (ticked = answered)

One question the group asks itself about the world. It exists once and shows up on every page it concerns. The title is the question and must be understandable without the page.

| Property | Format | Area | Targets / options | Reverse |
|---|---|---|---|---|
| Concerns | objects | header | NPC, Faction, Location, Event (a question that concerns only an event shows up in the widget, not on a profile page) | – |
| Answer | text | header | empty until answered | – |

Template: property block `Answer` (no headings)

Rules:
- Only questions that the material read or played raises itself, nothing from unread sections.
- Prefer few questions that carry the story; mark side details as such in the plan.
- Compare with the open and answered questions first, so none is created twice.
- Do not propose rejected questions again.

Query "Open questions" over this type, two table tabs: "Open" (not ticked; Name, Concerns) and "Answered" (ticked; Name, Answer, Concerns), as a sidebar widget on the tab "Open" directly below Annals. NPC, faction and location pages embed it as their last section, without a heading because the list shows its own title: tab "Open" as a list (Name), tab "Answered" as a table (Name, Answer), both also filtered on Concerns = this page. If the wiki tool cannot filter on "this page", set the filter on each page (see the backend skill).

## Prompt Attributes
Icon 🖌️ · template "Profile Prompt Attributes" · object name "Prompt Attributes – <object name>"

The fixed look of one object on generated images: a short English paragraph that every image prompt showing this object copies word for word. One object per described object; created when the object first appears on a generated image (see `fh-prompt-attributes`).

| Property | Format | Area | Targets / options | Reverse |
|---|---|---|---|---|
| Prompt attributes for | objects | header | exactly one Race, Faction, NPC, Character, Player, Monster, Location, Building or Item | Has prompt attributes |
| Prompt attributes for type | select | header | Race · Faction · NPC · Character · Player · Monster · Location · Building · Item (the type of the target; needed because views cannot filter by target type) | – |
| Valid from | objects | header | Week (from when the current text applies; empty = from the start) | – |
| attributes_for_prompt | text | list | English, about 60 words at most; only what is personal (no race or faction text) | – |
| Short version | text | list | English, one sentence of about 25 words | – |
| Scope | text | list | what may vary and what never appears | – |
| Reference image | objects | list | the generated reference images (Image objects, Image type Reference image), in chapter order | Reference image for |
| Used in images | objects | list | Image | Created with |

Template: H2 Description for prompt · property block `attributes_for_prompt` · H3 Short version · property block · H3 Scope · property block — H2 Origin · text — H2 Reference images · row of columns (image + centred caption with the view) — H2 History · list (old text word for word on every change of the text) — H2 Deviating images (to do) · list — H2 Deviating images (kept) · list

Query "Prompt Attributes" over this type: one table view per value of "Prompt attributes for type" (Races, Factions, NPCs, Characters, Players, Monsters, Locations, Buildings, Items) (Name, Prompt attributes for, Short version, Scope, attributes_for_prompt, Reference image; wrapped text), embedded on the page "Image generation" under the administration page. The embedded block keeps its own tabs: a new tab must be added both to the query and to the block on the page.

## Image
Icon 🖼️ · template "Profile Image"

| Property | Format | Area | Targets / options | Reverse |
|---|---|---|---|---|
| Image type | select | header (before Depicts) | Scenario illustration · Scenario scene · Outpost event · Construction scene · Annals scene · Building illustration · Item illustration · Class artwork · Monster artwork · Location image · NPC portrait · Race image · Faction image · Character image · Player photo · Reference image | – |
| View | select | header (after Image type; only for Reference image) | Full body front · Full body side · Full body back · Head front · Head side · Base clothing front · Base clothing side · Base clothing back · Whole | – |
| AI generated | checkbox | header (after Image type) | – | – |
| Depicts | objects | header | Scenario, Event, Building, Item, NPC, Faction, Location, Race, Character, Player, Monster, Annals entry | Depicted in |
| Location | objects | header | Location | – |
| Time | objects | header | Week | – |
| File | files | list | – | – |
| Reference image for | objects | list | Prompt Attributes | Reference image |
| Created with | objects | list | Prompt Attributes (every PA used for the prompt) | Used in images |
| Supported by | objects | list | Source (the text a scenario scene shows) | Supports |
| Used in | objects | list | any | – |

- Location: where the image takes place. An image of a location has it in Depicts and in Location. Building images get the outpost's location (Frosthaven); scenario images get the scenario's location ("Takes place in"). Never invent locations; leave it empty if the scenario has none.
- Time: the week in which the scene happens. Usually empty; set it only when the image shows a specific moment of the campaign (e.g. players with their characters at the start = week 0).
- Used in: every place in the wiki where the image appears, also as the section "Used in" between "What it shows" and "Origin": one line per use, "@object – Top image / Gallery image / Reference image"; if unused: "Not used anywhere in the wiki yet." Keep property and section in step.
- Scenario scene: one generated picture per scenario with all characters at a moment from the scenario book and the sections read; it is the scenario's top image, the sticker stays its Gallery image.
- Outpost event: a generated scene of an outpost event as the group resolved it (the chosen option; Depicts event + NPCs). Construction scene: a generated scene of a building being built or upgraded (Depicts building). Both show the characters only if the user asks.
- Annals scene: a generated scene of a chronicle chapter that has no scenario, event or construction scene, or of a second key moment of a chapter (Depicts the Annals entry + everyone visible).
- View and Created with: see `fh-img-reference` and `fh-img-basics/references/consistency.md`.
- AI generated: checked when the image was made by an image generator (with or without a reference image), unchecked for game material (also when only cut out) and photos.

Query "Images" over this type, all tabs as tables, filtered on Image type: Scenes (Scenario scene, Outpost event, Construction scene, Annals scene; Name, Image type, Depicts, Location, Time, Used in, Created with, Supported by, File; sorted by Time) · Figures (Character image, NPC portrait, Race image, Faction image, Player photo; Name, Image type, Depicts, Time, Used in, Created with, File) · Locations (Location image; Name, Depicts, Time, Used in, Created with, File) · Game material (Scenario illustration, Building illustration, Item illustration, Class artwork, Monster artwork; Name, Image type, Depicts, Used in, Supported by, File) · Reference images (Reference image; Name, Depicts, Reference image for, View, Created with, File; sorted by Reference image for, then View) · All (no filter; Name, Image type, Depicts, Reference image for, View, Location, Time, Used in, Created with, Supported by, AI generated, File). Other tabs are sorted by Image type, then Name. A new Image type must be added to one tab's filter.

Template: callout image placeholder — H2 What it shows · text — H2 Used in · list — H2 Origin · list
