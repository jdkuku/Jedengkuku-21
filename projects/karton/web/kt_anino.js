// shadows of the Karton world. One sun, three shadow maps: near (about 4 mm a texel), street, distance. Every edge is sharp where the thing stands and gets softer with the distance (PCSS).
// It replaces three.js' own shadow function for every material, so nothing else has to know about it. gfx.js calls ayos() before each picture.
import * as THREE from './lib/three.module.js'; const C = THREE.ShaderChunk, a = C.shadowmap_pars_fragment.indexOf('float getShadow('), b = C.shadowmap_pars_fragment.indexOf('vec2 cubeToUV('), P0 = C.shadowmap_pars_fragment;
/** how wide the sun is: metres of soft edge for every metre between the thing and its shadow */ export const ARAW = .030; const RANGE = 110, SPLIT = [6.5, 19, 70], SIZE = 2048;
const GLSL = `float ign_( vec2 p ){ return fract( 52.9829189 * fract( dot( p, vec2( .06711056, .00583715 ) ) ) ); }
	/* rad > 0: edge in uv for one unit of depth. rad < 0: a lamp, fixed edge of -rad texels */
	float malambot_( sampler2D m, vec2 sz, float bias, float rad, vec3 c, vec2 g ){ vec2 px = 1. / sz; float th = ign_( gl_FragCoord.xy ) * 6.2831853, z = c.z + bias, R = -rad * px.x; mat2 r = mat2( cos( th ), sin( th ), -sin( th ), cos( th ) );
		if ( rad > 0. ) { float sr = clamp( rad * .075, 2.6 * px.x, .030 ), n = 0., s = 0.; for ( int i = 0; i < 10; i ++ ) { float f = float( i ); vec2 o = r * vec2( cos( f * 2.39996 ), sin( f * 2.39996 ) ) * ( ( f + .35 ) / 9.4 ) * sr; float d = unpackRGBAToDepth( texture2D( m, c.xy + o ) ), k = step( d, z + dot( o, g ) ); n += k; s += k * d; } if ( n < .5 ) return 1.; R = clamp( ( z - s / n ) * rad, 1.25 * px.x, sr ); }
		float l = 0.; for ( int i = 0; i < 20; i ++ ) { float f = float( i ); vec2 o = r * vec2( cos( f * 2.39996 ), sin( f * 2.39996 ) ) * sqrt( ( f + .5 ) / 20. ) * R; l += step( z + dot( o, g ), unpackRGBAToDepth( texture2D( m, c.xy + o ) ) ); } return l / 20.; }
	/* slope of the surface as the lamp sees it, so that a wide soft edge does not shade the surface with itself */
	vec2 hilig_( vec3 c, float mx ){ vec3 x = dFdx( c ), y = dFdy( c ); float d = x.x * y.y - x.y * y.x; vec2 g = abs( d ) > 1e-14 ? vec2( y.y * x.z - x.y * y.z, x.x * y.z - y.x * x.z ) / d : vec2( 0. ); return clamp( g, -mx, mx ); }
	float getShadow( sampler2D m, vec2 sz, float k, float bias, float rad, vec4 c ){ c.xyz /= c.w; if ( c.x < 0. || c.x > 1. || c.y < 0. || c.y > 1. || c.z > 1. ) return 1.; return mix( 1., malambot_( m, sz, bias, rad > 0. ? -max( 1.4, rad ) : rad, c.xyz, vec2( 0. ) ), k ); }
	#if NUM_DIR_LIGHT_SHADOWS == 3
	float araw_(){ vec3 a = vDirectionalShadowCoord[ 0 ].xyz, b = vDirectionalShadowCoord[ 1 ].xyz, c = vDirectionalShadowCoord[ 2 ].xyz; float n = ign_( gl_FragCoord.yx + 17. ) * .05, r0 = directionalLightShadows[ 0 ].shadowRadius, r1 = directionalLightShadows[ 1 ].shadowRadius, r2 = directionalLightShadows[ 2 ].shadowRadius; const float T = ${(ARAW * 2.5).toFixed(4)};
		vec2 ga = hilig_( a, T / r0 ), gb = hilig_( b, T / r1 ), gc = hilig_( c, T / r2 ); float ea = max( abs( a.x - .5 ), abs( a.y - .5 ) ) + n, eb = max( abs( b.x - .5 ), abs( b.y - .5 ) ) + n, ec = max( abs( c.x - .5 ), abs( c.y - .5 ) ), s = 1.;
		if ( ea < .485 ) s = malambot_( directionalShadowMap[ 0 ], directionalLightShadows[ 0 ].shadowMapSize, directionalLightShadows[ 0 ].shadowBias, r0, a, ga ); else if ( eb < .485 ) s = malambot_( directionalShadowMap[ 1 ], directionalLightShadows[ 1 ].shadowMapSize, directionalLightShadows[ 1 ].shadowBias, r1, b, gb ); else if ( ec < .495 && c.z < 1. ) s = mix( malambot_( directionalShadowMap[ 2 ], directionalLightShadows[ 2 ].shadowMapSize, directionalLightShadows[ 2 ].shadowBias, r2, c, gc ), 1., smoothstep( .42, .495, ec ) );
		return mix( 1., s, directionalLightShadows[ 0 ].shadowIntensity ); }
	#endif
	`;
