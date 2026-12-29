# Anytype: tested call examples

Short, tested examples of the edit calls this plugin uses most. Use them instead of fetching the full op schema (`get-op-schema`), which is long and costs many tokens.

- Read this file only when you need one of these calls.
- If a call built from an example is refused, fetch the op schema once, fix the call, and correct the example here (after the user agrees to the plugin change).
- Add only examples that have actually worked. Block ids come from `get-object` with `outline=true`.

## Insert a heading and a table before a block
`patch-object`, with `expected_etag`:
```json
{"op": "insert_blocks", "before": "<block id>", "blocks": [
  {"type": "heading_2", "text": "Calendar entries"},
  {"type": "table", "columns": [{"width": 140}, {"width": 420}], "rows": [
    {"is_header": true, "cells": ["Section", "Origin"]},
    {"cells": ["156.1", "<mention object_id=\"<id>\">4 – Heart of Ice (Intro B)</mention>"]}
  ]}
]}
```
- Cells are strings (inline markup, mentions and `*italics*` work) or `null` for empty.
- Use `after` instead of `before`, or neither to append at the end; `position: "first"` inserts at the start.
- Plain paragraph: `{"type": "paragraph", "text": "…"}`; list item: `{"type": "bulleted_list_item", "text": "…"}`.

## Create an object with its own content (no template)
`create-object`, body in the document form:
```json
{"type": "<type key>", "template": "none",
 "icon": {"format": "emoji", "emoji": "📅"},
 "properties": {"name": "Week 5", "fh_wochen_nr": 5, "fh_saison": ["summer"], "fh_wochen_status": ["upcoming"]},
 "blocks": [{"type": "heading_2", "text": "…"}, {"type": "bulleted_list_item", "text": "*Placeholder*"}]}
```
- `type` stays at the top level, not inside `properties`.
- Select values are lists of option names; numbers are plain numbers.
- Test first with `dry_run: true` if unsure.

## Add a select option to a property
`update-type` on a type that has the property, with `create_missing_options: true`:
```json
{"ops": [{"op": "add_property", "property": "fh_wochen_status", "section": "featured",
          "options": [{"name": "upcoming", "color": "grey"}]}]}
```
- Keep the property's current `section`, otherwise it moves to another area.
- Options cannot be renamed or deleted through the API; the user does that in the app (the value on objects is kept when renamed).

## Rename a view and filter it
`patch-object` on the query, with `expected_etag`:
```json
{"op": "update_view", "view": "<view id>", "set": {"name": "Played weeks", "filter": "fh_wochen_status != \"upcoming\""}}
```
- Several select options: `fh_bildart IN ("A", "B")` with round brackets; square brackets are refused.

## Add a view (tab) as a copy of another
```json
{"op": "insert_view", "name": "Upcoming weeks", "copy_from": "<view id>", "set": {"filter": "fh_wochen_status = \"upcoming\""}}
```
- The new view id comes back in `created_views`.
- Check every view afterwards with `get-query-objects` and `view`.

## Reorder the columns of a view
Columns cannot be set as a list, and a new column is always appended at the end. To insert columns before an existing one, remove that column and append everything in the desired order (ops apply in order):
```json
[{"op": "update_view", "view": "<id>", "columns": {"fh_datei": null}},
 {"op": "update_view", "view": "<id>", "columns": {"fh_bild_ort": {"hidden": false}}},
 {"op": "update_view", "view": "<id>", "columns": {"fh_zeitpunkt": {"hidden": false}}},
 {"op": "update_view", "view": "<id>", "columns": {"fh_datei": {"hidden": false}}}]
```
- `set.columns` is refused; columns go through the op's `columns` channel, keyed by property key (`hidden`, `width`, `align`, `aggregation`; `null` removes).
- One column key per op: several keys in one `columns` map are applied in alphabetical order, not in the order sent.
- A tab from scratch: `insert_view` without `copy_from` shows every listed property; remove them all with `null`, then append the wanted ones, one op each. Properties not yet in the query's list are added by appending their column.

