# The Karton style: flat people in a realistic world

People are 2D drawings with a thick plum outline, drawn again for every frame, standing on cards in a 3D world with real shadows, scanned surfaces, haze and depth. This is the newest style of the kit and the default of `python kit.py new`. (The older style, round 3D heads, is in ENGINE.md; do not mix the two in one film.)

Look at `examples/karton/*.jpg` first: people, arm and body poses, faces, hats with their names. Copy from `films/karton_template/web/k1.js` (short, commented), then look things up in `films/heat_purge`, `films/torpedo` (Shorts) and `films/walnut` (6½ minutes, 16:9).

## A film

`films/<film>/web/film.json`

| key | values |
|---|---|
| `style` | `"karton"` |
| `ratio` | `"9:16"`, `"16:9"` |
| `world` | `"kalsada"` village street, `"abenida"` city avenue with cars and heat, `"baybayin"` coast, railway, submarine, night |
| `chapters` | `["k1", "k2"]`: one file per 20-25 s |
| `blur_cuts` | frames at which a picture jumps inside a shot (motion blur must not cross them) |
| `flash` | single white frames |
| `layers` | other folders whose `web/` may be used, e.g. `["films/torpedo"]` |
| `query` | extra options for the page |

A chapter exports `SHOTS = [[start second, (t) => { light; camera; people; return { f, b }; }], ...]`. `f` is the focus (a place `[x, y, z]` or metres), `b` how soft the background is (0..1). Everything is a pure function of `t`.

```js
import { at, TM, kam, TA, GG, lagay, tayo, bigkas, nagsasalita, gy, araw, UMAGA } from './all.js';   // street and avenue
const W = { hoy: at('Hoy!') };                                   // when the words are spoken
const s1 = (t) => {
  araw(t, UMAGA, { at: [0, 0, -6], R: 6 });                      // light; at, R: where the sharp shadows are
  kam(t, [[0, [1, 1.3, -2], [0, 1, -6], 44, .02], [3, [.6, 1.3, -2.6], [0, 1.05, -6], 43, 0]], { h: .01 });
  lagay('dodong', [0, gy(0, -6), -6], nagsasalita(bigkas(t, W.hoy, W.hoy + 1), { ...tayo(TA.dodong, t), L: GG.baywang }, { eye: 'bilog' }));
  return { f: [0, 1, -6], b: .5 };
};
export const SHOTS = [[0, s1]];
```

On the coast import from `./lahat.js` instead (`at` is there too; see the list at the end).

## Camera

`kam(t, [[time, position, look at, lens, roll, ease], ...], { h, uga: [[time, size], ...] })`. Lens = vertical angle in degrees, 38-54. Ease: none = smooth stop and go, `'v'` = keeps its speed through this key. `h` = breath of the hand (.006-.03). `uga` = shake. House style: every shot moves, size and side change from shot to shot, some wide shots between the close ones, a little more room round the people than feels needed.

9:16 is narrow: at lens 46 and 4.7 m the picture is 2.2 m wide. Two people need .9-1.1 m between them and about 4 m distance. Put the third one behind the gap.

## A person

`lagay(name, [x, y, z], P, { k })` stands somebody there (`k` size, 1 = normal). `gy(x, z)` = height of the ground. Many people: `bebang`, `dodong`, `berto`... see `examples/karton/tauhan_*.jpg`. `kopya('dodong2', 'dodong')` makes a second card of the same person.

**Pose `P`**, all optional:

| key | meaning |
|---|---|
| `x`, `hip`, `hop` | sideways shift, how far the knees are bent, height of a jump |
| `lean`, `rot`, `sq` | trunk leaning, whole figure turned, squash and stretch |
| `h: [dx, dy, tilt]` | head |
| `turn` | body turned: -1 left ... 1 right, `bk: 1` = from behind |
| `fl`, `fr` | feet `[x, y, turn, pointing -1/1]`; `nolegs: 1` when something hides them |
| `L`, `R` | arms, see below |
| `F` | face, see below |
| `likod`, `gitna`, `harap`, `lupa` | `(g, T) => ...` draws something behind the body, on it, in front, on the ground |

**Arm**: `{ p: [x, y], b, k, a, z }`. `p` = where the hand is, measured from the middle of the feet, outward (both arms are mirrored, so `x` is positive for both): waist y .8, chest 1.0, chin 1.25, top of the head 1.8. `b` = elbow: 1 down and out, -1 up. `k` = hand: `bukas tigil turo kamao hawak lambot okay`. `a` = direction of the hand, outward from straight up; **small `a` points away from the body, large `a` (2-3) towards it.** `z: 'h'` = in front of the head. Or `{ fk: [shoulder, elbow, hand] }` with angles. Or `mundo: [x, y, z]` instead of `p`: the hand reaches for that place in the world (a wheel, a rope, another person).
Ready arms: `KA.` baba baywang taas taas2 tigil turo pisngi ulo bibig dibdib suntok okay buhat, and, for speaking, `GG.` baywang baba taas suntok ulo bukas dibdib okay.
Moving arms: `kilosB(t, [[time, arm], ...])` goes from pose to pose, shoulder first, then elbow, then hand. `kaway(t)` waves.

