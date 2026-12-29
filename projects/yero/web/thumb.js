// thumbnail: Mang Ramon and the fence he cut full of holes stand; Toto's solid one comes down. The headline is added by ../../bote/thumb.py.
import { THREE, scene, camera, render, setGrade, setDof, faceTint } from './gfx.js'; import { T, PI } from './h.js'; import * as SK from './sky.js'; import * as Land from './land.js'; import * as Li from './light.js'; import * as F from './fence.js'; import * as Fx from './stage.js'; import { hold } from './open.js'; import './rest.js';
export const TOTAL = 4; const V = (x, y, z) => new THREE.Vector3(x, y, z), CX = 0, FK = 1.44;
const gc = document.createElement('canvas'); gc.width = gc.height = 1024; { const c = gc.getContext('2d'), n = 18; for (let i = 0; i < n; i++) { const a = i / n * 2 * PI + .1, w = .088; c.beginPath(); c.moveTo(512, 512); c.lineTo(512 + 510 * Math.cos(a - w), 512 + 510 * Math.sin(a - w)); c.lineTo(512 + 510 * Math.cos(a + w), 512 + 510 * Math.sin(a + w)); const r = c.createRadialGradient(512, 512, 30, 512, 512, 505); r.addColorStop(0, 'rgba(255,238,150,.95)'); r.addColorStop(.55, 'rgba(255,214,80,.55)'); r.addColorStop(1, 'rgba(255,190,50,0)'); c.fillStyle = r; c.fill(); } }
const tx = new THREE.CanvasTexture(gc); tx.colorSpace = THREE.SRGBColorSpace; const rays = new THREE.Mesh(new THREE.PlaneGeometry(7, 7), new THREE.MeshBasicMaterial({ map: tx, transparent: true, opacity: .55, depthWrite: false, fog: false })); rays.userData.nd = 'skip'; scene.add(rays);
const dark = new THREE.Mesh(new THREE.PlaneGeometry(4.6, 2.5), new THREE.MeshBasicMaterial({ color: '#16233f', fog: false })); dark.userData.nd = 'skip'; scene.add(dark);
{ const p = F.toto.o.paint.tex, c = p.image; c.getContext('2d').clearRect(0, 0, c.width, c.height); p.needsUpdate = true; } // only a slice of SOLID! would show beside his hair
const Vs = [{ ex: 'smirk', nx: 'shock', mad: 0 }, { ex: 'sly', nx: 'gasp', mad: 0 }, { ex: 'sly', nx: 'roar', mad: 1 }, { ex: 'tease', nx: 'shock', mad: 0 }];
export const frame = (f) => { const s = Vs[f % 4], t = 27.9; Fx.NONE(); F.left.g.visible = F.right.g.visible = Land.wallG.visible = false;
  { const g = F.ramon; for (let i = 0; i < 3; i++) g.all(i, 1); g.g.scale.setScalar(FK); g.g.position.set(-.06 - F.FW * FK, 0, 0); dark.position.set(-.06 - 2.35, 1.30, -.30); }
  { const g = F.toto; g.bulge(.05, t); g.g.scale.setScalar(1.12); g.g.rotation.set(.06, 0, -.36); g.g.position.set(-.02, .42, -.02); }
  const A = { x: -.435, z: .95 }, N0 = { x: .395, z: 1.02 };
  const M = Fx.go('ramon', t, 1, { ...A, ry: .14, ex: s.ex, look: [.35, 0], hy: .12, hp: .02, hr: -.05, open: .5, blink: 0, L: 'hip', R: [.13, .20, .40] }); M.hat.rotation.x = -.20; hold(M, 1, .75, .75);
  const N = Fx.go('toto', t, 2, { ...N0, ry: -.14, ex: s.nx, mad: s.mad, look: [-.2, .3], hy: -.10, hp: .04, hr: .10, open: 1, blink: 0, L: 'head', R: 'head', lean: .06 }); N.pomp.rotation.set(.10, 0, .24);
  Fx.leaves(t, 26, 9, [.2, 1.7, -.6], [4, 2.0, 3]);
  camera.position.set(CX, 1.56, 5.45); camera.fov = 32; camera.up.set(0, 1, 0); camera.lookAt(CX, 1.67, .9); camera.updateProjectionMatrix(); camera.updateMatrixWorld(true); camera.matrixWorldInverse.copy(camera.matrixWorld).invert();
  rays.position.set(CX, 1.45, -1.3); rays.quaternion.copy(camera.quaternion); Li.set(t, 'day', 'storm', .25, { at: [CX, 1, .8], wall: 1.9, wind: .8, blow: 22, R: 3.2 }); faceTint.value.setRGB(.99, .99, 1); SK.dome?.position.copy(camera.position);
  setGrade({ sat: 1.24, con: 1.13, gam: .80, vig: .22, bloom: .24 }); setDof(4.3, 0); render(f, null, 0); };
