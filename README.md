# frosthaven-wiki

A Claude plugin for keeping a wiki-style chronicle of a **Frosthaven** board game campaign in a wiki tool. **Anytype** is supported; more wiki tools (e.g. Obsidian with Bases, Notion) can be added as backends. Claude records scenarios, events, weeks, buildings, items, NPCs, factions, locations, races, classes and characters as linked pages, writes the story as prose, and keeps everything spoiler-safe.

> **Unofficial fan project.** Frosthaven is a trademark of Cephalofair Games. This plugin is not affiliated with or endorsed by Cephalofair Games. It contains no game material: no rules text, card text, book pages or game art. It only tells Claude how to summarise what your group has played, in its own words.

## Installation
In Claude Code:

```
/plugin marketplace add SpiderTom89ro/frosthaven-wiki
/plugin install frosthaven-wiki@frosthaven-wiki
```

Updates: `/plugin marketplace update frosthaven-wiki`. Every release raises the version in `.claude-plugin/plugin.json`; see `CHANGELOG.md` for what changed.

You can also copy the folder into a project and tell Claude in your project instructions to read the skills from there.

## Requirements
- A supported wiki tool with a space for the campaign. For Anytype: the Anytype desktop app and the Anytype MCP server, connected to Claude (for example through the Claude desktop app on the same computer). Claude and Anytype must both be running while you work.
- Optional: a local project folder connected to Claude for source material (PDFs, images).

## Structure
| Folder | What it holds |
|---|---|
| `skills/` | The core, the same for every wiki tool: spoiler protection, writing style, working style, the data model as concepts, and what goes on each page. |
| `backend-skills/` | One skill per wiki tool: how to read, write, link and build templates and views there. `fh-wiki-basics` loads the backend named in your project instructions. |
| `image-skills/` | Image creation in one shared style. Placing an image in the wiki uses the backend skill. |

Both extra folders are registered in `.claude-plugin/plugin.json` (`"skills": ["./image-skills/", "./backend-skills/"]`).

## Skills
| Skill | Use it for |
|---|---|
| `fh-wiki-basics` | Core rules: pick the backend, read state first, spoiler protection, working style, writing style. Loaded before every other skill. Includes `references/data-model.md` and `references/schema.md` (concepts, no tool-specific keys). |
| `fh-space-setup` | Build the types, properties, templates, queries and pages in a new or incomplete space. |
| `fh-template-migrate` | Change a type, template or icon and bring all existing objects in line. |
| `fh-template-check` | Check existing pages against their template and fix differences after approval. |
| `fh-property-check` | Check properties across all types for redundancy and ambiguity. Run before every property change. |
| `fh-chronicle` | Write and extend the narrative chronicle: one section per week, story chapters, source lines, week summary. Also adds one annals entry per chapter, with the same title and images, for the Annals timeline and gallery. |
| `fh-prose-sync` | Keep prose sections (members, encounters, sources …) consistent with relation properties and current object names. |
| `fh-session-log` | Record a play session: turn the session notes into a plan for approval, then update everything it touched. Includes `references/plan-template.md`. |
| `fh-scenario-profile` | Scenario pages. |
| `fh-scenario-flowchart` | Refresh the scenario flowchart: tracker link and screenshot of the storyline tracker from the wiki state. Includes `scripts/tracker_link.js`. |
| `fh-event-profile` | Outpost and road event pages. |
| `fh-week-profile` | Calendar week pages. |
| `fh-outpost-phase-profile` | Outpost phase pages: the five steps of the outpost phase at the start of a week. |
| `fh-building-profile` | Outpost building pages. |
| `fh-npc-profile` | NPC pages. |
| `fh-faction-profile` | Faction pages, including the party itself. |
| `fh-location-profile` | Location pages. |
| `fh-race-profile` | Race pages. |
| `fh-class-profile` | Class pages. |
| `fh-character-profile` | Character and player pages. |
| `fh-item-profile` | Item pages: the items the group knows, since when, where from and who carries them. |
| `fh-monster-profile` | Monster pages: one per monster type the group has fought, with artwork and Prompt Attributes. |
| `fh-source-import` | Get book pages, cards and character mats and record them as Source objects. |
| `fh-admin-page` | Build or refresh the administration page: templates overview, data model (diagrams, relation matrices) and the Image generation page. |
| `fh-prompt-attributes` | Prompt Attributes: the fixed English look of races, factions, NPCs, characters, locations and buildings, copied word for word into every image prompt so they look the same in all images. |

