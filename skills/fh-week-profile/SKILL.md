---
name: fh-week-profile
description: Create or update a Week page (campaign calendar) in a Frosthaven campaign wiki - status, link to the week's outpost phase, resources and values, and the scenarios of the week. Use when a new week starts.
---

# Week page

Load `fh-wiki-basics` first.

## Properties
- **Title:** "Week <n>" (in the wiki language). Week 0 holds the campaign start and the starting buildings.
- **Week No.**, **Season** (prologue · summer · winter), **Week status** (current = the running week · done = the next week has started; when a new week starts, set the previous week to done and the new one to current, then let `fh-chronicle` close the previous week) and **Year**.
- Links, all kept in both directions: Happens in (scenarios, events, buildings, outpost phase; reverse on the week: Includes scenarios, Includes events, Includes buildings, Includes outpost phase), Contains week (play sessions; reverse on the week: Contains play sessions).
- Includes sections: the Source objects of the sections read that week (one-sided).

## Sections
1. **Outpost phase:** a mention of the week's Outpost Phase object. Its five steps live there (`fh-outpost-phase-profile`). Week 0 has no outpost phase; say so in one line.
2. **Resources & values:** morale, prosperity, defense, gold, resources, as far as the user reported them. State changes ("morale +1 → 6").
3. **Scenarios this week:** links to the scenarios played, with the outcome.

## Spoiler pitfalls
- Do not list calendar entries (future sections) the group has not reached.

## Also update
- The events, buildings, scenarios and outpost phase of the week (`Happens in`), and the sources of sections read (`Includes sections`).
- The narrative chronicle: one collapsible H2 per week.
