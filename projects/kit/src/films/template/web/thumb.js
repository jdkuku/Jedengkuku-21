// the picture for the thumbnail: big faces, one idea, room for the headline above. Frame 0, 1 = two versions
import { camera, render, setDof, setGrade } from './gfx.js'; import { NONE, C, M4, mulM, place } from './stage.js';
import { araw, UMAGA } from './kalye.js'; import { tonio, rico } from './tauhan.js'; import { manok, ilagay } from './manok.js';
export const TOTAL = 2; const Z = -9.2;
export const frame = (f) => {
  NONE(); C.g.visible = false; const t = 2.2; araw(t, UMAGA, { at: [0, 0, Z], R: 3.4 });
  tonio(t, { at: [-.34, Z, .12], E: [[0, f ? 'rage' : 'gasp']], mad: f ? 1 : 0, open: 1, noblink: 1, look: [[0, 'cam']], hr: -.05, L: [[-1, 'hip']], R: [[-1, f ? 'fist' : 'cheek']], props: (r) => { ilagay(manok, t, 0, 0, 0, { flap: .9 }); place(manok, mulM(r.HT, M4([0, .235, -.01], [.05, .5, 0], 1))); } });
  rico(t, { at: [.42, Z - .10, -.20], E: [[0, 'laugh']], open: .9, noblink: 1, look: [[0, 'cam']], hr: .10, L: [[-1, 'belly']], R: [[-1, 'aha']] });
  camera.position.set(0, 1.42, Z + 4.3); camera.up.set(0, 1, 0); camera.fov = 40; camera.lookAt(0, 1.66, Z); camera.updateProjectionMatrix(); camera.updateMatrixWorld(true); camera.matrixWorldInverse.copy(camera.matrixWorld).invert();
  setGrade({ sat: 1.24, con: 1.12, gam: .84, vig: .24, bloom: .26 }); setDof(4.2, .3); render(f, null, 0);
};
