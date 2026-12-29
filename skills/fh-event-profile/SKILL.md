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
- **Drawn at:** the outpost phase (outpost event) or the scenario the group was travelling to (road or boat event); reverse: Includes events.
- **Happens in:** week.
- **Mentions:** every NPC, faction, location and race the group meets or hears of in it, not only the first time (reverse: Mentioned in).
- **Revealed on:** the play session it was drawn (reverse: Reveals).
- Causal relations, both directions: Unlocked by / Unlocks (scenarios, events, buildings, classes).
- **Supported by:** the Source for the event card (front and censored back).
- **Depicted in:** Image objects that show it (reverse of "Depicts").
- **Top of the page:** one row with two columns: left the card front, right the censored card back (the same two files as on the card's Source).

## Sections
1. **Situation:** what the card describes, in your own words.
2. **Our decision:** which option (A/B) the group chose and why, if known.
3. **Outcome:** what happened, with resources and morale changes, and links to anything it triggered.
4. **Context:** one sentence with plain links to where and when it was drawn: "Drawn in Outpost phase 2, in Week 2." or "Drawn on the way to Scenario 13 – Frozen Fjord, in Week 3."
5. **Sources:** a mention of the event card's Source.

## Censored card back
Show the whole card, never a cropped one, with everything the group did not read covered by ink:
- **Option not chosen:** one large ink area; only its letter ("B.") stays visible. Make the area the same size on every card, so it does not give away the length of the text.
- **Chosen option:** the condition (e.g. "LOSE 10 COLLECTIVE GOLD:"), the word "OTHERWISE:" and the branch that happened stay readable; the other branch is inked over. Without such a split nothing is hidden here.
- Hidden text is removed from the image, never blurred or only made transparent.

How: `scripts/censor_event_back.py` (needs `Pillow`, `numpy`, `scipy`).
1. Original: worldhaven `images/events/frosthaven/<outpost|road|boat>/fh-<soe|woe|sre|wre|be>-<NN>-b.png` (429×600; front `-f.png`).
2. `--lines` lists the text lines as an aid; then pass one `--hide x0,y0,x1,y1` per area. Usual areas: option B `50,322,414,560`; option A `50,16,414,268`. A branch that starts behind its condition needs two: the rest of that line, then the lines below it.
3. Look at the result: conditions fully readable, no hidden letter visible at the edges, tear and icons of the chosen option intact.
4. Never tell the user what the hidden text says, not even in passing.

## Spoiler pitfalls
- Describe **only the chosen option's outcome**. The other option's outcome stays unwritten, even if it is visible on the card back. The same goes for the branch of the chosen option that did not happen (condition / "OTHERWISE").
- Do not create objects for unread sections the event points to.

## Also update
- Outpost event: the Outpost Phase object of the week (section 2. Outpost event). Road or boat event: the scenario the group was travelling to (section Road event).
- The week (resources and values).
- Anything triggered (sections as Sources, buildings, NPCs).
- Open questions this raises or answers: propose them to the user, create or tick them only after their OK (`schema.md`, Open question).
