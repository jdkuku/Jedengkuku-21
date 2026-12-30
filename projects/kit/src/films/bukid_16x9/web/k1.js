// A long-form (16:9) example in the second world, the open field with the tree and the old car: film.json has "world": "bukid" and "car": true.
// Here people walk with trip(): legs of [from, to, [[x, z], ...], {run, yaw}] seconds and places; go() gets it as g.
import { at, shot, V, PI, ss, lerp, win, known, trip, orb, go, tip, light, WX, rain, bolts, flick, camera, TREE, gy } from './stage.js';
const T = { han: at('hanggang'), dil: at('dumilim'), tak: at('"Takbo!'), bag: at('bagyo!') };
const P = { bong: [-6.2, 1.0, .25], tess: [-5.35, .7, 0], nestor: [-4.5, 1.0, -.25] }, look = V(5, 6.5, -5);
// ---------- 1: a quiet noon, then the light goes ----------
shot(0, [{ u: 0, ...orb([-5.3, 1.05, .8], -.30, .05, 5.4, 36) }, { u: 1, ...orb([-5.3, 1.10, .8], .16, .10, 5.0, 36) }], (t) => {
  const k = ss(T.han, T.dil + .5, t); light(t, { k: .9 * k, wall: lerp(.06, 2.6, k), wind: lerp(.15, .5, k) }, { at: [-5, 0, 0], R: 9 });
  known({ bong: P.bong, tess: P.tess, nestor: P.nestor }); const H = tip(.35, 1.35), up = [[0, 'cam'], [T.dil - .05, look, .35]];
  go('bong', t, { at: P.bong, E: [[0, 'bliss'], [T.dil, 'gasp']], look: up, L: [[-1, 'hip']], R: [[-1, 'belly'], [T.dil, 'rest', .3]] });
  go('tess', t, { at: P.tess, E: [[0, 'smile'], [T.dil + .05, 'worry']], look: up, R: [[-1, 'hip'], [T.dil + .05, 'cheek', .3]], L: [[-1, 'hip']] });
  go('nestor', t, { at: P.nestor, E: [[0, 'smile'], [T.dil + .1, 'squint']], look: up, hat: H.lift, R: H.R });   // Mang Nestor lifts his hat for a moment
  return { f: 'tess', b: .4 };
});
// ---------- 2: lightning, rain, everybody runs ----------
const s2 = T.tak - .08, R = Object.fromEntries(Object.entries(P).map(([k, [x, z]], i) => [k, trip([x, z, PI / 2], [[s2 + .12 + .05 * i, s2 + 3.2, [[x + 3.0, z + .7], [x + 7.5, 2.3 + .25 * i]], { run: 1 }]])]));
shot(s2, [{ u: 0, p: [-2.6, 1.0, 5.6], l: [-4.9, 1.05, .8], v: 42 }, { u: 1, p: [-1.0, 1.2, 6.2], l: [-2.4, 1.0, .8], v: 44 }], (t) => {
  const fl = flick(t, s2 + .04); bolts[0].set(fl); light(t, WX.storm, { at: [-3, 0, 0], R: 10, fl }); rain(t, .8, [-3, 0, 1]);
  for (const [k, e] of [['bong', 'dread'], ['tess', 'shout'], ['nestor', 'shout']]) go(k, t, { g: R[k], E: [[0, e]], open: k === 'bong' ? null : .8, look: [[0, V(12, 1.2, 1)]], ...(k === 'bong' ? { talk: [[T.tak, 99]] } : {}) });
  return { f: 'tess', b: .3 };
}, { hh: 1.6, shake: [[s2 + .04, .02, .4]] });
void camera; void TREE; void gy; void win;
