// Renderer, materials and post of the Karton world. Everything up to the targets is the engine's own gfx.js; the picture after it is this world's: true depth, corner shadow (GTAO), contact shadow,
// haze and light standing in the air, a film curve for the world only (the flat people keep their colours), lens blur, glow, grade.
import * as THREE from './lib/three.module.js'; import { ayos, MGA } from './kt_anino.js';
export const Q = new URLSearchParams(window.WORLD_QUERY ?? location.search); // a host page (Remotion) can set WORLD_QUERY
export const AR = +(Q.get('ar') || 9 / 16), W = +(Q.get('w') || 1080), H = Math.round(W / AR), MN = Math.min(W, H); // ar = width / height (portrait by default)
export const canvas = document.getElementById('c');
export const renderer = new THREE.WebGLRenderer({ canvas, antialias: false, preserveDrawingBuffer: true });
renderer.setPixelRatio(1); renderer.setSize(W, H, false);
renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap; renderer.toneMapping = THREE.NoToneMapping;
export const scene = new THREE.Scene();
export const camera = new THREE.PerspectiveCamera(40, AR, 0.05, 600);
export const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
export const lerp = (a, b, t) => a + (b - a) * t;
export const ss = (a, b, x) => { const t = clamp((x - a) / (b - a)); return t * t * (3 - 2 * t); };
export const rng = (s) => () => ((s = (s * 1664525 + 1013904223) >>> 0) / 4294967296);

// ---------- toon materials ----------
const gradTex = (() => { const n = 128, d = new Uint8Array(n * 4); for (let i = 0; i < n; i++) { const x = i / (n - 1), v = 255 * (0.9 * ss(0.46, 0.70, x) + 0.1 * ss(0.6, 1, x)); d.set([v, v, v, 255], i * 4); }
  const t = new THREE.DataTexture(d, n, 1); t.magFilter = t.minFilter = THREE.LinearFilter; t.needsUpdate = true; return t; })();
const brushTex = (() => { const n = 256, c = document.createElement('canvas'); c.width = c.height = n; const g = c.getContext('2d'), r = rng(5); g.fillStyle = '#808080'; g.fillRect(0, 0, n, n);
  for (let i = 0; i < 900; i++) { const x = r() * n, y = r() * n, l = 14 + r() * 40, v = r() < 0.5 ? 0 : 255; g.strokeStyle = `rgba(${v},${v},${v},${0.03 + r() * 0.05})`; g.lineWidth = 2 + r() * 8; g.lineCap = 'round';
    for (const ox of [-n, 0, n]) for (const oy of [-n, 0, n]) { g.beginPath(); g.moveTo(x + ox, y + oy); g.quadraticCurveTo(x + ox + l * 0.5, y + oy + (r() - 0.5) * 10, x + ox + l, y + oy + (r() - 0.5) * 14); g.stroke(); } }
  const t = new THREE.CanvasTexture(c); t.wrapS = t.wrapT = THREE.RepeatWrapping; return t; })();
const patch = (m, o = {}) => { m.onBeforeCompile = (s) => {
  s.uniforms.brushT = { value: brushTex }; s.uniforms.bAmp = { value: o.brush ?? 0.22 }; s.uniforms.bScl = { value: o.bscale ?? 0.9 }; s.uniforms.rimC = { value: new THREE.Color(o.rim ?? '#8d86a8') };
  s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vOP;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvOP = position;');
  s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec3 vOP; uniform sampler2D brushT; uniform float bAmp, bScl; uniform vec3 rimC;')
    .replace('#include <opaque_fragment>', `float ndv_ = abs(dot(normalize(normal), normalize(vViewPosition)));
      outgoingLight *= mix(rimC, vec3(1.), smoothstep(0., .5, ndv_));
      float br_ = texture2D(brushT, (vOP.xy*vec2(1.,.8)+vOP.zz*vec2(.37,.61))*bScl).r; outgoingLight *= 1. + (br_-.5)*bAmp*2.;
      #include <opaque_fragment>`); }; m.customProgramCacheKey = () => 'toonp'; return m; };
const cache = new Map();
export const mat = (color, o = {}) => { const k = color + JSON.stringify({ ...o, map: o.map?.uuid }); if (cache.has(k)) return cache.get(k);
  const { brush, bscale, rim, ...rest } = o; const m = patch(new THREE.MeshToonMaterial({ color, gradientMap: gradTex, ...rest }), { brush, bscale, rim }); cache.set(k, m); return m; };
