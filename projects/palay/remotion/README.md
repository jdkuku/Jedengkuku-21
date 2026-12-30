# Palay in Remotion

Remotion runs the three.js world of `../web` frame by frame (`window.renderFrame(f)`), adds the voice, music and effects, and writes the video.

| Composition | What | Frames |
|---|---|---|
| `Palay` | the whole film, 1920x1080, 30 fps | 10460 |
| `Opening` | the first 35.77 s | 1073 |
| `CastSheet` | still with the cast | 1 |

1. `npm install`, then `npm run -s world` (copies the engine, the overlays and `../web` into `public/`).
2. `render-shots.sh <composition> <work dir> <cuts.txt> <frames> [min part] [jobs] [parts]` renders in parts that begin and end on cuts; a part that exists is not rendered again.
3. `../finish.sh <work dir> <mix.wav> <out.mp4> <seconds>` joins the parts and adds the sound at -14 LUFS.

The voice, the mix, `timing.json` and the renders are not in the repository.
