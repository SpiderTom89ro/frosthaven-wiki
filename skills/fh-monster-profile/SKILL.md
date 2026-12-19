---
name: fh-monster-profile
description: Create or update a Monster page in a Frosthaven campaign wiki - one page per monster type the group has fought, with its artwork as top and gallery image, race and faction, encounters and Prompt Attributes. Use when a scenario brings a monster type the group has not met before, or when a monster's look or role changes.
---

# Monster page

Load `fh-wiki-basics` first; for its images also `fh-img-basics`.

A **Monster** is a monster type from the monster deck (Hound, City Guard, Algox Archer …), not a single figure. Named persons the group meets are NPCs, also when they fight as a boss.

## When to create
- **At the first encounter:** when a played scenario lists the monster type (scenario book, or the scenario data the project names as source). Not in advance, and not for monsters of unplayed scenarios (spoiler rules).
- One page per monster type. Look for an existing page first.

## Properties
- **Title:** the English monster name from the game.
- **Belongs to race** / **Belongs to faction** (header): if the monster clearly belongs to one (Algox monsters → Algox and their clan; City Guard → the city guard faction). Leave empty if unknown.
- **Mentioned in:** every scenario (and event or building) in which it appears (reverse: Mentions).
- **Supported by:** the sources (scenario book page, monster data).
- **Depicted in:** its Image objects (reverse of Depicts).
- **Gallery image:** the monster artwork (hidden property).
- **Has prompt attributes** ↔ its Prompt Attributes.
- **Icon:** the type emoji.

## Sections
0. **Image** at the top: the monster artwork.
1. **At a glance** (paragraph, bold lead-in): one sentence, what it is and how it fights.
2. **Appearance** (text): how it looks, from the artwork.
3. **Encounters** (bullet list): one line per scenario with a mention, what happened.
4. **Sources** (bullet list): mentions of the sources.

## Images
- The **monster artwork** (official art, downloaded unchanged into the monster download folder) gets one Image object "Image – <monster>": Image type Monster artwork, AI generated unchecked, Depicts the monster, Used in the monster (Top image and Gallery image).
- **Prompt Attributes** (type Monster) are created together with the page, from the artwork (`fh-prompt-attributes`); its reference images are generated (`fh-img-reference`), without weapons in the hands.

## Overview
- No sidebar widget and no own query for monsters unless the user asks; monsters are found via the scenarios.

## Check
- Re-read the page: both directions of Mentioned in, Depicted in and Has prompt attributes set; the artwork at the top and in Gallery image; every encounter listed.
