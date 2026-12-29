// design sheet: every character front-on with an expression, on a plain cool backdrop
import { THREE, scene, camera, render, setGrade, setDof, mat } from './gfx.js'; import { Toon } from './cast.js'; import { CAST } from './cast2.js';
export const TOTAL = 8; scene.background = new THREE.Color('#8fd2ff'); const hemi = new THREE.HemisphereLight('#eaf2ff', '#a9b4c4', 1.75); scene.add(hemi); const sun = new THREE.DirectionalLight('#fff6e4', 2.5); sun.position.set(-3, 6, 6); sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048); Object.assign(sun.shadow.camera, { left: -4, right: 4, top: 4, bottom: -4 }); sun.shadow.normalBias = .02; sun.shadow.radius = 4; scene.add(sun);
const fl = new THREE.Mesh(new THREE.CircleGeometry(12, 40), mat('#6fb6ea')); fl.rotation.x = -Math.PI / 2; fl.receiveShadow = true; fl.userData.nd = 'skip'; scene.add(fl);
const T = {}; for (const k in CAST) T[k] = new Toon(scene, CAST[k]);
// frames: 4 per character = full body, then three expression close-ups
const S = {
  ramon: [{ ex: 'calm', R: 'hip', L: 'point', hr: -.04 }, { ex: 'smile' }, { ex: 'sly' }, { ex: 'stern' }],
  toto: [{ ex: 'laugh', open: 1, L: 'belly', R: 'point' }, { ex: 'smirk' }, { ex: 'rage', mad: 1 }, { ex: 'shock' }] };
const O = Object.keys(S), top = { ramon: 1.86, toto: 1.94 };
export const frame = (f) => { const k = O[Math.floor(f / 4)], i = f % 4; for (const n in T) T[n].root.visible = n === k; T[k].pose({ x: 0, ry: i ? 0 : .14, ...S[k][i] });
  const h = top[k], sm = false, full = i === 0, y = full ? h * .5 + .03 : h - (sm ? .33 : .40), span = full ? h * 1.16 : (sm ? .84 : 1.05), d = 6; camera.position.set(0, y + .12, d); camera.lookAt(0, y, 0); 
  camera.fov = 2 * Math.atan(span * (full ? .5 : .5 * 16 / 9) / d) * 180 / Math.PI; camera.updateProjectionMatrix(); camera.updateMatrixWorld(); setGrade({ sat: 1.0, con: 1.05, gam: .84, vig: 0, bloom: .2 }); setDof(d, 0); render(f, null); };
