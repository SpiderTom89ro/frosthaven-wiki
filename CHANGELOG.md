# Changelog

All notable changes to this plugin. Versions follow [Semantic Versioning](https://semver.org/). Raise the version in `.claude-plugin/plugin.json` with every release, otherwise installed copies do not update.

## [Unreleased]
### Added
- New type **Outpost Phase** (🏘️) with the profile skill `fh-outpost-phase-profile`: the five steps of a week's outpost phase move from the week page into their own object, listed in a query widget below Scenarios. New relation pairs Happens in ↔ Includes outpost phase and Contains play sessions ↔ Contains outpost phases; schema, data model and Anytype keys updated.
- Cover motif "Outpost phases" in `cover-prompts.md`.
- `anytype-api.md`: `create-widget` can place a widget with `after` / `before`; overviews without their own text are query widgets.
### Changed
- `fh-week-profile`, `fh-session-log`, `fh-event-profile`, `fh-wiki-basics`: route outpost phase content to `fh-outpost-phase-profile`; the week template keeps only a mention of its outpost phase.
- Repository skill `.claude/skills/fh-plugin-release/` for maintainers: checks version and CHANGELOG, then commits, tags and pushes a release. Not shipped with the plugin.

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
