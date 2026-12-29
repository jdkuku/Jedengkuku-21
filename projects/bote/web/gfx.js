// Renderer, materials and post. Look: soft toon shading + painterly noise, thick inverted-hull ink on characters,
// thin screen-space ink on the world, camera motion blur, bloom, cool-shadow grade.
import * as THREE from './lib/three.module.js';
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
const HF = THREE.HalfFloatType;
const rt = (w, h, o = {}) => new THREE.WebGLRenderTarget(w, h, { type: HF, ...o });
const rtC = rt(W, H, { samples: 4 }), rtN = rt(W, H, { minFilter: THREE.NearestFilter, magFilter: THREE.NearestFilter }), rtI = rt(W, H), rtD = rt(W, H);
const bw = W >> 2, bh = H >> 2, rtB1 = rt(bw, bh), rtB2 = rt(bw, bh);
const fsCam = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1), fsG = new THREE.PlaneGeometry(2, 2);
const VS = `varying vec2 vUv; void main(){ vUv=uv; gl_Position=vec4(position.xy,0.,1.); }`;
const pass = (u, fsh) => { const s = new THREE.Scene(); const m = new THREE.Mesh(fsG, new THREE.ShaderMaterial({ uniforms: u, vertexShader: VS, fragmentShader: fsh, depthTest: false, depthWrite: false })); m.frustumCulled = false; s.add(m); s.u = u; return s; };
const res = { value: new THREE.Vector2(W, H) };
const inkP = pass({ col: { value: rtC.texture }, nd: { value: rtN.texture }, res, px: { value: 1.35 * MN / 1080 }, wInk: { value: 1 }, ao: { value: 0 } }, `uniform sampler2D col, nd; uniform vec2 res; uniform float px, wInk, ao; varying vec2 vUv;
  float edge(vec2 uv){ vec4 c=texture2D(nd,uv); if(dot(c.rgb,c.rgb)<.01) return 0.; float d=c.a; vec3 n=c.rgb*2.-1.; if(dot(n,n)<.5) return 0.; float e=0.; float rr=px*clamp(6./d,.75,1.9);
    for(int i=0;i<8;i++){ float a=float(i)*.785398; vec2 o=vec2(cos(a),sin(a))*rr/res; vec4 s=texture2D(nd,uv+o); float ds=s.a; bool ch=dot(s.rgb,s.rgb)<.01;
      if(ch && ds>0.) continue; if(ch) ds=1e4; e+=.5*smoothstep(.012,.035,(ds-d)/d); if(!ch && abs(ds-d)/d<.05) e+=.34*smoothstep(.86,.6,dot(n,normalize(s.rgb*2.-1.))); }
    return min(e,1.)*(1.-smoothstep(45.,130.,d)*.75); }
  // soft contact shadow: how much nearer both neighbours are than a flat surface would be (1/depth is linear on a plane)
  float occ(vec2 uv){ vec4 c=texture2D(nd,uv); if(dot(c.rgb,c.rgb)<.01||c.a<=0.) return 0.; vec3 gn=c.rgb*2.-1.; bool gr=dot(gn,gn)<.5; float i0=1./c.a, s=0., k=clamp(3.2/c.a,.35,2.6)*min(res.x,res.y)/1080.;
    for(int i=0;i<8;i++){ float a=float(i)*.785398+.3, r=(i<4?9.:22.)*k; if(i>=4) a+=.39; vec2 o=vec2(cos(a),sin(a))*r/res; vec4 t1=texture2D(nd,uv+o), t2=texture2D(nd,uv-o); if(gr){ vec3 a1=t1.rgb*2.-1., a2=t2.rgb*2.-1.; if(dot(a1,a1)<.5&&dot(a2,a2)<.5) continue; } float d1=t1.a, d2=t2.a; if(d1<=0.) d1=c.a; if(d2<=0.) d2=c.a; float q=1.; if(d1<c.a*.86||d2<c.a*.86) q=.25; s+=q*smoothstep(.004,.07,(.5*(1./d1+1./d2)-i0)*c.a); } return s/8.; }
  void main(){ vec3 c=clamp(texture2D(col,vUv).rgb,0.,4.); /* one stray blinding pixel would become a coloured cloud in the glow */ float e=wInk>0.?edge(vUv)*wInk:0.; if(ao>0.) c*=1.-ao*min(1.,occ(vUv)*1.6)*vec3(.90,.94,.86); gl_FragColor=vec4(mix(c, c*.10+vec3(.006,.004,.006), e*.92),1.); }`);
