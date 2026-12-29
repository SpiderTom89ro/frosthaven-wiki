---
name: fh-building-profile
description: Create or update a Building page (outpost building) in a Frosthaven campaign wiki - building number, status, level, effect, upgrade history by week, damage and the people and stories tied to it. Use when a building is built, upgraded, damaged, repaired or wrecked.
---

# Building page

Load `fh-wiki-basics` first.

## Properties
- **Title:** English building name, e.g. "Hunting Lodge".
- **Building No.:** number from the building card.
- **Building status** (unlocked · built · damaged · wrecked) and **Level**.
- **Built** (Workshop only): what the group has built there: boat · sled · climbing gear. Empty on every other building.
- **Happens in:** the week it was built (starting buildings → Week 0).
- Causal relations, both directions: Unlocked by / Unlocks (scenarios, events, buildings, classes).
- **Mentions:** every NPC, faction, location and race the group meets or hears of in it, not only the first time (reverse: Mentioned in).
- **Supported by:** the building card and any sections read when building it.
- **Depicted in:** Image objects that show it (reverse of "Depicts").
- **Gallery image:** the building card artwork if available.
- **Top of the page:** the full building card of the current level (the file of its card Source), not the cut-out art.

## Sections
1. **What it does:** what the building means for the outpost and its people, told in narrative style. No game-mechanics terms (no Downtime, Building Operations, levels, prosperity, item numbers, resource costs). Base it on the card of the level built, but tell it as a story.
2. **Upgrade history:** a list "Week <n>: built / upgraded to level x", each week linked. Image skills read it to know the level of week N (`fh-img-basics/references/consistency.md`, section 3).
3. **Damage & repairs:** attacks, damage, repairs, with weeks.
4. **People & stories:** NPCs tied to the building and story moments, with links.
5. **Sources:** the building card plus sections read when building, each as a mention; must match Supported by.

## Spoiler pitfalls
- Describe only levels the group has built. No effects of higher levels.
- Sections read when building (e.g. a new NPC appearing) go in as Sources; do not read neighbouring sections.

## Also update
- **Boat, sled or climbing gear built in the Workshop:** add it to **Built** and to the upgrade history with the week. Then go through every **locked** scenario with **Needs** filled and **Locked by** empty: if everything it needs is now built, set it to **unlocked** (`fh-scenario-profile`, "Needs and status"). Refresh the flowchart once at the end of the task and name the scenarios that became playable in the report.
- The week's construction step.
- Unlocked classes (`fh-class-profile`, status "Unlocked") and mentioned NPCs ("Mentioned in").
- **Items:** when a building that makes items (e.g. Craftsman, Alchemist) is built or upgraded, add the items it makes available as Item objects (`fh-item-profile`): Unlocked by → the building, Known since → the week.
- **Prompt Attributes:** after construction or an upgrade, update the building's Prompt Attributes from the card of the new level (`fh-img-gallery-building`, section 4; `fh-prompt-attributes`): the old paragraph and Short version go word for word into a History line ("until Week n: level x"), **Valid from** → the week of the upgrade, and new reference images of the new level (`fh-img-reference`); the old ones move to the discarded folder, their Image objects stay with a note in Origin.
