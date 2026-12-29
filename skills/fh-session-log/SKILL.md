---
name: fh-session-log
description: Record a Frosthaven play session in the campaign wiki - turn the user's session notes into a reviewed plan, then create the play session page and update every scenario, event, week, building, NPC, location, source, image and the narrative chronicle it touched. Use after a game night or when the user reports what happened at the table.
---

# Record a play session

Load `fh-wiki-basics` first. This skill coordinates; for each object type follow its profile skill.

The work runs in two phases: **plan** (steps 0–3, nothing is written to the wiki) and **implement** (steps 4–6, only after the user says "go ahead"). If the user only asks for a plan, stop after step 3.

## 0. Intake
- Notes arrive as a file or pasted text. Read them completely.
- Separate **late additions** for earlier sessions (e.g. masteries, purchases in an earlier outpost phase) from what happened this session, and list them separately in the plan.
- Note the obvious gaps (session number, scenario name, outcome, road event of a newly started scenario that was not linked directly from the previous one). Do not ask yet; most gaps are answered by step 1.

## 1. Read the current state
Read from the wiki before planning; never plan from memory:
- The previous play session (its "Next time" section) and the next free session number.
- The current week (status, values), its Outpost Phase object and the running scenario (status, current point, sections already read).
- The upcoming weeks with their calendar entries, so no entry is added twice.
- The characters with their **current names**, classes and players. Notes often use player or class names; map them to the character objects.
- Every NPC, faction, location and race the notes or the scenario page mention, including their status and existing images.
- Existing Source objects, so no section is imported twice.

## 2. Evaluate the sections read
- Get every section the notes list (`fh-source-import`) and read **only** those sections. Where a section has conditional text ("read if …"), use only the branch that applies to the group.
- From them, collect:
  - **Unlocks:** scenarios, buildings, events and **classes**. A class unlock is often printed only as a symbol ("Unlock <symbol> class box"): render the page, look at the symbol and compare it with the class icons from worldhaven before naming the class.
  - **New** NPCs, factions, locations and races the group meets or hears of.
  - **Values:** morale, prosperity, resources, as the section states them.
  - **Calendar entries:** search every section read, and every event or building card resolved, for calendar instructions (e.g. "add section 12.3 to the calendar in 4 weeks", "… at the start of next winter"). For each one note the section number, the target week (computed as in `fh-week-profile`, "Future weeks"), the origin (the scenario, event or building that added it) and the Source of the section that gave the instruction. Never note the content of the section added.
  - **Open questions about the world:** go through every section read, event resolved and scenario played and ask what it leaves unexplained (who, why, where from, what next). Also check every existing open question: does the new material answer or change it? Rules: `schema.md`, Open question.
- **Duplicates:** check whether a "new" figure already exists under another name, e.g. a boss name in the scenario that belongs to a known NPC. Ask the user before merging.
- Apply the spoiler check from `fh-wiki-basics` to everything.

## 3. Show the plan
Use the tables in `references/plan-template.md`. Nothing is written to the wiki in this step.
1. **What is already in the space:** a few lines on the state read in step 1 that matters for the plan.
2. **Changes:** one row per object (new or existing), numbered, with the change in short.
3. **Images:** (see `fh-img-basics/references/image-catalog.md`) one row for **every** location, race, NPC, faction, monster, scenario, building and item the session created or touched whose Gallery image is empty, also if the page existed before (e.g. a race first met tonight), plus the scenes, so that every new chronicle chapter has at least one image (Annals scene if no other scene fits). Default: **do**. Leave out only for spoiler risk or a missing tool. No description yet: ask for a likeness under Questions for you.
4. **Open questions about the world:** one row per question from step 2 with a recommendation (create · tick with answer · reword · leave out). The user picks from them; create, tick or reword only what the go-ahead approves.
5. **Questions for you:** numbered, each with the cautious default you will take if the user does not answer.
- Revise the plan as the user answers; show the whole plan again when it changed substantially.
- Implement only after the user says "go ahead". Skip the images the plan recommends leaving out, unless the user explicitly asks for them.
- The go-ahead covers all images marked "do", generated ones included; do not ask again or only offer them at the end.