## Images in columns with captions (chapter "Reference images")
Read the row id with `get-object` (`outline=true`), then the image file ids with `get-object` and `block=<row id>`. Replace the whole row, with `expected_etag`:
```json
{"op": "replace_subtree", "id": "<row id>", "blocks": [
  {"type": "row"},
  {"type": "column", "relative_indent": 1},
  {"type": "image", "object_id": "<file id>", "relative_indent": 2},
  {"type": "paragraph", "text": "Full body front", "align": "center", "relative_indent": 2},
  {"type": "column", "relative_indent": 1},
  {"type": "image", "object_id": "<file id>", "relative_indent": 2},
  {"type": "paragraph", "text": "Full body side", "align": "center", "relative_indent": 2}
]}
```
- `object_id` of an image block is the **file** id, not the Image object id.
- Only add a caption below an existing image: `{"op": "insert_blocks", "after": "<image block id>", "blocks": [{"type": "paragraph", "text": "front", "align": "center"}]}` (lands in the same column).
- To swap an image: `{"op": "update_block", "id": "<image block id>", "set": {"object_id": "<new file id>"}}`.

## Put existing text next to an image (two columns)
Insert a row with a placeholder in the text column, move the paragraphs in, then delete the placeholder (two calls, each with `expected_etag`):
```json
[{"op": "insert_blocks", "after": "<block id>", "blocks": [
  {"type": "row"},
  {"type": "column", "relative_indent": 1},
  {"type": "paragraph", "text": "PLACEHOLDER", "relative_indent": 2},
  {"type": "column", "relative_indent": 1},
  {"type": "image", "object_id": "<file id>", "align": "center", "relative_indent": 2}]}]
```
```json
[{"op": "move_block", "id": "<paragraph id>", "inside": "<text column id>", "position": "last"},
 {"op": "delete_block", "id": "<placeholder id>"}]
```
- The ids of the new row, columns and placeholder come back in `created_blocks`.
- `delete_block` only deletes childless blocks; for a row with columns pass `"recursive": true`.
- To take a paragraph out of a column back to the top level: `{"op": "move_block", "id": "<paragraph id>", "after": "<heading id>"}`.

## Chronicle layout
- Swap the image side: `{"op": "move_block", "id": "IMAGE_COLUMN_ID", "before": "TEXT_COLUMN_ID"}`.
- More paragraphs into the text column: `{"op": "move_block", "id": "PARAGRAPH_ID", "inside": "TEXT_COLUMN_ID", "position": "last"}`.
- Double tile: insert a row with two columns holding one placeholder paragraph each before the first chapter heading, `move_block` heading, image, paragraph(s) and source line of each chapter into its column (`inside`, `position: last`), then delete the placeholders and the old rows (`"recursive": true`). Two calls, each with `expected_etag`.
- Image width inside its column: `{"op": "update_block", "id": "IMAGE_BLOCK_ID", "set": {"fields": {"width": 0.6}}}` (fraction of the column; accepted and read back, not yet checked visually in the app).
- **Column width can only be set when inserting:** `{"type": "column", "relative_indent": 1, "fields": {"width": 0.2}}` in `insert_blocks` (fractions of the row, e.g. 0.2 and 0.8). Changing it later with `update_block` is refused ("a column block must be nested under a row block"): insert a new row and delete the old one, or let the user drag the column edge in the app.

## Several images side by side at the top of a page
```json
[{"op": "insert_blocks", "position": "first", "blocks": [
  {"type": "row"},
  {"type": "column", "relative_indent": 1},
  {"type": "image", "object_id": "<file id 1>", "align": "center", "relative_indent": 2},
  {"type": "column", "relative_indent": 1},
  {"type": "image", "object_id": "<file id 2>", "align": "center", "relative_indent": 2}]}]
```

- `delete_block` and `replace_text` take the block as `id`: `{"op": "replace_text", "id": "<block id>", "find": "…", "replace": "…"}`.

## Set a select or a relation on an object
```json
{"op": "set_properties", "set": {"fh_ansicht": ["Head front"], "fh_erstellt_mit": ["<PA id>"]}}
```
- Select values are lists of option names; an unknown name is refused unless `create_missing_options: true`.
- A relation value replaces the whole list: read it first and send all ids.
- To append to a relation without resending the list: `{"op": "set_properties", "add": {"fh_bild": ["<image object id>"]}}` (`remove` works the same way).

## Find objects with an empty property
`search-space` with `filter`, values in double quotes:
```
fh_bildart = "Reference image" AND fh_ansicht IS EMPTY
```
- Use the option names as they are in the space. Brackets and unquoted values are refused.
