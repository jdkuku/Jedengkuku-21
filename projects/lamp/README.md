# LED Lamp: vertical animated Short

Same engine and look as `../bote`; this folder holds only what is new for this film.

| File | What it does |
|---|---|
| `web/cast2.js` | the new cast: Lito, Aling Rosa, the tanod, Bebang, the balut vendor |
| `web/night.js` | Lito's porch study corner, the lamp with a face, the foil reflector, the grill cart, street lights, small animals |
| `web/things.js` | hand props and gags (fan, barbecue sticks, oven, flashlight, signs) |
| `web/more.js` | props of the second half: foil sheet, light balls, hot bulb, meter, magnifier, books, the giant lamp and fireworks |
| `web/story.js` | camera flight and acting 0-19 s, and the frame loop |
| `web/rest.js` | camera flight, acting, light and signs 19-63 s; the end flies back into frame 0 |
| `web/cam.js` | `fit()`: frames a subject by width, so nothing is cropped |
| `web/sheet.js`, `cast_sheet.py` | cast sheet poses and layout |
| `cues.py` | sound effects and music, each aligned to its picture event |

`PROJ` tells the shared tools in `../bote` to use this folder first:

```
export PROJ=$PWD
./render_all.sh <frames dir> 0-1898                             # full-size frames, 4 browsers, restartable
python3 ../bote/mix.py voice.wav <sounds dir> <music dir> mix.wav 63.3
../bote/finish.sh <frames dir> mix.wav out.mp4 63.3            # captions + sound, -14 LUFS
S=/tmp/x ../bote/stills.sh name shots                           # one still from the middle of every shot
```

Not in the repo: the voiceover, `web/timing.json` made from it, sounds and renders.

Music: "Sunrise" from the FreeCol soundtrack by Alexander Zhelanov and Stian Grenborgen, CC BY 4.0: **credit is required wherever the video is published**. Effects: npm packages `game-sound-effects` and `media-cut-workbench-sounds-sfx` (CC0).

Thumbnail: `web/thumb.js` poses the still and `headline.py` holds the lettering. With `PROJ` set, run in `../bote`: `node render.mjs <dir> 0 1080 1 "&mode=thumb"`, then `python3 thumb.py <dir>/f0000.jpg <out.jpg>`.
