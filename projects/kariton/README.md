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

## Code

Engine from `../bote/web`; actors, camera and houses from `../kotse/web`; helpers from `../yero`, `../palayok` and `../tubo`. This film adds:

| File | What it does |
|---|---|
| `web/bukid.js` | the road: ruts, puddles, 770 stones with known shapes, rice, tree, hills; `gy(x, z)` is the height of the road with its stones |
| `web/kariton.js` | both carts and the sacks; `roller()` rolls a circle of the true size over that road, so the big wheel glides and the small one drops into every gap |
| `web/tauhan.js` | Mang Tonio (salakot he can lift), Rico, and walking behind a cart with planted feet |
| `web/kalye.js` | the houses along the road, the LUBAK! sign, everyday light |
| `web/k1.js` ... | the shots, every gesture on its spoken word |
| `web/story.js` | picks the shot for a moment, the frame loop |
| `web/manok.js` | the hen |
| `web/car.js`, `kites.js` | empty stand-ins, so the shared `stage.js` of Kotse runs unchanged |
| `cues.py` | sound effects and music, mixed by `../bote/mix.py` |

```
./render_all.sh frames 0-1926                                    # 4 browsers, continues where it stopped
PROJ=. python3 ../bote/mix.py voice.wav sfx music mix.wav 64.2
PROJ=. ../bote/finish.sh frames mix.wav kariton.mp4 64.2         # captions + sound, -14 LUFS
```

Cast sheet: `./render_all.sh dir 0-7 1080 "&mode=sheet"`, then `cast_sheet.py dir out.png`.

Not in the repo: the voiceover, `web/timing.json`, sounds and renders. Music: "Wagon Wheels", FreeCol soundtrack by Alexander Zhelanov, CC BY 4.0 (credit wherever the video is published); effects CC0.