C.shadowmap_pars_fragment = P0.slice(0, a) + GLSL + P0.slice(b);
{ const L = C.lights_fragment_begin, i = L.indexOf('#if ( NUM_DIR_LIGHTS > 0 ) && defined( RE_Direct )'), j = L.indexOf('#if ( NUM_RECT_AREA_LIGHTS > 0 )'), old = L.slice(i, j); C.lights_fragment_begin = L.slice(0, i) + `#if ( NUM_DIR_LIGHTS == 3 ) && defined( RE_Direct )
	getDirectionalLightInfo( directionalLights[ 0 ], directLight );
	#if defined( USE_SHADOWMAP ) && NUM_DIR_LIGHT_SHADOWS == 3
	directLight.color *= receiveShadow ? araw_() : 1.;
	#endif
	RE_Direct( directLight, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
#else
${old}
#endif
` + L.slice(j); }
/** the three lamps: the sun and two dark copies that only carry a shadow map */ export let MGA = null; const v = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z);
export const anino = (scene, key) => { MGA = [key, ...[1, 2].map(() => { const l = new THREE.DirectionalLight('#000000', 1); scene.add(l, l.target); return l; })]; MGA.forEach((l) => { l.castShadow = true; l.shadow.mapSize.set(SIZE, SIZE); const c = l.shadow.camera; c.near = 1; c.far = 1 + RANGE; l.shadow.bias = -.00005; }); };
/** lays the maps over what the camera sees, in whole texels so that edges stand still while the camera moves */ export const ayos = (cam) => { if (!MGA) return; const key = MGA[0], d = key.position.clone().sub(key.target.position).normalize(), e = cam.matrixWorld.elements, eye = v(e[12], e[13], e[14]), fw = v(-e[8], -e[9], -e[10]), k2 = (Math.tan(cam.fov * Math.PI / 360) ** 2) * (1 + cam.aspect ** 2), M = new THREE.Matrix4().lookAt(d, v(), v(0, 1, 0)), I = M.clone().invert(); let n = .3;
  MGA.forEach((l, i) => { const f = SPLIT[i], full = k2 >= (f - n) / (f + n), c = full ? f : .5 * (f + n) * (1 + k2), R = Math.ceil(4 * (full ? f * Math.sqrt(k2) : .5 * Math.sqrt((f - n) ** 2 + 2 * (f * f + n * n) * k2 + (f + n) ** 2 * k2 * k2)) + .5) / 4, tx = 2 * R / SIZE, o = eye.clone().addScaledVector(fw, c).applyMatrix4(I); o.x = Math.round(o.x / tx) * tx; o.y = Math.round(o.y / tx) * tx; o.applyMatrix4(M); if (i) { l.position.copy(o).addScaledVector(d, 65); l.target.position.copy(o); } else { l.position.copy(o).addScaledVector(d, 65); l.target.position.copy(o); } l.updateMatrixWorld(); l.target.updateMatrixWorld(); const q = l.shadow.camera; if (q.right !== R) { q.left = q.bottom = -R; q.right = q.top = R; q.updateProjectionMatrix(); } l.shadow.normalBias = tx * 1.4 + .002; l.shadow.radius = ARAW * RANGE / (2 * R); n = f * .92; }); };
