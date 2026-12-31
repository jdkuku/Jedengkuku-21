// pictures of the new props
import { camera, render, setDof } from './gfx.js'; import { NONE, C, place, M4, M4 as m4 } from './stage.js'; import { mundo } from './k1.js'; import { tayo, siwang } from './arko.js'; import * as G from './gamit4.js'; import { AX, BX } from './lugar.js'; import { pinto } from './arko.js';
export const TOTAL = 9; const cam = (p, l, v) => { camera.position.set(...p); camera.up.set(0, 1, 0); camera.lookAt(...l); camera.fov = v; camera.updateProjectionMatrix(); camera.updateMatrixWorld(true); camera.matrixWorldInverse.copy(camera.matrixWorld).invert(); };
export const frame = (f) => { NONE(); C.g.visible = false; const t = 2 + f * .13; mundo(t, { at: f < 4 ? [0, 0, 2.5] : [AX, 0, 0], R: 5 }); tayo(f === 5 ? { init: .8 } : {}); let d = 2;
  const M = [G.MX, G.MY, G.MZ];
  if (f < 3) { G.mesa.visible = true; const q = [{}, { sag: .02, crack: .9 }, { v: .62, crack: 1, out: .01 }][f], y = G.tabla(q); G.bigat.visible = true; G.bigat.position.set(M[0], M[1] + y, M[2]); cam([.15, M[1] + .35, M[2] + 1.5], [0, M[1] + .18, M[2]], 36); d = 1.5; }
  if (f === 3) { G.mesa.visible = true; G.munti(); G.bigat.visible = true; G.bigat.position.set(M[0], M[1] + G.MT, M[2]); G.agos(G.agosM, t, { H: .55 }); cam([.15, M[1] + .35, M[2] + 1.7], [0, M[1] + .24, M[2]], 36); d = 1.7; }
  if (f === 4) { G.andamyo.visible = true; G.karatula(9, 1, 2); G.agos(G.agosL, t); cam([AX + .3, 1.3, 4.6], [AX, 1.25, 0], 42); d = 4.6; }
  if (f === 5 || f === 6) { G.ipatong(t, [-1, -1, [-1, -1, -1, -1], -1]); G.sukatin(0, 9, 0, 20, [AX - .8, 2.95, .6], .8, .55); G.sukatin(1, 9, 0, 20, [AX + .8, 2.95, .6], .8, .55); G.ituro(0, [AX - .9, 2.0, .5], Math.PI / 2, 1); G.ituro(1, [AX + .9, 2.0, .5], -Math.PI / 2, 1, 1); if (f === 6) G.tumubo(1); cam([AX + .4, 1.7, 5.6], [AX, 1.6, 0], 46); d = 5.6; }
  if (f === 7) { pinto({ crack: 1, sag: 1 }); G.saklolo.visible = true; G.lipad(2, .5, 0, 1, [BX - 1, 1.2, 2], [BX + 1, 1.2, 2]); cam([BX + .3, 1.3, 4.6], [BX, 1.25, 0], 42); d = 4.6; }
  if (f === 8) { G.kalso1.visible = true; place(G.kalso1, m4([AX, 1.2, 1.5])); G.sako1.visible = true; place(G.sako1, m4([AX + .6, 1.0, 1.5], [0, 1.57, 0])); cam([AX + .3, 1.2, 3.2], [AX + .2, 1.1, 1.5], 40); d = 1.7; }
  setDof(d, .2); render(f, null); }; void siwang; void M4;
