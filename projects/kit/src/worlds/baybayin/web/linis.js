// the coast before every shot: splashes off, sky, train and ground as usual, no trampled grass, no hole
import { fxOff } from './fx6.js'; import { ayusin } from './mundo2.js'; import { ayosTren } from './tanaw.js'; import { LINIS, LINISK } from './bukid.js'; import { TAO } from './tauhan3.js';
export const linis = () => { TAO.kapitan.kuha = 0; fxOff(); ayusin(); ayosTren(); LINIS.value.set(0, -500, .001, .001); LINISK.value = 1; };
