# Tubo: "First-Flush Rain Diverter" Short

Mang Nestor lets the first minutes of rain run off through the lower pipe while the whole kanto collects it. Bong laughs from over the fence. Same engine and look as `../bote` and `../lamp`; this folder holds only what is new: cast, rainy set, water, props, story, sound cues.

- `web/cast2.js` cast: Mang Nestor, Bong, Aling Tess, Kiko, Lola Puring
- `web/rain.js` falling rain, splashes, puddles, running water (all driven by film time)
- `web/kanto.js` the two homes, fence, gutters, pipe rig, drums, street, frog, ducks
- `web/things.js` gabi leaf, five-minute timer, upside-down payong, signs
- `web/pipe.js` see-through pipes, the floating ball, the dust/leaf/mud characters, the clear drum, the kanto's own pipe rigs, rainbow
- `web/story.js` camera and acting for 0-19 s, cued to the measured start of each spoken word
- `web/rest.js` camera and acting for 19-64 s, ending on a move that loops to the first frame
- `web/pbr.js` weathered material sets made in code: boards, masonry, concrete, mud, soil, corrugated sheet
- `web/real.js` version 2 look: the world gets real materials, sky, leaves, grass, wooded hills and wet ground that mirrors the scene; the characters keep their toon shading and ink line
- `cues.py` sound cues and music (recorded sounds only)

`web/timing.json` (word times and mouth loudness) is made from the voice file and is not in git.

Stills: `S=<work dir> PROJ=<this folder> ../bote/stills.sh NAME 0,60,120`
All frames: `./render_all.sh <frames dir> 0-1919`
Sound and finish: `../bote/mix.py`, `../bote/finish.sh`
Thumbnail: `web/thumb.js` poses the still and `headline.py` holds the lettering. With `PROJ` set, run in `../bote`: `node render.mjs <dir> 0 1080 1 "&mode=thumb"`, then `python3 thumb.py <dir>/f0000.jpg <out.jpg>`.

Music: "Rainy Day" from FreeCol by Alexander Zhelanov and Stian Grenborgen, CC BY 4.0. Sound effects: CC0 libraries.
