// acting maths: keyed tracks with weight, smooth paths, soft noise, matrix helpers
import { THREE, clamp, lerp, ss, rng } from './gfx.js';
export { clamp, lerp, ss, rng }; export const PI = Math.PI;
export const V = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z);
const E = { io: (x) => x * x * (3 - 2 * x), io3: (x) => x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2, o: (x) => 1 - Math.pow(1 - x, 3), i: (x) => x * x * x, l: (x) => x,
  /** goes a little past the mark and settles */ b: (x) => { const c = 1.7; return 1 + (c + 1) * Math.pow(x - 1, 3) + c * Math.pow(x - 1, 2); },
  /** first a small move the other way */ a: (x) => { const y = x * x * (3 - 2 * x); return y - .16 * Math.sin(Math.min(1, x / .45) * PI) * (1 - x); } };
export const ease = (n, x) => E[n || 'io'](clamp(x));
export const mix = (a, b, k) => Array.isArray(a) ? a.map((v, i) => lerp(v, b[i], k)) : lerp(a, b, k);
/** [[t, value, ease into this key], ...]; stops at every key */
export const key = (t, K) => { if (t <= K[0][0]) return K[0][1]; for (let i = 1; i < K.length; i++) if (t < K[i][0]) return mix(K[i - 1][1], K[i][1], ease(K[i][2], (t - K[i - 1][0]) / (K[i][0] - K[i - 1][0]))); return K[K.length - 1][1]; };
/** the same keys, but flowing through them (camera paths): cubic Hermite, still at both ends; a key with a third value 0 also comes to rest */
export const flow = (t, K) => { const n = K.length; if (t <= K[0][0]) return K[0][1]; if (t >= K[n - 1][0]) return K[n - 1][1]; let i = 1; while (t >= K[i][0]) i++; const a = K[i - 1], b = K[i], h = b[0] - a[0], u = (t - a[0]) / h;
  const arr = Array.isArray(a[1]), g = (q, d) => arr ? q[1][d] : q[1], tan = (j, d) => { if (j === 0 || j === n - 1 || K[j][2] === 0) return 0; const p = K[j - 1], q = K[j], r = K[j + 1], s0 = (g(q, d) - g(p, d)) / (q[0] - p[0]), s1 = (g(r, d) - g(q, d)) / (r[0] - q[0]); return s0 * s1 <= 0 ? 0 : 2 * s0 * s1 / (s0 + s1); /* harmonic mean: never overshoots */ };
  const one = (d) => { const u2 = u * u, u3 = u2 * u; return (2 * u3 - 3 * u2 + 1) * g(a, d) + (u3 - 2 * u2 + u) * h * tan(i - 1, d) + (3 * u2 - 2 * u3) * g(b, d) + (u3 - u2) * h * tan(i, d); }; return arr ? a[1].map((_, d) => one(d)) : one(0); };
/** 1 between a and b with soft edges r */ export const win = (t, a, b, r = .2, r2 = r) => ss(a, a + r, t) * (1 - ss(b - r2, b, t));
/** soft irregular drift, -1..1, about f changes a second */ export const drift = (t, f, seed) => { const x = t * f + seed * 17.3, i = Math.floor(x), h = (n) => { const s = Math.sin(n * 127.1 + seed * 311.7) * 43758.5453; return (s - Math.floor(s)) * 2 - 1; }, u = x - i, k = u * u * u * (u * (u * 6 - 15) + 10); return lerp(h(i), h(i + 1), k); };
/** ringing after a hit at t0: size a, f swings a second, dies out in about d seconds */ export const ring = (t, t0, a, f = 3, d = .5) => t < t0 ? 0 : a * Math.exp(-(t - t0) / d * 3) * Math.sin((t - t0) * f * 2 * PI);
/** average of fn over the time around t: gives lag (all behind) or a smooth body path (both sides) */ export const blur = (fn, t, a, b, n = 9) => { let s = null; for (let i = 0; i < n; i++) { const v = fn(t + lerp(a, b, i / (n - 1))), w = 1 + Math.cos((i / (n - 1) * 2 - 1) * PI) * .92; if (!s) s = { v: v.map((x) => x * w), w }; else { v.forEach((x, j) => s.v[j] += x * w); s.w += w; } } return s.v.map((x) => x / s.w); };
export const M4 = (p, r = [0, 0, 0], s = 1, o = 'YXZ') => new THREE.Matrix4().compose(V(...p), new THREE.Quaternion().setFromEuler(new THREE.Euler(r[0], r[1], r[2], o)), typeof s === 'number' ? V(s, s, s) : V(...s));
export const mulM = (...m) => m.reduce((a, b) => a.multiply(b), new THREE.Matrix4());
/** from one place to another: positions blend (with an optional bow through the air), turns blend the short way */
export const blendM = (A, B, k, bow = null) => { if (k <= 0) return A.clone(); if (k >= 1) return B.clone(); const p = V(), q = new THREE.Quaternion(), s = V(), p2 = V(), q2 = new THREE.Quaternion(), s2 = V(); A.decompose(p, q, s); B.decompose(p2, q2, s2); p.lerp(p2, k); if (bow) p.addScaledVector(V(...bow), Math.sin(k * PI)); return new THREE.Matrix4().compose(p, q.slerp(q2, k), s.lerp(s2, k)); };
/** put an object at a world matrix, whatever its parent is */ export const place = (o, W) => { o.parent.updateWorldMatrix(true, false); const m = o.parent.matrixWorld.clone().invert().multiply(W); m.decompose(o.position, o.quaternion, o.scale); o.updateMatrix(); };
export const pt = (M, p) => V(...p).applyMatrix4(M); export const dirOf = (M, d) => V(...d).transformDirection(M);
/** turn a hand so its fingers point along f and its palm faces n */ export const face2 = (f, n) => { const y = f.clone().normalize(), z = n.clone().addScaledVector(y, -n.dot(y)); if (z.lengthSq() < 1e-6) z.set(0, 0, 1).addScaledVector(y, -y.z); z.normalize(); return new THREE.Quaternion().setFromRotationMatrix(new THREE.Matrix4().makeBasis(y.clone().cross(z), y, z)); };