const dofP = pass({ src: { value: rtI.texture }, nd: { value: rtN.texture }, res, focus: { value: 5 }, amt: { value: 0 } }, `uniform sampler2D src, nd; uniform vec2 res; uniform float focus, amt; varying vec2 vUv;
  float coc(vec2 uv){ float d=texture2D(nd,uv).a; if(d<=0.) d=400.; float k=1.-focus/d; return k>0.? amt*max(k-.12,0.) : min(-k*amt*.9,amt*1.3); }
  void main(){ float c0=coc(vUv); if(amt<.3||c0<.7){ gl_FragColor=texture2D(src,vUv); return; } vec3 a=vec3(0.); float ws=0.;
    for(int i=0;i<36;i++){ float fi=float(i), r=sqrt((fi+.5)/36.), t=fi*2.39996; vec2 o=vec2(cos(t),sin(t))*r*c0/res; float cs=coc(vUv+o); float w=smoothstep(r*c0-2.,r*c0+1.,cs+.8)+.02; a+=texture2D(src,vUv+o).rgb*w; ws+=w; }
    gl_FragColor=vec4(a/ws,1.); }`);
const brP = pass({ src: { value: rtD.texture } }, `uniform sampler2D src; varying vec2 vUv; void main(){ vec3 c=texture2D(src,vUv).rgb; float l=max(c.r,max(c.g,c.b)); gl_FragColor=vec4(c*(smoothstep(1.02,1.6,l)+.10*smoothstep(.55,1.,l)),1.); }`);
const blP = pass({ src: { value: null }, dir: { value: new THREE.Vector2() } }, `uniform sampler2D src; uniform vec2 dir; varying vec2 vUv; void main(){ vec3 a=vec3(0.); float w=0.; for(int i=-7;i<=7;i++){ float k=exp(-float(i*i)/22.); a+=texture2D(src,vUv+dir*float(i)).rgb*k; w+=k; } gl_FragColor=vec4(a/w,1.); }`);
const outP = pass({ src: { value: rtD.texture }, nd: { value: rtN.texture }, bl: { value: rtB1.texture }, res, inv: { value: new THREE.Matrix4() }, prev: { value: new THREE.Matrix4() }, cp: { value: new THREE.Vector3() }, fwd: { value: new THREE.Vector3() }, mb: { value: 0 },
  sat: { value: 1.15 }, con: { value: 1.08 }, gain: { value: new THREE.Color(1, 1, 1) }, lift: { value: new THREE.Color(0, 0, 0) }, vig: { value: 0.42 }, bloom: { value: 0.3 }, fr: { value: 0 }, fade: { value: 0 }, gam: { value: 1 }, weave: { value: .012 } },
`uniform sampler2D src, nd, bl; uniform vec2 res; uniform mat4 inv, prev; uniform vec3 cp, fwd, gain, lift; uniform float mb, sat, con, vig, bloom, fr, fade, gam, weave; varying vec2 vUv;
  float h(vec2 p){ return fract(sin(dot(p,vec2(12.9898,78.233)))*43758.5453); }
  vec3 toS(vec3 c){ return mix(c*12.92, 1.055*pow(max(c,0.),vec3(1./2.4))-.055, step(.0031308,c)); }
  void main(){ vec3 c; vec2 vel=vec2(0.);
    if(mb>0.){ float d=texture2D(nd,vUv).a; if(d<=0.) d=200.; vec4 w=inv*vec4(vUv*2.-1.,.5,1.); vec3 dir=w.xyz/w.w-cp; vec3 p=cp+dir*(d/dot(dir,fwd)); vec4 q=prev*vec4(p,1.); vel=(vUv-(q.xy/q.w*.5+.5))*mb; float L=length(vel*res); if(L>res.x*.14) vel*=res.x*.14/L; }
    if(length(vel*res)>1.5){ c=vec3(0.); float j=h(gl_FragCoord.xy+fr)-.5; for(int i=0;i<12;i++) c+=texture2D(src,vUv-vel*((float(i)+.5+j)/12.-.5)).rgb; c/=12.; } else c=texture2D(src,vUv).rgb;
    vec3 b=texture2D(bl,vUv).rgb; c=1.-(1.-min(c,1.))*(1.-min(b*bloom,1.));
    c=toS(c); c=pow(max(c,0.),vec3(gam))*gain+lift; float l=dot(c,vec3(.299,.587,.114)); c=mix(vec3(l),c,sat); c=(c-.5)*con+.5;
    vec2 q=vUv-.5; float v=dot(q*vec2(1.12,1.),q*vec2(1.12,1.)); c*=1.-vig*smoothstep(.08,.55,v);
    float g=sin((gl_FragCoord.x+gl_FragCoord.y)*2.1*1080./res.x*.5)*sin((gl_FragCoord.x-gl_FragCoord.y)*2.1*1080./res.x*.5); c+=g*weave*(1.-l); // faint canvas weave in the darks
    c+=(h(gl_FragCoord.xy*.7+fr*13.)-.5)*.014; c=mix(c,vec3(1.),fade); gl_FragColor=vec4(c,1.); }`);

