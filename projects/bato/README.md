# Bato (Short)

9:16, 1080x1920, 30 fps, 68.68 s. Mang Celso knocks the prop out from under his new stone arch; Dante, the neighbour with the flat doorway, laughs, until the load comes. `script.txt` is the exact narration; the voice recording matches it word for word.

| Time (s) | On screen |
|---|---|
| 0-3.4 | Two blows with the mallet: the prop flies, the wooden centering drops and topples, the arch stays up; Mang Celso peeks, then grins |
| 3.4-6.2 | "Walang bakal": he lifts the bundle of steel rods and throws it over the wall; the stones fan out to show that nothing is inside |
| 6.2-9.9 | Whip to Dante laughing over the bamboo fence; one neighbour topples over, another drops to the ground |
| 9.9-12.8 | "Hoy, Mang Celso! Babagsak 'yan!" over Mang Celso's shoulder, then arms crashing down |
| 12.8-14.9 | Dante at his flat doorway; on "patag" he strokes his own flat hair |
| 14.9-19.4 | "Hintayin mo lang": cap up and a wink; he knocks on the post, points at the flat lintel, Dante turns violet, then white again |

## Code

Engine from `../bote/web`; actors, camera and houses from `../kotse/web`; helpers from `../yero`, `../palayok` and `../tubo`. This film adds:

| File | What it does |
|---|---|
| `web/bato.js` | worn stone blocks and the stone material with relief |
| `web/arko.js` | the arch of 11 wedge stones that can open, close and move one by one; the centering, prop and wedges and how they fall; Dante's flat doorway that can crack and sag; mallet, rods, crumbs |
| `web/lugar.js` | the two front yards, walls, bamboo fence, light |
| `web/bukid.js` | the road, rice, tree and hills |
| `web/tauhan.js` | Mang Celso (cap he can lift, glasses), Dante (flat hair), mallet grips |
| `web/k1.js` | the shots, every gesture on its spoken word |
| `web/story.js` | picks the shot for a moment, the frame loop |
| `web/manok.js` | the hens |
| `cues.py` | sound effects and music, mixed by `../bote/mix.py` |

```
./render_all.sh frames 0-2059                                    # 4 browsers, continues where it stopped
PROJ=. python3 ../bote/mix.py voice.wav sfx music mix.wav 68.68
PROJ=. ../bote/finish.sh frames mix.wav bato.mp4 68.68             # captions + sound, -14 LUFS
```

Cast sheet: `./render_all.sh dir 0-7 1080 "&mode=sheet&ch=1"`, then `cast_sheet.py dir out.png`.

Not in the repo: the voiceover, `web/timing.json`, sounds and renders. Music: "Founders", FreeCol soundtrack by Alexander Zhelanov and Stian Grenborgen, CC BY 4.0 (credit wherever the video is published); effects CC0.
