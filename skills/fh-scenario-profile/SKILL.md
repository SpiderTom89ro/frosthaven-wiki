---
name: fh-scenario-profile
description: Create or update a Scenario page in a Frosthaven campaign wiki - naming, number, status, locations, week, the story of the scenario, sections read and what it unlocks or locks. Use whenever a scenario is unlocked, played, finished or locked.
---

# Scenario page

Load `fh-wiki-basics` first.

## Properties
- **Title:** "<n> – <English name>", with the intro in brackets if relevant: "4 – Heart of Ice (Intro B)". No leading zeros.
- **Scenario No.:** number (4B → 4).
- **Status:** unlocked · running · won · lost · locked. Default after play: **won**, unless the user says otherwise.
- **Needs:** what must be built before the scenario can be played (the symbols at the top right of its Scenario Book page): boat · sled · climbing gear. It decides the status, see "Needs and status".
- **Takes place in:** the concrete location(s), never their parent locations (reverse: Setting of).
- **Mentions:** every NPC, faction, location, race and **monster type** the group meets or hears of in it, not only the first time (reverse: Mentioned in). Every location in Takes place in is listed here as well. Monster types the group fought get a Monster page (`fh-monster-profile`).
- **Happens in:** week.
- **Includes events:** the road or boat event drawn on the way there (reverse: Drawn at).
- **Fought by:** the characters who fought in it (reverse of "Fights in").
- Causal relations, both directions: Unlocked by / Unlocks (scenarios, events, buildings, classes), Locked by / Locks.
- **Supported by:** sources (Scenario Book pages, sections read).
- **Depicted in:** Image objects that show it (reverse of "Depicts").
- **Gallery image:** the scenario sticker (see `fh-img-gallery-scenario`).
- **Top of the page:** the **Scenario scene** once the scenario is won or lost (`fh-img-scenario-scene`); until then the sticker.

## Needs and status
Check this whenever a scenario is unlocked, without asking the user:
1. Look up what it needs: `node tracker_link.js --needs fh.json <number> …` (`fh-scenario-flowchart`, scripts and game data). The output names only boat, sled and climbing gear.
2. Write it into **Needs**; "nothing" stays empty. Compare it with **Built** on the Workshop page:
   - something is not built yet → Status **locked**
   - everything is built, or nothing is needed → **unlocked**
3. **"other"** is a further kind of condition. Do not look it up or name it: set Needs to "further condition" and the status to **locked**, and tell the user only that there is one. When the user says it is met, set the status to unlocked.
4. Needs stays filled after the scenario is unlocked.

A scenario locked by a decision has **Locked by** filled; that is final and has nothing to do with Needs. Building something never unlocks it.

## Sections
1. **Starting situation:** why the group goes there, in prose. Never state the scenario goal from the Scenario Book.
2. **Road event:** which event card and which option, one sentence on what happened and its effect; link the Event object ("Summer Road Event SR-12 (Option A): …"). Its details live on the event page (`fh-event-profile`). If there was none, say so and why (start of the campaign, linked directly from the previous scenario, forgotten). Not recorded: ask the user, do not guess. Not played yet: "Not played."
3. **Beginning:** the first room and what awaits.
4. **Course:** what happened behind the doors, in order.
5. **Ending:** how it ended.
6. **Highlights at the table:** memorable moments, exhaustions, close calls.
7. **Chest:** one sentence on what the treasure chest held and who opened it; if the scenario has none, say so.
8. **Consequences:** what changed in the world, with links. Facts go in the relations; the prose tells the story.
9. **Sections read:** a list of links to the Source objects of every section read in this scenario.

A scenario in progress fills only what has happened so far. Name the current point ("the group is in the first room").

## Spoiler pitfalls
- An **unlocked or locked** scenario gets only its name, number, status, Needs and what unlocked or locked it. No description from the Scenario Book.
- Use only the **read** sections and the Scenario Book page parts the group has seen. Do not read ahead on the page.
- Do not describe rooms behind unopened doors.
- **Chest contents:** find the treasure number in the scenario or section data of `Lurkars/gloomhavensecretariat` (`data/fh/sections/*.json`, field `treasures`) and look it up in `data/fh/treasures.json` (number n = entry n). Write it only for chests the group has opened.

## Also update
- The Scenarios page if it is not an automatic query. After a scenario is won, unlocked or locked: refresh the flowchart once at the end of the task (`fh-scenario-flowchart`).
- The week ("Scenarios this week"), the location ("What happened here"), mentioned NPCs, factions, locations, races and monsters ("Mentioned in").
- After the scenario is won or lost: offer the Scenario scene (`fh-img-scenario-scene`).
- Open questions this raises or answers: propose them to the user, create or tick them only after their OK (`schema.md`, Open question).
