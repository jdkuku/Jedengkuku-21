# The engine

> This is the guide of the older **bilog** style (`--style bilog`). For flat cut-out people in the realistic world read KARTON.md.

Units: metres and seconds. `x` right, `y` up, `z` towards the viewer. A turn of 0 faces `+z` (the camera side), `PI/2` faces `+x`, `-PI/2` faces `-x`. A grown-up is about 1.65 m tall, the face is at about 1.3 m. 30 frames a second. `d` in hand poses: `+1` = the hand on the `+x` side when the person faces us (called `R`), `-1` = the other (`L`).

## How a frame is made

`kit.py` starts `engine/render.mjs`; it serves `films/<film>/web/` first, then the film's world, then `engine/web/` (the first file with a name wins, so a film can replace any engine file by having one with the same name). `main.js` loads `story.js`, which loads the chapter files of `film.json`. For every frame: `NONE()` hides everybody and everything, the shot for this moment is found, its camera is set, its `act(t)` shows and poses what belongs in the picture, and the picture is rendered with ink lines, depth of field, motion blur from the camera, bloom and grade.

`film.json`: `title`, `ratio` ("9:16" or "16:9"), `world` ("kalsada" = village road with houses, "bukid" = open field, tree, old car), `car` (true: the car of the bukid world stands in the picture), `chapters` (["k1", ...]), `music_credit`.

`timing.json` (made by `kit.py timing`): `words` with start and end, `env` = loudness of the voice, `dur` = length of the film.

## A shot

```js
import { at, shot, V } from './stage.js';
const T = { hoy: at('Hoy'), gulong: at('gulong!', 19) };  // start of a phrase; the number: search from that second on; a third argument 1 gives its end

shot(T.hoy - .10,                                          // where it begins: the cut. It ends where the next shot begins
  [{ u: 0, p: [.3, 1.4, 2.5], l: [0, 1.3, 0], v: 40 },     // camera keys: u 0..1 through the shot, p position, l looks at, v lens in degrees, r roll in degrees
   { u: 1, p: [.1, 1.4, 2.0], l: [0, 1.3, 0], v: 38 }],    // one key only = a slow push in
  (t, S) => { ...light, people, props...; return { f: 'tonio', b: .5 }; },  // f = focus: a name, metres, or (t) => metres; b = blur of the rest 0..1
  { track: (t) => [0, 0, z(t)],                            // moves the whole camera along
    shake: [[T.hoy, .02, .4]],                             // [when, strength, seconds]
    hh: 1.2,                                               // hand-held breathing (1 = normal, 0 = tripod)
    e: 'io3',                                              // stop at every key with this ease; without it the camera flows through the keys
    as: 61.9 });                                           // only for the last shot: look through the first shot's camera, shifted by this time, so that the film loops
```

`orb([x, y, z], az, el, dist, lens)` gives `{p, l, v}` for a camera around a point: `{ u: 0, ...orb([0, 1.1, 0], -.3, .05, 4, 40) }`.

Every shot must call a light: in the kalsada world `araw(t, UMAGA | HAPON | 'noon' | 'storm', { at: [x, 0, z], R: 7 })` (from `kalye.js`: light + houses + washing), in any world `light(t, WX.noon | sun | dim | dark | storm | after, { at, R })`. `at` and `R` = middle and radius of the sharp shadows: keep them on the people. `flick(t, t0)` is a lightning flicker for `fl:`.

## People

`go(name, t, options)` shows and poses one person. Names: `tonio rico` (use their own functions `tonio(t, o)`, `rico(t, o)` from `tauhan.js`), `bong kiko tess puring nestor`, `rosa lito tanod bebang balut nena totoy jomar kap berting ramon toto`. Pictures of all: `examples/cast.jpg`.

