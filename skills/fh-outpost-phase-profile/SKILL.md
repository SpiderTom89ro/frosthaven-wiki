---
name: fh-outpost-phase-profile
description: Create or update an Outpost Phase page in a Frosthaven campaign wiki - the five steps of the outpost phase at the start of a week (passage of time, outpost event, building operations, downtime, construction), linked to its week and play session. Use when the group plays an outpost phase.
---

# Outpost Phase page

Load `fh-wiki-basics` first.

One object per week, for the outpost phase at its start. Week 0 (prologue) has none. The week page only mentions this object; resources, values and the week's scenarios stay on the week (`fh-week-profile`).

## Properties
- **Title:** "Outpost phase <n>" (in the wiki language), no leading zeros.
- **Happens in:** the week (reverse: Includes outpost phase).
- **Week No.:** the week's number, so the overview can sort.
- **Contains play sessions:** the play session(s) it was played in (reverse: Contains outpost phases).
- **Includes events:** the outpost event drawn in it (reverse: Drawn at).
- **Supported by:** Sources of sections read during the phase, e.g. a construction section (reverse: Supports).

## Sections
One section per step, each in short prose with links (plain links in sentences, see `fh-wiki-basics`, section 5):
1. **Passage of time:** which week has ended and which begins ("Week <n−1> has ended, week <n> begins."), sections due from the calendar, which belong to the new week (only that something was due, never unread content).
2. **Outpost event:** which event card and which option; link the Event object. Its details live on the event page (`fh-event-profile`).
3. **Building operations:** what the buildings did.
4. **Downtime:** buying, selling, brewing, crafting, enhancing, per character. Items sold or passed on are "given away" in this week (`fh-item-profile`).
5. **Construction:** what was built, upgraded or repaired; link the buildings and the section read.

Leave a step's placeholder if nothing was recorded; do not guess.

Scenes of the phase (Outpost event, Construction scene; `image-catalog.md`, Scenes) go side by side in one row at the very top of the page, in step order, never inside a step section (`data-model.md`, Images on pages).

## Spoiler pitfalls
- Calendar entries: never write the content of a section the group has not read.
- The event's other option stays unwritten.

## Also update
- The week: Includes outpost phase, and the mention in its "Outpost phase" section.
- The play session: Contains outpost phases, and the phase as an item under "Course".
- Events (Happens in → week), buildings (Happens in → week, status) and Sources, through their own profile skills.
- Boat, sled or climbing gear built: the Workshop's Built and the scenarios waiting for it (`fh-building-profile`, Also update).
