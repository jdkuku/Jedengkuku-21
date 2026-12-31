# Karton: flat cut-out people in the 3D street

Every person is a 2D vector picture, drawn again on each frame and shown on a card that faces the camera inside the three.js world. The cards have real depth (people can hide behind drums, sacks and posts) and cast real shadows.

The look follows general proportions measured from a reference channel (head about a third of the height, thin dark limbs, thick plum outline, half-closed eyes). The nine people, their clothes and their jobs are our own. The numbers of the study are in `PAG-AARAL.md`.

## Files

| File | What it holds |
|---|---|
| `web/kt_guhit.js` | pen, shapes, two-bone limbs, hands, shoes, the four skin colours (`BALAT`) |
| `web/kt_mukha.js` | heads: eyes, brows, mouths, `BIGOTE`, `BALBAS`, `BUHOK`, `SUOT` (head wear); `F.mad` turns the face violet |
| `web/kt_tao.js` | body, clothes (`DAMIT`), arm poses, walking |
| `web/kt_braso.js` | shoulders and arms: `balikat` the joint, `arm` draws one, `kilosB(t, [[time, pose], …])` moves an arm through poses (shoulder, elbow, hand in turn), `kaway` waves, `bitin` idle arm |
| `web/kt_pisika.js` | weight and acting: `katawan(c, t, fn)` puts weight on any pose function; `tayo`, `talon`, `upuin`, `tawa`, `pasan`, `kibit` (shrug), `yuko` (duck), `pugay` (cap tip), `luhod` (kneel), `lawit` (hanging thing), `masa` how heavy a person is |
| `web/kt_bigat.js` | `mode=bigat`: test of shoulders, joints and weight, 510 frames |
| `web/kt_lakad.js` | walk and run: `sikad(c, u, dir, { run })`, `haba` metres of one cycle, `tagal` seconds of one cycle, `bilang` for a changing speed, `abot` moves one arm to another pose. `u` = metres gone / `haba`, so no foot slides. `dir` and `tilt` come from `tungo()` in `kt_mesh.js` |
| `web/kt_galaw.js`, `web/kt_dala.js` | sneak, crouch, blink (and the walk and run again); things held in the hand |
| `web/kt_cast.js` | the nine people (`TAUHAN`) |
| `web/kt_damit.js` | clothes with cloth, seams and metal: `TELA2` from the front, `LIKOD2` from behind |
| `web/kt_sumbrero.js` | hats with a real shape (`SUMBRERO`): pinuno, helmet, gupit, gora, salakot, toque, bandana |
| `web/kt_suot.js`, `web/kt_likod.js` | worn props (`suotan: [...]`), hair and clothes from behind |
| `web/kt_dyip.js` | the bevelled jeepney; `mode=dyip` shows it from six sides |
| `web/kt_mundo.js`, `mundo/` | `mode=mundo`: the world test, 468 frames, its sound cues and titles |
| `labo.py`, `grapiks.py`, `tapos.sh` | motion blur, titles and speed box, grade and join |
| `web/kt_lakbay.js`, `lakbay/`, `yapak.mjs`, `lakad_sheet.fn.js` | `mode=lakbay`: the walk and run test, 507 frames, its cues, titles and list of footfalls; the sheet of the cycles |
| `web/kt_mesh.js` | `Karton`: puts a person in the 3D world |
| `web/gfx.js` | picture of this world (stands in front of the engine's own `gfx.js`): true depth, corner shadow, contact shadow, haze and light in the air, mirror water, film curve for the world only, lens blur, grade |
| `web/kt_anino.js` | the sun's three shadow maps with edges that soften with distance |
| `web/light.js` | the light of each hour (`day`, `storm`, `dawn`): sun, sky, haze, exposure. A shot may give its own `dir`, `usok`, `sinag`, `lw` to `araw()` |
| `web/kt_tunay.js`, `web/tunay/`, `tunay.py` | 16 CC0 scans and the skins made of them; which part of the street gets which; woods on the hills; dry leaves. `salamin(mesh, k)` makes a flat mesh mirror the picture. Sources in `web/tunay/LISENSIYA.md` |
| `web/kt_gamit.js` | the truck tyre and the hiding places |
| `web/kt_sheet.js` | `mode=sheet`: frames 0-8, each person at work |
| `web/kt_kilos.js` | `mode=story`: the acting test, 480 frames |
| `ulo_sheet.fn.js` | the sheet of 16 heads |

## The real world around the flat people

- **Only the world is realistic.** The people are left out of the film curve, corner shadow, haze and mirror pass, so their colours stay as drawn. They still throw and block shadows.
- **Shadows.** Three 2048 maps follow the camera: to 6.5 m, 19 m and 70 m. Their edges are 30 mm soft for every metre between the thing and its shadow (`ARAW`). The maps move in whole texels, so edges do not crawl.
- **The card that throws the shadow** stands in the plane of the drawing, so the shadow starts at the soles. It turns only when the sun would see it from the side.
- **Soles.** The lowest 26 cm of a card is drawn 20 cm nearer to the camera, so uneven earth never cuts the boots.
- **Light.** Sun from the front right, on the fronts of the houses; the sky fills the shade in a cooler colour. On the finished picture shade is about .45 as bright as sunlit earth (the reference: .19 to .69), so dark legs stay readable in it.
- **A new material** made with `std()` gets a scan when its colour is in the table at the end of `kt_tunay.js`. Import `./kt_tunay.js` in every new mode.
- **Cost.** About 2 s a frame at 1080 x 1920 with four browsers (the older look: .8 s). Two thirds of that is the road.

## Make it again

```sh
# from projects/karton; the street comes from the older projects
./render_all.sh <frames dir> 0-479 1080 "&mode=story"
NOVO=1 PROJ=$PWD python3 ../bote/mix.py x <sounds dir> <music dir> mix.wav 16
./render_all.sh <sheet dir> 0-8 1080 "&mode=sheet" && python3 cast_sheet.py <sheet dir> cast.png
node dibuho.mjs heads.png 2160 2620 1 ulo_sheet.fn.js
# the walk and run test
./render_all.sh <frames> 0-506 1080 "&mode=lakbay" && python3 labo.py <frames> <blurred> 0-116,117-212,213-338,339-404,405-506
# the test of joints and weight
./render_all.sh <frames> 0-509 1080 "&mode=bigat" && python3 labo.py <frames> <blurred> 0-107,108-167,168-296,297-389,390-509
# the world test
./render_all.sh <frames> 0-467 1080 "&mode=mundo" && python3 labo.py <frames> <blurred> 0-80,109-131,142-152,344-353,387-467
python3 grapiks.py mundo/titles.json <titles> 468
NOVO=1 PROJ=$PWD/mundo python3 ../bote/mix.py x <sounds dir> <music dir> mix.wav 15.6
GRAPIKS=<titles> ./tapos.sh <blurred> mix.wav grade.cube out.mp4
```

## A new person

Add one entry to `TAUHAN` in `web/kt_cast.js`: skin, outfit, hair, moustache, beard, head wear. Then give them something to do for their job in the scene; nobody only stands.