## 4. Implement, in this order
1. **Files:** get the section pages, card or mat images, icons and stickers; store them in the project folder (one file per section page).
2. **Skeletons:** create every new object with name, type, key properties and template, so its id exists for links.
3. **Sources:** create the Source objects with summary, "Supports" and the embedded file (`fh-source-import`).
4. **New objects:** fill their content and relations (profile skills).
5. **Existing objects:** update content and relations (table in step 5). Write every calendar entry from step 2 into its target week (`fh-week-profile`, "Future weeks"); the week's skeleton comes from step 2 of this list, the Source mention from step 3. To merge two objects: move every reference to the object that stays, carry over real content, then move the other object and its Image and Prompt Attributes objects to the Bin (the backend's way of deleting, e.g. the Anytype Bin). Quote any text that exists only on a binned object in the report.
6. **Chronicle and annals** (`fh-chronicle`).
7. **Images** (`fh-img-plan` / the matching `fh-img-*` skill, then `fh-img-place`). Old local files go to the discarded folder. Order: reference images → scenes → locations → races and NPCs.
8. **Check:** re-read the main objects; check that every relation has both directions, that no reference points to a binned object, and that every calendar entry from step 2 is in its target week's table. Re-read the Gallery image of every row in the image table. An empty one is made now or listed in the report with the reason.

## 5. Play session page and touched objects

### Play session page
- Title "Play Session <n>" (in the wiki language), no date in the title. Session No. = n, Date, Participants (players), Contains week (week), Contains scenarios (scenarios), Reveals (events drawn).
- **Stand-ins:** If a player is absent and another player plays their character, the character still goes into the scenario's "Fought by" (and its own "Fights in"). The absent player is **not** added to Participants. Under "Course", say who played the character.
- No image.
- Sections:
  1. **Last time:** picks up "Next time" from the previous session. For the first session: the start of the campaign.
  2. **Course:** a list of scenarios and outpost phases in order, each with a short comment. Exhaustions and close calls go with the scenario they happened in. Outpost phase details (calendar, event, building) as indented sub-items.
  3. **Next time:** a short note on where it continues.
- Link every scenario, event, week, building, character and player.

### Touched objects
| What happened | Skill |
|---|---|
| Scenario started, continued or finished | `fh-scenario-profile` |
| Scenario, building or class unlocked | matching profile skill (unlocked objects get only name, number, status and what unlocked them; scenarios also Needs, which decides between unlocked and locked) |
| Event drawn and resolved | `fh-event-profile` |
| Outpost phase played | `fh-outpost-phase-profile` (incl. Contains play sessions ↔ Contains outpost phases) |
| Resources, morale | `fh-week-profile` |
| Section or card adds a calendar entry | `fh-week-profile` (create or update the target week, row in Calendar entries) |
| New week started in the outpost phase | `fh-week-profile` (set statuses), `fh-outpost-phase-profile` (new object for the new week), then `fh-chronicle` (close the previous week) |
| Building built, upgraded, damaged | `fh-building-profile` |
| Boat, sled or climbing gear built | `fh-building-profile` (Workshop: Built; unlock the scenarios that were waiting for it) |
| Section read, card or page used | `fh-source-import` |
| New or changed NPC, faction, location, race, class | matching profile skill |
| Question about the world raised or answered | Open question object: create it with Concerns, or tick it and fill Answer (`schema.md`, Open question) |
| Character progress (items, masteries, milestones) | `fh-character-profile` |
| Item bought, crafted, brewed, found, sold, used up or passed on | `fh-item-profile` (new item: Known since, Unlocked by; Carried by ↔ Equipment; given away: "given away in Week m" in both lists), plus the outpost phase's Downtime step |
| Player took part | player page: Participates in |

Maintain both directions of every relation.

### Narrative chronicle
- Continue the narrative chronicle and add the annals entries with `fh-chronicle`.

## 6. Report
- **Created:** one line per new object.
- **Updated:** grouped by object, what changed.
- **Calendar entries:** one line per entry, "Section <x> → Week <n> (origin)", and whether the week was created.
- **Moved to the Bin:** each object, with any text that existed only there quoted.
- **Images:** made, left out (with reason), and any manual steps.
- **Please check:** every gap filled by derivation, naming decisions (e.g. singular vs. plural) and fallbacks used.
- Proposals for plugin changes, as the project instructions ask.
