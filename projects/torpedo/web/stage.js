// what every shot shares, small version for this film: spoken word times, loudness of the voice, props that hide themselves
import { THREE, scene, clamp } from './gfx.js'; import { noFx } from './fx2.js';
export const TM = await (await fetch(new URL('timing.json', import.meta.url))).json(); const nz = (s) => s.toLowerCase().replace(/[^a-z0-9'ñ]/g, ''), WL = TM.words.map((o) => nz(o.w));
/** start of a phrase, searched from the last `sec` on; e = 1 gives its end */ export const at = (ph, sec = 0, e = 0) => { const p = ph.split(' ').map(nz); for (let i = 0; i < WL.length; i++) if (TM.words[i].s >= sec - .02 && p.every((x, j) => WL[i + j] === x)) return e ? TM.words[i + p.length - 1].e : TM.words[i].s; throw new Error('no phrase ' + ph); };
export const env = (t) => TM.env?.[clamp(Math.round(t * 30), 0, TM.env.length - 1)] || 0, say = (t) => clamp(.10 + env(t) * 1.12);
export const extra = []; /** a thing hidden unless a shot shows it */ export const prop = (g) => { g.visible = false; extra.push(g); return g; };
export const NONE = () => { for (const g of extra) g.visible = false; noFx(); }; export const C = { g: new THREE.Group() }; scene.add(C.g);
