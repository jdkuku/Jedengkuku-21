# Yero (Short)

9:16, 1080x1920, 30 fps, 66.35 s. Mang Ramon cuts gaps in his brand-new corrugated fence; Toto next door laughs, until the typhoon comes. `script.txt` is the exact narration; the voice recording must match it word for word.

| Time (s) | On screen |
|---|---|
| 0-3.4 | The hole saw bites the new sheet, sparks, the disc drops; Mang Ramon shows it off |
| 3.4-6.6 | The camera goes through the hole: rice field, storm wall, palms, fleeing birds |
| 6.6-10.4 | Toto pops up over the wall and laughs; both fences side by side |
| 10.4-15.7 | "Hoy, Mang Ramon!"; a little curtained window pops up round the hole |
| 15.7-20.4 | "Hintayin mo lang"; Toto's fence says SOLID! and starts to rattle |
| 20.4-26.6 | Chalk line, slots, then holes in every panel; the BAGO! tag flips to SIRA? |
| 26.6-29.5 | The typhoon runs over the field; both neighbours in the wind |
| 29.5-32.4 | WIND / PRESSURE / RELIEF boards land on their words |
| 32.4-40.7 | The solid fence takes the whole wind (WIND LOAD meter), becomes the sail of a ship, shakes and falls on Toto, who pops up through the O of SOLID! |
| 40.7-46.5 | Through the holes the wind just flows; the meter drops to green |
| 46.5-54.0 | "Bakit nakatayo pa rin 'yan?" (Toto turns violet, then white again) / "Pinadaan ko lang" |
| 54.0-61.4 | Next morning: Toto's fence in the mud with an egret on it, Mang Ramon's straight, coffee |
| 61.4-66.4 | New storm wall, the whole kanto drills; the last second is the first picture again, so picture and music loop |

## Code

Engine and characters from `../bote/web`, helpers from `../tubo/web` and `../palayok/web`; this film adds:

| File | What it does |
|---|---|
| `web/story.js` | picks the scene for a moment, camera keys with cuts, the frame loop |
| `web/open.js` | 0-20.35 s: acting, props, light, every gesture on its spoken word |
| `web/rest.js` | 20.35-66.35 s, same rules; the last 0.9 s calls `open.js` again with shifted time |
| `web/gust.js` | rain, mud and foam spray, wind arrows, the WIND LOAD meter, sea and ship, ruler, chalk, mug, egret |
| `web/stage.js` | hide everything, pose people, signs, sparks, leaves, birds |
| `web/land.js` | the two yards, rice field, palms, trees, houses, wall |
| `web/fence.js`, `sheetm.js` | corrugated fences with real cut-outs (picture, shadow and depth), wind bulge, falling, the drill |
| `web/wind.js`, `sky.js`, `light.js` | one wind that bends everything, the climbing storm wall, day / storm / morning light |
| `web/cast2.js` | Mang Ramon, Toto and the neighbours |
| `cues.py` | sound effects and music, mixed by `../bote/mix.py` |

```
./render_all.sh frames 0-1990                                    # 4 browsers, continues where it stopped
PROJ=. python3 ../bote/mix.py voice.wav sfx music mix.wav 66.35
PROJ=. ../bote/finish.sh frames mix.wav yero.mp4 66.35           # captions + sound, -14 LUFS
```

Cast sheet: `node render.mjs <dir> 0-7 1080 1 "&mode=sheet"` in `../bote` with `PROJ=../yero:../palayok:../tubo`, then `cast_sheet.py`.

Not in the repo: the voiceover, `web/timing.json`, sounds and renders. Music: FreeCol soundtrack by Alexander Zhelanov, CC BY 4.0 (credit wherever the video is published); effects CC0.

Thumbnail: `web/thumb.js` poses the still (frame 0: Toto shocked, frame 2: violet with anger) and `headline.py` holds the lettering. With `PROJ=../yero:../palayok:../tubo`, run in `../bote`: `node render.mjs <dir> 0,2 1080 1 "&mode=thumb"`, then `PROJ=../yero python3 thumb.py <dir>/f0000.jpg <out.jpg>`.