| Option | Meaning |
|---|---|
| `at: [x, z, turn]` | stands there |
| `g`, `y` | walks: `g: trip(...)`, or everything from `lakad(...).at(t)` |
| `flat: y` | ground height by hand (else the ground of the world, `gy(x, z)`) |
| `k: .9` | extra size |
| `E: [[t, 'smile'], [t2, 'gasp']]` | expressions; the brows travel, the eyes change behind a blink |
| `mad: 0..1` | violet with anger; use `mad: win(t, a, b, .18, .4)` |
| `talk: [[from, to]]`, `mouth: 'yell'` | mouth moves with the voice |
| `open: 0..1` | mouth by hand (laughing: `.5 + .5 * Math.abs(Math.sin(t * 10))`) |
| `look: [[t, 'cam'], [t2, 'rico', .3], [t3, V(x, y, z)]]` | eyes first, head after; a name works for people posed before or announced with `known({rico: [x, z]})` |
| `cheat: 0..1` | how much a face turned away comes back to the camera (.34) |
| `noblink: 1`, `still: 1` | no blink; less breathing |
| `L`, `R: [[-1, 'hip'], [t, 'fist', .25, [bx, by, bz], 'b']]` | hand keys: when it starts, pose, seconds to get there, bow of the path, ease. The first key usually starts at -1 |
| `lean side tw` | bend forward, sideways, twist (radians, .1-.4) |
| `hp hy hr` | head nod up, turn, tilt |
| `hip: [side, down, forward]`, `sq`, `sh: {1: a, '-1': b}` | hips, squash, shoulders up |
| `hop: metres`, `shake: 1` | off the ground; trembling |
| `sit: { seat: .30, fwd: .36, w: .1 }` | sits at that height, feet that far in front |
| `fall: 0..1`, `kick`, `rock` | on the back (use `hahandusay`) |
| `hat: 0..1`, `hatR` | tonio, nestor: hat lifted, turned |
| `props: (r) => {...}` | place held things here; runs after the body, before the hands. `r.Ch` chest, `r.H` head, `r.HT` hat (matrices), `r.pos`, `r.sc` size |

Poses for the hands (`examples/poses.jpg`): `rest hip wave call up high cup chest stop shrug cheek temple belly knees cross fist down lap hug pray hair nose ear chin aha`; `walk` and `pump` swing with the steps; for tonio and nestor `hat` and `hatNear` hold the brim. `pointAt(V(x, y, z))` or `pointAt(() => place)` points at something, `count(n)` shows n fingers.

Own pose: `pose([x, y, z], fingers, palm, shape, elbow)` in chest space (hip line `y = 0`, shoulders `.345`, face `.45-1.0`, x outwards for both hands): `pose([.40, .30, .30], [.6, .6, .5], [0, .8, .3], 'open')`. Shapes: `relax open flat reach grip fist pinch hook point`.

Expressions (`examples/expressions.jpg`): `smile calm bigsmile grin joy laugh bliss kindat smirk sly tease wow` / `puzzled worry sad tired puff squint silip pikit sleep` / `gasp shock dread shout` / `stern angry rage roar scold` / `talk`.

Ready behaviour, spread into the options:
- `...hahandusay(t, t0)`: topples onto the back laughing. Add `flat: gy(x, z) - .13 * ss(.1, .4, t - t0)` so that the body lies on the ground.
- `...upo(t, t0, 'lito')`: legs give way, sits laughing. `...tawa(t)`: laughing standing.
- `const h = tip(t0, t1)` then `hat: h.lift, R: h.R`: lifts the hat at t0, back on at t1.
- `specs(t0, t1)`: Mang Nestor takes his glasses off and on.

Walking:
- `lakad(zf, x, { S: .4 }).at(t)` -> `{g, y}`: walks along z wherever `zf(t)` says, feet planted by distance (they never slide). `ry: PI` for walking away.
- `trip([x, z, turn], [[t0, t1, [[x, z], [x, z]], { run: 1, yaw: .3 }], ...], size)` -> use as `g`: steps with arrival times. Build it once, outside the shot.

Background: `tao(t, [[name, act, x, z, turn, { to: V(...), e: 'joy', t0, o: {...} }], ...])` with the acts `nood` (watches) `turo` (points) `palakpak` (claps) `talon` (jumps) `kwento` (chats) `tawa` `gulat` (startled) `takot` `baywang` (hands on hips) `handusay` `upo` `takbo` `tahimik` `walis` (sweeps).

## Time helpers

