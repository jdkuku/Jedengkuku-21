# Ang Ibinabaon ni Lola Puring (long form)

16:9, 1920x1080, 30 fps, about 5 minutes. Same cast, kanto and realistic look as `../tubo`. `script.txt` is the exact narration; the voice recording must match it word for word.

| # | Chapter | On screen | New to build |
|---|---|---|---|
| 1 | Hook | Night garden, covered flashlight, something goes into the ground; flash of Bong's shocked face | Lola's back garden, night light |
| 2 | Tsismis | The rumour grows from palayok to jewels to gold to a pirate chest; Bong falls off the chairs | thought bubbles as real objects, stacked chairs |
| 3 | Hatinggabi | Bong crawls under the fence with a pot on the head, digs, opens the palayok: water; Lola with the tsinelas | dig hole, palayok, shovel |
| 4 | Tag-init | Cracked ground, wilted plants, two-pail ration, Lola's green garden and hammock | wilting plants, hammock, dry look |
| 5 | Sa ilalim ng lupa | Cutaway soil, zoom into the clay pores, water drawn out by dry soil and stopping in wet soil, roots hugging the pot | cutaway set, pore close-up, roots |
| 6 | Gumaya si Bong | Shiny red painted pot, still full after a week; paint covers the pores | painted pot |
| 7 | Tatlong tandaan | Bare clay, bury to the neck and plant within a handspan, cover it; old book | lid, handspan, old book |
| 8 | Ang tunay na dahilan | Lola looks left and right: it is hot in the morning | none |
| 9 | Wakas | Whole kanto digs at night, new neighbour whispers "ginto yata"; last small pot glows | new neighbour, glowing pot |

## Facts used, and where they come from

- Water leaves the pot only when the soil around it dries, and stops when the soil is wet: University of Arizona Cooperative Extension (az1911), UC Master Gardeners.
- Water saved: 50-70 % against conventional or can watering (same sources). The script says "mahigit kalahati" and "puwedeng".
- Reach: about twice the pot's width, 20-30 cm between pots (Arizona, NDSU Extension). The script says one handspan.
- Refill every one to several days, at about half full; cover against evaporation and mosquitoes; works better in loose soil than in heavy clay.
- Unglazed pot needed because water passes through the porous wall. That paint or glaze blocks it follows from this; no source tested painted pots.
- Described in the Chinese farming text Fan Shengzhi shu, 1st century BC.

## Code

16:9, 1920x1080, 30 fps. The engine and the characters come from `../bote/web`, shared helpers from `../tubo/web`; this film adds:

| File | What it does |
|---|---|
| `web/story.js` | picks the chapter for a moment, camera keys with cuts, the frame loop |
| `web/ch1.js` ... | one file per chapter: acting, props and light, every gesture on its spoken word |
| `web/stage.js` | shared by all chapters: hide everything, pose people, marks, fireflies |
| `web/light.js` | night, yard lamp, hot day, day, dusk |
| `web/yard.js`, `trees.js`, `plants.js`, `pots.js` | Lola Puring's back yard, trees, vegetables that grow and wilt, clay pots and tools |
| `web/under.js` | the ground cut open: soil, pots in section with water, roots, water pulled out |
| `web/mats.js`, `sky.js`, `world.js`, `cam.js` | surfaces, sky, mesh helpers, camera framing |
| `web/cast2.js` | the neighbours dressed for this story; `mad: 0..1` in a pose turns a face violet with anger |
| `cues.py` | sound effects and music, mixed by `../bote/mix.py` |

```
S=/tmp/x ./stills.sh name shots                      # one still from the middle of every shot
./render_all.sh frames 0-10284                       # 4 browsers, continues where it stopped, restarts a browser that dies
PROJ=. python3 ../bote/mix.py voice.wav sfx music mix.wav 342.83
CRF=22 PRE=slow ./finish.sh frames mix.wav palayok.mp4 342.83   # captions + sound, -14 LUFS; leave CRF and PRE out for a file twice as big
```

Checks before the film is finished:

```
node tools/signs.mjs 0-10284                         # every sign and bubble: off the picture, hidden, or on the captions (JOB=0/4 .. 3/4 to split)
python3 tools/glitch.py                              # frames: missing, frozen, holes, one-frame jumps (usage in the file)
python3 tools/cuts.py frames 0 10284 cuts.txt        # a cut that lands one frame early or late; cuts.txt = the CUTS line the page logs
```

Thumbnail: `web/thumb.js` poses the still and `headline.py` holds the lettering. With `PROJ=../palayok:../tubo`, run in `../bote`: `node render.mjs <dir> 0 1920 1 "&ar=1.7777778&mode=thumb"`, then `PROJ=../palayok python3 thumb.py <dir>/f0000.jpg <out.jpg>`.

Not in the repo: the voiceover, `web/timing.json`, sounds and renders. Music: FreeCol soundtrack by Alexander Zhelanov, CC BY 4.0 (credit wherever the video is published); effects CC0.
