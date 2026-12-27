# Bote: vertical animated Short

Real-time toon 3D (three.js in headless Chromium), rendered frame by frame. 1080x1920, 30 fps.

| File | What it does |
|---|---|
| `web/gfx.js` | renderer: toon materials, ink outlines, depth of field, motion blur, colour grade |
| `web/cast.js` | the five characters, their poses and expressions |
| `web/world.js`, `web/tex.js` | Mang Berting's yard and street, the door / rope / bottle rig, painted textures |
| `web/fx.js` | speech bursts, `?` / `!` marks, sparks, water drops |
| `web/story.js` | the action timeline: every camera move and gesture is cued to a spoken word |
| `web/sheet.js` | cast sheet poses (`&mode=sheet`) |

```
node render.mjs out 0-595 1080              # frames; JOB=0/4 .. 3/4 to split, RESUME=1 to continue, GPU=1 on a PC
./finish.sh out voice.wav bote.mp4 19.83    # captions + voice
S=/tmp/x ./stills.sh name shots             # one still from the middle of every shot
```

Not in the repo: the voiceover, `web/timing.json` (word timings and loudness curve made from it) and renders.

Third party: `web/lib/three.module.js` (three.js, MIT), `web/LilitaOne.ttf` (SIL Open Font License).
