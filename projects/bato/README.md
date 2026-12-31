# Bato (Short)

9:16, 1080x1920, 30 fps, 68.68 s. Mang Celso knocks the prop out from under his new stone arch; Dante, the neighbour with the flat doorway, laughs, until the load comes. `script.txt` is the exact narration; the voice recording matches it word for word.

| Time (s) | On screen |
|---|---|
| 0-3.4 | Two blows with the mallet: the prop flies, the wooden centering drops and topples, the arch stays up; Mang Celso peeks, then grins |
| 3.4-6.2 | "Walang bakal": he lifts the bundle of steel rods and throws it over the wall; the stones fan out to show that nothing is inside |
| 6.2-9.9 | Whip to Dante laughing over the bamboo fence; one neighbour topples over, another drops to the ground |
| 9.9-12.8 | "Hoy, Mang Celso! Babagsak 'yan!" over Mang Celso's shoulder, then arms crashing down |
| 12.8-14.9 | Dante at his flat doorway; on "patag" he strokes his own flat hair |
| 14.9-19.4 | "Hintayin mo lang": cap up and a wink; he knocks on the post, points at the flat lintel, wide shot of both doorways, Dante turns violet, then white again |
| 19.4-24.3 | How it was built: stones set left and right from a scaffold, one wedge shown to the camera with glowing edges, the last pair, the keystone heaved up |
| 24.3-27.3 | The keystone goes in, two pats, the joints glow |
| 27.3-30.2 | "Ang sikreto?": glasses off; two hanging boards, ARCH and COMPRESSION |
| 30.2-35.9 | A bench with a little flat door: a stone marked BIGAT makes it bend, crack and collapse |
| 35.9-40.0 | The same stone on a little arch: chevrons run down both sides; Dante presses with both hands, violet, nothing moves |
| 40.0-44.1 | The real arch: arrows out, then down into the two posts |
| 44.1-49.8 | Fill, coping, cement bags, the big stone and two boys on top; meters BIGAT and HIGPIT; the joints close |
| 49.8-58.4 | "Teka": Dante knocks on the post; Mang Celso explains with his arms; a bag slips onto the flat hair, one neighbour topples over, another sits down |
| 58.4-63.0 | Months: calendar pages, rain, vines; the flat lintel cracks and comes down in three steps while Dante holds it |
| 63.0-66.2 | Both doorways wide, then Mang Celso with coffee, cap lifted |
| 66.2-68.7 | Dante gets an arch too, nobody is surprised; the last 0.7 s is the first picture again (loop) |

## Code

Engine from `../bote/web`; actors, camera and houses from `../kotse/web`; helpers from `../yero`, `../palayok` and `../tubo`. This film adds:

| File | What it does |
|---|---|
| `web/bato.js` | worn stone blocks and the stone material with relief |
| `web/arko.js` | the arch of 11 wedge stones that can open, close and move one by one; the centering, prop and wedges and how they fall; Dante's flat doorway that can crack and sag; mallet, rods, crumbs |
| `web/lugar.js` | the two front yards, walls, bamboo fence, light |
| `web/bukid.js` | the road, rice, tree and hills |
| `web/tauhan.js` | Mang Celso (cap he can lift, glasses), Dante (flat hair), mallet grips |
| `web/gamit4.js` | bench with the two little models (the slab bends and breaks in the geometry), BIGAT stone, chevrons, arrows, hanging boards, wall over the arch, cement bags, scaffold, meters, mug, calendar pages, vines, timber props |
| `web/k1.js` - `web/k4.js` | the shots, every gesture on its spoken word |
| `web/story.js` | picks the shot for a moment, widens every shot by 15 %, the frame loop |
| `web/manok.js` | the hens |
| `cues.py` | sound effects and music, mixed by `../bote/mix.py` |

```
./render_all.sh frames 0-2059                                    # 4 browsers, continues where it stopped
PROJ=. python3 ../bote/mix.py voice.wav sfx music mix.wav 68.68
PROJ=. ../bote/finish.sh frames mix.wav bato.mp4 68.68             # captions + sound, -14 LUFS
```

Cast sheet: `./render_all.sh dir 0-7 1080 "&mode=sheet&ch=1"`, then `cast_sheet.py dir out.png`.

Not in the repo: the voiceover, `web/timing.json`, sounds and renders. Music: "Founders", FreeCol soundtrack by Alexander Zhelanov and Stian Grenborgen, CC BY 4.0 (credit wherever the video is published); effects CC0.

## Thumbnails

`web/thumb.js` poses three pictures (frame 0: Dante shocked, 1: Dante violet, 2: Mang Celso with the prop) and `thumb.py` adds the light and the headline. With the `PROJ` list of `render_all.sh`, run in `../bote`: `node render.mjs <dir> 0,1,2 2160 1 "&mode=thumb&ch=1"`, then `python3 thumb.py <dir>/f0000.jpg <out.jpg> bakal` (or `violet` with frame 1, `suporta` with frame 2).
