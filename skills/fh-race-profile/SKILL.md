---
name: fh-race-profile
description: Create or update a Race page in a Frosthaven campaign wiki - one background text, an embedded list of known members filtered on this race, and sources. Use when a race becomes known through a class, NPC or story.
---

# Race page

Load `fh-wiki-basics` first.

## Properties
- **Title:** English race name, e.g. Vermling, Algox, Human, Valrath, Quatryl, Aesther, Inox, Harrower.
- No properties under the title.
- **Contains NPCs** / **Contains characters** / **Contains classes**: reverse of "Belongs to race" on NPCs, characters and classes. Both directions.
- **Mentioned in:** every scenario, event or building in which the race appears or is mentioned, not only the first (reverse: Mentions). Never a source.
- **Comes from:** the race's home location(s), if known (reverse: Home of).
- **Supported by:** sources (character mat backs carry race lore).
- **Depicted in:** Image objects that show it (reverse of "Depicts").

## Content, in this order
0. **Image** at the top: the Gallery image, once it exists.
1. **## Background:** one coherent text: origin, culture, relations to other races, known classes, experiences in the campaign. Links to classes, NPCs, locations, factions. Merge all sources into one text.
2. An **empty paragraph**, then an **embedded list** of the query "Known members" (tab "NPCs + Characters", list layout), filtered on "Belongs to race" = this race. No heading above it. If the wiki tool cannot filter on "this page" (Anytype cannot), the filter is set by hand on each page and stays empty with a note in the template (backend skill).
3. **## Sources:** a list of links to the Source objects.

## Spoiler pitfalls
- Create a race only when the group knows it (a played class, a met NPC, a read text).
- Sealed classes of this race are not mentioned.

## Also update
- Characters' and NPCs' "Belongs to race"; classes' "Belongs to race".
- **Prompt Attributes:** new information about the race's look → update its Prompt Attributes, if it has any, and check those of its NPCs (`fh-prompt-attributes`, Lifecycle step 2).
