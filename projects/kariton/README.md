# Kariton (Short)

9:16, 1080x1920, 30 fps, 64.2 s. Mang Tonio puts two giant wheels on his push cart; Rico laughs, until both carts meet the stony road. `script.txt` is the exact narration; the voice recording must match it word for word (the recording says "...ang kailangan sa malubak!", without "na daan").

| Time (s) | On screen |
|---|---|
| 0-2.7 | Mang Tonio rolls a giant wheel along the road, hand over hand |
| 2.7-4.5 | He heaves it onto the axle: KLANK, and gives it a spin |
| 4.5-7.3 | From the wheel over the cart to the long stony road; he lifts his salakot to look |
| 7.3-11 | Whip to Rico at the roadside: he laughs, one neighbour topples over, another drops to the ground |
| 11-15.7 | "Hoy, Mang Tonio!"; Rico knocks on the wheel, leans on it, and it rolls away from under his elbow |
| 15.7-18.4 | "Hintayin mo lang": hat up, a wink, and the cart rolls with one hand |
| 18.4-20.3 | Rico's wheel is smaller than a hen; he turns violet, then white again |
| 20.3-23.2 | Both throw their last sack on: 150 KILO = 150 KILO |
| 23.2-25.4 | Low over the stones as both carts start |
| 25.4-27.7 | "Parang mataas na pader": the stone grows into a wall in front of Rico, then shrinks back |
| 27.7-29.2 | Close on the small wheel: it hits the stone and stops |
| 29.2-32.1 | Rico's cart dives, he flies over the bar, then pulls in vain while Mang Tonio passes |
| 32.1-35.5 | "Ang sikreto?"; three boards land on LOWER, ROLLING, RESISTANCE |
| 35.5-40.5 | Cut-away of both wheels against the same stone: 31 degrees for the big wheel, 57 for the small one |
| 40.5-45.9 | Rico hits and his feet slip; slow motion of the giant wheel climbing over, the path of its hub drawn in green |
| 45.9-49.1 | "Teka...": one hand on the bar, coffee in the other |
| 49.1-53.6 | "Hindi lang sa bigat"; two PWERSA gauges: one finger against a violet Rico |
| 53.6-58.5 | From above: Rico rolls into the mud hole, pants, slips and sits down |
| 58.5-61.9 | Mang Tonio glides by with the hen on his sacks, lifts his salakot |
| 61.9-64.2 | The whole kanto on giant wheels, then the first picture again (the film loops) |

## Code

Engine from `../bote/web`; actors, camera and houses from `../kotse/web`; helpers from `../yero`, `../palayok` and `../tubo`. This film adds:

| File | What it does |
|---|---|
| `web/bukid.js` | the road: ruts, puddles, 770 stones with known shapes, rice, tree, hills; `gy(x, z)` is the height of the road with its stones |
| `web/kariton.js` | both carts and the sacks; `roller()` rolls a circle of the true size over that road, so the big wheel glides and the small one drops into every gap |
| `web/tauhan.js` | Mang Tonio (salakot he can lift), Rico, and walking behind a cart with planted feet |
| `web/kalye.js` | the houses along the road, the LUBAK! sign, everyday light |
| `web/k1.js`, `k2.js`, `k3.js` | the shots, every gesture on its spoken word |
| `web/gamit3.js` | the stone wall, the boards, the cut-away (angles computed from the stone's own outline), PWERSA gauges, coffee mug, mud, spare giant wheels |
| `web/story.js` | picks the shot for a moment, the frame loop |
| `web/manok.js` | the hen |
| `web/car.js`, `kites.js` | empty stand-ins, so the shared `stage.js` of Kotse runs unchanged |
| `cues.py` | sound effects and music, mixed by `../bote/mix.py` |

```
./render_all.sh frames 0-1926                                    # 4 browsers, continues where it stopped
PROJ=. python3 ../bote/mix.py voice.wav sfx music mix.wav 64.2333
PROJ=. ../bote/finish.sh frames mix.wav kariton.mp4 64.2333         # captions + sound, -14 LUFS
```

Cast sheet: `./render_all.sh dir 0-7 1080 "&mode=sheet"`, then `cast_sheet.py dir out.png`.

Not in the repo: the voiceover, `web/timing.json`, sounds and renders. Music: "Wagon Wheels", FreeCol soundtrack by Alexander Zhelanov, CC BY 4.0 (credit wherever the video is published); effects CC0.

Thumbnail: `web/thumb.js` poses the still (frame 0: Rico shocked, frame 3: violet with anger) and `headline.py` holds the lettering. With the `PROJ` list of `render_all.sh`, run in `../bote`: `node render.mjs <dir> 0,3 1080 1 "&mode=thumb"`, then `PROJ=../kariton python3 thumb.py <dir>/f0000.jpg <out.jpg>`.
