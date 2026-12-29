---
name: fh-location-profile
description: Create or update a Location page in a Frosthaven campaign wiki - place hierarchy (located in / contains), map coordinate, description, events, inhabitants and dangers. Use when the group visits or hears of a place.
---

# Location page

Load `fh-wiki-basics` first.

## Properties
- **Title:** English place name.
- **Located in** ↔ **Contains locations**: the place hierarchy (e.g. a cave in a region). Both directions.
- **Mentioned in:** every scenario, event or building in which the location appears or is mentioned, not only the first (reverse: Mentions). Never a source. Every scenario in Setting of is listed here as well.
- **Map coordinate:** from the world map, if known.
- **Region:** The Northern Coast (default) or The Southern Part. A location inside another takes the region of its parent. It chooses the weather on generated images (`style-guide.md`, section 3).
- Reverse links: **Setting of** (scenarios; reverse of Takes place in), **Hosts NPCs** (reverse of Stays in), **Hosts factions** (reverse of Based in), **Home of** (races; reverse of Comes from).
- **Supported by:** sources.
- **Depicted in:** Image objects that show it (reverse of "Depicts").
- **Gallery image:** location sticker or artwork if available (see `fh-img-gallery-location`).

## Sections
1. **Description:** what the place is like, in prose.
2. **What happened here:** the party's history at this place, with links to scenarios and events.
3. **Who is here:** linked NPCs and factions.
4. **Dangers & features:** monsters, hazards, special rules in story terms.
5. **Located in** and 6. **Contains locations:** link lists matching the properties.
7. **Open questions** (embedded query, last on the page, no heading): what the group wonders about the place. Never write questions as text on the page. Create one Open question object per question and list every affected page in Concerns; its title must be understandable without the page. On a new page, set the Concerns filter to this page in both tabs and delete the template's note. Answered: tick the question and fill Answer.

## Spoiler pitfalls
- Create a location only once the group has visited it or the game has named it to them.
- No map stickers or regions that are not yet placed on the group's map.
- Broad world regions only with general lore, and only if the user asks.

## Also update
- The parent and child locations, scenarios taking place here, the Locations page. New location: set Region.
- **Prompt Attributes:** new information about how the location looks → update its Prompt Attributes, if it has any (`fh-prompt-attributes`, Lifecycle step 2).
