# Image catalog

Which image goes where. `fh-img-plan` uses this table to find missing images; `fh-img-place` uses it to place a finished one. Every generated image that shows a race, faction, NPC, character, player, monster, location, building or item uses its **Prompt Attributes** and reference images (`fh-img-basics/references/consistency.md`). Type and property names are concepts (see `fh-wiki-basics/references/data-model.md`); use the names in the space.

## Space icon
| Target | Size | How | Source | Skill | Placement |
|---|---|---|---|---|---|
| The campaign space | 1024×1024 | generate (Emblem) | – | `fh-img-space-icon` | **By the user in the app**, unless the backend skill says Claude can set it (Anytype cannot). Put it on the manual task list. |

## Covers
| Target | Size | How | Skill | Placement |
|---|---|---|---|---|
| Every overview page, query and collection listed in `cover-prompts.md` | 2400×480 | generate from the cover motif | `fh-img-cover` | **By the user in the app.** The plugin creates the file and puts it on the manual task list (object, file). **Never** add the image as a block to the page. |

How to tell whether a cover is set: backend skill (Anytype: `get-object` returns the field `cover`). A file `Cover_<name>.png` without a set cover goes on the manual task list.

## Gallery images
1600×900 each. Placement for all: file in the hidden **Gallery image** property; an **Image** object (Depicts → object, reverse Depicted in) where the type has "Depicted in"; and, for the types listed under "Images on pages" in `data-model.md`, the image as the first block of the page (buildings and items: the full card instead, see `data-model.md`).

| Type | How | Sources | Rules | Skill |
|---|---|---|---|---|
| Scenario | download the scenario sticker, centre it on a flat #EAEAEA background | worldhaven (scenario/location stickers) | only scenarios the group has unlocked | `fh-img-gallery-scenario` |
| Building | download the building card, cut out the building, centre it on a flat #EAEAEA background | worldhaven (building cards, the current level) | only buildings the group has unlocked | `fh-img-gallery-building` |
| Location | generate (Landscape) | descriptions from the Sources | no people, or only tiny figures without focus | `fh-img-gallery-location` |
| Faction | generate (Group) | descriptions from the Sources, known NPCs of the faction | several people, so it reads as a group | `fh-img-gallery-faction` |
| Race | generate (Portrait) | Sources, character mat backs, general appearance descriptions from the internet | two people, a man and a woman (woman about half a head shorter, no exaggerated gender features); creature races whose sexes are unknown: two individuals, one a little smaller; heads and upper bodies | `fh-img-gallery-race` |
| Class | download the character mat (front), crop | worldhaven character mats | crop so that head and upper body show; only starting or unlocked classes | `fh-img-gallery-class` |
| Character | new scene painted from the reference images of the character and the player | reference images of both Prompt Attributes (from the character mat and the player's photo) | the character and the player, arms around each other's shoulders, laughing into the camera, sunshine, ground by season and region; items of the week; photo only with the player's consent | `fh-img-gallery-character` |
| NPC | generate (Portrait) | descriptions from the Sources and the internet | one person; head and upper body | `fh-img-gallery-npc` |
| Monster | download the monster artwork, unchanged | worldhaven monster artwork | only monsters the group has fought; also the top block | `fh-monster-profile` |
| Item | download the item card, cut out the item art against a blank parchment template, centre it on a flat #EAEAEA background | worldhaven (item cards, front) | only items the group knows; Gallery image property and Image object (Item illustration); the first block of the page shows the full card | `fh-img-gallery-item` |

Play sessions, weeks, events and sources get no Gallery image.

## Scenes
| Target | Size | How | Rules | Skill | Placement |
|---|---|---|---|---|---|
| Scenario (won or lost) | 1600×900 | generate (Action) from the Prompt Attributes and reference images of all characters who fought, monsters and NPCs of the moment, the location | one per scenario; moment only from the Scenario Book and sections read; weather by region and season of its week | `fh-img-scenario-scene` | **top block** of the scenario page; Image object (Image type Scenario scene, Depicts scenario + characters); the Gallery image stays the sticker |
| Outpost event (resolved) | 1600×900 | generate (Action or Calm) like a scenario scene: Prompt Attributes and reference images of the NPCs and the location | the chosen option only; characters only if the user asks; weather by region and season of its week | pipeline of `fh-img-scenario-scene` | Image object (Image type Outpost event, Depicts event + NPCs); top row of the outpost phase page; two-column row in the chronicle chapter |
| Building under construction | 1600×900 | generate like a scenario scene from the Prompt Attributes of the building, the townsfolk and the outpost | the building half built, townsfolk building it; characters only if the user asks; weather by region and season of its week | pipeline of `fh-img-scenario-scene` | Image object (Image type Construction scene, Depicts building); top row of the outpost phase page; two-column row in the chronicle chapter |
| Annals entry (chapter without a scenario, event or construction scene, or a second key moment of a chapter) | 1600×900 | generate (Action or Calm) like a scenario scene: Prompt Attributes and reference images of everyone visible, the location | moment only from the chronicle chapter and the sections read; at most 3 images per chapter; weather by region and season of its week | pipeline of `fh-img-scenario-scene` | Image object (Image type Annals scene, Depicts the Annals entry + everyone visible); section Images of the Annals entry; two-column row in the chronicle chapter |

## Reference images
| Target | Size | How | Rules | Skill | Placement |
|---|---|---|---|---|---|
| Prompt Attributes (race, NPC, character, player, monster, building, item) | 2K 16:9 sheet, cut per view | generate, never artwork | views per type, flat light-grey background, no larger objects on persons and monsters, no weather | `fh-img-reference` | chapter "Reference images" of the PA (captioned); Image objects with Image type Reference image and View |

## Player photos
| Type | How | Source | Rules | Placement |
|---|---|---|---|---|
| Player | supplied by the user, never generated | the user (folder named in the project instructions) | only with the player's consent; never search the web for it | first block of the player page; Image object "Depicts" the player (reverse Depicted in) |

## Portraits (icons)
| Type | Size | How | Source | Skill | Placement |
|---|---|---|---|---|---|
| Class | 1024×1024 | download the class icon, fit to the square | worldhaven class icons | `fh-img-portrait-class-icon` | object icon of the class |
| Character | 1024×1024 | same file as its class | worldhaven class icons | `fh-img-portrait-class-icon` | object icon of the character |

## Manual task list
Things the wiki tool's API cannot do (backend skill). `fh-img-place` collects them; `fh-img-plan` reports them at the end as one table: Object · What · File · How.
- Cover: open the object in the app → add cover → upload the file.
- Space icon: space settings → icon → upload the file.
