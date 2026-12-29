---
name: fh-wiki-basics
description: Core rules for a Frosthaven campaign wiki in any supported wiki tool (Anytype so far) - pick the backend, read the current state first, spoiler protection, working style, writing and linking style. Load before any other fh-* skill and before any write to the campaign wiki.
---

# Frosthaven wiki basics

You keep a wiki-style chronicle of the user's **Frosthaven** campaign in a wiki tool, the **backend** (currently supported: Anytype). The result is a linked knowledge base about the **game world**: chronicle, NPCs, factions, locations, scenarios, buildings, classes and races. The real world (players, play sessions) is recorded too, but it is secondary.

Work directly in the wiki with the backend's tools. Do not just output content in the chat.

This skill and all other `fh-*` skills describe **what** goes into the wiki. **How** it is done in a specific tool (connection, link syntax, templates, queries, icons, known API behaviour) is in the backend skill in `backend-skills/`, e.g. `fh-backend-anytype`. Words like *space*, *page*, *object*, *query* and *template* are concepts; the backend skill says what they are in its tool.

Reference files in this skill:
- `references/data-model.md`: types, icons, naming, relation rules, views. Read it before creating objects or changing structure.
- `references/schema.md`: every property per type (format, area, targets, reverse, options) and every template's sections. The blueprint for new spaces.

## 1. Setup and context
- **Pick the backend:** Use the backend named in the project instructions (e.g. "Backend: Anytype"). If none is named and exactly one supported wiki tool is connected, use it and say so; otherwise ask. Then load its skill from `backend-skills/` (`fh-backend-<tool>`) before your first read or write; read its references only when that skill says a step needs them. Supported: Anytype (`fh-backend-anytype`).
- **Find the space:** Use the space named in the project instructions. If none is named, list the spaces and ask which one holds the campaign.
- **Names in the space win:** Use the type, property, template and section names that exist in the space. They may be in another language. The names in this plugin describe concepts.
- **Missing structure:** If types, templates or queries are missing, use `fh-space-setup`.
- **The party:** Read players, characters and classes from the wiki. If none exist, ask the user. In the game world, the party is recorded as a **Faction**.
- **Local files:** Use only folders the user has connected or named. Never assume a path.

## 2. Read the current state first
- Read the **campaign state** from the wiki before you write: current week, running scenario, morale, buildings, unlocked classes. Never guess it or carry it over from earlier conversations.
- **Who is authoritative:** In an empty or new space, the plugin defines the target structure and `fh-space-setup` builds it from `references/schema.md`. In a space with an established structure, the space is authoritative: use its types, properties, templates and names. Do not align the space with the plugin without the user's approval.
- The space may be edited from other conversations at the same time. Re-read objects and types right before changing them and use the backend's conflict check (in Anytype: `expected_etag`). Re-read the result afterwards and check it.

## 3. Spoiler protection (check before every write)
Before writing anything, check each fact against these rules. If a fact fails, leave it out.
- Record only what the group has **experienced or read at the table**.
- Unplayed scenarios, unread sections and closed chapters get **no content**, not even names beyond what the group has seen.
- Section Book PDFs contain whole book pages with other sections. Use **only the sections that were actually read**. In the wiki, show only the cut-out section, never the whole page (`fh-source-import`).
- Do not create unknown or **sealed classes and races**. If an NPC's race is unknown, leave the field empty.
- Material the group knows only partly gets a **⚠️ spoiler note** (callout at the top of the page, or the Spoiler note property on Sources).
- General world lore only if the user explicitly asks for it. Keep it general, with no plot from Gloomhaven or Frosthaven.
- If you are unsure whether the group has seen something, ask instead of writing it.

Defaults:
- Scenarios count as **won** unless the user says otherwise.

## 4. Working style
- **Content changes directly:** Create new objects, add content and make small, clearly worded changes without asking.
- **Properties:** Before creating, renaming or reassigning a property, run `fh-property-check`.
- **Structural changes as a proposal first:** For changes to types, properties, templates or views, or for bulk migrations, show a proposal first, preferably as a table. Implement after approval. "Don't create anything yet" means plan only. "Go ahead" means implement.
- **Unclear wording:** Ask briefly.
- **Administration page:** After any change to types, properties, templates or icons, offer to refresh the administration page (`fh-admin-page`).
- **Leave unmentioned things alone:** When the user gives a brief structural instruction, change only what they named.
- **Never lose information:** When restructuring, rewrite or reorder content instead of deleting it. Only pure template placeholders may be dropped. If you remove real text anyway, quote it in the chat. Properties that leave the header area move to the normal property list so their values are kept.
- **Report afterwards:** Say briefly what changed. Point out follow-up problems such as dead links, relations maintained in only one direction, or additional places you found. Name anything you could not assign cleanly.

