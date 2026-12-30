// no kites either: empty groups with the names stage.js expects
import { THREE } from './gfx.js';
const none = (par) => { const g = new THREE.Group(); g.tails = []; par.add(g); return g; }; export const fishKite = none, potKite = none, doorKite = none;
export const sheet = () => new THREE.BufferGeometry(), stick = () => {}; export class Tail { set() {} }
