---
name: fh-week-profile
description: Create or update a Week page (campaign calendar) in a Frosthaven campaign wiki - calendar entries, status, link to the week's outpost phase, resources and values, and the scenarios of the week. Use when a new week starts or a section adds an entry to the calendar.
---

# Week page

Load `fh-wiki-basics` first.

## Properties
- **Title:** "Week <n>" (in the wiki language). Week 0 holds the campaign start and the starting buildings.
- **Week No.**, **Season** (prologue · summer · winter), **Week status** (done = the next week has started · current = the running week · upcoming = a future week that exists only for its calendar entries; when a new week starts, set the previous week to done and the new one to current, then let `fh-chronicle` close the previous week) and **Year**.
- Links, all kept in both directions: Happens in (scenarios, events, buildings, outpost phase; reverse on the week: Includes scenarios, Includes events, Includes buildings, Includes outpost phase), Contains week (play sessions; reverse on the week: Contains play sessions).
- Includes sections: the Source objects of the sections read that week (one-sided).

## Future weeks
- Create a future week only when a calendar entry points to it, with Week status upcoming. Do not create empty future weeks.
- **Target week:** "in N weeks" = the week in which the instruction was read + N. Read during a scenario → the week of that scenario; read in an outpost phase → the week that outpost phase starts. "At the start of next summer/winter" → the first week of that season after the current week. If the wording is unclear, or the target week is the current week or already done, ask the user.
- **Season and year of week n:** year = ⌊n / 20⌋ + 1; summer if n mod 20 is less than 10, otherwise winter (a season has 10 weeks, a year 20). Example: Week 10 = winter, year 1; Week 20 = summer, year 2; Week 40 = summer, year 3.
- **Adding an entry:** read the target week first. If it does not exist, create it (title, Week No., Season, Year, Week status upcoming, template). If its table already lists the section, do not add it again. Otherwise add one row Section · Origin, and replace a "no entries" line with the table.
- **Removing an entry:** if a text removes a section from the calendar, delete its row. If an upcoming week is left with no entries, ask the user whether to move it to the Bin.
- In a new campaign, create the weeks for the entries pre-printed on the calendar sheet (origin: Campaign start). Box n of the sheet is Week n:

  | Week | Sections |
  |---|---|
  | 5 | 32.3 |
  | 10 | 183.3, 21.4 |
  | 20 | 129.3 |
  | 25 | 183.3 |
  | 30 | 183.3 |
  | 40 | 184.1 |
  | 80 | 137.2 |

  Checked against a printed sheet and the Gloomhaven Secretariat data (`data/fh/campaign.json`). If the user's sheet differs, follow the sheet and tell the user.

## Sections
1. **Calendar entries:** a table Section · Origin with every section due at the start of this week. Origin is "Campaign start" (in the wiki language) for pre-printed entries; otherwise a mention of the object that added it (scenario, event, building) and a mention of the Source of the section that said so. With no entries, write one line saying so.
2. **Outpost phase:** a mention of the week's Outpost Phase object. Its five steps live there (`fh-outpost-phase-profile`). Week 0 has no outpost phase; say so in one line.
3. **Resources & values:** morale, prosperity, defense, gold, resources, as far as the user reported them. State changes ("morale +1 → 6").
4. **Scenarios this week:** links to the scenarios played, with the outcome.

## Spoiler pitfalls
- Calendar entries hold only the section number and its origin, never the content of a section the group has not read.

## Also update
- The events, buildings, scenarios and outpost phase of the week (`Happens in`), and the sources of sections read (`Includes sections`).
- The narrative chronicle: one collapsible H2 per week.
