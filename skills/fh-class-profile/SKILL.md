---
name: fh-class-profile
description: Create or update a Class page in a Frosthaven campaign wiki - class status, race, class symbol as icon, Gallery image, narrative traits text from the character mat and sources. Use for starting classes and whenever a class is unlocked.
---

# Class page

Load `fh-wiki-basics` first.

## Properties
Under the title, in this order:
1. **Class status:** Starting class · Unlocked · Locked. Whether it is played follows from the characters; retirement is recorded on the character.
2. **Belongs to race** (reverse: Contains classes on the race).
3. **Contains characters:** reverse of the character's "Belongs to class".
4. **Played by:** players.

Further: **Unlocked by** (scenarios, events, buildings, classes), **Unlocks** (scenarios, events, buildings, classes), Class symbol (file), **Supported by** (sources), **Gallery image** (hidden).

- **Icon:** the class symbol as an image (never overwrite it with an emoji).
- Class symbols and mats come from worldhaven (see `fh-source-import`, `fh-img-gallery-class`, `fh-img-portrait-class-icon`).

## Content
1. Gallery image at the very top.
2. **## Traits:** two paragraphs of narrative flavour text, like a story, based on the class notes on the front of the character mat.
   - No game terms: no hex, token, round, initiative, focus, summon as a term.
   - Hand size becomes stamina, hit points become toughness in battle.
   - Describe summons narratively.
   - Work the mat's class traits (e.g. Armored, Agile, Arcane, Outcast) in as character traits.
3. **## Sources:** links to the character mat Sources (front; the back belongs to the race).

## Spoiler pitfalls
- **Never create sealed classes.** Only starting classes and classes the group has unlocked.
- Do not describe ability cards beyond what the mat shows.

## Also update
- The race page, the building or scenario that unlocked it, characters playing it.
