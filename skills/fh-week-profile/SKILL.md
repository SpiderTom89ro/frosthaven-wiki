---
name: fh-week-profile
description: Create or update a Week page (campaign calendar) in a Frosthaven campaign wiki - the outpost phase steps, resources and values, and the scenarios of the week. Use when a new week starts or an outpost phase is played.
---

# Week page

Load `fh-wiki-basics` first.

## Properties
- **Title:** "Week <n>" (in the wiki language). Week 0 holds the campaign start and the starting buildings.
- **Week No.**, **Season** (prologue · summer · winter), **Week status** (current = the running week · done = the next week has started; when a new week starts, set the previous week to done and the new one to current, then let `fh-chronicle` close the previous week) and **Year**.
- Links, all kept in both directions: Happens in (scenarios, events, buildings; reverse on the week: Includes scenarios, Includes events, Includes buildings), Contains week (play sessions; reverse on the week: Contains play sessions).
- Includes sections: the Source objects of the sections read that week (one-sided).

## Sections
1. **Outpost phase 1–5:** one subsection per step (passage of time, outpost event, building operations, downtime, construction), each in short prose with links. Leave a step empty if nothing was recorded; do not guess.
2. **Resources & values:** morale, prosperity, defense, gold, resources, as far as the user reported them. State changes ("morale +1 → 6").
3. **Scenarios this week:** links to the scenarios played, with the outcome.

## Spoiler pitfalls
- Do not list calendar entries (future sections) the group has not reached.

## Also update
- The events, buildings and scenarios of the week (`Happens in`), and the sources of sections read (`Includes sections`).
- The narrative chronicle: one collapsible H2 per week.
