// CHAPTER 1 of the Karton template: flat cut-out people in the realistic street. Start your own film with  python kit.py new <name>  and copy the patterns from here.
// A chapter exports SHOTS: [start second, (t) => { light; camera; people; return { f: focus, b: blur }; }]. Everything is a function of the time t: the same t always gives the same picture.
import { at, TM, PI, S, io, bo, lerp, clamp, mixp, pulso, kam, TA, KA, GG, D, tungo, lagay, bigkas, nagsasalita, lakad, takbo, haba, tayo, tawa, upuin, kilosB, kaway, gy, araw, UMAGA, ulan } from './all.js';

// ---------- when the words are spoken: every gesture hangs on one of these ----------
const W = { lolo: at('Lolo!', 2), wala: at('Wala'), ulan: at('ulan!'), ulanE: at('ulan!', 0, 1), nat: at('Natawa'), hindi: at('Hindi'), tum: at('Tumingala'), big: at('biglang'), bum: at('bumuhos!'), l2: at('Lolo…', at('bumuhos!')), pah: at('pahiram'), end: TM.dur };

// ---------- small helpers of this film ----------
const put = (n, x, z, P, o = {}) => lagay(n, [x, gy(x, z) + (o.dy || 0), z], P, o);                 // stand somebody on the ground
const blink = (t, s = 0) => ((t * .31 + s) % 1) < .04 ? 1 : 0;                                       // eyes shut now and then
/** the flattened carton held over the head with both hands: drawn in the axes of the trunk, so it leans with the body */
const bubong = (P, t, wet = 0) => ({ ...P, L: { p: [.74, 1.73], b: -1, k: 'hawak', a: 1.5, z: 'h' }, R: { p: [.74, 1.73], b: -1, k: 'hawak', a: 1.5, z: 'h' }, harap: (g, T) => g.at(0, T.th + 1.07 + .012 * S(t * 9), .04 * S(t * 4.5), 1.15, 1.15, () => { D.bubong(g); if (wet) for (let i = 0; i < 7; i++) { const q = (t * 3.1 + i * .37) % 1, X = -.8 + i * .27; g.ln([[X, .14 + q * .10], [X + (i % 2 ? .07 : -.07) * q, .17 + q * .16]], .016 * (1 - q) + .004, 'rgba(235,244,255,.9)'); } }) });
/** the neighbours behind: everybody has something to do, nobody just stands */
const kapit = (t, tingin = 0, skip = '') => { const F = (s, o = {}) => ({ turn: s * tingin, eye: blink(t, s * .3 + .5) ? 'guhit' : 'bilog', mouth: 'ngiti', ...o });
  if (!skip.includes('dodong')) { const u = t * 1.5, h = Math.max(0, S(u * 2 * PI)); put('dodong', -2.05, -10.6, { ...tayo(TA.dodong, t, { s: .3 }), F: F(.5, { look: [0, -.6] }), R: { p: [.52, lerp(.72, 1.42, h)], b: -1, k: 'hawak', a: 1.2 + .5 * h, z: 'h', under: (g) => D.martilyo(g) }, L: { p: [.36, .62], b: 1, k: 'hawak', a: .4 } }); }      // hammers
  if (!skip.includes('bebang')) put('bebang', 1.75, -10.9, { ...tayo(TA.bebang, t, { s: .7 }), lean: .10 * S(t * 2.6), F: F(-.5), R: { p: [.44 + .16 * S(t * 2.6), .66], b: 1, k: 'hawak', a: -1.3, z: 'h', under: (g) => D.walis(g, 1.05) }, L: { p: [.30, .96], b: 1, k: 'hawak', a: -.6 } });   // sweeps
};

// ---------- shot 1: Lolo Amboy walks towards us under his carton, the camera goes along ----------
const V1 = haba(TA.amboy) / .78, z1 = (t) => -9.4 + V1 * t * 1.15;          // one walking cycle in .78 s: the feet never slide, because the phase comes from the metres gone
const s1 = (t) => { const z = z1(t), x = -.25; araw(t, UMAGA, { at: [0, 0, z - .6], R: 6 }); kapit(t, .4);
  kam(t, [[0, [1.55, 1.05, z + 4.3], [-.05, 1.16, z], 47, .02], [W.lolo, [1.05, 1.30, z + 3.5], [-.12, 1.26, z], 45, 0]], { h: .012 });
  const go = tungo(x, z, .16, 1), u = (z + 9.4) / haba(TA.amboy); put('amboy', x, z, bubong(lakad(TA.amboy, u, go.dir, { tilt: go.tilt, F: { eye: blink(t) ? 'guhit' : 'hati', mouth: 'sipol' } }), t)); return { f: [x, 1.2, z], b: .5 }; };