export const glow = (color) => new THREE.MeshBasicMaterial({ color });
export const texOf = (c, rx = 1, ry = 1) => { const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(rx, ry); t.anisotropy = 8; return t; };
export const cv = (w, h, fn) => { const c = document.createElement('canvas'); c.width = w; c.height = h; fn(c.getContext('2d'), w, h); return c; };

// ---------- character ink (inverted hull) ----------
const hullU = { res: { value: H }, th: { value: 0.3 }, inkC: { value: new THREE.Color('#15100f') } };
export const hullMat = new THREE.ShaderMaterial({ uniforms: hullU, side: THREE.BackSide,
  vertexShader: `uniform float res, th; void main(){ vec3 n = normalize(normalMatrix*normal); vec4 mv = modelViewMatrix*vec4(position,1.); float d = max(-mv.z,.05);
    float pw = d*2.*th/res; float w = min(.0062 + pw*3.6*(res/1920.), .024); mv.xyz += n*w; gl_Position = projectionMatrix*mv; }`,
  fragmentShader: `uniform vec3 inkC; void main(){ gl_FragColor = vec4(inkC,1.); }` });
export const inkCol = hullU.inkC;
// the same ink for very small things: the line shrinks with the object, so it never swallows it
export const hullSmall = hullMat.clone(); hullSmall.uniforms = hullU; hullSmall.vertexShader = hullMat.vertexShader.replace('mv.xyz += n*w;', 'w *= clamp(length(modelMatrix[0].xyz)*.62, .12, 1.); mv.xyz += n*w;');
// white head: never lit by the scene, only a fixed soft shade + a per-scene tint
export const faceTint = { value: new THREE.Color(1, 1, 1) };
/** one lamp that also reaches the white heads (colour black = off): position in the world, colour, reach in metres */ export const headLamp = { p: { value: new THREE.Vector3() }, c: { value: new THREE.Color(0, 0, 0) }, r: { value: 3 } };
export const headMat = new THREE.ShaderMaterial({ uniforms: { tint: faceTint, lampP: headLamp.p, lampC: headLamp.c, lampR: headLamp.r, mad: { value: 0 } },
  vertexShader: `varying vec3 vN, vWN, vW; varying float vY; void main(){ vY = normal.y; vN = normalize(normalMatrix*normal); vWN = normalize(mat3(modelMatrix)*normal); vec4 w = modelMatrix*vec4(position,1.); vW = w.xyz; gl_Position = projectionMatrix*viewMatrix*w; }`,
  fragmentShader: `uniform vec3 tint, lampP, lampC; uniform float lampR, mad; varying vec3 vN, vWN, vW; varying float vY; void main(){ vec3 n = normalize(vN); float s = dot(n, normalize(vec3(-.38,.5,.72)));
    vec3 c = mix(vec3(.50,.49,.60), vec3(.965,.96,.975), smoothstep(-.42,.42,s)); c = mix(c*vec3(.72,.71,.8), c, smoothstep(.0,.42,n.z)); if (mad > 0.) c = mix(c, c*vec3(.60,.25,.90)+vec3(.03,.0,.06)*n.z, smoothstep(-.14,.14,mad*1.32-.16-(vY*.5+.5))); vec3 L = lampP-vW; float ld = length(L), la = smoothstep(-.35,.75,dot(normalize(vWN),L/max(ld,.001)))*pow(clamp(1.-ld/lampR,0.,1.),1.3); gl_FragColor = vec4(c*tint + c*lampC*la,1.); }` });

/** a head of its own that can turn violet with anger: same shared light, own mad 0..1 (rises from the chin) */ export const headMatOwn = () => { const m = new THREE.ShaderMaterial({ vertexShader: headMat.vertexShader, fragmentShader: headMat.fragmentShader }); m.uniforms = { ...headMat.uniforms, mad: { value: 0 } }; return m; };

// ---------- normal/depth pass ----------
const ndVS = `varying vec3 vN; varying float vD; void main(){ vec4 p = vec4(position,1.); vec3 n = normal;
#ifdef USE_INSTANCING
 p = instanceMatrix*p; n = mat3(instanceMatrix)*n;
#endif
 vN = normalize(normalMatrix*n); vec4 mv = modelViewMatrix*p; vD=-mv.z; gl_Position = projectionMatrix*mv; }`;
