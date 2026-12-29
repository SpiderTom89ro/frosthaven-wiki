# Schema mapping: Anytype

How the concepts in `fh-wiki-basics/references/schema.md` and `data-model.md` are built in Anytype. Keys are the suggested API keys for a new space; they are fixed once created. In an existing space, match by key first, then by name (`fh-space-setup`).

## Concepts
| Concept | In Anytype |
|---|---|
| Wiki / space | Space |
| Type | Type (with key, icon, layout) |
| Page / object | Object |
| Property, format `objects` / `select` / `number` / `text` / `date` / `files` | Property with the same format |
| Area `header` / `list` / `hidden` | Property section `featured` / `null` (normal list) / `hidden`, set on the **type** |
| Template | Template of the type, set as default |
| Query / view | Query (set) or collection with views; embedded on a page as a `dataview` block |
| Plain link / mention | `[text](anytype://object?objectId=…)` / `<mention object_id="…">Name</mention>` |
| Diagram | `embed` block with `processor: mermaid` |
| Deleting | Move to the Bin (`delete-object`) |

## Types
| Type | Key | Layout |
|---|---|---|
| Scenario | `fh_szenario` | basic |
| Event | `fh_ereignis` | basic |
| Building | `fh_gebaeude_typ` | basic |
| Week | `fh_woche_typ` | basic |
| Outpost Phase | `fh_aussenpostenphase` | basic |
| NPC | `fh_person` | basic |
| Faction | `fh_fraktion_typ` | basic |
| Location | `fh_ort_typ` | basic |
| Race | `fh_rasse_typ` | basic |
| Class | `fh_klasse_typ` | basic |
| Character | `fh_charakter` | profile |
| Item | `fh_gegenstand` | basic |
| Monster | `fh_monster` | basic |
| Player | `fh_spieler_typ` | profile |
| Play Session | `fh_spieleabend` | basic |
| Source | `fh_quelle_typ` | basic |
| Annals entry | `fh_annaleneintrag` | basic |
| Open question | `fh_offene_frage` | todo |
| Prompt Attributes | `fh_prompt_attribute` | basic |
| Image | `fh_bild_typ` | basic |

Layout `basic` shows the emoji icon at the top of the page; `profile` shows only an image icon (round) or the first letter (see `anytype-api.md`, Icons).

## Properties
One key per property; a shared property uses the same key on every type.

