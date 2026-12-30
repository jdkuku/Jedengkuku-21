// reference pictures of the kit: ?mode=people every person, ?mode=poses every hand pose, ?mode=faces every expression (film.json with "world": "kalsada")
import { camera, render, setDof, Q } from './gfx.js'; import { NONE, C, A, ST, EXPR, go } from './stage.js'; import { araw, UMAGA } from './kalye.js'; import { tonio, rico } from './tauhan.js';
const mode = Q.get('mode'), Z = -9.2, skip = new Set(['walk', 'pump']), L = { people: Object.keys(A), poses: Object.keys(ST).filter((k) => !skip.has(k)), faces: Object.keys(EXPR) }[mode];
export const TOTAL = L.length; console.log('NAMES ' + L.join(','));
const cam = (p, l, v) => { camera.position.set(...p); camera.up.set(0, 1, 0); camera.lookAt(...l); camera.fov = v; camera.updateProjectionMatrix(); camera.updateMatrixWorld(true); camera.matrixWorldInverse.copy(camera.matrixWorld).invert(); };
export const frame = (f) => { NONE(); C.g.visible = false; const n = L[f % L.length], t = 1.4, one = (k, o) => ({ tonio, rico })[k] ? ({ tonio, rico })[k](t, o) : go(k, t, o); araw(t, UMAGA, { at: [0, 0, Z], R: 3.5 }); const o = { at: [0, Z, .06], noblink: 1, look: [[0, 'cam']] };
  if (mode === 'people') { cam([0, 1.0, Z + 4.4], [0, .96, Z], 31); one(n, { ...o, E: [[0, 'smile']], L: [[-1, 'rest']], R: [[-1, 'wave']] }); }
  if (mode === 'poses') { cam([0, 1.05, Z + 3.9], [0, 1.02, Z], 32); rico(t, { ...o, E: [[0, 'smile']], L: [[-1, n]], R: [[-1, n]] }); }
  if (mode === 'faces') { cam([0, 1.26, Z + 2.6], [0, 1.24, Z], 24); rico(t, { ...o, E: [[0, n]], mad: ['rage', 'roar', 'scold'].includes(n) ? 1 : 0, L: [[-1, 'rest']], R: [[-1, 'rest']] }); }
  setDof(4, .3); render(f, null, 0); };