## Backend skills (`backend-skills/`)
| Skill | Use it for |
|---|---|
| `fh-backend-anytype` | Anytype: connection, concept mapping, link and mention syntax, steps for setup, template changes, checks, the administration page and images. Includes `references/anytype-api.md` (known API behaviour) and `references/schema-mapping.md` (keys and layouts). |
| `fh-backend-notion`, `fh-backend-obsidian`, `fh-backend-capacities` | Planned. Placeholder folders with a README only, no skill yet. |

A new wiki tool gets its own `fh-backend-<tool>` skill with the same sections; the core skills stay unchanged.

## Image skills (`image-skills/`)
Image creation lives in its own folder. The look of every image is defined in one place: `image-skills/fh-img-basics/references/style-guide.md`.

| Skill | Use it for |
|---|---|
| `fh-img-basics` | Core rules for images: kinds and sizes, prompt building from the style guide, post-processing to the exact size, files, spoiler and consent rules. Loaded before every other image skill. Includes `references/style-guide.md`, `references/image-catalog.md` and `references/cover-prompts.md`. |
| `fh-img-plan` | Overview of all missing images, approval, batch run. Runs after `fh-space-setup` and whenever images are wanted. |
| `fh-img-place` | Upload a finished image and put it in the right place, or on the manual task list (covers, space icon). |
| `fh-img-space-icon` | Space icon, 1024×1024. |
| `fh-img-cover` | Covers of overview pages, queries and collections, 2400×480 (5:1). Set by the user in the app. |
| `fh-img-gallery-scenario` | Scenario Gallery image: the scenario sticker centred on a flat #EAEAEA background, 1600×900. |
| `fh-img-gallery-building` | Building Gallery image: the building art from the card centred on a flat #EAEAEA background, 1600×900. |
| `fh-img-gallery-item` | Item Gallery image: the item art cut out of the card against a blank parchment template, centred on a flat #EAEAEA background, 1600×900. Includes `scripts/`. |
| `fh-img-gallery-location` | Location Gallery image, generated, no people in focus, 1600×900. |
| `fh-img-gallery-faction` | Faction Gallery image, generated, several members, 1600×900. |
| `fh-img-gallery-race` | Race Gallery image, generated, two people, 1600×900. |
| `fh-img-gallery-class` | Class Gallery image cropped from the character mat, 1600×900. |
| `fh-img-gallery-character` | Character Gallery image: character and player together, 1600×900. |
| `fh-img-gallery-npc` | NPC Gallery image, generated, one person, 1600×900. |
| `fh-img-scenario-scene` | Scenario scene: all characters at one moment of a played scenario, top image of the scenario page, 1600×900. |
| `fh-img-reference` | Generated reference images of a Prompt Attributes object, one view each, captioned in its chapter. Includes `scripts/split_sheet.py`. |
| `fh-img-portrait-class-icon` | Class icon as portrait of the class and its characters, 1024×1024. |

Image generation needs an image generation tool (and, for some kinds, an image editing tool) connected to Claude. Without one, only the download-based images work.

## Your own project instructions
The plugin contains only general rules. Put everything about your group into your Claude project instructions, for example:

```
Use the plugin frosthaven-wiki. Load fh-wiki-basics before any write.
- Backend: Anytype
- Anytype space: "<space name>"
- Wiki language: <language>; game names stay English
- Players and characters: <player> – <class> – "<character object name>", …
- Our party as a faction: "<faction name>"
- Home page: "<title>"
- Local project folder: <path> with subfolders Sources/, Icons/, Images/
- How Claude can get files onto my computer: <route>
- Folder for generated images: <path>
```

Project instructions override the plugin defaults where they differ.

## Source material
Game material and downloaded images come from the public repository [any2cards/worldhaven](https://github.com/any2cards/worldhaven). The skills only ever use material the group has already played or read.

## Contributing
Issues and pull requests are welcome, especially new backends (`backend-skills/fh-backend-<tool>/`). Keep the core skills tool-neutral and put anything tool-specific into the backend skill.

For maintainers: everyday commits use `/commit` from Anthropic's plugin [commit-commands](https://github.com/anthropics/claude-plugins-official). Releases use the repository skill `.claude/skills/fh-plugin-release/` (checks version and CHANGELOG, then commit, tag and push). It is not part of the installed plugin.

## License
[MIT](LICENSE). Game names and terms belong to their owners (see the note at the top).