const ndWorld = new THREE.ShaderMaterial({ side: THREE.DoubleSide, vertexShader: ndVS, fragmentShader: `varying vec3 vN; varying float vD; void main(){ vec3 n=normalize(vN); if(!gl_FrontFacing) n=-n; gl_FragColor=vec4(n*.5+.5,vD); }` });
/** for open ground (object.userData.ndm): no ink, and contact shadows only from things that stand on it; marked by a half-length normal */ export const ndGround = new THREE.ShaderMaterial({ side: THREE.DoubleSide, vertexShader: ndVS, fragmentShader: `varying vec3 vN; varying float vD; void main(){ vec3 n=normalize(vN); if(!gl_FrontFacing) n=-n; gl_FragColor=vec4(n*.25+.5,vD); }` });
const ndChar = new THREE.ShaderMaterial({ side: THREE.DoubleSide, vertexShader: ndVS, fragmentShader: `varying float vD; void main(){ gl_FragColor=vec4(0.,0.,0.,vD); }` });
// ---------- targets ----------
const HF = THREE.HalfFloatType, NF = { minFilter: THREE.NearestFilter, magFilter: THREE.NearestFilter };
const rt = (w, h, o = {}) => new THREE.WebGLRenderTarget(w, h, { type: HF, ...o }), dT = new THREE.DepthTexture(W, H, THREE.FloatType); dT.minFilter = dT.magFilter = THREE.NearestFilter;
const rtC = rt(W, H, { samples: 4, depthTexture: dT }), rtN = rt(W, H, NF), rtI = rt(W, H), rtD = rt(W, H), aw = W >> 1, ah = H >> 1, rtA = rt(aw, ah, NF), rtA2 = rt(aw, ah, NF);
const bw = W >> 2, bh = H >> 2, rtB1 = rt(bw, bh), rtB2 = rt(bw, bh), rtS1 = rt(bw, bh), rtS2 = rt(bw, bh);
const fsCam = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1), fsG = new THREE.PlaneGeometry(2, 2);
const VS = `varying vec2 vUv; void main(){ vUv=uv; gl_Position=vec4(position.xy,0.,1.); }`;
const pass = (u, fsh) => { const s = new THREE.Scene(); const m = new THREE.Mesh(fsG, new THREE.ShaderMaterial({ uniforms: u, vertexShader: VS, fragmentShader: fsh, depthTest: false, depthWrite: false })); m.frustumCulled = false; s.add(m); s.u = u; return s; };
const res = { value: new THREE.Vector2(W, H) }, U = { dp: { value: dT }, res, pj: { value: new THREE.Vector4() }, iv: { value: new THREE.Matrix4() }, cp: { value: new THREE.Vector3() }, Lv: { value: new THREE.Vector3() }, Lw: { value: new THREE.Vector3() }, fr: { value: 0 } };
/** what the light of the hour sets: see light.js */ const mundo = { usok: .01, taas: 14, sinag: .03, lw: 1, ao: 1, dikit: 1 };
const DP = `uniform sampler2D dp; uniform vec2 res; uniform vec4 pj; varying vec2 vUv; float ign(vec2 p){ return fract(52.9829189*fract(dot(p,vec2(.06711056,.00583715)))); }
  float vz(vec2 q){ float z=texture2D(dp,q).r; return z>=1.?900.:pj.z*pj.w/(pj.w-z*(pj.w-pj.z)); } vec3 VP(vec2 q){ float d=vz(q); return vec3((q*2.-1.)*pj.xy*d,-d); }\n`;
