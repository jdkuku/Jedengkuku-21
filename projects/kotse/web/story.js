// the whole film: picks the shot for a moment, sets the camera, lets the shot act, renders. ?ch=1,2 loads only some chapters
import { THREE, scene, camera, render, setDof, Q } from './gfx.js'; import { SH, NONE, C, aim, prevVP, TM, focusOn, WH } from './stage.js';
const N = (Q.get('ch') || '1,2,3,4,5,6,7,8,9').split(','); for (const n of N) await import(`./k${n}.js`);
SH.sort((a, b) => a.t - b.t); SH.forEach((s, i) => { s.t1 = s.end ?? (SH[i + 1] ? SH[i + 1].t : TM.dur); }); export const TOTAL = Math.ceil(TM.dur * 30) - 1;
export const shots = SH; console.log('SHOTS ' + SH.map((s) => Math.round((s.t + (s.t1 - s.t) * .55) * 30)).join(',')); console.log('CUTS ' + SH.map((s) => Math.ceil((s.t - 5e-6) * 30)).join(','));
export const frame = (f) => { const t = f / 30 + 5e-6; let i = SH.length - 1; while (i > 0 && t < SH[i].t) i--; const S = SH[i]; NONE(); C.salamin(S.cam[0].loob ? .30 : 1); const pv = prevVP(S, Math.max(S.t, t - 1 / 60)); aim(S, t); const o = S.act(t, S) || {}; aim(S, t); const fo = o.f ?? S.f; setDof(typeof fo === 'string' ? focusOn(fo) : typeof fo === 'function' ? fo(t) : fo ?? 6, o.b ?? S.b ?? .8); if (Q.get('log')) console.log(f, (S.t).toFixed(2), Object.entries(WH).map(([k, v]) => k + ' ' + v.toArray().map((x) => x.toFixed(2)).join(',')).join(' | ')); window.POSE || render(f, pv, .8); };
export { THREE, scene, camera };
