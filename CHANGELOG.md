# Changelog

All notable changes to this plugin. Versions follow [Semantic Versioning](https://semver.org/). Raise the version in `.claude-plugin/plugin.json` with every release, otherwise installed copies do not update.

## [Unreleased]
### Added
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
