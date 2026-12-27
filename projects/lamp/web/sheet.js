// design sheet: every character front-on with an expression, on a plain warm backdrop
import { THREE, scene, camera, render, setGrade, setDof, mat } from './gfx.js'; import { Toon } from './cast.js'; import { CAST } from './cast2.js';
export const TOTAL = 20; scene.background = new THREE.Color('#ffd98c').convertSRGBToLinear();
scene.background = new THREE.Color('#ffcf73'); const hemi = new THREE.HemisphereLight('#e3ecff', '#b9a68a', 1.7); scene.add(hemi); const sun = new THREE.DirectionalLight('#fff3dc', 2.6); sun.position.set(-3, 6, 6); sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048); Object.assign(sun.shadow.camera, { left: -4, right: 4, top: 4, bottom: -4 }); sun.shadow.normalBias = .02; sun.shadow.radius = 4; scene.add(sun);
const fl = new THREE.Mesh(new THREE.CircleGeometry(12, 40), mat('#f3b95a')); fl.rotation.x = -Math.PI / 2; fl.receiveShadow = true; fl.userData.nd = 'skip'; scene.add(fl);
const T = {}; for (const k in CAST) T[k] = new Toon(scene, CAST[k]);
// frames: 4 per character = full body, then three expression close-ups
const S = {
  lito: [{ ex: 'smile', R: 'wave', L: 'hip', hr: -.05 }, { ex: 'joy' }, { ex: 'sly', L: 'hang', R: 'chin' }, { ex: 'calm' }],
  rosa: [{ ex: 'smirk', R: 'point', L: 'hip', lean: -.05 }, { ex: 'laugh', open: 1 }, { ex: 'tease', open: .5, R: 'mouth', L: 'hang' }, { ex: 'gasp', L: 'cheek', R: 'cheek' }],
  tanod: [{ ex: 'stern', L: 'hip', R: 'hip' }, { ex: 'puzzled', R: 'chin' }, { ex: 'shock' }, { ex: 'bigsmile' }],
  bebang: [{ ex: 'joy', R: 'up', L: 'hip' }, { ex: 'shock' }, { ex: 'laugh', open: 1 }, { ex: 'wow' }],
  balut: [{ ex: 'bigsmile', L: 'hip', R: 'wave' }, { ex: 'puzzled' }, { ex: 'gasp' }, { ex: 'joy' }] };
const O = Object.keys(S);
export const frame = (f) => { const k = O[Math.floor(f / 4)], i = f % 4; for (const n in T) T[n].root.visible = n === k; T[k].pose({ x: 0, ry: i ? 0 : .12, ...S[k][i] });
  const top = new THREE.Box3().setFromObject(T[k].root).max.y, h = Math.min(top, k === 'bebang' ? 1.3 : k === 'rosa' ? 2.02 : 1.98), full = i === 0; const y = full ? h * .5 : h - (k === 'bebang' ? .33 : .42), span = full ? h * 1.12 : (k === 'bebang' ? .82 : 1.05); const d = 6; camera.position.set(0, y + .12, d); camera.lookAt(0, y, 0); camera.aspect = 9 / 16;
  camera.fov = 2 * Math.atan(span * (full ? .5 : .5 * 16 / 9) / d) * 180 / Math.PI; camera.updateProjectionMatrix(); camera.updateMatrixWorld(); setGrade({ sat: .98, con: 1.05, gam: .84, vig: 0, bloom: .2 }); setDof(d, 0); render(f, null); };
