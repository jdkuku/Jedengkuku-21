// CHAPTER 1 of a Karton film. This start works with any script: two shots, two people who talk. Replace it with your own shots, one after the other.
// Patterns to copy: films/karton_template/web/k1.js (short, commented), films/heat_purge (a whole Short), films/walnut (a whole long-form film). Helpers: docs/KARTON.md
import { at, TM, S, io, kam, TA, GG, lagay, tayo, bigkas, nagsasalita, gy, araw, UMAGA } from './all.js';

// const W = { hoy: at('Hoy!'), gulong: at('gulong', 12) };   // times of the words that matter; gestures hang on these
const Z = -6.4, half = TM.dur / 2, put = (n, x, z, P, o = {}) => lagay(n, [x, gy(x, z), z], P, o);
const s1 = (t) => { araw(t, UMAGA, { at: [0, 0, Z], R: 6 }); kam(t, [[0, [1.0, 1.25, Z + 4.4], [0, 1.02, Z], 44, .02], [half, [.6, 1.3, Z + 3.8], [0, 1.05, Z], 43, 0]], { h: .010 });
  put('dodong', -.50, Z, nagsasalita(bigkas(t, 0, half, { saya: 1 }), { ...tayo(TA.dodong, t), L: GG.baywang, R: { p: [.60, 1.02 + .05 * S(t * 3)], b: 1, k: 'bukas', a: .6 } }, { turn: .2, eye: 'bilog' }));
  put('junjun', .55, Z + .15, { ...tayo(TA.junjun, t, { s: .5 }), F: { turn: -.5, eye: 'bilog', mouth: 'ngiti', look: [-.4, .5] }, R: GG.baywang }); return { f: [0, 1, Z], b: .4 }; };
const s2 = (t) => { araw(t, UMAGA, { at: [0, 0, Z], R: 6 }); kam(t, [[half, [-.5, 1.1, Z + 3.4], [.3, .95, Z], 40, -.01], [TM.dur, [-.2, 1.12, Z + 2.9], [.35, .97, Z], 40, .01]], { h: .008 }); const k = io(t, half + .2, half + .5);
  put('junjun', .45, Z + .15, nagsasalita(bigkas(t, half, TM.dur - .2), { ...tayo(TA.junjun, t), L: GG.baywang, R: { p: [.58, .6 + .6 * k], b: k > .5 ? -1 : 1, k: 'bukas', a: 1.1 } }, { turn: -.1, eye: 'bilog' }));
  put('dodong', -.65, Z - .5, { ...tayo(TA.dodong, t), F: { turn: .5, eye: 'hati', mouth: 'ngisi', look: [.4, -.3] }, L: GG.baywang }); return { f: [.4, 1, Z], b: .5 }; };
export const SHOTS = [[0, s1], [half, s2]]; void at;