`key(t, [[t0, v0], [t1, v1, 'io']])` value with stops · `flow(t, keys)` runs through · `win(t, a, b, in, out)` 1 between a and b with soft edges · `ease('io3', x)` · `ring(t, t0, size, swings, seconds)` ringing after a hit · `drift(t, f, seed)` soft irregular motion · `lerp clamp ss`. Eases: `io io3 o i l`, `b` past the mark and back, `a` first the other way.

## Things

Make them once, at the top of a module, hidden; show and place them in the shot:

```js
import { prop, M4, mulM, place, pt, HP } from './stage.js'; import { mesh, grp, box, cyl, sph, tubeG } from './world.js'; import { std } from './mats.js'; import { scene } from './gfx.js';
export const susi = prop(grp(scene)); mesh(box(.04, .10, .01), std('#d9a441', { roughness: .4 }), susi);

// held in the right hand: the prop follows the chest, the hand follows the prop
props: (r) => { const K = mulM(r.Ch, M4([.22, .30, .36], [0, 0, .2])); susi.visible = true; place(susi, K);
  r.susi = (d) => ({ w: pt(K, [0, -.05, 0]), M: K, f: [0, .6, .8], n: [-1, 0, 0], ...HP.pinch, e: [d, -.6, -.3] }); },
R: [[-1, 'susi']]
```

Hand state: `w` world place of the grip, `M` the matrix whose axes `f` (fingers) and `n` (palm) are given in (`fw: 1` = world axes), `c` finger curl 0..1 (one number or three), `th` thumb, `sp` spread, `e` where the elbow points.

- `M4([x, y, z], [rx, ry, rz], scale)`, `mulM(A, B)`, `place(object, matrix)`, `pt(matrix, [x, y, z])`, `blendM(A, B, k)`.
- Materials: `std(colour, { roughness, blot, scale, dirt, dirtC })` real surfaces; `mat(colour, { brush, rim })` toon surfaces for characters; `signM(w, h, background, [['TEXT', size, colour, y 0..1, outline]])` painted boards (`gamit.js`); ready textures in `mats.js` (`clayS bambooS thatchS grassS weave()`) and `pbr.js` (`boards masonry mud concrete sheet`).
- Mesh option `o.nd` / `userData.nd = 'skip'`: no ink line round it (glows, water, see-through things).
- `kariton.js` push carts `lagay('T' | 'R', z, {...})`, wheels `gulong`, sack `sako`, `hawak(cart)` hands on the bar; `manok.js` hen `ilagay(manok, t, x, z, turn, { tuka, tingin, lakad, flap })`; `gamit3.js` boards, PWERSA gauges, coffee mug, stone wall; `gamit.js` stool, tin can, goat, banana, banner; `kanto.js` houses, tricycle, motorcycle; `bahayan.js` store, washing, broom; `things.js` basket, towel.

## Effects

`dust.burst(t, t0, [x, y, z], { r0, r1, sp, up, col, a })` one cloud · `dust.rise(t, t0, p, { rise, life, r0, r1, wind })` steady; `dust dust2 smoke smoke2` are separate, use each once per frame · `sparks.set(t, t0, p, {...})` · `num.set(t, t0, t1, '150 KILO', V(...), .5, { col })` big floating text, also `num2` · `new Rib(24, { col, w }).set([points])` line, rope, trail; `sag(a, b, .3)` hanging rope · `S1.set(t, t0, V(from), V(to))` near lightning, `bolts[0].set(0..1)` far lightning · `rain(t, 0..1, [x, 0, z])`.

## Kalsada, the village road

The road runs along z. x -2.5..2.5 is road, houses stand on the left at about x -4.5 facing the road, rice field on the right, tree at [5.4, -13.4]. From z = -5 towards +z the road is full of stones and puddles; z -14..-6 is smooth. The camera usually stands on the right and looks left (houses in the picture) or along the road. `gy(x, z)` = height of the ground with its stones.

## Tests

`python kit.py stills <film> 100,110,120 -w 540` (sheet in `out/`), `--query "&ch=k2"` loads one chapter only, `--query "&log=1"` with `node engine/render.mjs` prints where every head is. Errors of the page are printed by `kit.py` ("no phrase ..." = `at()` did not find these words: spelling must be as in script.txt, search start too late).
