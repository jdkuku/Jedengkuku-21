// node render.mjs <outdir> <a-b|1,2,3> [w=1080] [step=1] [extra query]   (RESUME=1 skips finished frames; JOB=i/n renders every n-th slice)
import { createRequire } from 'module'; const { chromium } = createRequire(import.meta.url)('playwright'); import http from 'http'; import fs from 'fs'; import path from 'path'; import { fileURLToPath } from 'url';
const [, , out, spec, w = '1080', step = '1', extra = ''] = process.argv; fs.mkdirSync(out, { recursive: true });
// PROJ=<project dir>[:<second dir>] puts those projects' web/ in front of this one (first one wins, the rest of the engine is shared)
const roots = [...(process.env.PROJ || '').split(':'), path.dirname(fileURLToPath(import.meta.url))].filter(Boolean).map((d) => path.join(path.resolve(d), 'web')), [ji, jn] = (process.env.JOB || '0/1').split('/').map(Number);
let F = []; for (const p of spec.split(',')) { if (p.includes('-')) { const [a, b] = p.split('-').map(Number); for (let f = a; f <= b; f += +step) F.push(f); } else F.push(+p); } F = F.filter((_, i) => i % jn === ji);
const MIME = { '.js': 'text/javascript', '.html': 'text/html', '.ttf': 'font/ttf', '.json': 'application/json' };
const srv = http.createServer((q, s) => { const u = decodeURIComponent(q.url.split('?')[0]), p = roots.map((r) => path.join(r, u)).find((x, i) => x.startsWith(roots[i]) && fs.existsSync(x)); if (!p) { s.writeHead(404); return s.end(); } s.writeHead(200, { 'Content-Type': MIME[path.extname(p)] || 'application/octet-stream' }); fs.createReadStream(p).pipe(s); }).listen(0, '127.0.0.1');
await new Promise((r) => srv.on('listening', r));
const b = await chromium.launch({ args: process.env.GPU ? ['--ignore-gpu-blocklist'] : ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
const pg = await b.newPage(); pg.on('console', (m) => console.log('PAGE', m.text())); pg.on('pageerror', (e) => console.log('ERR', e.message));
await pg.goto(`http://127.0.0.1:${srv.address().port}/index.html?w=${w}${extra}`); await pg.waitForFunction(() => window.ready || window.err, null, { timeout: 120000 });
if (await pg.evaluate(() => window.err)) { await b.close(); srv.close(); process.exit(1); }
const t0 = Date.now(); let n = 0;
for (const f of F) { const fn = path.join(out, `f${String(f).padStart(4, '0')}.jpg`); if (process.env.RESUME && fs.existsSync(fn)) continue;
  const d = await pg.evaluate((f) => { window.renderFrame(f); return document.getElementById('c').toDataURL('image/jpeg', 0.95); }, f); fs.writeFileSync(fn + '.tmp', Buffer.from(d.split(',')[1], 'base64')); fs.renameSync(fn + '.tmp', fn); n++; }
console.log(`done ${n} frames ${((Date.now() - t0) / Math.max(n, 1) / 1000).toFixed(2)} s/frame`); await b.close(); srv.close();