// corners: ground truth ambient occlusion, 3 slices x 2 sides x 5 steps at half size, plus a short walk towards the sun for the shadow right under small things
const aoP = pass({ ...U }, DP + `uniform vec3 Lv; uniform float fr; /* a place is always read at the middle of its picture point: this pass is half size, its middles lie on the seam between two points of the depth, and which of the two it met changed every few columns - that drew fine upright ribs on smooth things */ vec3 VQ(vec2 q){ return VP((floor(q*res+.02)+.5)/res); }
  void main(){ vec3 p=VQ(vUv); float d=-p.z; if(d>120.){ gl_FragColor=vec4(1.,1.,d,1.); return; } vec2 e=1./res; vec3 r=VQ(vUv+vec2(e.x,0.))-p, l=p-VQ(vUv-vec2(e.x,0.)), t=VQ(vUv+vec2(0.,e.y))-p, b=p-VQ(vUv-vec2(0.,e.y)); vec3 n=normalize(cross(abs(r.z)<abs(l.z)?r:l, abs(t.z)<abs(b.z)?t:b)), V=normalize(-p); p+=n*d*.0012;
    float g=ign(gl_FragCoord.xy), g2=fract(g*7.31+ign(gl_FragCoord.yx+11.)), Rw=.62+.03*d, rp=clamp(Rw/(d*2.*pj.y),.004,.16), vis=0.;
    for(int s=0;s<3;s++){ float a=(float(s)+g)*1.0471976; vec2 q=vec2(cos(a),sin(a)); vec3 sd=vec3(q,0.), o=sd-dot(sd,V)*V, ax=cross(sd,V), pn=n-ax*dot(n,ax)/max(dot(ax,ax),1e-5); float ln=length(pn), cn=clamp(dot(pn,V)/max(ln,1e-4),0.,1.), na=sign(dot(o,pn))*acos(cn);
      vec2 h=vec2(cos(na+1.5707963),cos(na-1.5707963)), h0=h; for(int j=0;j<5;j++){ float k=(float(j)+g2+.15)/5.2; k*=k; vec2 u=q*k*rp*vec2(res.y/res.x,1.); vec3 A=VQ(vUv+u)-p, B=VQ(vUv-u)-p; float la=length(A), lb=length(B); h.x=max(h.x,mix(h0.x,dot(A,V)/la,clamp(1.6-1.6*la/Rw,0.,1.))); h.y=max(h.y,mix(h0.y,dot(B,V)/lb,clamp(1.6-1.6*lb/Rw,0.,1.))); }
      float h1=acos(clamp(h.x,-1.,1.)), h2=-acos(clamp(h.y,-1.,1.)); h1=na+min(h1-na,1.5707963); h2=na+max(h2-na,-1.5707963); float sn=sin(na); vis+=ln*.25*((cn+2.*h1*sn-cos(2.*h1-na))+(cn+2.*h2*sn-cos(2.*h2-na))); }
    float c=1., nl=dot(n,Lv); if(nl>.02){ float L=min(.05+.030*d,.34); for(int i=0;i<9;i++){ float k=(float(i)+g)/9.; vec3 q=p+n*d*.0016+Lv*L*k*k; vec2 u=q.xy/(-q.z)/pj.xy*.5+.5; if(u.x<0.||u.x>1.||u.y<0.||u.y>1.) break; float z=vz(u), f=-q.z-z; if(f>.0014*d&&f<.05+.02*d){ c=k*k*.75; break; } } }
    gl_FragColor=vec4(clamp(vis/3.,0.,1.),c,d,1.); }`);
const abP = pass({ ao: { value: null }, dir: { value: new THREE.Vector2() } }, `uniform sampler2D ao; uniform vec2 dir; varying vec2 vUv; void main(){ vec4 c=texture2D(ao,vUv); vec2 s=c.rg; float w=1.; for(int i=-4;i<=4;i++) if(i!=0){ vec4 q=texture2D(ao,vUv+dir*float(i)); float k=exp(-float(i*i)/9.)*max(0.,1.-abs(q.b-c.b)/(.035*c.b+.01)); s+=q.rg*k; w+=k; } gl_FragColor=vec4(s/w,c.ba); }`);
// light in the air: walks the line of sight and asks the sun's own shadow maps whether that place is lit
const siP = pass({ ...U, m0: { value: null }, m1: { value: null }, m2: { value: null }, x0: { value: new THREE.Matrix4() }, x1: { value: new THREE.Matrix4() }, x2: { value: new THREE.Matrix4() }, taas: { value: 10 } }, `#include <packing>\n` + DP + `uniform mat4 iv, x0, x1, x2; uniform sampler2D m0, m1, m2; uniform vec3 cp, Lw; uniform float taas, fr;
  float lit(vec3 w){ vec4 a=x0*vec4(w,1.); if(all(lessThan(abs(a.xy-.5),vec2(.49)))) return step(a.z-.0004,unpackRGBAToDepth(texture2D(m0,a.xy))); a=x1*vec4(w,1.); if(all(lessThan(abs(a.xy-.5),vec2(.49)))) return step(a.z-.0004,unpackRGBAToDepth(texture2D(m1,a.xy))); a=x2*vec4(w,1.); if(all(lessThan(abs(a.xy-.5),vec2(.49)))) return step(a.z-.0006,unpackRGBAToDepth(texture2D(m2,a.xy))); return 1.; }
  void main(){ float d=min(vz(vUv),60.); vec3 v=vec3((vUv*2.-1.)*pj.xy,-1.), D=(iv*vec4(v,0.)).xyz; float g=ign(gl_FragCoord.xy), s=0.; const int N=26; float t0=0.; for(int i=0;i<N;i++){ float k=(float(i)+1.)/float(N), t1=d*k*k, t=mix(t0,t1,g); vec3 w=cp+D*t; s+=(t1-t0)*lit(w)*exp(-max(w.y,0.)/taas-t*.02); t0=t1; } float m=dot(normalize(D),Lw), q=.62, ph=(1.-q*q)/pow(1.+q*q-2.*q*m,1.5)*.5+.30; gl_FragColor=vec4(vec3(s*ph),1.); }`);
