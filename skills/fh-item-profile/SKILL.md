---
name: fh-item-profile
description: Create or update an Item page in a Frosthaven campaign wiki - item number, equipment slot, since when the group knows it, who carries it, where it comes from (starting supply, crafted, brewed, found, reward) and its item card as Source. Use when items become available in the supply, are bought, crafted, brewed or found, or change hands.
---

# Item page

Load `fh-wiki-basics` first.

One object per item the group knows: every item available in the supply or owned by a character. Copies of the same item are one object; who carries it is in **Carried by**.

## Properties
- **Title:** English item name from the card, e.g. "Spyglass", without the number.
- **Item No.:** number from the card (number; 001 is stored as 1).
- **Equipment slot** (select): Head · Body · Legs · One Hand · Two Hands · Small Item. Take it from `data/fh/items.json` of the public repo **`Lurkars/gloomhavensecretariat`** (field `slot`: head · body · legs · onehand · twohand · small; also `cost` and `count`), not from the card art; worldhaven has no slot data. Check: the slot symbol at the bottom centre of the card (one fist = One Hand, two fists = Two Hands).
- **Known since:** the week in which the item became available or was found (reverse on the week: New items). The starting supply → Week 0.
- **Unlocked by:** the building that makes it available (e.g. Craftsman, Alchemist), or the scenario, event or section that gave it (reverse: Unlocks).
- **Carried by:** the characters who own it (reverse on the character: Equipment).
- **Supported by:** the item card as a Source, "Item Card – <NNN> <Name>" (`fh-source-import`).
- **Gallery image:** the item art cut out of the card (`fh-img-gallery-item`).
- **Top of the page:** the full item card (the file of its card Source), not the cut-out art.
- **Icon:** the type icon 🗡️. Each item gets an Image object (Image type Item illustration) for its Gallery image.

## Sections
1. **Description:** what the item is and how it feels in the hand, told in narrative style. No game-mechanics terms (no item numbers, costs, slots, uses, modifiers, card text). Base it on the card art and name, but tell it as a story.
2. **Origin:** where the group knows the item from and since when, with the week linked: starting supply (say explicitly that it was available from the start; name the starting classes the Rule Book suggests it for), crafted at a building, brewed, found in a scenario, reward of an event or section. Link the building, scenario, event or section.
   - **Blueprint** found in a scenario chest or section: Unlocked by → the scenario; say in Origin that it can now be crafted; Carried by stays empty until someone crafts it.
3. **Carried by:** list of the characters who carry or carried it, as mentions, each with the week they got it if known, and "– given away in Week m" when they no longer have it. The property Carried by holds only the current owners. "Nobody yet" if empty.
4. **Sources:** the item card, plus sections that gave the item, each as a mention; must match Supported by.

## Starting supply
- At campaign start every new character gets starting gold and buys from the **purchasable starting supply, items 120–128** (Rule Book, "Creating a Character"; it also lists a suggested purchase per starting class). Create all nine as Item objects from Week 0: Known since → Week 0, no Unlocked by, Origin "starting supply".
- Sources: the item card **and** one shared Source for the Rule Book section ("Rule Book – Creating a Character"), which lists the suggested purchases.
- Ask the user which items each character bought at the start and set Carried by ↔ Equipment.
- Items 001–010 come with the starting Craftsman and are made there; they are not the bought starting supply.

## Spoiler pitfalls
- Only items the group can see: in the supply, owned, or explicitly given. Never list the next items a building would unlock at a higher level.
- Item cards of items found in scenarios or sections: only after the group has received them.
- The card back and unrevealed item numbers stay closed.

## Also update
- The week: New items (reverse of Known since).
- The building, scenario or event: Unlocks.
- The character: Equipment (reverse of Carried by) and its "Equipment" section (`fh-character-profile`). **Given away** (sold, used up, passed on): remove it from Equipment ↔ Carried by, keep both list lines and add "given away in Week m"; passed on to another character: add it there with "received from <character> in Week m".
- The outpost phase, when the item was bought, crafted or brewed in downtime (`fh-outpost-phase-profile`, section 4).
- Prompt Attributes: create the item's Prompt Attributes as soon as its gallery image exists, with the item's Image object as Reference image (`fh-prompt-attributes`).
