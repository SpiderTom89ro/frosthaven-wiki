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
