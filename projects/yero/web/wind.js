// the wind of this film: one strength W.w (0 calm .. 1 storm) and one time; everything that grows or hangs bends with it, always from the field (-z) to the yards (+z)
import { THREE } from './gfx.js'; import { noiseT } from './pbr.js';
export const W = { t: { value: 0 }, w: { value: .12 }, p: { value: 0 }, nT: { value: noiseT } };
/** bend in world space: amp = metres of push per (height / h)^2 at full storm, fl = flutter of single leaves */
export const windM = (m, o = {}) => { const { h = 1, amp = .5, fl = .02, inst = true, y0 = 0, sheen = 0, key = '' } = o, prev = m.onBeforeCompile; m.onBeforeCompile = (s, r) => { prev && prev.call(m, s, r); Object.assign(s.uniforms, { wT: W.t, wW: W.w, wP: W.p, wN: W.nT }); s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nuniform float wT, wW, wP; uniform sampler2D wN;').replace('#include <project_vertex>', `vec4 mvPosition=vec4(transformed,1.);
  #ifdef USE_INSTANCING
   mvPosition=instanceMatrix*mvPosition;
  #endif
  { vec4 w0=modelMatrix*mvPosition; vec3 b0=${inst ? 'vec3(modelMatrix*instanceMatrix[3])' : 'w0.xyz'}; float hh=max(0.,w0.y-(${y0.toFixed(2)}))/${h.toFixed(2)}; float g=textureLod(wN,vec2(b0.x*.021,b0.z*.021-wP*.021*7.),0.).r; float k=wW*(.45+1.1*g)+.05; float a=k*(1.+.18*sin(wT*(3.+4.*wW)+b0.x*.9+b0.z*1.7)); float q=hh*hh/(1.+.55*hh*a); w0.z+=${amp.toFixed(3)}*a*q; w0.x+=${(amp * .55).toFixed(3)}*a*q; w0.y-=${(amp * .42).toFixed(3)}*a*a*q; w0.xyz+=${fl.toFixed(4)}*(.25+wW*1.4)*position.y*vec3(sin(wT*11.+b0.x*23.+b0.y*9.),cos(wT*13.+b0.z*31.),sin(wT*9.+b0.y*17.)); mvPosition=viewMatrix*w0; ${sheen ? `vColor.rgb*=1.+${sheen.toFixed(2)}*(g-.46)*(.35+wW*1.6);` : ''} }
  gl_Position=projectionMatrix*mvPosition;`); }; m.customProgramCacheKey = () => 'wind' + key + [h, amp, fl, inst, y0, sheen].join(); return m; };