// ---------- shot 2: Junjun calls to him. The lips follow the letters (bigkas), the body follows the voice ----------
const JX = .42, JZ = -6.2;
const s2 = (t) => { araw(t, UMAGA, { at: [JX, 0, JZ], R: 5 }); kapit(t, .2, 'bebang'); const q = bigkas(t, W.lolo, W.ulanE, { saya: 1, brow: [.05, .10], g: 1.2 }), up = bo(t, W.ulan - .10, .22, 1.8);
  kam(t, [[W.lolo - .1, [.70, 1.10, JZ + 2.9], [JX - .02, .98, JZ], 40, -.02], [W.nat, [.55, 1.14, JZ + 2.45], [JX - .02, 1.00, JZ], 39, .012]], { h: .008 });
  const arm = kilosB(t, [[0, { p: [.42, .40], b: 1, k: 'kamao', a: 3.4 }], [W.lolo - .05, kaway(t, { hz: 2.4 })], [W.wala - .05, { p: [.62, 1.02], b: 1, k: 'bukas', a: .6 }], [W.ulan - .05, { p: [.58, 1.52], b: -1, k: 'bukas', a: 1.3 }]]);
  put('junjun', JX, JZ, nagsasalita(q, { ...tayo(TA.junjun, t), lean: .05 * S(t * 2.3), hop: .07 * pulso(t, W.lolo, .10, .16), L: GG.baywang, R: arm }, { turn: -.18, eye: 'bilog', look: [-.3, .15 + .5 * up] })); return { f: [JX, 1, JZ], b: .5 }; };

// ---------- shot 3: the whole corner laughs: one drops to the ground, one folds over ----------
const s3 = (t) => { araw(t, UMAGA, { at: [0, 0, -7.2], R: 6 }); const a = t - W.nat; kam(t, [[W.nat - .05, [.95, 1.80, -1.7], [.0, .95, -7.0], 46, .02], [W.hindi, [.55, 1.55, -2.1], [0, .93, -7.0], 46, -.01]], { h: .010 });
  const face = (o = {}) => ({ eye: 'pikit', mouth: 'tawa', open: .55 + .45 * Math.abs(S(t * 11)), ...o });
  { const c = TA.berto, k = upuin(c, a - .25, .20), q = tawa(c, t, .8); put('berto', -.72, -7.3, { ...q, hip: k + .03 * q.b, F: face(), fl: [lerp(-.22, -.62, clamp(k * 2)), .03, .2, -1], fr: [lerp(.22, .62, clamp(k * 2)), .03, .2, 1], L: KA.dibdib, R: { p: [.30, .40], b: 1, k: 'lambot', a: 2.6 } }); }      // his legs give way
  put('junjun', .68, -6.9, { ...tawa(TA.junjun, t, 1.1, { s: 2 }), F: face({ sweat: 1 }), L: KA.dibdib, R: { p: [.92, 1.02], b: -1, k: 'turo', a: .1 } });
  put('dodong', .0, -8.9, { ...tawa(TA.dodong, t, 1, { s: 1, d: -1 }), F: face(), R: KA.ulo, L: KA.dibdib }); put('bebang', -1.75, -9.5, { ...tawa(TA.bebang, t, .8, { s: 3 }), F: face(), R: { p: [.20, 1.10], b: -1, k: 'tigil', a: 2.0 }, L: KA.dibdib }); return { f: [0, 1, -7], b: .25 }; };

// ---------- shot 4: Lolo: violet with anger, calm again, and a look up ----------
const LX = -.15, LZ = -5.6;
const s4 = (t) => { const dim = io(t, W.tum, W.big + .1); araw(t, { a: 'day', b: 'storm', k: .55 * dim, wall: 1.5 * dim, wind: .2 }, { at: [LX, 0, LZ], R: 5 }); kapit(t, .1);
  const mad = io(t, W.hindi + .05, W.hindi + .22) * (1 - io(t, W.tum - .35, W.tum - .05)), up = io(t, W.tum - .02, W.tum + .25);
  kam(t, [[W.hindi - .05, [.28, 1.16, LZ + 2.5], [LX, 1.20, LZ], 44, .02], [W.tum - .1, [.12, 1.20, LZ + 2.05], [LX, 1.24, LZ], 43, 0, 'v'], [W.big, [.02, .98, LZ + 2.0], [LX, 1.34, LZ], 46, -.012]], { h: .007, uga: [[W.hindi + .06, .010]] });
  put('amboy', LX, LZ, bubong({ ...tayo(TA.amboy, t), x: .012 * mad * S(t * 47), h: [0, .03 * up, .05 * up], F: { turn: lerp(.25, -.05, up), eye: mad > .4 ? 'galit' : up > .5 ? 'bilog' : 'hati', look: [0, .9 * up], mouth: mad > .4 ? 'ngipin' : up > .5 ? 'ngisi' : 'linya', brow: mad > .4 ? [-.03, -.32] : [.04 * up, .1 * up], mad } }, t)); return { f: [LX, 1.2, LZ], b: .55 }; };