const HILL = `vec3 film(vec3 c){ c=mat3(.59719,.07600,.02840,.35458,.90834,.13383,.04823,.01566,.83777)*c; c=(c*(c+.0245786)-.000090537)/(c*(.983729*c+.4329510)+.238081); return clamp(mat3(1.60475,-.10208,-.00327,-.53108,1.10813,-.07276,-.07367,-.00605,1.07602)*c,0.,1.); }\n`;
const inkP = pass({ ...U, col: { value: rtC.texture }, nd: { value: rtN.texture }, ao: { value: rtA.texture }, si: { value: rtS1.texture }, px: { value: 1 }, wInk: { value: 0 }, uk: { value: new THREE.Vector4() }, uC: { value: new THREE.Color() }, sC: { value: new THREE.Color() }, lw: { value: 1 }, aa: { value: 1 } }, DP + HILL + `uniform sampler2D col, nd, ao, si; uniform mat4 iv; uniform vec3 cp, Lw, uC, sC; uniform vec4 uk; uniform float lw, aa;
  /* still water: follow the mirrored ray through the picture; what it meets is what the water shows */ vec3 salamin(vec3 c, vec3 D, float d, float a){ vec3 w=cp+(iv*vec4((vUv*2.-1.)*pj.xy*d,-d,0.)).xyz; vec3 n=normalize(vec3(.0035*sin(w.x*13.+w.z*7.)+.0020*sin(w.z*29.),1.,.0035*sin(w.z*15.-w.x*5.)+.0020*sin(w.x*27.))), R=reflect(D,n); if(R.y<.01) R.y=.01; mat4 V=inverse(iv); vec3 o=(V*vec4(w,1.)).xyz, r=(V*vec4(R,0.)).xyz; float g=ign(gl_FragCoord.xy), F=.05+.95*pow(1.-clamp(dot(-D,n),0.,1.),4.), t0=0., hit=0.; vec3 q; vec2 u=vec2(0.);
    for(int i=0;i<34;i++){ float s=(float(i)+g+.3)/34., t=.03+11.*s*s; q=o+r*t; if(q.z>-.06) break; u=q.xy/(-q.z)/pj.xy*.5+.5; if(u.x<.002||u.x>.998||u.y<.002||u.y>.998) break; float z=vz(u), f=-q.z-z; if(f>0.&&f<(t-t0)*1.6+.10){ float a0=t0, b0=t; for(int j=0;j<9;j++){ float h=.5*(a0+b0); q=o+r*h; u=q.xy/(-q.z)/pj.xy*.5+.5; if(-q.z-vz(u)>0.) b0=h; else a0=h; } hit=1.; break; } t0=t; }
    vec2 ed=smoothstep(0.,.08,u)*smoothstep(0.,.08,1.-u); vec3 S=vec3(0.); float bw=(1.2+2.2*t0)/res.y; for(int i=0;i<8;i++){ float a1=(float(i)+g)*2.39996; S+=min(texture2D(col,u+vec2(cos(a1),sin(a1)*1.6)*sqrt((float(i)+.5)/8.)*bw).rgb,vec3(3.)); } S/=8.; return hit>0.?mix(c,S*.92,clamp(F*1.25+.07,0.,.72)*a*ed.x*ed.y):c; }
  void main(){ vec3 c=clamp(texture2D(col,vUv).rgb,0.,30.); float d=vz(vUv), k=texture2D(nd,vUv).a; vec4 mk=texture2D(nd,vUv); bool dito=k>0.&&abs(k-d)<.005*d+.012; if(dito&&mk.r<.01){ gl_FragColor=vec4(min(c,vec3(4.)),1.); return; }
    vec3 D=normalize((iv*vec4((vUv*2.-1.)*pj.xy,-1.,0.)).xyz); float m=max(dot(D,Lw),0.); if(dito) c=salamin(c,D,d,mk.r);
    if(d<850.){ vec2 h=res*.5, q=vUv*h-.5, f=fract(q); q=(floor(q)+.5)/h; vec2 s=vec2(0.); float w=0.; for(int i=0;i<4;i++){ vec2 o=vec2(mod(float(i),2.),floor(float(i)*.5)); vec4 t=texture2D(ao,q+o/h); float g=mix(1.-f.x,f.x,o.x)*mix(1.-f.y,f.y,o.y)*max(1e-4,1.-abs(t.b-d)/(.06*d+.01))+1e-5; s+=t.rg*g; w+=g; } s/=w;
      float a=mix(1.,s.x,aa); vec3 al=clamp(c*.9,0.,.75), A=2.0404*al-.3324, B=-4.7951*al+.6417, G=2.7552*al+.6903; vec3 mb=max(vec3(a),((a*A+B)*a+G)*a); c*=mb*mix(vec3(.94,.97,1.05),vec3(1.),a); c*=mix(vec3(.50,.54,.66),vec3(1.),mix(1.,s.y,aa));
      /* haze: thick low down, thin above, brighter towards the sun */ float r=d*length(vec3((vUv*2.-1.)*pj.xy,1.)), y0=cp.y, dy=D.y*r, fh=abs(dy)>.01?(exp(-y0/uk.y)-exp(-max(y0+dy,-2.)/uk.y))*uk.y/dy:exp(-y0/uk.y), T=exp(-uk.x*max(r-2.,0.)*max(fh,0.)); vec3 hz=mix(uC,sC,.55*pow(m,5.)); c=mix(hz*uk.w,c,T); }
    vec3 bl=vec3(0.); vec2 e=2.2/res; for(int i=0;i<4;i++) bl+=texture2D(si,vUv+(vec2(mod(float(i),2.),floor(float(i)*.5))-.5)*e*2.).rgb; c+=sC*bl.r*.25*uk.z; gl_FragColor=vec4(film(c*lw),1.); }`);
