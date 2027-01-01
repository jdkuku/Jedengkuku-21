// what every shot shares: spoken word and letter times, loudness of the voice, props that hide themselves.
// The shots and people of the Torpedo Short are used again here: they ask for `at` and must get that film's own times (a table of numbers), this film asks for `sa`.
import { THREE, scene, clamp } from './gfx.js'; import { noFx } from './fx2.js';
export const TM = await (await fetch(new URL('timing.json', import.meta.url))).json(); const nz = (s) => s.toLowerCase().replace(/[^a-z0-9'ñ-]/g, ''), WL = TM.words.map((o) => nz(o.w));
/** start of a phrase, searched from the last `sec` on; e = 1 gives its end */ export const sa = (ph, sec = 0, e = 0) => { const p = ph.split(' ').map(nz); for (let i = 0; i < WL.length; i++) if (TM.words[i].s >= sec - .02 && p.every((x, j) => WL[i + j] === x)) return e ? TM.words[i + p.length - 1].e : TM.words[i].s; throw new Error('no phrase ' + ph + ' after ' + sec); };
const LUMA = await (await fetch(new URL('luma.json', import.meta.url))).json(); /** times of the old film: the same call gives the same number as there */ export const at = (ph, sec = 0, e = 0) => { const v = LUMA[[ph, sec, e].join('|')]; if (v == null) throw new Error('luma: ' + [ph, sec, e].join('|')); return v; };
/** [new time, old time] pairs -> the old film's time at t */ export const habi = (t, K) => { let i = 0; while (i < K.length - 2 && t > K[i + 1][0]) i++; const [a, b] = K[i], [c, d] = K[i + 1]; return b + (t - a) * (d - b) / (c - a); };
export const env = (t) => TM.env?.[clamp(Math.round(t * 30), 0, TM.env.length - 1)] || 0, say = (t) => clamp(.10 + env(t) * 1.12);
export const extra = []; /** a thing hidden unless a shot shows it */ export const prop = (g) => { g.visible = false; extra.push(g); return g; };
export const NONE = () => { for (const g of extra) g.visible = false; noFx(); }; export const C = { g: new THREE.Group() }; scene.add(C.g);
