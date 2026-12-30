// no car in this film: an empty stand-in, so the shared stage.js of Kotse runs unchanged
import { THREE, scene } from './gfx.js';
export const makeCar = () => { const g = new THREE.Group(); scene.add(g); return { g, reset() {}, at: ([x, y, z]) => new THREE.Vector3(x, y, z).applyMatrix4(g.matrixWorld), salamin() {} }; };
