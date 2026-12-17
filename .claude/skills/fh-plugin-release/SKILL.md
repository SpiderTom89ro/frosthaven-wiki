---
name: fh-plugin-release
description: Release a new version of the frosthaven-wiki plugin from its git repository - check that the version in plugin.json was raised and the CHANGELOG has an entry for it, then commit "chore(release) <version>", tag v<version> and push. Developer tool for this repository only; not part of the installed plugin. Use when the user says "release", "neue Version", "Version x.y.z veröffentlichen" or similar.
---

# Release the plugin

Developer tool for the maintainer of this repository. It lives in `.claude/skills/` so that it is **not** shipped with the plugin: installed copies only load `skills/`, `image-skills/` and `backend-skills/`.

Run every command from the repository root (the folder that holds `.claude-plugin/`).

## Ordinary commits
For everyday commits use `/commit` from Anthropic's plugin **commit-commands** (`/plugin install commit-commands@claude-plugins-official`). This skill only handles the release itself.

## 1. Check the state
1. `git status`: the working tree must be clean except for the release changes (plugin.json, CHANGELOG.md). Other open changes: commit them first with `/commit`, or stop and ask.
2. `git fetch origin` and compare: the local `main` must not be behind `origin/main`. If it is, stop and ask.
3. Read the new version `<version>` from `.claude-plugin/plugin.json` (`"version"`).
4. Read the last release tag: `git describe --tags --abbrev=0` (none yet: the first release is the version itself).

## 2. Checks (stop on any failure and tell the user what is missing)
| Check | How |
|---|---|
| Version raised | `<version>` is higher than the last tag (Semantic Versioning: fix → patch, new skill or feature → minor, breaking change in data model or schema → major). |
| Tag free | `git tag -l v<version>` is empty, also on the remote (`git ls-remote --tags origin v<version>`). |
| CHANGELOG entry | `CHANGELOG.md` has a heading `## [<version>] – <YYYY-MM-DD>` with at least one line below it. A section `## [Unreleased]` is renamed to this heading, with today's date. |
| JSON valid | `plugin.json` and `marketplace.json` parse. |
| No private data | No absolute paths, e-mail addresses, space IDs or player names in the diff since the last tag (`git diff <last tag> --stat`, then search). |

Do not raise the version or write the CHANGELOG yourself unless the user asked for it; propose the text and wait for a yes.

## 3. Release
```
git add .claude-plugin/plugin.json CHANGELOG.md
git commit -m "chore(release): <version>"
git tag -a v<version> -m "v<version>"
git push origin main
git push origin v<version>
```
Commit identity comes from the repository's own git config (GitHub noreply address). Never set a private e-mail address.

## 4. Report
Tell the user: version, tag, link `https://github.com/<owner>/<repo>/releases/tag/v<version>`. Installed copies update on the next `/plugin marketplace update`.

Optional: offer a GitHub release with the CHANGELOG section as text. Without the `gh` CLI the user creates it on github.com → Releases → "Draft a new release" → tag `v<version>`.
