# Bote: vertical animated Short

Real-time toon 3D (three.js in headless Chromium), rendered frame by frame. 1080x1920, 30 fps.

| File | What it does |
|---|---|
| `web/gfx.js` | renderer: toon materials, ink outlines, depth of field, motion blur, colour grade |
| `web/cast.js` | the five characters, their poses and expressions |
| `web/world.js`, `web/tex.js` | Mang Berting's yard and street, the door / rope / bottle rig, painted textures |
| `web/fx.js` | speech bursts, `?` / `!` marks, sparks, water drops |
| `web/story.js` | the opening (0-20 s) and the frame loop: every camera move and gesture is cued to a spoken word |
| `web/acts.js` | the rest of the film, 20-109 s: camera flight, acting, lighting by scene |
| `web/h.js` | word cues, keyframes, hand tracks, idle life |
| `web/props.js`, `web/sets.js` | tools, signs, arrows, Earth, mosquitoes; the cloud stage, Jomar's house, Mang Berting's room |
| `cues.py`, `mix.py` | voice + recorded music + recorded effects, each aligned to its picture event |
| `web/sheet.js` | cast sheet poses (`&mode=sheet`) |

```
node render.mjs out 0-3269 1080             # frames; JOB=0/4 .. 3/4 to split, RESUME=1 to continue, GPU=1 on a PC
python3 mix.py voice.wav sfx_dir music_dir mix.wav 109
./finish.sh out mix.wav bote.mp4 109        # captions + sound, -14 LUFS, true peak under -2 dB
S=/tmp/x ./stills.sh name shots             # one still from the middle of every shot
```

Not in the repo: the voiceover, `web/timing.json` (word timings and loudness curve made from it) and renders.

Third party: `web/lib/three.module.js` (three.js, MIT), `web/LilitaOne.ttf` (SIL Open Font License).

Sound (downloaded separately, not in the repo): effects from the npm packages `game-sound-effects` and `media-cut-workbench-sounds-sfx` (all CC0). Music from the FreeCol soundtrack by Alexander Zhelanov and Stian Grenborgen, CC BY 4.0: **credit is required wherever the video is published**.

Thumbnail: `node render.mjs <dir> 0 1080 1 "&mode=thumb"`, then `python3 thumb.py <dir>/f0000.jpg <out.jpg>` adds the headline and arrow (needs Pillow).
