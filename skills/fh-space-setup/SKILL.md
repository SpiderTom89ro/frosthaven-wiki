---
name: fh-space-setup
description: Set up or complete the space of a Frosthaven campaign wiki in its wiki tool (e.g. Anytype) - types, properties, templates, queries, collections, home page and widgets. Use when the campaign space is new or parts of the data model are missing.
---

# Set up the campaign space

Load `fh-wiki-basics` first. The target structure is in `fh-wiki-basics/references/schema.md` (properties, options, templates) and `references/data-model.md` (rules, naming, views). How each step is done in the wiki tool, with keys and layouts: the backend skill (Anytype: `fh-backend-anytype`, sections 4 and 5, and `references/schema-mapping.md`).

## 1. Take stock
- List the spaces and confirm with the user which one to use.
- List the existing types, properties, templates, queries and collections.
- Compare them with the data model. Match existing items by key first, then by name (they may be in another language).

## 2. Propose
Show the user a table: what exists, what is missing, what you would create, with display names in the wiki language. Ask about:
- wiki language
- the party: players, characters, classes, the party's faction name
- the title of the home page

Build only after approval.

## 3. Build, in this order
1. **Properties** (run `fh-property-check` first if the space already has properties) with their final format (formats cannot be changed later): number properties per type (Scenario No., Building No., Session No., Event No. as text, Annals No. on Annals entry), Date, status selects, relation properties for both directions of each pair, Gallery image (files, hidden).
2. **Types** with the keys from the backend's schema mapping and the icons from the data model. Set each property's area (header / list / hidden) as in `schema.md`.
3. **Templates** per type, set as default, with the type icon and the sections and block types from `schema.md`. Placeholders in italics.
4. **Queries** per type with the type icon. Galleries (tab 1) and tables (tab 2) for NPCs, characters, locations, classes, factions. Sorting per the data model. Query Open questions (❓) with the tabs "Open" and "Answered".
5. **Annals and collections:** query Annals (📜) over Annals entry, table "Timeline" and gallery "Gallery" (large cards, cover Gallery image), both sorted by Annals No.; collection Relationship networks (🕸️, graph tabs).
6. **Pages:** home page (❄️), Scenarios and Locations pages with embedded queries (the Scenarios page starts with the collapsible section "Flowchart", filled later by `fh-scenario-flowchart`), narrative chronicle, administration page (⚙️, see `fh-admin-page`).
7. **Starting objects:** players, characters, their classes (status "Starting class"), the party faction, Week 0 with the starting buildings. Follow the profile skills for each.
8. **Widgets** in the sidebar for the home page, narrative chronicle, Annals and main queries. The Open questions widget goes directly below Annals. The administration page's widget comes last.
9. **Images:** ask the user whether images can be created in this environment (an image generation tool connected to Claude). If yes, hand over to `fh-img-plan`, which shows the overview of all images and waits for approval. If no, mention that `fh-img-plan` can be run later.

## 4. Report
List what was created, what the user must do by hand in the app (the backend skill lists these, e.g. select option colours, real page covers, per-page filters on embedded lists), and any deviations from the data model.
