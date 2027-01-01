# New characters, things, places

> Karton people (the default style): see "New person" in KARTON.md; longer examples are `worlds/baybayin/web/tauhan3.js` and `worlds/abenida/web/tauhan2.js`. The rest of this page is for the older bilog style; things and places are made the same way in both.

## A character
Add an entry to `CAST` in a file of your film (for example `films/<film>/web/bagong_tauhan.js`), make the Actor once, and import that file at the top of `k1.js`. `engine/web/tauhan.js` (Tonio, Rico) and `cast4.js` are complete examples.

```js
import { THREE, scene, mat } from './gfx.js'; import { Actor } from './actor.js'; import { A, CAST, go } from './stage.js';
CAST.lena = {
  scale: 1, fat: 1,                       // size, width of the body
  dress: false,                           // true: skirt instead of trousers
  sleeve: '#2f7fe0', cuff: '#ffffff', pants: '#3a3f55', hem: .84, hemR: .076, shoe: '#e2382f',
  face: { browW: 14, browC: '#3a2a26', lash: 1, cheek: '255,176,176' },   // also: stache (colour), stubble: 1, freckles: 1, mole: 1
  hair: { col: '#3a2a26', front: .55, side: .05, back: -.66, th: .06, jag: .06, jn: 24, seed: 7 },  // how far it comes down, thickness, spikes
  cloth: (g, w, h) => {                   // paints the shirt on a 1024 x 512 canvas; the middle of the chest is x = 512, the belt line about y = 350
    g.fillStyle = '#2f7fe0'; g.fillRect(0, 0, w, h); g.fillStyle = '#3a3f55'; g.fillRect(0, 352, w, h - 352);
  },
  extra: (hs, t, add, me) => {            // 3D parts: hs = head (radius .285, middle at 0), t = body (hip line y = 0, shoulders .345); add(geometry, material, parent, { p, r, s })
    add(new THREE.SphereGeometry(.03, 14, 10), mat('#ffcf3a'), hs, { p: [.30, -.10, .05] });
  },
};
A.lena = new Actor(scene, CAST.lena); A.lena.root.visible = false;
export const lena = (t, o = {}) => go('lena', t, o);
```

Rules: strong simple shapes, 3-4 clear colours, one thing by which one knows the person in the dark (hat, hair, glasses). Two leads must differ in colour, outline and size. A hat covers hair: keep the brow line free. Show the user the cast sheet before you animate: write `web/sheet.js` like `films/kariton/web/sheet.js` and run `python kit.py cast <film>`; without a `sheet.js` that command shows the people of the kit.

A hat that can be lifted: copy `tonio()` in `tauhan.js` (the hat is a group placed every frame from the head matrix `r.H`; `hat` and `hatNear` are hand states on its brim).

## A thing
True size, true material, no floating parts. If it moves by a law (rolls, falls, swings), compute it (`roller()` in `kariton.js` rolls a circle over the real ground) instead of drawing it by hand. If something is explained with numbers or angles, take them from the model, not from the air.

## A place
A world is a folder `worlds/<name>/web/` with a `bukid.js` that exports `gy(x, z)` (height of the ground), `ground`, `TREE`, `tree`, `wetU`, and, because the shared stage asks for them, `car.js` (`makeCar`) and `kites.js`. Copy the ones of `engine/web/` (road) or `worlds/bukid/web/` (field) and change them. Smaller changes need no new world: add houses, walls or a room with `prop(grp(scene))` in a module of your film and show it in the shots; for a room, hide the field with `field(false)`.