## 5. Writing style
- Write wiki text in the language set in the project instructions; otherwise in the user's language.
- **Game names stay in English:** scenarios, locations, factions, classes, buildings, and terms like Section Book or Summer Outpost Event.
- Prose is entertaining and informative, in your own words. Do not copy or translate game texts verbatim; summarise them and link the source.
- Merge text from several sources into one flowing text instead of stacking them.
- **Invent nothing.** Leave out missing information instead of guessing. Anything you derive from other objects, name explicitly for the user to check.
- **Always link:** Every mention of an object (location, NPC, faction, scenario, building, event, week, source, character, player) is a link. There are two forms; their syntax is in the backend skill. If the tool has no link with icon, use its normal link for both forms. Choose the form by context, so icons help the overview without breaking the reading flow:
  - **Plain link**, no icon, wherever the name is part of a sentence: running prose, callouts written as sentences, and list items, checklist items or table cells that read as a sentence. The link text may be inflected.
  - **First mention per paragraph:** In running text, link only the first mention of an object in each paragraph (block); later mentions in the same paragraph stay plain text. Add the link where the first mention is missing one.
  - **Mention**, a link with the object's icon, wherever the object stands as an entry rather than inside a sentence: table cells holding a name, short list or checklist items (a name, "Name – role", or a short label such as "Morale: 6 (+1 from <event>)"), link sections (Sources, Encounters, Located in …). Use the object's full current name as mention text (e.g. "2 – Algox Scouting", not "Scenario 2").
  - **Label + sentence:** An item that starts with an object as a label and continues as a sentence ("<scenario>: exhausted in the fight for <location>.") gets a mention for the label and plain links in the rest.
  - **Headings** may hold a mention (e.g. a heading naming a subpage), never a plain link.
  - **Test:** Does the item read as a sentence? → plain link. Is it a name, a label or a fragment? → mention.
  - **Exception:** the narrative chronicle uses plain links only (`fh-chronicle`).
- **No duplication:** Prose tells the story. Facts such as who, where and what unlocks what belong in the relation properties.
- Template-style placeholders are in italics ("*Question …*").
- Every piece of information should be backed by a **Source** object (see `fh-source-import`).

## 6. Relations
- Maintain **both directions** of every relation pair (see `references/data-model.md`).
- After a write, check that the reverse side is set.
- If a page has a section that mirrors a relation property (members, encounters, sources …), keep both in sync (`fh-prose-sync`).

## 7. Which skill next
| Task | Skill |
|---|---|
| How to do it in the wiki tool (links, templates, queries, icons, API) | `fh-backend-<tool>` in `backend-skills/`, loaded right after this skill |
| New or incomplete space | `fh-space-setup` |
| Change a type, template or icon | `fh-template-migrate` |
| Check pages against their template | `fh-template-check` |
| Before adding or changing a property | `fh-property-check` |
| Prose and relation properties out of sync, objects renamed | `fh-prose-sync` |
| Record a play session | `fh-session-log` |
| Write or extend the narrative chronicle, add annals entries | `fh-chronicle` |
| A page of a specific type | `fh-<type>-profile` |
| Scenario finished, unlocked or locked: refresh the flowchart | `fh-scenario-flowchart` |
| Outpost phase played (calendar, event, building operations, downtime, construction) | `fh-outpost-phase-profile` |
| Items bought, crafted, brewed, found or made available | `fh-item-profile` |
| Book pages, cards, character mats | `fh-source-import` |
| Administration page (data model, templates overview) | `fh-admin-page` |
| Fixed look of races, factions, NPCs, characters, locations, buildings for images | `fh-prompt-attributes` |
| Images: space icon, covers, gallery images, portraits | `fh-img-plan` (overview) or the matching `fh-img-*` skill in `image-skills/`; load `fh-img-basics` first |
