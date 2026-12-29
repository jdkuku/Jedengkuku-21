import { shot, light, WX, inCar, SEAT, ccam, C, V, A } from './stage.js'; import { split } from './puno.js';
shot(0, [{ p: [-8.6, 1.6, 7.6], l: [-10.4, 3.4, -2.6], v: 52 }], (t) => { split(0); light(t, WX.storm, { at: [-9, 0, -1], R: 9 }); }, { hh: 0 });
shot(1, [{ p: [-8.6, 1.6, 7.6], l: [-10.4, 3.4, -2.6], v: 52 }], (t) => { split(1); light(t, WX.storm, { at: [-9, 0, -1], R: 9 }); }, { hh: 0 });
shot(2, [{ p: [-9.6, 1.6, 2.6], l: [-10.4, 1.9, -2.6], v: 52 }], (t) => { split(1); light(t, WX.storm, { at: [-9, 0, -1], R: 9 }); }, { hh: 0 });
shot(3, [{ p: [-8.6, 1.6, 7.6], l: [-10.4, 3.4, -2.6], v: 52 }], (t) => { split(1, { fresh: 1, glow: 0 }); light(t, WX.sun, { at: [-9, 0, -1], R: 9 }); }, { hh: 0 });
const five = (t) => { inCar('nestor', t, 'FL', {}); inCar('bong', t, 'FR', {}); inCar('tess', t, 'RL', {}); inCar('kiko', t, 'RM', {}); inCar('puring', t, 'RR', {}); };
shot(4, [ccam([1.95, 1.42, 0], [0, 1.12, 0], 42)], (t) => { five(t); light(t, WX.storm, { at: [0, 0, 0], R: 4 }); }, { hh: 0, f: 2 });
shot(5, [ccam([.62, 1.38, 0], [-.4, 1.12, 0], 70)], (t) => { five(t); light(t, WX.storm, { at: [0, 0, 0], R: 4 }); }, { hh: 0, f: 1.2 });
