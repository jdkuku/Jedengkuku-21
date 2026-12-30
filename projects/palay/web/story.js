// The whole film: picks the shot for a moment, sets the camera, lets the shot act, renders.
// The film's own film.json names the chapter files: {"chapters": ["k1", "k2"]}. ?ch=k1 loads only some of them (faster tests).
import { camera, render, setDof, Q } from './gfx.js';
import { SH, NONE, C, aim, prevVP, TM, focusOn, WH } from './stage.js';
const FILM = await (await fetch(new URL('film.json', import.meta.url))).json();
for (const n of Q.get('ch') ? Q.get('ch').split(',') : FILM.chapters) await import(`./${n}.js`);
SH.sort((a, b) => a.t - b.t);
SH.forEach((s, i) => { s.t1 = s.end ?? (SH[i + 1] ? SH[i + 1].t : TM.dur); });
export const TOTAL = Math.round(TM.dur * 30);
console.log('CUTS ' + SH.map((s) => Math.ceil((s.t - 5e-6) * 30)).join(','));
export const frame = (f) => {
  const t = f / 30 + 5e-6; let i = SH.length - 1; while (i > 0 && t < SH[i].t) i--;
  const S = SH[i]; NONE(); C.g.visible = !!FILM.car;
  // as: the last shot can look through the camera of the very first shot, time shifted, so that the film loops
  const Z = S.as ? SH[0] : S, d = S.as || 0, pv = prevVP(Z, S.as ? t - d - 1 / 60 : Math.max(S.t, t - 1 / 60));
  aim(Z, t - d); const o = S.act(t, S) || {}; aim(Z, t - d);
  const fo = o.f ?? S.f; setDof(typeof fo === 'string' ? focusOn(fo) : typeof fo === 'function' ? fo(t) : fo ?? 6, o.b ?? S.b ?? .6);
  if (Q.get('log')) console.log(f, S.t.toFixed(2), Object.entries(WH).map(([k, v]) => k + ' ' + v.toArray().map((x) => x.toFixed(2)).join(',')).join(' | '));
  render(f, pv, .8);
};
