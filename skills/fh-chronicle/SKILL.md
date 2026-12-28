---
name: fh-chronicle
description: Write and extend the narrative chronicle of a Frosthaven campaign wiki - one collapsible section per week, story chapters per scenario, event or building, a source line under each chapter, a week summary callout, plus the annals entries for the timeline (the Annals query, not to be confused with the chronicle page). Use after a play session (called from fh-session-log) or when the user asks to add or revise a week.
---

# Write the chronicle

Load `fh-wiki-basics` first.

## When
- After a play session, called from `fh-session-log`.
- On request, e.g. to add a missing week or revise one.
- The current week is written while it runs; its section grows with every play session.

## 1. Read
- The chronicle page (the narrative chronicle; its title is in the space or the project instructions).
- The week concerned and everything linked to it: scenarios, events, buildings, sources (sections read), characters.
- Use only what the group has played or read.

## 2. Structure
- Gallery image at the top of the page (leave it as it is).
- One collapsible H2 per week: "Week <n> – <title>" in the wiki language. The title sums up the week in a few words.
- Under it, one H3 chapter per scenario, event or building, in the order they happened, each with its own short title.
- A scenario that runs over several play sessions stays one chapter; continue it at its end.
- A chapter shows the 1–3 images of its Annals entry (section 7), in story order: its **Scenario scene**, **Outpost event**, **Construction scene** or **Annals scene** (`fh-img-scenario-scene`, `image-catalog.md`), each in a two-column row, never full width. Write the text first and freely: **never add or stretch text to fill the layout.** Lay it out with this rule:
  - **X** = visible characters that fit beside a 16:9 image in a 50/50 row (default 1450 at full page width; the project instructions may override it).
  - Put the first k paragraphs beside the image, with k as large as possible while their characters stay ≤ 1.05·X. The remaining paragraphs and the source line run full width below.
  - Fill ratio f = characters beside / X. f ≥ 0.85 → 50/50. 0.65 ≤ f < 0.85 → image column 20–30 %. f < 0.65 → pair the chapter with a short neighbouring chapter as a **double tile** (two columns, each with heading, image, text and source line). With no short neighbour, use a 20 % image column.
  - **Two or three images:** put each beside the paragraphs it belongs to, one row per image. If the text is too short for that, put the images side by side in one row under the heading and run the text full width below.
  - Alternate the image side from chapter to chapter (right, left, …). A double tile counts as neutral.
  - Keep the layout when revising a chapter, and recompute it if the text changes.

## 3. Writing style
- Narrative prose in the wiki language, in your own words, told from the party's point of view (the party's faction name comes from the project instructions).
- No rules jargon: no hexes, cards, conditions, rounds, tokens. Exhaustions and close calls become scenes.
- Every mention of an object (character, NPC, faction, location, scenario, event, building, week) is a link to the object, always as a **plain link** without icon (syntax in the backend skill), never as a mention; this also applies to the source line and the week summary. Link the first mention per paragraph (`fh-wiki-basics`, section 5).
- Invent nothing. Leave gaps open or ask the user.
- Do not copy or translate game text; summarise.

## 4. Source line
- Below each chapter, one italic line: "↳ Annals · <Scenario n / Event <no.> / Building <name>> · Section Book <x.y>, …", with plain links to the objects and Source objects. "Annals" (in the wiki language) links to the chapter's Annals entry.

## 5. Week summary
- When a week changes from current to done, add the callout "Week summary" (in the wiki language) at the end of its section: morale, prosperity, new and locked scenarios, buildings built or upgraded, classes unlocked.
- Take the values from the week page and the relations; do not guess.
- The current week gets no summary yet.

## 6. Existing text
- **Current week:** its chapters may be written, extended and revised at any time (e.g. a scenario that continues).
- **Finished weeks (done):** leave their text unchanged unless the user explicitly asks. If you notice an error there, report it instead of fixing it.

## 7. Annals entries
The **Annals** are a query over the type Annals entry, shown as a timeline and as a gallery. They are the short, visual version of the narrative chronicle page.
- **One chronicle chapter = one Annals entry** (type `fh_annaleneintrag`), with the same title and the same 1–3 images. Several moments of one chapter share one entry. If the titles differ, the chapter title wins. One object may appear in several entries.
- **No text twice:** the long text lives only in the chronicle, the short one only in the property Annals description. Never copy text between them.
- What deserves a chapter (and so an entry): scenario played · event decided · building built, upgraded, damaged or wrecked · first meeting with a named NPC who has a role · turning point (e.g. an NPC changes sides) · death · faction first contact or change of attitude · important location first reached · character joins or retires · special milestones.
- **Name** and **Annals description** are purely narrative and in the wiki language. No game terms: not "scenario played", "unlocked", "morale", "section", "card", "won/lost". Name = a short title of what happened (e.g. "Frosthaven burns"); description = one to three sentences.
- **Annals No.:** next free number in steps of 10, in story order. Gaps are fine. Never renumber existing entries unless the user asks.
- **Happens in:** the week; also add the entry to the week's "Includes annals entries".
- **Concerns:** every object involved (scenario, event, building, NPC, faction, location, character); add the entry to each object's "In the annals". One entry may concern several objects, so not every object needs its own entry.
- **Page:** H2 Images (each image with a one-line caption, several side by side), H2 Description (a property block showing Annals description), then a grey line linking to the chronicle ("↳ Chapter in the chronicle: <title>"). Fill only the property; never type the description into the page as text.
- **Image properties:** Depicted in = the Image objects in story order (add the entry to their Depicts and Used in); Gallery image = the file of the first image.
- Take the content from the chronicle chapter you just wrote; invent nothing.

## 8. Spoilers
- The rules in `fh-wiki-basics` apply.
- From a Section Book page use only the sections that were read.
- A running scenario ends at the point the group reached.
