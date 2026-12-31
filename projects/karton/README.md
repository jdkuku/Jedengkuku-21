# Karton: flat cut-out people in the 3D street

Every person is a 2D vector picture, drawn again on each frame and shown on a card that faces the camera inside the three.js world. The cards have real depth (people can hide behind drums, sacks and posts) and cast real shadows.

The look follows general proportions measured from a reference channel (head about a third of the height, thin dark limbs, thick plum outline, half-closed eyes). The eight people, their clothes and their jobs are our own.

## Files

| File | What it holds |
|---|---|
| `web/kt_guhit.js` | pen, shapes, two-bone limbs, hands, shoes, the four skin colours (`BALAT`) |
| `web/kt_mukha.js` | heads: eyes, brows, mouths, `BIGOTE`, `BALBAS`, `BUHOK`, `SUOT` (head wear); `F.mad` turns the face violet |
| `web/kt_tao.js` | body, clothes (`DAMIT`), arm poses, walking |
| `web/kt_galaw.js`, `web/kt_dala.js` | run, walk, sneak, crouch; things held in the hand |
| `web/kt_cast.js` | the eight people (`TAUHAN`) |
| `web/kt_mesh.js` | `Karton`: puts a person in the 3D world |
| `web/kt_gamit.js` | the truck tyre and the hiding places |
| `web/kt_sheet.js` | `mode=sheet`: frames 0-7, each person at work |
| `web/kt_kilos.js` | `mode=story`: the acting test, 480 frames |
| `ulo_sheet.fn.js` | the sheet of 16 heads |

## Make it again

```sh
# from projects/karton; the street comes from the older projects
./render_all.sh <frames dir> 0-479 1080 "&mode=story"
NOVO=1 PROJ=$PWD python3 ../bote/mix.py x <sounds dir> <music dir> mix.wav 16
./render_all.sh <sheet dir> 0-7 1080 "&mode=sheet" && python3 cast_sheet.py <sheet dir> cast.png
node dibuho.mjs heads.png 2160 2620 1 ulo_sheet.fn.js
```

## A new person

Add one entry to `TAUHAN` in `web/kt_cast.js`: skin, outfit, hair, moustache, beard, head wear. Then give them something to do for their job in the scene; nobody only stands.
