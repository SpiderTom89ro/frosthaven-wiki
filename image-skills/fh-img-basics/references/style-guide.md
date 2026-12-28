# Style guide

**The central place for the look of every image the plugin creates.** All `fh-img-*` skills build their prompts from this file (see `fh-img-basics`, section 3). Change something here and every future image follows. Images that already exist are not changed automatically; regenerate them on request.

Prompts are written in English. Game names stay English.

## 1. Base style (in every prompt, word for word)
> A dark fantasy illustration in the gritty, textured, expressive painterly style of the official *Frosthaven* board game artwork. Official tabletop board game illustration style, expressive painterly brushstrokes, textured matte fantasy digital painting, high dynamic range, cinematic volumetric rim lighting, gritty textural details.

Optional artist reference (add as a second sentence; drop it if the model refuses or ignores artist names):
> Inspired by the work of Alexandr Elichev.

## 1a. Painting technique (in every prompt, word for word, after the base style)
> A realistic digital oil painting like cinematic film concept art; soft blended edges, visible loose brush strokes, natural realistic proportions and anatomy; desaturated, atmospheric colours with depth haze. Absolutely no line art, no ink outlines, no cel shading, no flat colour areas, no comic, cartoon or storybook look.

- Image models drift towards comic ink outlines; this sentence holds the style. The style is set **by text only**: no input image serves as a style template.
- Label every input image "for identity only; ignore its drawing style and pose".
- The label alone does not stop the model from copying the reference pose. Describe pose, turn of the body and overlap of every figure. If a figure still matches its reference, edit the result once: closer camera, new poses, same identity.

## 2. Materials, clothing, equipment
- Tactile realism: cold-weather survival gear, weathered armor, layered furs, frost-rimed metal, worn leather, hand-forged and patched equipment.
- Everything looks used: scratches, frost, snow in the folds, breath visible in the cold air.
- No modern objects, no clean or shiny fantasy armor, no glamour styling.

## 3. Light, weather, mood
- **Weather depends on season and region** (`consistency.md`, section 1). Put the row's weather into the line "Weather and light" and its negative into the negative line:

| Region | Season | Weather (prompt) | Negative (add) |
|---|---|---|---|
| The Northern Coast (default) | Winter (weeks 11–20) | Closed snow cover; only cleared paths and larger rocks are free of snow. No snowfall up to dense, large snowflakes; drifting snow, encroaching frost, atmospheric haze. | – |
| The Northern Coast | Summer (weeks 1–10) | Patchy remnants of snow with open ground: grass, mud and bare earth show through. At most light snowfall, mostly none; cold, clear air. | no closed snow cover, no blizzard |
| The Southern Part | both | No snow on the ground. Snow at most far away on a mountain range at the horizon. | no snow on the ground, no snowfall |

- Reference images have no weather (flat light-grey background, see `fh-img-reference`).
- Light sources: pale arctic sunlight, fiery torches and braziers, bioluminescent ice, glowing magical runes.
- Cinematic volumetric rim lighting; strong contrast between cold surroundings and warm light sources.
- Mood: harsh, dangerous, survival at the edge of the world, but with dignity and warmth at the fire.

## 4. Palette
> Primary tones: desaturated slate grays, cold cerulean blues, bone whites. Contrasting accents: fiery embers, glowing amber, spectral purples, blood crimson (use sparingly).

Adapt the accents to the motif (e.g. amber for an outpost at night, purple for magic), keep the cold primary tones.

## 5. Peoples and creatures
- **Races, factions, NPCs, characters, locations and buildings are described by their Prompt Attributes**, copied word for word (`fh-img-basics`, section 3; `skills/fh-prompt-attributes`). Write new Prompt Attributes from the sources below.
- Take the look of races, factions, NPCs and monsters from the wiki: the object's Sources, character mats, stickers and cards the group has seen. Do not guess the look of anything the group has not seen.
- For a race, general published descriptions of its appearance may be added (appearance only, no plot).
- If a figure's race is unknown, hide it (hood, shadow, back view) instead of choosing one.

## 6. Negative line (in every prompt)
> No text, no lettering, no numbers, no logos, no watermark, no signature, no frame or border, no UI elements, no modern objects.

## 7. Prompt frame
Fill the angle brackets from the motif; keep the order.
```
<Base style>
<Focus: who or what is in front, what they do, pose, expression, framing>
<Background: terrain, architecture, depth of field, vanishing point>
<Weather and light: weather, light sources, haze, mood>
<Palette>
<Composition: aspect ratio, subject position, crop-safe area>
<Negative line>
```

## 8. Variants (focus line per image kind)
Use the variant that fits the image kind; the other lines of the frame stay.

| Variant | Used for | Focus line |
|---|---|---|
| **Action** | scenario motifs, action covers | High-energy focal battle action: clash dynamics, foreground debris, snow displacement, weapon impacts or spellcasts directly confronting the viewer or the primary adversary. A brutal, chaotic, desperate fight, not a calm tableau. Every figure caught mid-motion in an aggressive, extreme pose: lunging, leaping, swinging with full force, snarling, screaming; motion blur on weapons and claws, flying snow, splinters and debris; blood splatters, bleeding wounds, blood on blades (gritty, not gory). Strong diagonal composition, tilted dynamic camera, sense of noise and haste. Characters and monsters only as the wiki and the sources show them. |
| **Portrait** | NPC (one person), race (two people) | Head and upper body, three-quarter view, expressive face, clothing and gear of the person's people and role, eye level, background softly out of focus with no other people. Papers, signs or banners carry no writing. If the race is unknown: face completely in black shadow, no facial features visible. |
| **Buddy** | character (character and player) | Two friends side by side, arms around each other's shoulders, laughing into the camera, free arms may wave; heads and upper bodies, same scale. Exception to section 3: sunshine and a cheerful mood; ground and snow still follow the row of the season and region. Details in `fh-img-gallery-character`. |
| **Group** | faction | Several members of the group together (three to six), clearly one group through shared colours, gear or banners; leaders slightly in front. |
| **Landscape** | location | The place itself: terrain, architecture, scale, atmosphere. No people, or only tiny figures for scale without focus. |
| **Still life / scene** | covers of overview pages | A calm, readable scene or arrangement of objects that stands for the page's content; no fighting unless the cover prompt says so. |
| **Emblem** | space icon | One strong central symbol, simple silhouette, readable at very small size, painted texture, plain dark background. |

## 9. Composition per image kind
| Kind | Ratio | Crop-safe area |
|---|---|---|
| Cover | 5:1 (2400×480) | The wiki shows covers as a flat strip, top-aligned (Anytype: about 5:1). Main subject completely inside the left half (nothing of it crosses the vertical centre line), in the upper two thirds. The whole width is one continuous scene: same place, background, horizon, perspective and light from edge to edge; the right half continues the setting of the left half, never a second scene. |
| Gallery image | 16:9 (1600×900) | Subject centred; gallery cards crop the edges. Faces in the upper half. |
| Portrait / icon | 1:1 (1024×1024) | Subject centred and filling about 90 %; icons are shown round and tiny. |
