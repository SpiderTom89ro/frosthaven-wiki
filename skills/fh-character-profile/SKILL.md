---
name: fh-character-profile
description: Create or update Character and Player pages in a Frosthaven campaign wiki - status, class, race, player, faction, personal quest, level history, equipment, milestones and retirement. Use when a character is created, levels up, gains items, completes a quest or retires, and for player pages.
---

# Character and player pages

Load `fh-wiki-basics` first.

## Character properties
Under the title, in this order:
1. **Character status:** active · retired.
2. **Belongs to class** (reverse: Contains characters on the class).
3. **Belongs to race:** derived from the class.
4. **Played by:** the player.

Normal list: **Belongs to faction** (the party's faction), **Fights in** (scenarios), Exhaustions, **Equipment** (items; reverse: Carried by), **Depicted in** (images). Hidden: Gallery image.

- **Title:** as the group names it (see project instructions), e.g. "<Player>'s <Class>" or the character's own name.
- **Icon:** the icon file of its class (`fh-img-portrait-class-icon`). **Gallery image:** the character and its player together (`fh-img-gallery-character`).

## Character sections
1. **Personal quest:** the quest in your own words, only as far as the player wants it public.
2. **Level history:** "Level n: Play Session x / Scenario y", with links.
3. **Equipment:** the character's items as mentions, with the week they were bought, crafted or found if known; must match the Equipment property (`fh-item-profile`).
4. **Milestones:** perks, achievements, memorable moments.
5. **Retirement:** when and why, and what it unlocked. Empty until retirement.

## Player pages
- Title: the player's name. Template "Profile Player". No properties under the title. Keep an existing image icon.
- Links: Plays (characters), Participates in (play sessions), Depicted in (images).
- **Photo:** the player's photo, supplied by the user, as the first block of the page and as an Image object (Depicts → player, Depicted in ← Image). Only with the player's consent; never generated, never searched on the web. Kept in the project folder.
- **Played characters:** a table Character · Class · From week · To week · Status, entries as mentions. From week = the week of the character's first scenario; To week = the week of retirement, or "–" while active. Add a row when a player starts a new character.
- **Absent from:** the embedded query "Absent from play sessions" (tab "List"), filtered on Participants does not contain this player. If the wiki tool cannot filter on "this page" (Anytype cannot), set the filter by hand on each page; in the template it stays empty with a note (backend skill).
- Keep it short; the real world is secondary.

## Spoiler pitfalls
- Personal quests are private by default. Write them only if the user says so.
- Retirement unlocks: only what has actually been opened.

## Also update
- The class (Contains characters, Played by), the party faction, the race's known members.
- Items: Carried by on each item in Equipment (`fh-item-profile`).
