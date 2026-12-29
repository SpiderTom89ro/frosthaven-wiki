# Anytype API: known behaviour and workarounds

## Connection
- Access is through the Anytype MCP server on the user's computer. The Claude desktop app and Anytype must be running. Whether the connection works only shows on the first call.

## Reading
- Re-read before every change and pass `expected_etag`. Re-read after the change and check it.
- `list-objects` returns no icons (use `get-object`, e.g. with `include=properties`) and does not show every object. Some pages are only reachable through links or widgets; use search or follow links.
- Full-text search does not find emojis.
- `get-object` with `outline=true` also returns the icon. `outline` and `block` cannot be combined.
- Opening an object in the app changes its etag. On an etag conflict, re-read; retry only if the content is unchanged.

## Icons
- Objects and templates: `patch-object` with `set_properties {"icon_emoji": "…"}`. `dry_run` and `diff_stats` wrongly report 0 changes, but the icon is set.
- Types: `update-type` with `{"icon": {"format":"emoji","emoji":"…"}}`.
- Replacing an image icon with an emoji: `set_properties` with `set {"icon_emoji": "…"}` **and** `unset ["icon_image"]`. Setting only the emoji leaves the image, and the app keeps showing it, although `get-object` already reports the emoji.
- Image icon: upload the file, then `patch-object` with `set_properties {"set": {"icon_image": "<file id>"}}`. Here too `diff_stats` wrongly reports 0 changes; check with `get-object` (`icon.format: file`).
- Layout `profile` never shows an emoji at the top of the page, only an image (round) or the first letter of the name. For an emoji icon at the top, the type needs layout `basic` (`update-type` with `{"layout":"basic"}`; applies to all objects of the type at once).

## Types and properties
- `update-type`: prefer the ops envelope (`add_property`, `remove_property`, `move_property`); it changes one property at a time. `property_definitions` replaces the whole list.
- Select options can be added with `add_property` + `options` and `create_missing_options=true`. A new option for an existing select property on an object (e.g. a new Book value) also comes from `create_missing_options=true` when setting the value.
- Relation lists on objects: use `set_properties` with `add` / `remove` so existing links are kept.
- Which properties appear under the title (header) is set on the **type**, not the template, and affects all objects immediately.
- Move a property between areas with `add_property` and `section`: `featured` (under the title), `null` (normal list), `hidden`. Change the order inside an area with `move_property`.
- A property's format is fixed once created. To change it, create a new property and copy the values.
- A property has the same name everywhere. Different column names per type need separate properties.
- Select options cannot be deleted or recoloured through the API. The user does that in the app.
- The API does not show which target types an objects property allows. Take them from the property pairs and `fh-wiki-basics/references/schema.md`.
- `delete-property` leaves the values on the objects under the old key (the response reports how many objects hold one), but search can no longer filter or return that key. Before deleting, check which objects hold values and copy them; afterwards the leftovers cannot be found.
- To merge or rename-with-new-key: create the new property, add it to the types, copy the values (both directions), switch views, remove the old one from the types, then delete it.

## Creating objects
- `create-object` with the document form: `type` belongs in the envelope (top level), not in `properties`; otherwise the call is refused.
- To insert blocks into an existing page (`insert_blocks`), you need the ids of neighbouring blocks: read the page with `outline=true` first.

