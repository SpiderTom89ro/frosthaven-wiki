# Image catalog

Which image goes where. `fh-img-plan` uses this table to find missing images; `fh-img-place` uses it to place a finished one. Every generated image that shows a race, faction, NPC, character, location or building uses its **Prompt Attributes** (`fh-img-basics`, section 3). Type and property names are concepts (see `fh-wiki-basics/references/data-model.md`); use the names in the space.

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
| Race | generate (Portrait) | Sources, character mat backs, general appearance descriptions from the internet | two people, always a man and a woman (woman about half a head shorter, no exaggerated gender features); heads and upper bodies | `fh-img-gallery-race` |
| Class | download the character mat (front), crop | worldhaven character mats | crop so that head and upper body show; only starting or unlocked classes | `fh-img-gallery-class` |
| Character | new scene painted from the character art and a photo of the player | worldhaven character mat (front); player photo from the space or from the user | the character and the player, arms around each other's shoulders, laughing into the camera, sunny winter setting; heads and upper bodies; photo only with the player's consent | `fh-img-gallery-character` |
| NPC | generate (Portrait) | descriptions from the Sources and the internet | one person; head and upper body | `fh-img-gallery-npc` |
| Item | download the item card, cut out the item art against a blank parchment template, centre it on a flat #EAEAEA background | worldhaven (item cards, front) | only items the group knows; Gallery image property and Image object (Item illustration); the first block of the page shows the full card | `fh-img-gallery-item` |

Play sessions, weeks, events and sources get no Gallery image.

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
