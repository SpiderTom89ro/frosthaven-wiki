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
- Count weeks on: a season has 10 weeks, a year 20 (summer weeks 1-10, winter weeks 11-20 of each year). "In four weeks" counts from the week in which the section was read.
- In a new campaign, create the weeks for the entries pre-printed on the calendar sheet (ask the user for them; do not take them from the game material).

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