## Content blocks
- Object references: `<mention object_id="…">Name</mention>` shows the object's icon; `[text](anytype://object?objectId=…)` is a plain link without icon. Both also work in table cells and headings. A mention stores the text sent with it; send the object's current name. Which form to use where: `fh-wiki-basics`, section 5.
- Never insert links with `replace_text`; it produces raw text. Rewrite the whole paragraph with the link in it. Changing plain text next to a mention with `replace_text` is fine; the mention stays intact.
- Objects without a template: create with `template: none` and send the content blocks along.
- Swap the image in an existing image block: `update_block` with `{"id": "<block>", "set": {"object_id": "<file id>"}}`. `update_block` takes only `id`, `match` and `set`, no `block`.
- Add a table row: `update_block` on the table with the full `rows` list; existing rows keep their `id`, the new row has none (its id comes back in `created_blocks`). Single cells: `set_cell`.
- Nesting (children of toggle headings, `row` → `column` → content) is set with `indent` on the following blocks in preorder.
- Empty table cells are `null`.
- **Property block** (`{"type":"property","property":"<key>"}`): shows one property of the object inside the content and is editable there; edits change the property itself. Works in templates; objects created from the template get the block.
- Diagrams: an `embed` block with `processor: mermaid` (also graphviz, kroki, drawio); `text` holds the source. Anytype uses Mermaid 11.17.
  - Flowcharts fail with "Syntax error in text" unless HTML labels are off. Start with `%%{init: {"htmlLabels": false, "flowchart": {"htmlLabels": false, "curve": "step"}}}%%` (`step` draws right-angled lines). Use `<br/>` for line breaks; no `<b>` or `<i>`.
  - `erDiagram` shows each entity as a table (rows `<type> <name> "<comment>"`) and draws curved lines only. Use ASCII entity ids with aliases for display names (`SZ["⚔️ Scenario"]`); aliases allow emojis and umlauts. Attribute words may contain letters including umlauts, `-` and `.`, but no spaces; U+2007 (figure space) works as a visible space, a normal or non-breaking space does not. `direction TB|LR` is supported.
  - Mermaid places boxes automatically; the only levers are the order of entities and relationships and `direction`. See `fh-admin-page/scripts/er_layout_search.cjs`.

## Widgets and deleting
- `create-widget` with `position: last` adds a widget at the bottom of the sidebar; `after` or `before` (a widget id or its target) places it next to another widget.
- A widget on a query uses layout `compact_list` with a `limit` from the app's list (6, 10, 14, 30, 50) and a `view_id`; a page gets `link`. An overview without its own text is a query widget, not a page with an embedded query.
- `delete-object` moves an object to the Bin. Put test pages there when done.
- Objects in the Bin cannot be edited (error `object_archived`). Restore them first, or fix the reference somewhere else.

## Queries, collections, graphs
- Queries and sets cannot hold their own text blocks. Workaround: a normal page with an embedded query.
- Embedded views need a high `page_size`, otherwise entries are missing.
- An embedded query (`dataview` block with `object_id`) has its **own views**. Inserting it with only `object_id` gives a block without views; send `properties` and `views` along (copy them from the query).
- The title of an embedded list is the query's name. Set the tab name with `update_view`. If an embedded list needs its own title, create a separate query with that name instead of renaming a shared one.
- Queries cannot filter on "this object". The API accepts the placeholder `_filter_template_2_`, but the list stayed empty in the app (tested 2026-12). Use the page's own object id as a fixed filter. In templates, leave the filter empty with a note; set it on each page.
- Graphs can only be filtered by node type, not by relation. The filter value must be the type's **object id** (`get-type` → `id`, e.g. `bafyrei…`), never the type key (`fh_person`): with keys the view stays empty without any error. After setting a filter, read the view with `get-collection-objects` and `view` and check that it returns objects.
- Kanban views can only group by select, multi-select or checkbox properties. A `group_by` on an objects property (e.g. Happens in → Week) is silently dropped and the view stays empty.
- Queries and collections keep their **own property list** (dataview properties), separate from the type. A property must be in that list before a view can use it as cover, column, sort or filter; having it on the type is not enough. Add it with `update_view` and a column entry (`hidden: true` if it should not show). Old properties can linger in that list after the type changed.
- Embedded query blocks also keep their own property list. A filter on a property missing there can look saved and be gone on the next read. Insert the block anew with the property in `properties`, delete the old block, then re-read.
- Types with layout `todo` show a checkbox (property `done`) instead of the emoji. It can be ticked directly in lists and in `compact_list` widgets. Filter with `done = false` / `done = true`.
- The column title "Name" cannot be changed for one list. Renaming the property changes it in the whole space.
- Remove lingering columns per view with `update_view` and `columns: {"<key>": null}`. A sort on a property that no longer exists silently does nothing; replace it.

## Files and covers
- Upload files with the local path on the user's computer.
- A real page cover cannot be set on existing pages. Workaround: image at the top of the content plus the Gallery image property. The user can set a real cover in the app.
- `get-object` returns a set cover as its own field `cover` (next to `icon`); no field means no cover.
- A widget can point to an object in the Bin (`is_archived: true`); report it when checking widgets.
- A cover cannot be set through the API, not even when creating a query or collection; the user sets it in the app.