const dofP = pass({ ...U, src: { value: rtI.texture }, nd: { value: rtN.texture }, focus: { value: 5 }, amt: { value: 0 } }, DP + `uniform sampler2D src; uniform float focus, amt;
  float coc(vec2 q){ float d=vz(q), k=1.-focus/d; return k>0.? amt*max(k-.10,0.) : min(-k*amt*.9,amt*1.3); }
  void main(){ float c0=coc(vUv), mx=c0, z0=vz(vUv); for(int i=0;i<6;i++){ float a=float(i)*1.0472; vec2 q=vUv+vec2(cos(a),sin(a))*amt*.55/res; if(vz(q)<z0) mx=max(mx,coc(q)*.9); } if(amt<.3||mx<.6){ gl_FragColor=texture2D(src,vUv); return; } vec3 a=vec3(0.); float ws=0., g=ign(gl_FragCoord.xy)*6.2831;
    for(int i=0;i<30;i++){ float fi=float(i), r=sqrt((fi+.5)/30.), t=fi*2.39996+g*.25; vec2 o=vec2(cos(t),sin(t))*r*mx/res; float zs=vz(vUv+o), cs=coc(vUv+o); if(zs>z0) cs=min(cs,c0*1.05+.2); float w=smoothstep(r*mx-1.5,r*mx+1.,cs+.6)/(1.+cs*cs*.06)+.0008; vec3 s=texture2D(src,vUv+o).rgb; a+=s*w; ws+=w; }
    gl_FragColor=vec4(a/ws,1.); }`);
