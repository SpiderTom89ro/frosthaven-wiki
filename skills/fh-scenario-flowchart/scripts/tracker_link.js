// Builds a share link for frosthaven-storyline.com from the campaign state.
// Usage: node tracker_link.js state.json fh.json   (needs the npm package lz-string)
// fh.json: resources/js/games/fh.json of github.com/teamducro/gloomhaven-storyline
// state.json: {"scenarios": {"4": {"status": "won", "chest": true, "random_item": 188,
//              "answer": 2, "unlocks": [5, 7, 8]}, "14": {"status": "locked", "needs": ["boat"]}},
//              "items": [57, 76, 188], "built": []}
// needs: what the wiki lists under Needs (boat, sled, climbing gear, other); built: the Workshop's Built (boat, sled, climbing gear)
// Lookup only: node tracker_link.js --needs fh.json 14 5   prints what each scenario needs, further conditions only as "other"
// Exit code 2 = facts are missing or a status does not fit its needs; they are listed on stderr and no link is printed.
const fs = require('fs');
const GEAR = {boat: ['boat', 'A'], sled: ['sled', 'B'], rope: ['climbing gear', 'C']};
const needsOf = d => [...new Set((d.required_by || []).flatMap(r => r.complete || []).map(x => GEAR[x]?.[0] || 'other'))];
if (process.argv[2] === '--needs') {
  const all = JSON.parse(fs.readFileSync(process.argv[3], 'utf8')).scenarios;
  for (const no of process.argv.slice(4)) {
    const d = all.find(x => String(x.id) === no);
    if (!d) throw new Error(`Scenario ${no}: unknown number`);
    console.log(`${no}: ${needsOf(d).join(', ') || 'nothing'}`);
  }
  process.exit(0);
}
const LZ = require('lz-string');
const [state, game] = process.argv.slice(2, 4).map(f => JSON.parse(fs.readFileSync(f, 'utf8')));
const STATUS = {won: 'complete', running: 'incomplete', unlocked: 'incomplete', lost: 'incomplete', locked: 'blocked'};
const out = {}, missing = [], built = state.built || [];
for (const b of built) if (!Object.values(GEAR).some(g => g[0] === b)) throw new Error(`Unknown entry in built: "${b}"`);
for (const [no, s] of Object.entries(state.scenarios)) {
  const d = game.scenarios.find(x => String(x.id) === no);
  if (!d || !STATUS[s.status]) throw new Error(`Scenario ${no}: unknown number or status "${s.status}"`);
  const o = {state: STATUS[s.status]}, done = o.state === 'complete';
  const needs = needsOf(d), noted = s.needs || [], open = needs.filter(n => n !== 'other' && !built.includes(n));
  if (['unlocked', 'locked'].includes(s.status)) {
    if (needs.some(n => !noted.includes(n)) || noted.some(n => !needs.includes(n)))
      missing.push(`Scenario ${no}: Needs in the wiki must be: ${needs.join(', ') || 'empty'}`);
    if (s.status === 'unlocked' && open.length) missing.push(`Scenario ${no}: must be locked, not built yet: ${open.join(', ')}`);
    if (s.status === 'locked' && needs.length && !needs.includes('other') && !open.length && !s.locked_by)
      missing.push(`Scenario ${no}: everything it needs is built, set it to unlocked (or "locked_by": true if a scenario locks it)`);
    if (s.status === 'locked' && needs.length && !s.locked_by) o.state = 'required';
  }
  if (d.treasures?.length) {
    if (s.chest) o.treasures = d.treasures;
    else if (done && s.chest === undefined) missing.push(`Scenario ${no}: was the chest opened?`);
  } else if (s.chest) throw new Error(`Scenario ${no} has no chest`);
  if (s.random_item) {
    if (!d.loot?.['random-item-treasure']) throw new Error(`Scenario ${no} has no random item`);
    o.random_item_treasure = true;
  }
  if (done && d.prompt) {
    if (s.answer) o.promptChoice = s.answer;
    else missing.push(`Scenario ${no}: answer to the tracker question "${d.prompt}"`);
  }
  if (done && d.choices) {
    const chosen = (s.unlocks || []).filter(n => d.choices.includes(n));
    if (chosen.length) o.choice = chosen.join(',');
    else missing.push(`Scenario ${no}: which scenarios did it unlock?`);
  }
  if (done) {
    const won = [...(d.achievements_awarded || []), ...(d.achievements_awarded_by_choice?.[s.answer - 1] || [])];
    for (const a of won) out['achievement-' + a] = {awarded: true, count: (out['achievement-' + a]?.count || 0) + 1};
  }
  out['scenario-fh-' + no] = o;
}
if (missing.length) { console.error('MISSING\n' + missing.join('\n')); process.exit(2); }
for (const [name, id] of Object.values(GEAR)) if (built.includes(name)) out['overlay-fh-' + id] = {present: true};
out['sheet-fh'] = {itemDesigns: Object.fromEntries((state.items || []).map(i => [i, true]))};
out['migrated-donations-sheet-fh'] = true;
console.log('https://frosthaven-storyline.com/tracker/#/shared/1/local/' + LZ.compressToEncodedURIComponent(JSON.stringify(out)) + '/story/fh');
