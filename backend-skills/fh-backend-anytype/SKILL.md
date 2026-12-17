---
name: fh-backend-anytype
description: Backend for a Frosthaven campaign wiki in Anytype - connection, how concepts map to Anytype, link and mention syntax, and the Anytype steps for setup, template changes, checks, the administration page and placing images. Load right after fh-wiki-basics whenever the campaign wiki lives in Anytype.
---

# Backend: Anytype

Load `fh-wiki-basics` first. The other `fh-*` skills say **what** to do; this skill says **how** to do it in Anytype. Where a skill names a step for "the backend", look it up here.

Reference files in this skill:
- `references/anytype-api.md`: known API behaviour and workarounds. Read it before your first write in a conversation.
- `references/anytype-ops.md`: tested examples for the common edit calls (insert blocks and tables, create objects with content, add select options, views with filters). Read it before such a call instead of fetching the op schema.
- `references/schema-mapping.md`: how the concepts of `schema.md` and `data-model.md` are built in Anytype (keys, layouts, areas, links). The blueprint for keys in a new space.

## 1. Connection and space
- Access is through the Anytype MCP server on the user's computer. The Claude desktop app and Anytype must be running. Whether the connection works only shows on the first call; if it fails, say so before writing anything.
- **Space:** use the space named in the project instructions. If none is named, list the spaces and ask which one holds the campaign.
- **Conflict check:** re-read objects and types right before changing them and pass `expected_etag`. Re-read the result afterwards and check it.

## 2. Reading and writing
- **Finding objects:** search per type; `list-objects` may miss objects and returns no icons. Some pages are only reachable through links or widgets.
- **Reading structure:** `get-type` for a type's properties and areas; `get-object` with `outline=true` for a page's or template's headings, block types and icon.
- **New objects:** with the type's default template, or with `template: none` and the content blocks sent along (e.g. Source objects, `fh-source-import`).
- **Relation lists:** `set_properties` with `add` / `remove`, so existing links are kept. Set the reverse direction the same way.
- **Links in text:** rewrite the whole paragraph or block with the link in it. Never insert links with `replace_text`; it produces raw text.
- **Deleting:** `delete-object` moves an object to the **Bin**. Objects in the Bin cannot be edited; restore them first. Put test pages there when done.

## 3. Links and mentions
The two link forms of `fh-wiki-basics`, section 5:
- **Plain link**, no icon: `[text](anytype://object?objectId=…)`. The link text may be inflected.
- **Mention**, with icon: `<mention object_id="…">Name</mention>`. A mention stores the text sent with it; send the object's full current name.
- Both work in table cells and headings.

## 4. Views and embedded lists
- Lists of objects are **queries** (sets) or **collections** with views (table, gallery, list, kanban, calendar, graph). On a normal page they are embedded as a `dataview` block; send `properties` and `views` along and use a high `page_size`.
- **Filters on "this page"** are not possible. Where the schema asks for a list filtered on the current page (race "Known members", player "Absent from play sessions"), leave the filter empty in the template with a note and set it by hand on each page.
- **Gallery views** take their card image from the hidden Gallery image property. The property must be in the view's own property list, and the gallery's `cover_property` must point to it (`anytype-api.md`, Queries).
- **Sidebar widgets:** `create-widget`; `position: last` puts a widget at the bottom, `after` / `before` places it next to another widget (`anytype-api.md`, Widgets). The administration page's widget is always the last one.

## 5. Structure changes
Used by `fh-space-setup`, `fh-template-migrate`, `fh-property-check`.
- **Types:** create them with the keys, icons and layouts from `references/schema-mapping.md`. In an existing space, match items by key first, then by name.
- **Properties:** create each with its final format; formats cannot be changed later. To change a format, create a new property, copy all values, then retire the old one after the user agrees.
- **Areas** (header / list / hidden) are set on the **type** and affect all its objects at once: `update-type` with `add_property` and `section` (`featured` / `null` / `hidden`); reorder with `move_property`. Prefer the ops envelope; `property_definitions` replaces the whole list.
- **Templates:** one default template per type, with the type icon.
- **Icons:** see `anytype-api.md`, Icons. Never touch objects with an image icon (class symbols, portraits).
- **Things only the user can do in the app:** select option colours, deleting or renaming select options, deleting properties without an API key, real page covers, the space icon, per-page filters on embedded lists. Put them on the report as tasks.

## 6. Checks
Used by `fh-template-check`, `fh-property-check`, `fh-prose-sync`.
- **Template check:** read the type and its default template with `get-object` (`outline=true`), then every object of the type by search per type.
- **Property check:** list all properties of the space with name, key and format. The API does not show which target types an objects property allows; derive them from the property pairs and `schema.md`. Deleting a property needs care: see `anytype-api.md` (`delete-property`).
- **Prose sync:** add missing property values together with their reverse direction (`set_properties` with `add`). Dead links are links to deleted objects or to objects in the Bin.

## 7. Administration page
Used by `fh-admin-page`.
- Read every campaign type with `get-type` and every default template with `get-object` (`outline=true`). Leave out Anytype's built-in types and templates (Page, Note, Task …).
- Relation targets are not exposed by the API: derive them from the property pairs and `schema.md`, and say so on the page.
- Two columns: a `row` block with two `column` children (nesting with `indent`, see `anytype-api.md`).
- Diagrams: an `embed` block with `processor: mermaid`; Anytype uses Mermaid 11.17. Its limits (labels, spaces, curved lines) are in `anytype-api.md`, Content blocks.
- Header properties are set on the type and shown under every object's title; note that once on the Templates page.
- Update existing pages in place (same objects, same block ids where possible) so mentions and the widget keep working.

## 8. Images
Used by `fh-img-place`, `fh-img-cover`, `fh-img-space-icon`, `fh-img-plan`.
- **Upload** the file with its path on the user's computer (derived from the project folder), then use the returned file id.
- **Gallery image:** set the hidden files property to the uploaded file (`set_properties`), replacing any previous file.
- **Image block** at the top of a page: the first content block; to swap the image, `update_block` with `set.object_id` (`anytype-api.md`, Content blocks).
- **Object icon (portrait):** `patch-object` with `set_properties {"set": {"icon_image": "<file id>"}}`; check with `get-object` (`icon.format: file`).
- **Covers:** cannot be set through the API. `get-object` returns a set cover as the field `cover`. Covers go on the manual task list: "open the object → add cover → upload". Anytype shows covers as a flat strip of about 5:1, top-aligned.
- **Space icon:** cannot be set through the API. Manual task: "space settings → icon → upload".
- After placing a Gallery image, check the gallery views of the target type (section 4).