// ---------- shot 5: the rain. Everybody runs, he walks on ----------
const s5 = (t) => { const a = t - W.big; araw(t, 'storm', { at: [0, 0, -6.5], R: 7, gain: [1.34, 1.36, 1.42] }); ulan(t, io(t, W.big - .05, W.big + .15), { wet: io(t, W.big, W.bum + .5) });
  kam(t, [[W.big - .05, [1.9, 2.5, -1.7], [-.05, .90, -6.4], 46, .03], [W.l2, [1.4, 1.9, -2.2], [-.05, .95, -6.4], 46, -.01]], { h: .012, uga: [[W.big, .02]] });
  const run = (n, x0, z0, vx, vz, s, P = {}) => { const d = Math.hypot(vx, vz) * a, x = x0 + vx * a, z = z0 + vz * a, go = tungo(x, z, vx, vz); put(n, x, z, { ...takbo(TA[n], d / haba(TA[n], 1) + s, go.dir, { tilt: go.tilt * .6, F: { eye: 'pikit', mouth: 'ngipin' } }), ...P }); };
  const cover = { L: { p: [.34, 1.66], b: -1, k: 'bukas', a: 2.1 }, R: { p: [.34, 1.66], b: -1, k: 'bukas', a: 2.1 } };
  run('dodong', .55, -9.6, -1.9, -.3, .2, cover); run('bebang', 1.5, -8.9, -2.0, -.8, .6, cover); run('berto', -1.1, -7.5, -.5, 1.5, .1, cover); run('junjun', .55, -7.0, .10, 1.5, .4, cover);
  const z = -5.9 + V1 * .5 * a, go = tungo(-.35, z, .1, 1); put('amboy', -.35, z, bubong(lakad(TA.amboy, (z + 5.9) / haba(TA.amboy), go.dir, { tilt: go.tilt, F: { eye: 'saya', mouth: 'sipol' } }), t, 1)); return { f: [-.35, 1, z], b: .25 }; };

// ---------- shot 6: "Lolo… pahiram ng karton!" ----------
const s6 = (t) => { araw(t, 'storm', { at: [0, 0, -5.6], R: 5, gain: [1.34, 1.36, 1.42] }); ulan(t, 1, { at: [0, 0, -4], near: 1.2 }); const q = bigkas(t, W.l2, W.end - .2, { brow: [.07, .22], g: .9 }), pl = io(t, W.pah - .1, W.pah + .15);
  kam(t, [[W.l2 - .05, [.30, 1.18, -1.75], [.06, 1.10, -5.6], 47, .015], [W.end, [.20, 1.20, -2.05], [.08, 1.12, -5.6], 47, -.01]], { h: .008 });
  put('amboy', -.40, -5.75, bubong({ ...tayo(TA.amboy, t), F: { turn: lerp(.1, .55, io(t, W.l2 + .1, W.l2 + .35)), eye: t > W.pah + .5 ? 'saya' : 'hati', mouth: 'ngisi', look: [.5, -.3] } }, t, 1));
  put('junjun', .52, -5.45, nagsasalita(q, { ...tayo(TA.junjun, t, { s: .4 }), x: .010 * S(t * 41), lean: .05, hip: .06, L: { p: mixp([.34, .50], [.16, .78], pl), b: 1, k: 'lambot', a: 2.4 }, R: { p: mixp([.34, .50], [.16, .84], pl), b: 1, k: 'lambot', a: 2.4 } }, { turn: -.45, eye: 'lungkot', look: [-.5, .5], sweat: 2, st: (t * 1.4) % 1 })); return { f: [.1, 1.1, -5.6], b: .4 }; };

export const SHOTS = [[0, s1], [W.lolo - .10, s2], [W.nat - .05, s3], [W.hindi - .05, s4], [W.big - .05, s5], [W.l2 - .05, s6]];
