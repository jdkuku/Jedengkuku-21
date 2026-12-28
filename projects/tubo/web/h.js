// shared timing + acting helpers: word cues, keyframes, hand tracks, idle life
import { scene, Q, clamp, lerp, ss, rng } from './gfx.js'; import { Toon } from './cast.js'; import { CAST } from './cast2.js';
export const TM = await (await fetch('timing.json')).json(); export const norm = (s) => s.toLowerCase().replace(/[^a-z']/g, '');
/** start time of the n-th occurrence of a word at/after time `from` */ export const w = (x, from = 0, end = false) => { const k = TM.words.find((o) => norm(o.w) === norm(x) && o.s >= from - .01); if (!k) throw new Error('no word ' + x); return end ? k.e : k.s; };
export const env = (t) => TM.env[clamp(Math.round(t * 30), 0, TM.env.length - 1)] || 0;
export const T = {}; for (const k in CAST) T[k] = new Toon(scene, CAST[k]); export const PI = Math.PI;
// ---------- helpers ----------
export const eio = (x) => { x = clamp(x); return x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2; }; export const eo = (x) => 1 - Math.pow(1 - clamp(x), 3);
export const mixv = (a, b, k) => Array.isArray(a) ? a.map((v, i) => lerp(v, b[i], k)) : lerp(a, b, k);
/** keyframes [[t, value], ...] smooth between */ export const kf = (t, K, e = (x) => ss(0, 1, x)) => { if (t <= K[0][0]) return K[0][1]; for (let i = 1; i < K.length; i++) if (t < K[i][0]) return mixv(K[i - 1][1], K[i][1], e((t - K[i - 1][0]) / (K[i][0] - K[i - 1][0]))); return K[K.length - 1][1]; };
export const st = (t, K) => { let v = K[0][1]; for (const [a, b] of K) if (t >= a) v = b; return v; };
/** hand pose track */ export const hd = (t, K, d = .22) => { let a = K[0][1], out = a; for (let i = 1; i < K.length; i++) if (t >= K[i][0]) { const k = eio((t - K[i][0]) / (K[i][2] || d)); out = k >= 1 ? K[i][1] : { a: out, b: K[i][1], t: k }; } return out; };
/** last scene -> finale: everybody runs from the old place (P) to the new one while MV.k goes 0..1 */ export const MV = { k: 1, P: { nestor: [-.66, 0, .72, 0], bong: [2.30, 0, .40, -.80], tess: [-1.22, 0, .22, .55], kiko: [.80, 0, .98, -.75], puring: [-1.62, 0, .86, .60] } }, mv = (n, p) => { if (MV.k >= 1) return p; const a = MV.P[n], k = MV.k; return { ...p, x: lerp(a[0], p.x, k), y: lerp(a[1], p.y || 0, k), z: lerp(a[2], p.z, k), ry: lerp(a[3], p.ry || 0, k), hop: (p.hop || 0) + .16 * Math.sin(k * PI) }; };
/** 1 inside [a, b] with soft edges */ export const seg = (t, a, b, r = .16) => ss(a - r / 2, a + r / 2, t) * (1 - ss(b - r / 2, b + r / 2, t));
export const hop = (t, t0, h = .12, d = .32) => { const k = (t - t0) / d; return k > 0 && k < 1 ? h * 4 * k * (1 - k) : 0; }; export const squ = (t, t0, a = .12) => { const k = t - t0; return k < -.12 || k > .5 ? 0 : k < 0 ? a * ss(-.12, 0, k) : a * Math.exp(-k * 9) * Math.cos(k * 26); };
export const blink = (t, s) => { const p = 2.1 + (s * .37) % 1.3, q = (((t + s * .71) % p) + p) % p; return q < .10 ? 1 : 0; };
export const dart = (t, s, a = .5) => { const n = Math.floor((t + s * .3) / .7), r = rng((n + 3) * 77 + s * 131); return [(r() - .5) * 2 * a, (r() - .5) * a]; };
export const life = (t, s) => ({ hr: .035 * Math.sin(t * 1.9 + s) + .02 * Math.sin(t * 3.7 + s * 2), side: .02 * Math.sin(t * 1.5 + s * 1.7), sx: .012 * Math.sin(t * 1.5 + s * 1.7), blink: blink(t, s) }); export const add = (a, b) => { const o = { ...a, ...b }; for (const k of ['hr', 'side', 'sx', 'hop']) if (a[k] !== undefined && b[k] !== undefined) o[k] = a[k] + b[k]; return o; };
export const ground = (z) => z > 2.85 && z < 4.35 ? .12 : z < 1.05 && z > 0 ? .045 : 0;
