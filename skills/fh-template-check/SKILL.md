---
name: fh-template-check
description: Check that the existing pages of a type in a Frosthaven campaign wiki match their default template - sections, order, block types, leftover placeholders and icons - report the differences and fix them after approval. Use on request, after a template change, or as part of a full consistency check.
---

# Check pages against their template

Load `fh-wiki-basics` and the backend skill first. How to read types, templates and pages in the wiki tool: the backend skill (Anytype: `fh-backend-anytype`, section 6).

## When
- On request, for one type or for all types.
- After a template was changed (to find pages that were not migrated).
- As part of a full consistency check together with `fh-property-check` and `fh-prose-sync`.

## 1. Read
- Read the type and its default template (outline with block types, icon).
- Read every object of the type (outline with block types, icon). Make sure you find all of them (backend skill).

## 2. Compare each page with the template
- **Missing sections:** a template heading that the page does not have.
- **Extra sections:** a heading on the page that the template does not have.
- **Order:** sections in a different order than in the template.
- **Block type:** a section filled with a different block type than the template uses (e.g. text instead of a list, list instead of checkboxes, callout instead of heading).
- **Leftover placeholders:** italic template text that is still on the page although the section has real content, or a section that still holds only the placeholder (report, do not count as an error).
- **Icon:** a type emoji other than the template's. Pages with an image icon (class symbol, portrait) are always fine.

## 3. Report
- Show one table: Page · Difference · Proposal.
- Change nothing in this step.

## 4. Fix (only after the user approves)
- Insert missing sections with the template placeholder.
- Reorder sections; rename headings to the template's wording.
- Move real text into the matching section. Never delete real text. Only pure placeholders may be removed.
- Text that fits no section: leave it in place and quote it word for word in the report.
- Re-read each page after the change and check it.

## Scope
- Redundant or ambiguous properties are checked by `fh-property-check`.
- Whether prose and relation properties say the same thing is checked by the prose/property sync skill.
- If the template itself has to change, use `fh-template-migrate`.
