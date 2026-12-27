# LED Lamp: vertical animated Short

Same engine and look as `../bote`; this folder holds only what is new for this film.

| File | What it does |
|---|---|
| `web/cast2.js` | the new cast: Lito, Aling Rosa, the tanod, Bebang, the balut vendor |
| `web/night.js` | Lito's porch study corner, the lamp with a face, the foil reflector, the grill cart, street lights, small animals |
| `web/things.js` | hand props and gags (fan, barbecue sticks, oven, flashlight, signs) |
| `web/story.js` | camera flight and acting, cued to the spoken words |
| `web/sheet.js`, `cast_sheet.py` | cast sheet poses and layout |
| `cues.py` | sound effects and music, each aligned to its picture event |

`PROJ` tells the shared tools in `../bote` to use this folder first:

```
export PROJ=$PWD
./render_all.sh <frames dir> 0-566                              # full-size frames, 4 browsers, restartable
python3 ../bote/mix.py voice.wav <sounds dir> <music dir> mix.wav 18.87
../bote/finish.sh <frames dir> mix.wav out.mp4 18.87            # captions + sound, -14 LUFS
S=/tmp/x ../bote/stills.sh name shots                           # one still from the middle of every shot
```

Not in the repo: the voiceover, `web/timing.json` made from it, sounds and renders.

Music: "Sunrise" from the FreeCol soundtrack by Alexander Zhelanov and Stian Grenborgen, CC BY 4.0: **credit is required wherever the video is published**. Effects: npm packages `game-sound-effects` and `media-cut-workbench-sounds-sfx` (CC0).
