#!/usr/bin/env node
// Find an entity/relationship order for a Mermaid erDiagram with as few line
// crossings as possible (and no lines running through a box).
// Mermaid's ER layout cannot be positioned directly; it only depends on the
// order of entities and relationships in the source and on `direction`.
// This script renders many shuffled orders in a headless browser, counts
//   - pairs of relationship lines that cross
//   - lines that run through a box they do not connect
// and keeps the smallest diagram with the fewest problems.
//
// Usage: node er_layout_search.cjs <input.mmd> [iterations=300] [output.mmd]
// Needs puppeteer and mermaid (npm). Paths can be set with PUPPETEER_PATH and
// MERMAID_JS; otherwise they are resolved with require.resolve.
// Input format: `erDiagram`, then entities (one line each, optional `{ … }`
// block on the following lines, closing `}` on its own line), then
// relationship lines containing `}o--o{` (or any other cardinality).

const fs = require('fs');
const path = require('path');
const [, , input, itersArg, outArg] = process.argv;
if (!input) { console.error('Usage: node er_layout_search.cjs <input.mmd> [iterations] [output.mmd]'); process.exit(1); }
const iters = +(itersArg || 300);
const output = outArg || input.replace(/\.mmd$/, '') + '_best.mmd';
const puppeteer = require(process.env.PUPPETEER_PATH || 'puppeteer');
const mermaidJs = process.env.MERMAID_JS || require.resolve('mermaid/dist/mermaid.min.js');

const src = fs.readFileSync(input, 'utf8').split('\n').filter(l => l.trim() && !/^\s*direction\s/.test(l));
const ents = [], rels = []; let cur = null;
for (const l of src.slice(1)) {
  if (/[|}o][|o]?--[|o][|{o]?|\.\./.test(l) && l.includes(':')) rels.push(l);
  else if (cur) { cur.push(l); if (l.trim() === '}') cur = null; }
  else { cur = [l]; ents.push(cur); if (!l.trim().endsWith('{')) cur = null; }
}
const shuffle = a => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
const inter = (a, b, c, d) => {
  const den = (b[0] - a[0]) * (d[1] - c[1]) - (b[1] - a[1]) * (d[0] - c[0]);
  if (Math.abs(den) < 1e-9) return false;
  const t = ((c[0] - a[0]) * (d[1] - c[1]) - (c[1] - a[1]) * (d[0] - c[0])) / den;
  const u = ((c[0] - a[0]) * (b[1] - a[1]) - (c[1] - a[1]) * (b[0] - a[0])) / den;
  return t > 0 && t < 1 && u > 0 && u < 1;
};

(async () => {
  const browser = await puppeteer.launch({ args: ['--no-sandbox'] });
  const page = await browser.newPage();
  await page.setContent('<html><body><div id=c></div></body></html>');
  await page.addScriptTag({ path: mermaidJs });
  await page.evaluate(() => mermaid.initialize({ startOnLoad: false }));
  let best = null;
  for (let i = 0; i < iters; i++) {
    const dir = i === 0 ? 'TB' : (Math.random() < 0.5 ? 'TB' : 'LR');
    const E = i === 0 ? ents : shuffle(ents), R = i === 0 ? rels : shuffle(rels);
    const text = `erDiagram\n  direction ${dir}\n` + E.map(e => e.join('\n')).join('\n') + '\n' + R.join('\n') + '\n';
    let res;
    try {
      res = await page.evaluate(async (t, id) => {
        const { svg } = await mermaid.render('g' + id, t);
        const c = document.getElementById('c'); c.innerHTML = svg;
        const paths = [...c.querySelectorAll('path[class*="relationshipLine"]')];
        const polys = paths.map(pa => { const L = pa.getTotalLength(), M = pa.getScreenCTM(), pts = [];
          for (let s = 0; s <= 40; s++) { const q = pa.getPointAtLength(L * s / 40).matrixTransform(M); pts.push([q.x, q.y]); } return pts; });
        const nodes = [...c.querySelectorAll('g[id*="entity-"]')].filter(g => /entity-[^-]+-\d+$/.test(g.id)).map(g => {
          const r = g.getBoundingClientRect(); return { id: g.id.match(/entity-([^-]+)-\d+$/)[1], x: r.x, y: r.y, w: r.width, h: r.height }; });
        const bb = c.querySelector('svg').viewBox.baseVal;
        return { polys, nodes, ids: paths.map(p => p.id), w: bb.width, h: bb.height };
      }, text, i);
    } catch (e) { console.error('Render error:', e.message.split('\n')[0]); process.exit(2); }
    const P = res.polys, G = res.ids.map(d => d.replace(/cyclic-special.*/, 'cyc'));
    let crossings = 0, through = 0;
    for (let x = 0; x < P.length; x++) for (let y = x + 1; y < P.length; y++) {
      if (G[x] === G[y]) continue; let hit = false;
      for (let s = 3; s < P[x].length - 4 && !hit; s++) for (let r = 3; r < P[y].length - 4; r++) if (inter(P[x][s], P[x][s + 1], P[y][r], P[y][r + 1])) { hit = true; break; }
      if (hit) crossings++;
    }
    P.forEach((pl, ix) => {
      const ends = [...res.ids[ix].matchAll(/entity-([^-_]+)/g)].map(m => m[1]);
      for (const nd of res.nodes) { if (ends.includes(nd.id)) continue;
        if (pl.some(([x, y]) => x > nd.x + 2 && x < nd.x + nd.w - 2 && y > nd.y + 2 && y < nd.y + nd.h - 2)) through++; }
    });
    const score = through * 1e6 + crossings * 1e5 + res.w * res.h / 1000;
    if (!best || score < best.score) {
      best = { score, crossings, through, text };
      console.log(`try ${i}: crossings ${crossings}, lines through boxes ${through}, size ${Math.round(res.w)}x${Math.round(res.h)}`);
    }
  }
  fs.writeFileSync(output, best.text);
  console.log(`Best: crossings ${best.crossings}, lines through boxes ${best.through} -> ${output}`);
  await browser.close();
})();
