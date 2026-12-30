// CHAPTER 1 of the template film. Copy the film with  python kit.py new <name>  and write your own shots here.
// A shot = when it starts, where the camera is, and what everybody does at the time t (seconds). Nothing is random: the same t gives the same picture.
import { at, shot, V, PI, ss, gy, lerp, clamp, ease, win, ring, key, M4, mulM, place, known, WH, pointAt, tip, hahandusay, upo, dust } from './stage.js';
import { araw, UMAGA } from './kalye.js';                 // the village street and its light
import { tonio, rico, lakad } from './tauhan.js';         // the two leads and walking with planted feet
import { tao } from './tao.js';                           // people in the background, one line each
import { manok, ilagay } from './manok.js';               // the hen
import { go } from './stage.js';                          // go(name, t, {...}) poses anybody else

// ---------- when the words are spoken: every gesture hangs on one of these ----------
const T = { tawa: at('Biglang'), hoy: at('Hoy!'), ano: at('Anong'), mt: at('Mang Tonio…', 3), may: at('may manok'), sal: at('salakot') };

// ---------- things that are the same in several shots ----------
const street = (t, look) => {                             // light, houses and neighbours: call it in every shot
  araw(t, UMAGA, { at: [0, 0, -7], R: 8 });
  tao(t, [
    ['rosa', 'walis', -3.4, -10.9, 1.1, { to: look }],    // name, what they do, x, z, turn, options
    ['nena', 'nood', -3.5, -8.0, 1.3, { to: look, e: 'wow' }],
    ['totoy', t > T.tawa ? 'talon' : 'nood', -3.0, -7.2, 1.4, { to: look, e: 'joy' }],
    ['kap', 'baywang', -3.5, -5.0, 1.6, { to: look, e: 'puzzled' }],
  ]);
};
/** the hen rides on the salakot: first pose her, then put her on the hat (r.HT = the hat in the world) */
const hen = (t, flap = 0) => (r) => {
  ilagay(manok, t, 0, 0, 0, { tingin: .5 * Math.sin(t * 2.1), flap });
  place(manok, mulM(r.HT, M4([0, .235, -.01], [.05, .5 + .06 * Math.sin(t * 3), 0], .86)));
};
const walkZ = (t) => -10.6 + .95 * t, walk = lakad(walkZ, -.35, { S: .40 });   // z of the walk at any time

// ---------- shot 1: Mang Tonio comes walking, the camera goes along ----------
shot(0,
  [{ u: 0, p: [1.75, 1.05, 2.9], l: [-.45, 1.08, 0], v: 46 },  // u 0..1 = through the shot, p = camera, l = looks at, v = lens (degrees)
   { u: 1, p: [1.35, 1.30, 3.2], l: [-.42, 1.14, 0], v: 44 }],
  (t) => {
    street(t, V(-.3, 1.2, walkZ(t)));
    const hat = tip(.75, 1.75);                            // lifts his hat a little at .75 s, puts it back at 1.75 s
    tonio(t, { ...walk.at(t), E: [[0, 'smile'], [1.5, 'bliss']], look: [[0, 'cam']], lean: .05, hat: (q) => .45 * hat.lift(q), props: hen(t, win(t, .9, 1.6, .15)), R: hat.R, L: [[-1, 'walk']] });
    dust.rise(t, 0, [-.35, .02, walkZ(t) - .4], { rise: .12, life: .9, r0: .02, r1: .10, col: '#b59f7c', a: .22, spread: .08 });
    return { f: 'tonio', b: .5 };                          // focus on him, b = how blurred the rest is
  },
  { track: (t) => [0, 0, walkZ(t)] });                     // the camera keys above move along with him

