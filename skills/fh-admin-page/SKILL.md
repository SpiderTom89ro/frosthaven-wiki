---
name: fh-admin-page
description: Build or refresh the administration page of a Frosthaven campaign wiki - a snapshot of the space structure with a templates overview and a data model (diagrams and relation matrices). Use when the user asks for it, after setup, or after a change to types, properties, templates or icons.
---

# Administration page

Load `fh-wiki-basics` and the backend skill first. How to read the structure and build the pages in the wiki tool: the backend skill (Anytype: `fh-backend-anytype`, section 7). Display names below are concepts; use the wiki language and the names in the space.

The page is a **snapshot**. It does not update itself. Refresh it on request or when you offer it after a structural change.

## 1. Read the structure
- Every campaign type: name, icon, properties with format and area (header / list / hidden).
- Every default template: icon, headings with level, block type of each section's content.
- Relation targets: if the wiki tool does not expose which types a relation property may point to (Anytype does not), derive them from the property pairs on the types and from `references/schema.md`, and say so on the page.
- Leave out the wiki tool's built-in types and templates.

## 2. Page structure
- **Administration** (⚙️), a normal page: a callout "Snapshot of <date> …", then one H2 per subpage holding a mention of it (Templates, Data model, then Image generation). Its sidebar widget is the last one.
- **Templates** (📋), two columns:
  - Left: one table · Template (as a mention; it shows the icon, so no separate icon column) · Header properties · Number of chapters.
  - Right: one collapsible H3 per template ("<icon> <template name>") with a table · Chapter · Level (H2, H3, "before the first chapter") · Content type (text, list, checklist, callout, embedded query …).
  - Header properties are set on the type and shown under every object's title; note that once at the top.
- **Image generation** (🖌️): not a snapshot but a working page. Callout explaining Prompt Attributes — H2 Prompt Attributes with the embedded query "Prompt Attributes" (one table tab per type: Races, Factions, NPCs, Characters, Players, Monsters, Locations, Buildings, Items; columns Name · Prompt attributes for · Short version · Scope · attributes_for_prompt · Reference image; the embedded block keeps its own tabs, so a tab added to the query must also be added to the block on this page) — H2 Rules (short list of the rules in `fh-prompt-attributes`) — H2 Consistency rules (short list from `fh-img-basics/references/consistency.md`: week and weather by region, cast list, state at week N, layer model, view per pose, base clothing under Body items, up to 14 input images). Create it if missing; on a refresh leave its content alone unless the rules changed.
- **Data model** (🗄️):
  - At the top: a reading guide for diagrams and for matrices, and the note on derived relation targets.
  - Collapsible H2 sections without numbers: Overview · Game world · Campaign · Unlocks · Occurrences · Sources and images (one collapsible H3 each for Source and Image).
- Update existing pages in place (same objects, same block ids where possible) so mentions and the widget keep working. Re-read before each write and use the backend's conflict check.

## 3. Diagrams (Overview, Game world, Campaign)
Mermaid `erDiagram`, embedded as the backend skill describes. Each type is a box; in Game world and Campaign the box is a table of its own properties. Lines are curved (an `erDiagram` cannot draw right-angled lines).
```
erDiagram
  direction TB
  SZ["⚔️ Scenario"] {
    Status Select "header"
    Scenario-No. Number
    Gallery-image Files "hidden"
  }
  SP["👤 Player"]
  SZ }o--o{ WO : "Happens in / Includes scenarios"
```
- **Boxes:** one per type. Short ASCII id with the display name as alias: `SZ["<icon> <type name>"]`.
- **Table rows:** one per property that is not a relation, columns in this order: **name · format · area**: `<property name> <format> "header"|"hidden"` (nothing for the normal list). Mermaid calls the first column "type"; putting the name there is intended. Names may contain `-` and `.`, but no spaces: replace a space with U+2007 (figure space), e.g. `Chosen\u2007option`. A type without such properties gets no `{ … }` block (an empty box with its name).
- **Lines:** one per property pair, n:m with crow's feet: `A }o--o{ B : "<forward> / <reverse>"`. One-sided properties: `"<name> / (one-sided)"`. Self-relations are fine (`A }o--o{ A : "…"`).
- **Overview:** all types without tables, all core pairs. Leave the pairs that have their own matrix out.
- **Game world:** NPC, Faction, Location, Race, Class, Character, Player, Monster with tables.
- **Campaign:** Scenario, Event, Building, Week, Outpost Phase, Play Session, Player, Class with tables; no Character, Location, NPC, Faction.
- **As few crossings as possible:** No line may run through a box it does not connect, and lines should cross as rarely as possible. Sometimes a crossing cannot be avoided; then take the layout with the fewest. The layout depends only on the order of boxes and lines in the source and on `direction`. Find a good order with `scripts/er_layout_search.cjs` (renders many shuffled orders with Mermaid in a headless browser, counts crossings and lines through boxes, keeps the smallest best result): `node scripts/er_layout_search.cjs <diagram.mmd> 300`. Run it in the cloud workspace, where puppeteer and mermaid are available; set `PUPPETEER_PATH` and `MERMAID_JS` if they are not resolvable. Paste the result into the embed block.
- Render each diagram locally before writing it (`mmdc`), and look at the picture.

## 4. Matrices (Unlocks, Occurrences, Sources and images)
Tables, rows and columns are types. **The row type holds the property, the column type is its target.**
- Header row: "Row → Column", then the column types with icon. First column: row types in bold with icon.
- A cell lists the property names (one per line) that the row type can point to the column type with. Empty cells stay empty (`null`).
- Above each matrix, a bullet list with one line per property pair: *Property pair "<forward> / <reverse>" between <types> and <types>.*
- **Unlocks:** Scenario, Event, Building, Class among each other ("Unlocks / Unlocked by").
- **Occurrences:** every relation between Scenario, Event, Building and NPC, Faction, Location, Race, Character ("Mentions / Mentioned in", "Takes place in / Setting of", "Fought by / Fights in"). Relations within either group stay out.
- **Source:** Source and every type it supports, plus the week's one-sided "Includes sections". **Image:** Image and every type it depicts.

## 5. Check and report
- Re-read the pages. If possible, have the user glance at the diagrams, since rendering errors often only show in the app.
- Report differences between the space and `references/schema.md` (properties, sections, placeholders). Do not fix them here; propose `fh-template-migrate` or `fh-template-check`.
