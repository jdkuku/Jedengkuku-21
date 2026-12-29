# Long form: "Bakit sa Kotse Siya Tumakbo?"

16:9, 1920x1080, 30 fps, 5:40 (10 203 frames). Same cast and realistic look as `../palayok`. `script.txt` is the exact narration (about 805 words); the voiceover was recorded from it and sets every cut and every movement (`web/timing.json`, not in Git: it is made from the recording).

| # | Chapter | On screen | New to build |
|---|---|---|---|
| 1 | Hook | Open rice field, one big tree, one car, four run left and one runs right | field, tree, car |
| 2 | Lata ng sardinas | Sunny kite contest; Bong's door-sized kite with his own face | kites, picnic |
| 3 | Ang bilang | Flash behind the hill, counting 15, 9, 3; Bong turns violet and ties his kite to the tree | storm front over the field |
| 4 | Ang takbuhan | Under the tree, Bong's hair rises, the dash, the tree splits, then the car is hit | lightning bolts, split tree |
| 5 | Buhay pa tayo? | Five squeezed in the car; burnt aerial, flat tyre | car interior |
| 6 | Ang sikreto | See-through car, current runs over the shell; Faraday's foil room; side flash and ground current at the tree | cutaway car, foil room |
| 7 | Gumaya si Bong | Tricycle, motorcycle, waiting shed, then his own front door | tricycle, motorcycle, shed |
| 8 | Tatlong tandaan | The three rules as real objects | none |
| 9 | Wakas | Next year: thunder far away, all five pile into the car for 30 minutes with the windows shut | regrown tree |

## Facts used, and where they come from

- The metal shell of a hard-topped vehicle protects the people inside with the windows closed; the vehicle itself can be damaged; rubber tyres do not protect (weather.gov/safety/lightning-cars, weather.gov/safety/lightning-myths). Open or soft-topped vehicles do not count.
- Do not touch metal inside. Not presented as perfect protection; a building with walls, wiring and plumbing comes first (NOAA JetStream lightning safety).
- Height, pointy shape and isolation decide where lightning strikes; metal does not attract it (weather.gov/safety/lightning-myths).
- Side flash from a tree and current along the ground (weather.gov/safety/lightning-struck).
- Seconds between flash and thunder divided by 3 = kilometres; 15 s = 5 km; wait 30 minutes after the last thunder (NOAA JetStream).
- Hair standing on end can come seconds before a strike, but most strikes give no warning, so the script says not to wait for it.
- Michael Faraday's foil-lined room, 1836: an electroscope inside showed no charge.
- Do not show a character being struck.

## How it is made

- `web/` the three.js world. `actor.js` (hands with fingers, planted feet, bending spine, eyes that lead the head), `cast3.js` (Mang Nestor with his hat and glasses), `cast4.js` (neighbours), `things.js` (towel, basket, lightning), `car.js`, `bukid.js` (fields, tree, road), `kites.js`, `kanto.js` and `bahayan.js` (the street, its houses, the shop), `bahay.js` (Bong's living room), `silid.js` (Faraday's foil room), `tao.js` (the crowd in the background), `light.js`.
- `web/stage.js` is the toolkit of the story: `at('phrase')` gives the moment those words are spoken, `go()` moves one character, `tawa`, `hahandusay` and `upo` are the three ways to laugh (standing, falling over, sitting down). `web/k1.js` to `k9.js` are the nine chapters, `web/story.js` plays them.
- `cues.py` the sound effects and music, mixed by `../bote/mix.py`; `cuts.txt` the first frame of every shot; `captions_long.py` the captions.
- `remotion/` puts the film together and renders it. See its README.
- `test/` the acting test: 18.5 s, one unbroken shot.

```
cd remotion && ./render-shots.sh Kotse <work dir> ../cuts.txt 10203    # draws the film in parts that begin and end on a cut
./redo-frames.sh Kotse <parts> <new parts> <frames.txt>   # draw only the listed frames again and put them into the finished parts
PROJ=$PWD/.. python3 ../../bote/mix.py <voice.wav> <sounds> <music> mix.wav 340.11
CRF=25 PRE=slow ../finish.sh <work dir> mix.wav <out.mp4> 340.1       # joins the parts, captions, sound at -14 LUFS; CRF 22 gives 530 MB, 25 fits under 500 MB
```

Not in the repo: the voiceover, `web/timing.json`, sounds and renders. Music: FreeCol soundtrack by Alexander Zhelanov, CC BY 4.0 (credit wherever the video is published); effects CC0.

Thumbnails: `web/thumb.js` poses the stills (frame 0 "BAKAL 'YAN!", 1 + 2 the halves of "SINO ANG LIGTAS?", 3 "BUHAY PA TAYO?!", 4 "TAKBO NA!") and `headline.py` holds the lettering. With `PROJ=../kotse:../yero:../palayok:../tubo`, run in `../bote`: `node render.mjs <dir> 0-4 1920 1 "&ar=1.7777778&mode=thumb"`, then `THUMB=bakal|ligtas|buhay|takbo PROJ=../kotse python3 thumb.py <dir>/f000N.jpg <out.jpg>` with N = 0, 1, 3, 4.
