// small mesh helpers of this film (the yard itself is in yard.js)
import { THREE, scene, mat, hullMat, texOf } from './gfx.js';
const V = (x, y, z) => new THREE.Vector3(x, y, z);
export const mesh = (geo, m, par = scene, p = [0, 0, 0], r = [0, 0, 0], o = {}) => { const a = new THREE.Mesh(geo, m); a.position.set(...p); a.rotation.set(...r); a.castShadow = o.cast ?? true; a.receiveShadow = o.recv ?? true; if (o.nd) a.userData.nd = o.nd; par.add(a); if (o.hull) { const h = new THREE.Mesh(geo, hullMat); h.userData.nd = 'skip'; a.add(h); a.userData.nd = 'char'; } return a; };
export const grp = (par = scene, p = [0, 0, 0], ry = 0) => { const g = new THREE.Group(); g.position.set(...p); g.rotation.y = ry; par.add(g); return g; };
export const box = (w, h, d) => new THREE.BoxGeometry(w, h, d);
/** box with uv in metres / t */
export const tbox = (w, h, d, t = 1) => { const g = box(w, h, d), uv = g.attributes.uv, D = [[d, h], [d, h], [w, d], [w, d], [w, h], [w, h]]; for (let f = 0; f < 6; f++) for (let k = 0; k < 4; k++) { const i = f * 4 + k; uv.setXY(i, uv.getX(i) * D[f][0] / t, uv.getY(i) * D[f][1] / t); } return g; };
export const uvp = (w, h, t = 1.1) => { const g = new THREE.PlaneGeometry(w, h), uv = g.attributes.uv; for (let i = 0; i < 4; i++) uv.setXY(i, uv.getX(i) * w / t, uv.getY(i) * h / t); return g; };
export const cyl = (a, b, h, n = 14) => new THREE.CylinderGeometry(a, b, h, n), sph = (r, a = 20, b = 14) => new THREE.SphereGeometry(r, a, b);
export const tubeG = (pts, r, n = 24, k = 8, closed = false) => new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts.map((p) => V(...p)), closed), n, r, k, closed);
export const tm = (t, c = '#ffffff', o = {}) => mat(c, { map: t, brush: .10, ...o });
