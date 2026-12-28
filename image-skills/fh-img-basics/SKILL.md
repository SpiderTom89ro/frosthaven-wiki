---
name: fh-img-basics
description: Core rules for creating images for a Frosthaven campaign wiki - image kinds and target sizes, the central style guide, prompt building, post-processing to the exact size, file storage, spoiler and consent rules. Load before any other fh-img-* skill.
---

# Image basics

Load `fh-wiki-basics` first (read the state first, spoiler rules, working style). This skill adds what is specific to images. Every `fh-img-*` skill loads it.

Reference files in this skill:
- `references/consistency.md`: **read before every prompt with named figures, items, buildings or a place:** week and weather, cast list, state at week N, layer model, choice of reference images, what to record.
- `references/style-guide.md`: **the central visual style.** Every generated image is built from it. To change the look of all future images (painting style, clothing, mood, light, palette), change this file.
- `references/image-catalog.md`: which image kind belongs to which object, its size, source, skill and where it is placed.
- `references/cover-prompts.md`: the motif of every cover image.

## 1. Can this environment make images?
- Look for an image generation tool (for example `generate_image` and `edit_image` of an image MCP server). Load deferred tools with ToolSearch before deciding.
- **Generation tool missing:** say so. The kinds that only download and crop (scenario stickers, building cards, item cards, class mats, class icons) still work; generated kinds wait.
- **Editing tool** (an image as input): needed to extend backgrounds (outpainting) and for character pictures. Without it, use the fallbacks in section 5.
- **Model and size:** use the best image model available; the project instructions name it. Ask for 2K (`image_size` "2K", `aspect_ratio` "16:9" gives 2720×1530) where the tool supports it, then scale down to the target size.
- **Several input images:** if the editing tool takes a list (`image_urls`, up to 14), pass every reference as its own image, as a local file path in full size. Otherwise one reference sheet (`consistency.md`, section 5).
- Generators rarely return the target size. Always post-process (section 5).

## 2. Image kinds
| Kind | Size | Ratio | Placement | Skill |
|---|---|---|---|---|
| Space icon | 1024×1024 | 1:1 | space icon, **set by the user in the app** unless the backend can set it | `fh-img-space-icon` |
| Cover | 2400×480 | 5:1 | cover of a page, query or collection, **set by the user in the app** unless the backend can set it | `fh-img-cover` |
| Gallery image | 1600×900 | 16:9 | Gallery image property, Image object, top of page where the data model says so | `fh-img-gallery-<type>` |
| Portrait | 1024×1024 | 1:1 | object icon | `fh-img-portrait-class-icon` |
| Scenario scene | 1600×900 | 16:9 | top block of the scenario page, Image object | `fh-img-scenario-scene` |
| Outpost event / Construction scene | 1600×900 | 16:9 | top row of the outpost phase page, chronicle (two columns), Image object | pipeline of `fh-img-scenario-scene` (`image-catalog.md`, Scenes) |
| Annals scene | 1600×900 | 16:9 | Annals entry (section Images), chronicle (two columns), Image object | pipeline of `fh-img-scenario-scene` (`image-catalog.md`, Scenes) |
| Reference image | cut from a 2K 16:9 sheet | – | chapter "Reference images" of the Prompt Attributes | `fh-img-reference` |

Per object type: `references/image-catalog.md`. Placing: `fh-img-place`. Overview and batch runs: `fh-img-plan`.

## 3. Building a prompt
A prompt is put together from four parts, in this order:
1. **Base style:** the base style block from `style-guide.md`, word for word.
2. **Motif:** the frame for the image kind from `style-guide.md` (section "Variants"), filled with what the wiki says: the object's page, its Sources, linked objects (location, faction, race). Every named figure, item, building or place in the image is described by its **Prompt Attributes**, put together as `consistency.md` says (layer model, state at week N). Weather from season and region (`style-guide.md`, section 3).
3. **Palette:** the palette line from `style-guide.md`, adapted to the motif if useful.
4. **Composition:** aspect ratio, where the subject sits (keep it inside the crop-safe area of the image kind), and the negative line ("no text, no lettering, no logos, no watermark, no frame").

