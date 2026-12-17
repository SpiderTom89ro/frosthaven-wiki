---
name: fh-template-migrate
description: Change a type, template, header properties or icon in a Frosthaven campaign wiki and bring all existing objects of that type in line without losing content. Use for any structural change to a type or its template.
---

# Change a template or type and migrate

Load `fh-wiki-basics` and the backend skill first. How each step is done in the wiki tool: the backend skill (Anytype: `fh-backend-anytype`, section 5).

## 1. Propose
- Read the type, its template and all objects of the type.
- Show the user the change as a table: before / after, for properties (header, list, hidden), sections and icon. Name every object that will be touched and any content that does not fit the new structure.
- Change only what the user named. Everything else stays.
- Implement after approval.

## 2. Type and properties
- Before adding, renaming or reassigning a property, run `fh-property-check`.
- Read the type fresh and use the backend's conflict check.
- Change the type's properties and areas as the backend skill describes. In Anytype, header changes go on the type and affect all objects at once.
- Properties leaving the header move to the normal list. Never delete a property that holds values.
- To change a property's format: create a new property, copy all values, then retire the old one after the user agrees.

## 3. Template
- Update the default template: sections, placeholders in italics, type icon.

## 4. Migrate every object
For each object of the type:
1. Read it fresh.
2. Map existing content to the new sections. Rewrite or reorder; never drop real content. Only pure placeholders may disappear.
3. Content that fits nowhere goes into the closest section, and you note it for the report.
4. Write the whole changed paragraphs, links included (link syntax and pitfalls: backend skill).
5. Re-read and check.

## 5. Icon changes
Change the icon everywhere: the type, its template, every object that still has the old emoji, and the matching query. Never touch objects with an image icon (class symbols, portraits).

## 6. Report
- What changed on the type and template.
- Which objects were migrated.
- Removed real text, quoted word for word.
- Content you could not place cleanly, dead links, one-sided relations.
