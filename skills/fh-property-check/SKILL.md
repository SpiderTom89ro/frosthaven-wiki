---
name: fh-property-check
description: Check the properties of a Frosthaven campaign wiki for redundancy and ambiguity across all types - same meaning under two properties, values derivable from another property, duplicates of template sections, duplicate reverse links, unused properties, and one property with two meanings. Run before every property change, especially before adding a property.
---

# Check properties for redundancy and ambiguity

Load `fh-wiki-basics` and the backend skill first. How to list and change properties in the wiki tool: the backend skill (Anytype: `fh-backend-anytype`, sections 5 and 6).

This check looks only at the space itself. It does not compare the space with the plugin's data model.

## When
- **Always before** a property is created, renamed, added to a type or given a new meaning. Run it before the change, not after.
- On request, for the whole space.

## 1. Read the current state
- List all properties of the space: name, key, format.
- For each property: which types use it, and for relation properties which types its values point to.
- For text properties: read a few values to understand what they hold.
- Read the default templates' section headings.

## 2. Before adding a property
- Is there already a property with the same meaning? Then reuse it (add it to the type) instead of creating a new one.
  Example: a building's construction week uses "Happens in", not a new "Built in".
- Is the intended reverse link already covered by an existing property? Reuse it.
- Would the new property duplicate a template section or be derivable from another property? Then do not create it.

## 3. Look for redundancy
- **Same meaning, different property:** two properties that record the same fact.
  Example: "Result" (won/open) next to "Status" (won/running/locked).
- **Derivable:** a value that follows from another property.
  Example: a text "Region" next to the relation "Located in".
- **Duplicate of a template section:** a text property that repeats what a section holds.
  Example: a text property "Outcome" next to the section "Outcome".
- **Duplicate reverse link:** two properties that both serve as the reverse of the same forward link.
- **Unused:** a property that no type uses any more.

## 4. Look for ambiguity
- **One property, two meanings:** the same property used on different types for different relations.
  Example: "Plays" used for player → character and for play session → scenario.
- Check the target types of the values: if one property points to unrelated target types depending on the source type, report it.
- A shared property is fine when it means the same on every type (e.g. "Supported by", "Depicted in").

## 5. Report
- One table: Property · Problem (redundant to … / two meanings) · Reason · Proposal (reuse / merge / split / delete).
- Change nothing in this step.

## 6. Apply (only after the user approves)
- Merge: copy all values into the remaining property, then remove the other one from the types, then delete it.
- Split: create a new property for one meaning, copy the values of the affected type, remove the old property from that type.
- Before deleting, quote every value that would be lost in the report.
- Things the wiki tool's API cannot do (backend skill; in Anytype e.g. renaming or deleting select options) go into the report as tasks for the user in the app.
- Re-read the affected types and objects afterwards and check them.