- Write prompts in English. Game names stay English.
- The motif uses only what the group knows (spoiler rules). Story facts are never invented. Visual details such as weather, light and pose may be chosen freely within the style.
### Prompt Attributes: same look in every image
Each race, faction, NPC, character, player, monster, location, building and item has one fixed English description of its look, the **Prompt Attributes** object (`skills/fh-prompt-attributes`), with a Short version, a Scope and generated reference images. It keeps things looking the same across all images.
- **Before writing a prompt,** follow `references/consistency.md`: cast list, state at week N, layer model, reference images per view. A missing PA is written first (rules in `fh-prompt-attributes`) and shown with the prompt.
- **Copy PA texts word for word.** Do not paraphrase, shorten or "improve" them in the prompt. If one seems wrong, change the Prompt Attributes object first (with a History line that keeps the old text).
- **Reference images** are always the generated ones in the PA's chapter "Reference images" (`fh-img-reference`), chosen by view; never artwork or game material directly.
- **Order in batch runs:** race → NPC → faction → character; locations and buildings before covers. Single pictures come before group pictures.
- **Unnamed extras** get no Prompt Attributes; they wear only the markers of their faction.
- **Check:** the result must match the Prompt Attributes of everyone and everything in it (face, hair, colours, gear, shape). A mismatch is a reason to regenerate.

- Set **Created with** on the Image object (every PA used) together with Time and Location (`consistency.md`, section 6).
- Save the final prompt: in the "Origin" section of the Image object; for images without an Image object (covers, space icon, portraits) as a text file next to the image (`<file name>.prompt.txt`). This makes later re-generation reproducible.

## 4. Quality check
- Look at every result before placing it (stage it and view it).
- Regenerate (at most twice) if it has text or letters, the wrong number of people, broken anatomy, modern objects, a look that contradicts the Prompt Attributes, or a style far from the style guide.
- Rejected results go to the discarded folder (section 6). Report rejected attempts briefly.

## 5. Post-processing to the exact size
Work on the user's computer (shell with Python/PIL or ImageMagick).
- **Larger or wider than needed:** crop to the target ratio around the subject, then scale with a high-quality filter (PIL `LANCZOS`). Never stretch or squash.
- **Too narrow or too small** (cards, mats): extend the canvas. Scenario stickers, building cards and item cards are the exception: they go on a flat #EAEAEA canvas, see `fh-img-gallery-scenario`, `fh-img-gallery-building` and `fh-img-gallery-item`.
  1. Preferred: editing tool, e.g. "Extend the background to the left and right to a 16:9 frame in the same painted style. Do not add figures, text or frames."
  2. Fallback: the image itself, enlarged to fill the frame, strongly blurred and darkened as background, the original centred on top with a soft vignette.
- Generators sometimes return JPEG data with a .png extension. Open every result, check its real format, and save the final image as a real PNG.
- Save as PNG and check the final pixel size before placing.

