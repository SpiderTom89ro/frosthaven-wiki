// Builds a share link for frosthaven-storyline.com from the campaign state.
// Usage: node tracker_link.js state.json fh.json   (needs the npm package lz-string)
// fh.json: resources/js/games/fh.json of github.com/teamducro/gloomhaven-storyline
// state.json: {"scenarios": {"4": {"status": "won", "chest": true, "random_item": 188,
//              "answer": 2, "unlocks": [5, 7, 8]}}, "items": [57, 76, 188]}
// Exit code 2 = facts are missing; they are listed on stderr and no link is printed.
const LZ = require('lz-string'), fs = require('fs');
const [state, game] = process.argv.slice(2, 4).map(f => JSON.parse(fs.readFileSync(f, 'utf8')));
const STATUS = {won: 'complete', running: 'incomplete', unlocked: 'incomplete', lost: 'incomplete', locked: 'blocked'};
const out = {}, missing = [];
for (const [no, s] of Object.entries(state.scenarios)) {
  const d = game.scenarios.find(x => String(x.id) === no);
  if (!d || !STATUS[s.status]) throw new Error(`Scenario ${no}: unknown number or status "${s.status}"`);
  const o = {state: STATUS[s.status]}, done = o.state === 'complete';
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
out['sheet-fh'] = {itemDesigns: Object.fromEntries((state.items || []).map(i => [i, true]))};
out['migrated-donations-sheet-fh'] = true;
console.log('https://frosthaven-storyline.com/tracker/#/shared/1/local/' + LZ.compressToEncodedURIComponent(JSON.stringify(out)) + '/story/fh');
