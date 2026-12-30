// lists the modules a film really uses: node kitlib.mjs <web dirs, first wins, joined by :> <start files...>
import fs from 'fs'; import path from 'path';
const P = process.argv[2].split(':').map((d) => path.resolve(d, 'web')), seen = new Map();
const find = (u) => P.map((r) => path.join(r, u)).find((x) => fs.existsSync(x));
const go = (u) => { if (seen.has(u)) return; const p = find(u); if (!p) return; seen.set(u, p); if (!/\.(js|html)$/.test(u) || u.includes('three.')) return; const s = fs.readFileSync(p, 'utf8'); for (const m of s.matchAll(/(?:from\s*|import\s*\(?\s*|src=|url\()['"`]?([^'"`$)]+?\.(?:js|ttf))['"`)]/g)) go(path.normalize(path.join(path.dirname(u), m[1]))); };
process.argv.slice(3).forEach(go); for (const [u, p] of seen) console.log(u + '\t' + path.relative(process.cwd(), p));
