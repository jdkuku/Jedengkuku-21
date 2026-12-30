// CHAPTER 1. This start works with any script: two shots, two people. Replace it with your own shots, one after the other.
// Patterns to copy: films/template/web/k1.js (short, commented), films/kariton/web/k1.js (a complete film). Helpers: docs/ENGINE.md
import { at, shot, TM, V, known, win, tip, pointAt } from './stage.js';
import { araw, UMAGA } from './kalye.js'; import { tonio, rico } from './tauhan.js'; import { tao } from './tao.js';

// const T = { hoy: at('Hoy!'), gulong: at('gulong', 12) };   // times of the words that matter; gestures hang on these
const Z = -8.6, TZ = [-.42, Z, .30], RZ = [.52, Z - .05, -.35], half = TM.dur / 2;
const street = (t) => { araw(t, UMAGA, { at: [0, 0, Z], R: 7 }); tao(t, [['rosa', 'walis', -3.4, -11, 1.1, { to: V(0, 1, Z) }], ['kap', 'baywang', -3.5, -7.4, 1.4, { to: V(0, 1, Z) }]]); known({ tonio: TZ, rico: RZ }); };

shot(0, [{ u: 0, p: [1.3, 1.25, Z + 4.4], l: [.05, 1.10, Z], v: 46 }, { u: 1, p: [.7, 1.30, Z + 3.9], l: [.05, 1.16, Z], v: 45 }], (t) => {
  street(t); const hat = tip(.4, 1.4);
  tonio(t, { at: TZ, E: [[0, 'smile']], talk: [[0, half]], look: [[0, 'cam'], [1.6, 'rico', .3]], hat: hat.lift, R: hat.R, L: [[-1, 'hip']] });
  rico(t, { at: RZ, E: [[0, 'puzzled'], [1.5, 'smirk']], look: [[0, 'tonio']], L: [[-1, 'hip']], R: [[-1, 'chin']] });
  return { f: 'tonio', b: .3 };
});
shot(half, [{ u: 0, p: [-.6, 1.25, Z + 4.2], l: [.04, 1.12, Z], v: 46 }, { u: 1, p: [-.2, 1.28, Z + 3.7], l: [.06, 1.16, Z], v: 46 }], (t) => {
  street(t);
  rico(t, { at: RZ, E: [[0, 'grin']], talk: [[half, 99]], look: [[0, 'cam']], L: [[-1, 'shrug']], R: [[-1, 'shrug']] });
  tonio(t, { at: TZ, E: [[0, 'smirk']], look: [[0, 'rico']], L: [[-1, 'cross']], R: [[-1, 'cross']] });
  return { f: 'rico', b: .3 };
});
void at; void win; void pointAt;