const brP = pass({ src: { value: rtC.texture }, lw: inkP.u.lw }, `uniform sampler2D src; uniform float lw; varying vec2 vUv; void main(){ vec3 c=min(texture2D(src,vUv).rgb*lw,vec3(12.)); float l=max(c.r,max(c.g,c.b)); gl_FragColor=vec4(min(c,vec3(5.))*(smoothstep(1.15,2.6,l)*.62+.06*smoothstep(.55,1.,l)),1.); }`);
const blP = pass({ src: { value: null }, dir: { value: new THREE.Vector2() } }, `uniform sampler2D src; uniform vec2 dir; varying vec2 vUv; void main(){ vec3 a=vec3(0.); float w=0.; for(int i=-7;i<=7;i++){ float k=exp(-float(i*i)/22.); a+=texture2D(src,vUv+dir*float(i)).rgb*k; w+=k; } gl_FragColor=vec4(a/w,1.); }`);
const outP = pass({ ...U, src: { value: rtD.texture }, bl: { value: rtB1.texture }, prev: { value: new THREE.Matrix4() }, mb: { value: 0 },
  sat: { value: 1.15 }, con: { value: 1.08 }, gain: { value: new THREE.Color(1, 1, 1) }, lift: { value: new THREE.Color(0, 0, 0) }, vig: { value: 0.42 }, bloom: { value: 0.3 }, fade: { value: 0 }, gam: { value: 1 }, weave: { value: .012 } },
DP + `uniform sampler2D src, bl; uniform mat4 iv, prev; uniform vec3 cp, gain, lift; uniform float mb, sat, con, vig, bloom, fr, fade, gam, weave;
  float h(vec2 p){ return fract(sin(dot(p,vec2(12.9898,78.233)))*43758.5453); }
  vec3 toS(vec3 c){ return mix(c*12.92, 1.055*pow(max(c,0.),vec3(1./2.4))-.055, step(.0031308,c)); }
  void main(){ vec3 c; vec2 vel=vec2(0.);
    if(mb>0.){ float d=min(vz(vUv),200.); vec3 p=cp+(iv*vec4((vUv*2.-1.)*pj.xy*d,-d,0.)).xyz; vec4 q=prev*vec4(p,1.); vel=(vUv-(q.xy/q.w*.5+.5))*mb; float L=length(vel*res); if(L>res.x*.14) vel*=res.x*.14/L; }
    if(length(vel*res)>1.5){ c=vec3(0.); float j=h(gl_FragCoord.xy+fr)-.5; for(int i=0;i<12;i++) c+=texture2D(src,vUv-vel*((float(i)+.5+j)/12.-.5)).rgb; c/=12.; } else c=texture2D(src,vUv).rgb;
    vec3 b=texture2D(bl,vUv).rgb; c=1.-(1.-min(c,1.))*(1.-min(b*bloom,1.));
    c=toS(c); c=pow(max(c,0.),vec3(gam))*gain+lift; float l=dot(c,vec3(.299,.587,.114)); c=mix(vec3(l),c,sat); c=(c-.5)*con+.5;
    vec2 q=vUv-.5; float v=dot(q*vec2(1.12,1.),q*vec2(1.12,1.)); c*=1.-vig*smoothstep(.08,.55,v);
    c+=(h(gl_FragCoord.xy*.7+fr*13.)-.5)*.014; c=mix(c,vec3(1.),fade); gl_FragColor=vec4(c,1.); }`);

