---
name: fh-prose-sync
description: Keep the prose of Frosthaven campaign wiki pages consistent with their relation properties - sections that list members, encounters, inhabitants, sources or scenarios must match the matching properties, link texts must match current object names, and links must not be dead. Use after creating or changing a page, after relation changes or renames, or on request.
---

# Sync prose sections with relation properties

Load `fh-wiki-basics` and the backend skill first. How to write links and relation values in the wiki tool: the backend skill (Anytype: `fh-backend-anytype`, sections 2, 3 and 6).

## When
- After a page was created or changed.
- After relation properties were changed or objects were renamed.
- On request, for one type or the whole space.

## Section ↔ property pairs
Use the section and property names that exist in the space. Concepts:

| Type | Section | Property |
|---|---|---|
| Faction | Leaders & known members | Contains NPCs, Contains characters |
| NPC | Encounters | Mentioned in |
| Location | Who is here | Hosts NPCs, Hosts factions |
| Location | Located in / Contains locations | Located in, Contains locations |
| Scenario | Sections read | Supported by (section sources) |
| Class, Race | Sources | Supported by |
| Building | Sources | Supported by |
| Week | Scenarios this week | Includes scenarios |
| Player | Played characters | Plays |

When a template gets a new section that mirrors a property, add the pair here.

## 1. Compare each page
- Every object in the property appears in the section, and every object linked in the section is in the property.
- Link texts match the current object names (e.g. after a rename).
- No dead links (deleted or archived objects).

## 2. Report
- One table: Page · Finding (missing in text / missing in property / outdated link text / dead link) · Proposal.
- Change nothing in this step.

## 3. Fix (only after the user approves)
- Add missing entries in the section's format (e.g. "Name – role", "<scenario>: what happened"), using only information that already exists. Mark anything you derived so the user can check it.
- If no description is known, add the link alone. Invent nothing.
- Update outdated link texts to the current object name.
- Add missing property values together with their reverse direction, keeping existing values.
- Rewrite whole blocks with the links in them (backend skill).
- Remove dead links only after quoting the surrounding text in the report.
- Re-read each page afterwards and check it.