**Face** `F: { turn, pitch, eye, look: [x, y], mouth, open, brow: [height, slope], mad, sweat, blink, red }`. Eyes: `hati bilog tuldok saya pikit guhit tulog kindat galit lungkot`. Mouths: `linya ngiti ngisi simangot alon o tawa sigaw ngipin sipol bungisngis nguso`. `mad: 0..1` turns the face violet: **up with the anger, back to normal after it.** `sweat: 1-3` drops.

**Body helpers** (`c = TA.name`): `tayo(c, t)` standing with weight and breath; `lakad(c, u, dir)` and `takbo(c, u, dir)` with `u = metres gone / haba(c)` (`haba(c, 1)` for running), so that no foot slides; `tungo(x, z, vx, vz)` gives `{ dir, tilt }` for a direction in the world; `tawa(c, t, strength)` laughing; `upuin(c, seconds since, depth)` legs give way; `talon` jump; `kibit` shrug; `yuko` duck; `luhod` kneel; `pugay`, `TABING` tip the hat; `pasan` carry; `masa(c)` weight.

## Lip-sync

`timing.json` holds the time of every letter. `q = bigkas(t, from, to, { saya: 1, brow: [.05, .1], g: 1.2 })` gives the mouth for these letters, `nagsasalita(q, P, F)` puts it on the person and lets head and chest move with the voice. Rules: the speaker's face is at least a fifth of the picture height; nobody else's mouth moves; the hands speak on the same words; closed lips on m, b, p are checked in the stills.
In the script, numbers and short forms are written `[nineteen forty-five|1945]`: spoken form | caption.

## New person

Add to your chapter (or a `tauhan.js` of your film):
```js
import { TAUHAN } from './kt_cast.js'; import { Karton, LAHAT } from './kt_mesh.js';
TAUHAN.pilo = { ...TAUHAN.dodong, balat: 'kutis', damit: 'clothes', buhok: 'kulot', bigote: 'walrus', balbas: 0, suot: 'gora', suotan: ['relo'] }; LAHAT.pilo = new Karton('pilo', TAUHAN.pilo);
```
Skins `puti kutis kayumanggi brown`. Mix them in every film, and give each person other hair, beard, hat and work. Pictures of all hats, hair and beards: `examples/karton/sumbrero_buhok.jpg`.
Worn things `suotan`: `sinturon antipara headset bimpo slingbag relo banda radyo salbabida susi lapis maskara plaslayt alampay bulaklak`. Held things `D.` (`kt_dala.js`): `tungkod martilyo asarol kahon hblock basket bandeha pito tunog walis papel lagari alikabok bilis tanda bubong`, used inside an arm: `R: { p, k: 'hawak', a, under: (g) => D.martilyo(g) }` (`under` = behind the fingers, `over` = in front).

## Light and weather (street, avenue)

`araw(t, w, { at, R, gain })` with `w` = `UMAGA`, `HAPON`, `'noon'`, `'sun'`, `'dim'`, `'dark'`, `'storm'`, `'after'`, or a mix `{ a: 'day', b: 'storm', k: .4, wall: .6, wind: .3 }`. `ulan(t, k, { wet, at, near })` = rain, wet ground, mirroring puddles with rings. `basa(k)` wet ground alone. `buga` dust or breath, `mainit` hot air, `malamig` cold air.

## The coast (`lahat.js`)

`araw`, `gabi` (day, night), `PL`, `SL` (point and spot lights), `setTren`, `usok` (train, its smoke), `lutang`, `sub` (submarine), `ilawLoob`, `LO` (inside the submarine), `bangkaSa`, `gaod` (boats, rowing), `tore`, `akyat`, `guwardiya` (tower, ladder, guard), `nuez`, `laruan`, `silip` (insert pictures), `alon`, `bula` (sea), and everything of `mundo2.js` (flag, map, harbour, sky). Each has one line of explanation where it is exported. Examples: `films/torpedo/web/b*.js`, `films/walnut/web/k*.js`.

## Last steps, in this order

1. `python kit.py dry <film>` after every change: errors in seconds.
2. `python kit.py stills <film>`, and look.
3. `python kit.py kinis <film>` when the acting is finished: arms that would jump in one frame get in-betweens. Run it again when shots change.
4. `render`, `check`, `blur`, `light`, `mix`, `finish`, or all of it: `python kit.py all <film>`.