export const setGrade = (g) => { const u = outP.u; for (const k of ['sat', 'con', 'vig', 'bloom', 'fade', 'gam', 'weave']) if (g[k] !== undefined) u[k].value = g[k]; u.gain.value.set(...(g.gain || [1, 1, 1])); u.lift.value.set(...(g.lift || [0, 0, 0])); };
export const setDof = (focus, amt) => { dofP.u.focus.value = focus; dofP.u.amt.value = amt * 11 * MN / 1080; };
/** post: uniforms, the light of the hour (mundo), and an optional extra pass between the world and the lens blur (gets the picture, the mask of the people, and a target to draw into) */
export const post = { u: { wInk: inkP.u.wInk, ao: { value: 1 } }, mundo, extra: null, pass, rtN, U, DP, tingin: null }; const rtX = { t: null };
let list = null; export const rescan = () => { list = null; };
const collect = () => { list = []; scene.traverse((o) => { if (o.isMesh || o.isPoints || o.isLine || o.isSprite) list.push(o); }); };
const draw = (s, t) => { renderer.setRenderTarget(t); renderer.render(s, fsCam); };
/** prevVP: view-projection half a frame earlier, for camera motion blur */
export const render = (f, prevVP, mb = 1) => {
  collect(); hullU.th.value = Math.tan(camera.fov * Math.PI / 360); ayos(camera); const t = hullU.th.value; U.pj.value.set(t * camera.aspect, t, camera.near, camera.far); U.iv.value.copy(camera.matrixWorld); U.cp.value.setFromMatrixPosition(camera.matrixWorld); U.fr.value = f % 97; if (MGA) { U.Lw.value.copy(MGA[0].position).sub(MGA[0].target.position).normalize(); U.Lv.value.copy(U.Lw.value).transformDirection(camera.matrixWorldInverse); }
  /* the haze is drawn from the true depth, so the materials' own fog stays out of the way */ const F = scene.fog, n0 = F?.near, f0 = F?.far; if (F) { F.near = 1e5; F.far = 1e6; }
  renderer.setRenderTarget(rtC); renderer.setClearColor(0x88bbee, 1); renderer.clear(); renderer.render(scene, camera); if (F) { F.near = n0; F.far = f0; }
  // only the flat people: where they are, the picture is left as they were drawn
  const au = renderer.shadowMap.autoUpdate; renderer.shadowMap.autoUpdate = false; scene.fog = null; for (const o of list) { o.userData.m0 = o.material; o.userData.v0 = o.visible; const k = o.userData.nd; if (k === 'karton' || (k === 'basa' && o.visible)) o.material = o.userData.ndm; else if (k === 'char') o.material = ndChar; else o.userData.wala = 1; } const L = scene.children.filter((o) => o.isLight && o.visible); for (const o of list) if (o.userData.wala) { o.layers.disable(0); o.userData.wala = 0; o.userData.w1 = 1; }
  renderer.setRenderTarget(rtN); renderer.setClearColor(0x000000, 0); renderer.clear(); renderer.render(scene, camera); void L;
  for (const o of list) { o.material = o.userData.m0; if (o.userData.w1) { o.layers.enable(0); o.userData.w1 = 0; } } renderer.shadowMap.autoUpdate = au; scene.fog = F;
  draw(aoP, rtA); abP.u.ao.value = rtA.texture; abP.u.dir.value.set(1 / aw, 0); draw(abP, rtA2); abP.u.ao.value = rtA2.texture; abP.u.dir.value.set(0, 1 / ah); draw(abP, rtA);
  { const u = siP.u; u.taas.value = mundo.taas; if (MGA?.[2].shadow.map) MGA.forEach((l, i) => { u['m' + i].value = l.shadow.map.texture; u['x' + i].value = l.shadow.matrix; }); if (mundo.sinag > 0 && MGA) { draw(siP, rtS1); blP.u.src.value = rtS1.texture; blP.u.dir.value.set(.8 / bw, 0); draw(blP, rtS2); blP.u.src.value = rtS2.texture; blP.u.dir.value.set(0, .8 / bh); draw(blP, rtS1); } }
  { const u = inkP.u; u.lw.value = mundo.lw; u.aa.value = mundo.ao; if (F) u.uC.value.copy(F.color); if (MGA) u.sC.value.copy(MGA[0].color).multiplyScalar(Math.min(1.6, .30 * MGA[0].intensity)); u.uk.value.set(mundo.usok, mundo.taas, mundo.sinag, 1); }
  draw(inkP, rtI); let top = rtI; if (post.extra) { rtX.t ||= rt(W, H); post.extra.u.src.value = rtI.texture; post.extra.u.nd.value = rtN.texture; post.before?.(); draw(post.extra, rtX.t); top = rtX.t; } dofP.u.src.value = top.texture; draw(dofP, rtD); draw(brP, rtB1); for (let i = 0; i < 2; i++) { blP.u.src.value = rtB1.texture; blP.u.dir.value.set((1 + i * 1.6) / bw, 0); draw(blP, rtB2); blP.u.src.value = rtB2.texture; blP.u.dir.value.set(0, (1 + i * 1.6) / bh); draw(blP, rtB1); }
  const u = outP.u; u.mb.value = prevVP ? mb : 0; if (prevVP) u.prev.value.copy(prevVP); draw(outP, null);
};
export { THREE };
