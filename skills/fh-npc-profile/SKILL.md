---
name: fh-npc-profile
description: Create or update an NPC page in a Frosthaven campaign wiki - life status, faction, race, appearance, what the group knows and the relationship to the party. Use when a named character of the game world, or an unnamed one shown in an Annals or chronicle image, appears or changes.
---

# NPC page

Load `fh-wiki-basics` first.

## Properties
- **Title:** the NPC's English name as the game uses it.
- **Life status:** alive · dead · unknown.
- **Belongs to faction** and **Belongs to race**: both directions (Contains NPCs). Leave race **empty** if the group does not know it.
- **Mentioned in:** every scenario, event or building in which the NPC appears or is mentioned, not only the first (reverse: Mentions). Never a source.
- **Role:** short text, e.g. "Mayor of Frosthaven".
- **Stays in:** location(s), if known (reverse: Hosts NPCs on the location).
- **Supported by:** sources.
- **Depicted in:** Image objects that show it (reverse of "Depicts").
- **Icon:** always the type emoji. Portraits go into Gallery image, the first block of the page and Image objects, never into the icon.

## Sections
0. **At a glance** (callout below the top image, no heading): one sentence: who they are and why they matter.
1. **Appearance** (text): only how they look and come across, from what the group has seen or read. No encounters here.
2. **What we know** (bullet list): facts about them and their story so far, with links.
3. **Relationship to the group** (text): how they treat the party, deals, debts, conflicts.
4. **Encounters** (bullet list): one item per encounter: "<scenario, event or week, linked>: what happened". Matches "Mentioned in".
5. **Open questions** (embedded query, last on the page, no heading): what the group wonders about them. Never write questions as text on the page. Create one Open question object per question and list every affected page in Concerns; its title must be understandable without the page. On a new page, set the Concerns filter to this page in both tabs and delete the template's note. Answered: tick the question and fill Answer.

## Spoiler pitfalls
- Only facts from played scenarios and read sections. No later fate, no hidden allegiance.
- A figure from the story that is shown in an image of the Annals or the chronicle is an NPC, even without a name and even if its monster type has its own page. Other unnamed creatures and monster types are not NPCs.

## Also update
- The faction ("Leaders & known members"), the race's known members list, the location ("Who is here").
- Relationship networks follow from the relations; check both directions.
- **Prompt Attributes:** new information about the NPC's look (or the race or faction look changes) → update its Prompt Attributes, if it has any (`fh-prompt-attributes`, Lifecycle step 2).
