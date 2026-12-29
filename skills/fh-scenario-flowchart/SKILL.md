---
name: fh-scenario-flowchart
description: Refresh the scenario flowchart of a Frosthaven campaign wiki - build a share link for the storyline tracker from the wiki state, take a screenshot of the real tracker page, put both on the Scenarios page and archive the previous ones. Use once after a scenario is finished or a scenario is unlocked or locked in between, or when the user asks for it.
---

# Scenario flowchart

Load `fh-wiki-basics` first. The wiki is always the source; nothing is read back from the tracker (https://frosthaven-storyline.com/tracker/#/story).

## When
- A scenario is **won**, or a scenario is **unlocked or locked in between** (e.g. by an event). Otherwise only when the user asks.
- **Once per task**, as the last step, when ending, chest and unlocks are in the wiki.
- Not for interrupted or lost scenarios (the tracker shows them as open) and not for text corrections.

## 1. Read the state, sparingly
- Get number, status, unlocks, Needs and Locked by of all scenarios with **one query**, and Built from the Workshop page.
- Keep the state file (`state.json`, format in the script header) between runs. Open only scenario pages changed since its last update, and take from them the chest (section Chest), decisions and items found.
- **Random item:** an item drawn from the loot deck in the scenario (item page, Origin). Nothing in the wiki = none was drawn; do not ask.
- `items`: numbers of blueprints and items gained from chests and loot.
- `needs` (per scenario) and `built`: from Needs and Built, in the English words of the script header; a scenario with Locked by filled gets `"locked_by": true`.

## 2. Build the link
- Game data: `resources/js/games/fh.json` from `github.com/teamducro/gloomhaven-storyline`. It contains spoilers: never show it or quote from it, and do not store it in the plugin.
- `node scripts/tracker_link.js state.json fh.json`. The link always holds the complete state, no delta.
- If a status does not fit Needs and Built, the script says so and prints no link: correct the wiki first (`fh-scenario-profile`, "Needs and status"), then the state file.
- `--needs fh.json <numbers>` only looks up what scenarios need, without spoilers.
- Meaning of the `answer` numbers: `resources/js/lang/en/prompts.js` in the same repository. Read only the entry the script names.

## 3. Unsure? Ask once, then record it
If the script lists missing facts, or the wiki is unclear about something the tracker needs:
1. Look in the wiki first: scenario page, sections read, play session, week.
2. Still unsure: **ask the user**, all questions in one message, in words of the game world. Never guess. Mention only finished scenarios.
3. **Write the answer into the wiki** where it belongs, so it is never asked again:
   - chest opened or left behind, by whom → scenario page, section Chest
   - decision or outcome (side taken, survivors) → scenario page, Ending or Consequences
   - unlocked or locked scenarios → Unlocks / Locks, both directions
   - random item → item page (`fh-item-profile`), Origin
4. Update the state file and run the script again.

## 4. Screenshot
- Open the link in a browser that does **not** hold the user's own tracker state; the link replaces the local campaign there. Confirm "Replace" only if the stored state is from an earlier run.
- Viewport 1440 × 1080, reload `#/story`, wait until the tree is drawn, take the screenshot, reset the viewport. Crop the margin with the menu button.
- Compare it with the wiki: won, open and locked scenarios must match.

## 5. Scenarios page
Collapsible section "Flowchart":
1. current screenshot
2. link "Open the scenario tree in the tracker" with date and week
3. collapsible, smaller: "Old flowcharts"

Move the previous screenshot and link to the top of "Old flowcharts", never delete them: one row per entry, thumbnail left (about 20 % wide), date, week and link right.