```python
from PIL import Image, ImageOps, ImageFilter, ImageEnhance

def fit(src, dst, w, h, centering=(0.5, 0.5)):
    """Crop to the target ratio around `centering` and scale. Never stretches."""
    ImageOps.fit(Image.open(src).convert("RGBA"), (w, h), Image.LANCZOS, centering=centering).save(dst)

def pad_blur(src, dst, w, h, scale=0.85):
    """Fallback for narrow sources: blurred, darkened copy as background, original centred."""
    im = Image.open(src).convert("RGBA")
    bg = ImageOps.fit(im, (w, h), Image.LANCZOS).filter(ImageFilter.GaussianBlur(40))
    bg = ImageEnhance.Brightness(bg).enhance(0.45)
    f = min(w * scale / im.width, h * scale / im.height)
    fg = im.resize((int(im.width * f), int(im.height * f)), Image.LANCZOS)
    bg.alpha_composite(fg, ((w - fg.width) // 2, (h - fg.height) // 2))
    bg.save(dst)
def seam_check(path, threshold=8.0):
    """Cover check (hint only, never rejects): light/colour step at the vertical centre,
    measured against the linear light trend of the neighbourhood. Returns (step, hint)."""
    import numpy as np
    a = np.asarray(Image.open(path).convert("L").resize((1200, 240))).astype(float)
    c = a.shape[1] // 2; prof = a.mean(0)
    xs = np.r_[c-240:c-40, c+40:c+240]; k = np.polyfit(xs, prof[xs], 1)
    lft = (prof[c-40:c-5] - np.polyval(k, np.arange(c-40, c-5))).mean()
    rgt = (prof[c+5:c+40] - np.polyval(k, np.arange(c+5, c+40))).mean()
    step = abs(lft - rgt)
    return step, step > threshold   # calibrated on the first 16 covers: clear light seams ~10, good covers mostly < 8

def even_seam(src, dst, near=0.06, ramp=0.25):
    """Cover fallback: soften a light/colour step at the vertical centre. Per channel, both sides
    are scaled towards their common mean at the centre, fading back to 1 over `ramp` of the width."""
    import numpy as np
    im = np.asarray(Image.open(src).convert("RGB")).astype(float); W = im.shape[1]; c = W // 2
    n = int(W * near); T = int(W * ramp)
    L = im[:, c-n:c].reshape(-1, 3).mean(0); R = im[:, c:c+n].reshape(-1, 3).mean(0); M = (L + R) / 2
    x = np.arange(W); w = np.clip(1 - np.abs(x - c) / T, 0, 1); w = w * w * (3 - 2 * w)
    g = np.where((x < c)[:, None], 1 + w[:, None] * (M / L - 1), 1 + w[:, None] * (M / R - 1))
    Image.fromarray(np.clip(im * g[None], 0, 255).astype(np.uint8)).save(dst)
```

## 6. Files
- **Folders:** generated images go to the folder the project instructions name for them; downloads go to the per-type download folders. Without instructions, ask once.
- **Names:** `<Prefix>_<Object name>_<Kind>.png`, ASCII only, spaces as underscores. Examples: `NPC_Satha_Gallery.png`, `Cover_Scenarios.png`, `Class_Blinkblade_Portrait.png`, `Space_Icon.png`. Keep the type prefixes the project folder already uses.
- **Replacing an image:** move the old file to the discarded folder (named in the project instructions), never delete it.

## 7. Rules
- **Spoilers:** the rules in `fh-wiki-basics` apply to pictures too: no sealed classes, unknown races, unvisited locations, unmet monsters or unread plot in any image, also not in the background.
- **No text** in any image.
- **Real people:** use a player's photo only if that player agreed. Ask the user to confirm it. Never search the web for photos of players. Player photos stay in the project folder.
- **Existing images:** never overwrite an icon image, Gallery image or cover without the user asking for a replacement.
- **Covers are never placed as a block on a page.** The user sets them in the app, unless the backend skill says Claude can (Anytype cannot).

## 8. Which skill next
| Task | Skill |
|---|---|
| Overview of missing images, batch run, after space setup | `fh-img-plan` |
| Upload and place a finished image | `fh-img-place` |
| Space icon | `fh-img-space-icon` |
| Cover of a page, query or collection | `fh-img-cover` |
| Gallery image of a scenario / building / item / location / faction / race / class / character / NPC | `fh-img-gallery-scenario` · `-building` · `-item` · `-location` · `-faction` · `-race` · `-class` · `-character` · `-npc` |
| Portrait (icon) of a class and its characters | `fh-img-portrait-class-icon` |
| Reference images of a Prompt Attributes object | `fh-img-reference` |