| Property | Key | Format |
|---|---|---|
| Supported by | `fh_quelle` | objects |
| Depicted in | `fh_bild` | objects |
| Happens in | `fh_woche` | objects |
| Mentioned in | `fh_wird_erwaehnt_in` | objects |
| Mentions | `fh_erwaehnt` | objects |
| Unlocked by | `fh_freigeschaltet_durch` | objects |
| Unlocks | `fh_schaltet_frei` | objects |
| Belongs to race | `fh_rasse` | objects |
| Belongs to faction | `fh_fraktion` | objects |
| Contains NPCs | `fh_personen` | objects |
| Contains characters | `fh_gespielt_von` | objects |
| Played by | `fh_charakter_gespielt_von` | objects |
| Contains play sessions | `fh_spieleabende` | objects |
| Annals No. | `fh_chronik_nr` | number |
| In the annals | `fh_in_annalen` | objects |
| Gallery image | `fh_titelbild` | files |
| Has prompt attributes | `fh_hat_prompt_attribute` | objects |
| File | `fh_datei` | files |
| Status | `fh_szenario_status` | select |
| Needs | `fh_benoetigt` | multi_select |
| Takes place in | `fh_ort` | objects |
| Scenario No. | `fh_szenario_nummer` | number |
| Fought by | `fh_charaktere` | objects |
| Locked by | `fh_gesperrt_durch` | objects |
| Locks | `fh_sperrt` | objects |
| Event No. | `fh_ereignis_nr` | text |
| Event kind | `fh_ereignis_art` | select |
| Chosen option | `fh_option` | select |
| Drawn at | `fh_gezogen_bei` | objects |
| Revealed on | `fh_aufgedeckt_an` | objects |
| Building status | `fh_gebaeude_status` | select |
| Level | `fh_stufe` | number |
| Building No. | `fh_gebaeude_nr` | number |
| Built | `fh_gebaut` | multi_select |
| Week No. | `fh_wochen_nr` | number |
| Season | `fh_saison` | select |
| Week status | `fh_wochen_status` | select |
| Year | `fh_jahr` | number |
| Includes scenarios | `fh_beinhaltet_szenarien` | objects |
| Includes events | `fh_beinhaltet_ereignisse` | objects |
| Includes annals entries | `fh_beinhaltet_annaleneintraege` | objects |
| Includes sections | `fh_abschnitte` | objects |
| Includes buildings | `fh_gebaeude` | objects |
| Includes outpost phase | `fh_beinhaltet_aussenpostenphase` | objects |
| Life status | `fh_lebensstatus` | select |
| Role | `fh_rolle` | text |
| Stays in | `fh_orte` | objects |
| Attitude | `fh_haltung` | select |
| Based in | `fh_ansaessig_in` | objects |
| Located in | `fh_liegt_in` | objects |
| Map coordinate | `fh_koordinate` | text |
| Region | `fh_region` | select |
| Contains locations | `fh_umfasst_orte` | objects |
| Hosts NPCs | `fh_beherbergt_npcs` | objects |
| Hosts factions | `fh_beherbergt_fraktionen` | objects |
| Home of | `fh_heimat_von` | objects |
| Setting of | `fh_schauplatz_von` | objects |
| Contains classes | `fh_klassen` | objects |
| Comes from | `fh_heimat` | objects |
| Class status | `fh_klassen_status` | select |
| Class symbol | `fh_klassensymbol` | files |
| Character status | `fh_charakter_status` | select |
| Belongs to class | `fh_klasse_ref` | objects |
| Fights in | `fh_kaempft_in` | objects |
| Exhaustions | `fh_erschoepfungen` | text |
| Plays | `fh_spielt` | objects |
| Participates in | `fh_nimmt_teil_an` | objects |
| Date | `fh_datum` | date |
| Participants | `fh_spieler` | objects |
| Session No. | `fh_spieleabend_nr` | number |
| Contains scenarios | `fh_umfasst_szenarios` | objects |
| Reveals | `fh_ereignisse` | objects |
| Contains week | `fh_faellt_in` | objects |
| Contains outpost phases | `fh_umfasst_aussenpostenphasen` | objects |
| Item No. | `fh_gegenstand_nr` | number |
| Equipment slot | `fh_ausruestungsplatz` | select |
| Known since | `fh_bekannt_seit` | objects |
| New items | `fh_neue_gegenstaende` | objects |
| Carried by | `fh_getragen_von` | objects |
| Equipment | `fh_ausruestung` | objects |
| Book | `fh_buch` | select |
| Page | `fh_seite` | text |
| Supports | `fh_belegt` | objects |
| Spoiler note | `fh_spoiler_hinweis` | text |
| Annals description | `fh_annalen_beschreibung` | text |
| Concerns (Annals entry; Open question, there without a reverse) | `fh_betrifft` | objects |
| Answer | `fh_antwort` | text |
| Answered (checkbox of the layout `todo`) | `done` | checkbox |
| Prompt attributes for | `fh_prompt_attribute_fuer` | objects |
| Prompt attributes for type | `fh_prompt_attribut_fuer_typ` | select |
| attributes_for_prompt | `fh_attributes_for_prompt` | text |
| Short version | `fh_kurzfassung_prompt` | text |
| Scope | `fh_spielraum` | text |
| Valid from | `fh_gueltig_ab` | objects |
| Used in images | `fh_verwendet_in_bildern` | objects |
| Reference image | `fh_referenzbild` | objects |
| Depicts | `fh_gehoert_zu` | objects |
| Location (image) | `fh_bild_ort` | objects |
| Time | `fh_zeitpunkt` | objects |
| Reference image for | `fh_referenzbild_fuer` | objects |
| Image type | `fh_bildart` | select |
| View | `fh_ansicht` | select |
| Created with | `fh_erstellt_mit` | objects |
| AI generated | `fh_ki_generiert` | checkbox |
| Used in | `fh_verwendet_in` | objects |
