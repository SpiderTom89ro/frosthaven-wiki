---
name: fh-faction-profile
description: Create or update a Faction page in a Frosthaven campaign wiki - self-image, leaders and members, relationship to Frosthaven and how its attitude changed, including the party itself as a faction. Use when a faction appears or its stance changes.
---

# Faction page

Load `fh-wiki-basics` first.

## Properties
- **Title:** English faction name. The party itself is also a faction; its name comes from the project instructions.
- **Attitude:** allied · neutral · hostile · unclear · ourselves (the party's own faction).
- **Contains NPCs** / **Contains characters**: reverse of "Belongs to faction" on NPCs and characters. Both directions.
- **Mentioned in:** every scenario, event or building in which the faction appears or is mentioned, not only the first (reverse: Mentions). Never a source.
- **Based in:** the faction's home location(s), if known (reverse: Hosts factions on the location).
- **Supported by:** sources.
- **Depicted in:** Image objects that show it (reverse of "Depicts").
- **Gallery image:** if available.

## Sections
1. **Self-image:** how the faction sees itself and what it wants, in prose.
2. **Leaders & known members:** linked NPCs with their role.
3. **Relationship to Frosthaven:** ally, rival, enemy, trading partner, and why.
4. **Attitude over time:** a short chronological list of changes ("Week 1: … after Scenario 2"), with links.
5. **Open questions** (embedded query, last on the page, no heading): what the group wonders about the faction. Never write questions as text on the page. Create one Open question object per question and list every affected page in Concerns; its title must be understandable without the page. On a new page, set the Concerns filter to this page in both tabs and delete the template's note. Answered: tick the question and fill Answer.

For the party's own faction: self-image of the mercenary group, members are the characters, relationship to Frosthaven as hired help.

## Spoiler pitfalls
- No faction goals, leaders or betrayals the group has not learned about.

## Also update
- NPCs' "Belongs to faction", the relationship networks.
- **Prompt Attributes:** new information about the faction's colours, clothing or symbols → update its Prompt Attributes, if it has any, and check those of its named members (`fh-prompt-attributes`, Lifecycle step 2).