export const setGrade = (g) => { const u = outP.u; for (const k of ['sat', 'con', 'vig', 'bloom', 'fade', 'gam', 'weave']) if (g[k] !== undefined) u[k].value = g[k]; u.gain.value.set(...(g.gain || [1, 1, 1])); u.lift.value.set(...(g.lift || [0, 0, 0])); };
export const setDof = (focus, amt) => { dofP.u.focus.value = focus; dofP.u.amt.value = amt * MN / 1080; };
/** post: ink/contact-shadow uniforms, and an optional extra pass between ink and lens blur (gets the picture, the normal/depth buffer, and a target to draw into) */
export const post = { u: inkP.u, extra: null, pass, rtN }; const rtX = { t: null };
let list = null; export const rescan = () => { list = null; };
const collect = () => { list = []; scene.traverse((o) => { if (o.isMesh) list.push(o); }); };
const draw = (s, t) => { renderer.setRenderTarget(t); renderer.render(s, fsCam); };
/** prevVP: view-projection half a frame earlier, for camera motion blur */
export const render = (f, prevVP, mb = 1) => {
  if (!list) collect(); hullU.th.value = Math.tan(camera.fov * Math.PI / 360);
  renderer.setRenderTarget(rtC); renderer.setClearColor(0x88bbee, 1); renderer.clear(); renderer.render(scene, camera);
  const au = renderer.shadowMap.autoUpdate; renderer.shadowMap.autoUpdate = false; const bg = scene.fog; scene.fog = null;
  for (const o of list) { o.userData.m0 = o.material; o.userData.v0 = o.visible; const k = o.userData.nd; if (k === 'skip') o.visible = false; else o.material = k === 'char' ? ndChar : o.userData.ndm || ndWorld; }
  renderer.setRenderTarget(rtN); renderer.setClearColor(0x000000, 0); renderer.clear(); renderer.render(scene, camera);
  for (const o of list) { o.material = o.userData.m0; o.visible = o.userData.v0; } renderer.shadowMap.autoUpdate = au; scene.fog = bg;
  draw(inkP, rtI); if (post.extra) { rtX.t ||= rt(W, H); post.extra.u.src.value = rtI.texture; post.extra.u.nd.value = rtN.texture; post.before?.(); draw(post.extra, rtX.t); dofP.u.src.value = rtX.t.texture; } draw(dofP, rtD); draw(brP, rtB1); for (let i = 0; i < 2; i++) { blP.u.src.value = rtB1.texture; blP.u.dir.value.set((1 + i * 1.6) / bw, 0); draw(blP, rtB2); blP.u.src.value = rtB2.texture; blP.u.dir.value.set(0, (1 + i * 1.6) / bh); draw(blP, rtB1); }
  const u = outP.u; u.fr.value = f % 97; u.mb.value = prevVP ? mb : 0; if (prevVP) { u.prev.value.copy(prevVP); u.inv.value.multiplyMatrices(camera.projectionMatrix, camera.matrixWorldInverse).invert(); u.cp.value.copy(camera.position); camera.getWorldDirection(u.fwd.value); }
  draw(outP, null);
};
export { THREE };
