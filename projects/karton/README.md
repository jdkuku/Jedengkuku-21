# Karton: flat cut-out people in the 3D street

Every person is a 2D vector picture, drawn again on each frame and shown on a card that faces the camera inside the three.js world. The cards have real depth (people can hide behind drums, sacks and posts) and cast real shadows.

The look follows general proportions measured from a reference channel (head about a third of the height, thin dark limbs, thick plum outline, half-closed eyes). The nine people, their clothes and their jobs are our own. The numbers of the study are in `PAG-AARAL.md`.

## Files

| File | What it holds |
|---|---|
| `web/kt_guhit.js` | pen, shapes, two-bone limbs, hands, shoes, the four skin colours (`BALAT`) |
| `web/kt_mukha.js` | heads: eyes, brows, mouths, `BIGOTE`, `BALBAS`, `BUHOK`, `SUOT` (head wear); `F.mad` turns the face violet |
| `web/kt_tao.js` | body, clothes (`DAMIT`), arm poses, walking |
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
| `web/kt_gamit.js` | the truck tyre and the hiding places |
| `web/kt_sheet.js` | `mode=sheet`: frames 0-8, each person at work |
| `web/kt_kilos.js` | `mode=story`: the acting test, 480 frames |
| `ulo_sheet.fn.js` | the sheet of 16 heads |

## Make it again

```sh
# from projects/karton; the street comes from the older projects
./render_all.sh <frames dir> 0-479 1080 "&mode=story"
NOVO=1 PROJ=$PWD python3 ../bote/mix.py x <sounds dir> <music dir> mix.wav 16
./render_all.sh <sheet dir> 0-8 1080 "&mode=sheet" && python3 cast_sheet.py <sheet dir> cast.png
node dibuho.mjs heads.png 2160 2620 1 ulo_sheet.fn.js
# the world test
./render_all.sh <frames> 0-467 1080 "&mode=mundo" && python3 labo.py <frames> <blurred> 0-80,109-131,142-152,344-353,387-467
python3 grapiks.py mundo/titles.json <titles> 468
NOVO=1 PROJ=$PWD/mundo python3 ../bote/mix.py x <sounds dir> <music dir> mix.wav 15.6
GRAPIKS=<titles> ./tapos.sh <blurred> mix.wav grade.cube out.mp4
```

## A new person

Add one entry to `TAUHAN` in `web/kt_cast.js`: skin, outfit, hair, moustache, beard, head wear. Then give them something to do for their job in the scene; nobody only stands.