// ---------- shot 2: the whole corner laughs: one topples over, one sits down ----------
const RX = 1.05, RZ = -6.4;
shot(T.tawa - .08,                                         // cut just before the word
  [{ u: 0, p: [1.75, 1.35, -3.2], l: [.86, .98, RZ], v: 52 },
   { u: 1, p: [1.60, 1.15, -2.5], l: [.86, .84, RZ], v: 53 }],
  (t) => {
    const him = V(-.35, 1.3, -5.2); street(t, him);
    rico(t, { at: [RX, RZ, -.35], E: [[0, 'laugh']], open: .5 + .5 * Math.abs(Math.sin(t * 10)), noblink: 1, look: [[0, him]], lean: .10 + .07 * Math.sin(t * 9), L: [[-1, 'belly']], R: [[-1, pointAt(him)]] });
    const t0 = T.tawa + .35;                               // the moment he lets go; flat = the ground he lands on (a little lower: he lies on his back)
    go('jomar', t, { at: [.12, RZ + .15, .5], flat: gy(.12, RZ + .15) - .13 * ss(.10, .40, t - t0), ...hahandusay(t, t0) });
    go('lito', t, { at: [1.68, RZ - .35, -.25], ...upo(t, T.tawa + .55, 'lito') });
    return { f: 'rico', b: .35 };
  }, { hh: 1.3 });                                         // hh = how much the hand-held camera breathes

// ---------- shot 3: he turns violet with anger, then white again ----------
const TZ = -5.2, stand = { at: [-.35, TZ, .55] };
shot(T.hoy - .10,
  [{ u: 0, p: [.75, 1.30, TZ + 3.0], l: [-.34, 1.42, TZ], v: 46 },
   { u: 1, p: [.60, 1.36, TZ + 2.6], l: [-.34, 1.46, TZ], v: 46 }],
  (t) => {
    street(t, V(-.3, 1.2, TZ)); known({ rico: [RX, RZ + 2.2] });   // where Rico is, for the looks
    const mad = win(t, T.hoy - .05, T.ano + .55, .18, .40);         // 0 = white, 1 = violet
    tonio(t, { ...stand, E: [[0, 'rage'], [T.ano + .5, 'puzzled']], mad, talk: [[T.hoy, T.mt - .15]], look: [[0, V(1.1, 1.2, -2.8)]], lean: .10 * mad, sq: .05 * ring(t, T.hoy, 1, 5, .3), hop: .05 * win(t, T.hoy, T.hoy + .22, .08), props: hen(t, .5 * mad),
      R: [[-1, 'fist'], [T.ano + .05, 'shrug', .25]], L: [[-1, 'fist'], [T.ano + .05, 'shrug', .25]] });
    return { f: 'tonio', b: .55 };
  }, { shake: [[T.hoy, .018, .35]] });                     // shake: [when, how strong, how long]

// ---------- shot 4: Rico tells him; the eyes go up; the hen answers ----------
shot(T.mt - .08,
  [{ u: 0, p: [1.25, 1.25, TZ + 4.3], l: [.14, 1.12, TZ], v: 45 },
   { u: 1, p: [.95, 1.35, TZ + 3.7], l: [.08, 1.24, TZ], v: 45 }],
  (t) => {
    street(t, V(-.3, 1.5, TZ)); known({ tonio: [-.35, TZ, 0, 1], rico: [.60, TZ - .05] });
    const top = V(-.35, 1.98, TZ);                         // the hen's place
    rico(t, { at: [.60, TZ - .05, -.55], E: [[0, 'grin'], [T.sal, 'laugh']], talk: [[T.mt, 99]], look: [[0, 'tonio'], [T.may, top, .3]], R: [[-1, 'hip']], L: [[-1, 'chest'], [T.may - .05, pointAt(top), .28, [-.08, .05, .05]]], lean: .04 });
    tonio(t, { ...stand, at: [-.35, TZ, .35], E: [[0, 'puzzled'], [T.sal - .1, 'gasp'], [T.sal + .75, 'grin']], look: [[0, 'rico'], [T.sal - .15, V(-.30, 2.6, TZ + .8), .3], [T.sal + .75, 'cam', .3]], props: hen(t, win(t, T.sal + .1, T.sal + .9, .1)), L: [[-1, 'hip']], R: [[-1, 'rest'], [T.sal + .02, 'cheek', .28, [.1, 0, .05]]] });
    return { f: 'tonio', b: .3 };
  });
void PI; void lerp; void clamp; void ease; void key; void WH;
