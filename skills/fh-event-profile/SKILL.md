---
name: fh-event-profile
description: Create or update an Event page (outpost, road or boat event card) in a Frosthaven campaign wiki - event number, the situation, the option the group chose and its outcome. Use when the group resolves an event card.
---

# Event page

Load `fh-wiki-basics` first.

## Properties
- **Title:** the event's English name if it has one, otherwise its card number, e.g. "SO-05".
- **Event No.:** text, e.g. SO-05 (Summer Outpost 05).
- **Event kind:** Summer Outpost · Summer Road · Winter Outpost · Winter Road · Boat.
- **Chosen option:** A · B.
- **Happens in:** week.
- **Mentions:** every NPC, faction, location and race the group meets or hears of in it, not only the first time (reverse: Mentioned in).
- **Revealed on:** the play session it was drawn (reverse: Reveals).
- Causal relations, both directions: Unlocked by / Unlocks (scenarios, events, buildings, classes).
- **Supported by:** the Source for the event card (front, and back only for the chosen option).
- **Depicted in:** Image objects that show it (reverse of "Depicts").

## Sections
1. **Situation:** what the card describes, in your own words.
2. **Our decision:** which option (A/B) the group chose and why, if known.
3. **Outcome:** what happened, with resources and morale changes, and links to anything it triggered.

## Spoiler pitfalls
- Describe **only the chosen option's outcome**. The other option's outcome stays unwritten, even if it is visible on the card back.
- Do not create objects for unread sections the event points to.

## Also update
- Outpost event: the Outpost Phase object of the week (section 2. Outpost event). Road or boat event: the scenario the group was travelling to (section Road event).
- The week (resources and values).
- Anything triggered (sections as Sources, buildings, NPCs).
- Open questions this raises or answers: propose them to the user, create or tick them only after their OK (`schema.md`, Open question).
