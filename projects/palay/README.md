# Long form: "Sinunog ni Mang Tonio ang Sariling Palay"

16:9, 1920x1080, 30 fps, 5:49 (10460 frames). Same style and cast as `../kotse` and `../kariton`. `script.txt` is the exact narration (750 words); the owner's voiceover sets every cut (word times in `web/timing.json`, not in the repository).

| # | Chapter | On screen | New to build |
|---|---|---|---|
| 1 | Hook | Hilltop, stacked rice, one match, the whole village climbing up angry, then hugging him | hill, rice stacks, fire |
| 2 | Pista | Beach fiesta: bunting, roast pig, Bong singing on a stage, Lola with covered ears | beach, stage, tables, lechon |
| 3 | Lindol | Long shaking, table falls, the lechon flies and Lola catches it, everybody laughs | none |
| 4 | Umurong ang dagat | Sea floor laid bare, fish and shells, Bong runs out with a basin; Mang Tonio looks from sea to rice | sea that draws back |
| 5 | Sunog | Smoke on the hill, buckets, Bong violet, counting heads, Kiko, the roar, the wave takes the empty beach | big wave |
| 6 | Ang sikreto | Cutaway sea: two plates, the snap, the wave slows and grows; trough first or crest first | cutaway model |
| 7 | Totoong nangyari | Japan 1854 by firelight; Moro Gulf 1976 at night | two short sets |
| 8 | Gumaya si Bong | Soap in his hair, one slipper, running from Mang Nestor's rattling car | car from `../kotse` |
| 9 | Tatlong U | Uga, Urong, Ugong as real scenes; wait for the all-clear | none |
| 10 | Wakas | Next year's fiesta on the hill; Bong grills fish next to the new harvest | none |

Files in `web/`: `k1.js`…`k10.js` are the chapters (`film.json` lists them); `araw.js`, `light.js`, `sky.js`, `bukid.js`, `burol.js`, `baryo.js` are the place and its light; `tauhan.js`, `tauhan2.js` the cast and the village; `gamitan.js`, `detalye.js`, `paligo.js`, `senyas.js`, `handaan.js` the props; `dyorama.js` the cut-open model of the sea; `papel.js` the paper theatre. `cues.py` places the sounds and the music, `remotion/` renders, `finish.sh` joins.

## Thumbnails (YouTube, 1920 x 1080)

`web/thumb.js` holds the scenes (open the page with `?mode=thumb`): frame 0 "BAKIT SINUNOG?!", frame 1 "LUMINGON KAYO!", frame 2 "LIBRENG ULAM?!", frame 3 the wave from the side, for checking. `web/daluyong.js` is the big curling wave, made only for these stills. Draw a frame at 3840 x 2160, then:

    python thumb.py <still.jpg> <out.jpg> sunog|lingon|ulam

`thumb.py` makes it 1920 x 1080 and adds the light, the embers, the colours and the headline. Look at the result 320 pixels wide too: that is how it is seen on a phone.

## Movement and camera: like the Shorts (asked for by the owner)

The pattern is `../kariton`, not `../kotse`. Counted in the shot files: Kariton uses about 3 camera keys per shot, 14 camera shakes a minute and a camera that travels with the people (`track`); Kotse has 2.4 keys, 8 shakes a minute and no `track`. So here, for the whole five minutes:

- The camera goes somewhere in every shot: travels beside a runner, circles, rises over the hill, dives to the sea floor. No shot is only a slow push in.
- It moves with the action (starts on the gesture, arrives on the word) and shakes on every hit: earthquake, table, wave, slipper.
- Everybody in the picture does something at every phrase: a hand key, a look or a new expression at least every 1.5 s; big readable poses, overshoot, feet planted with `trip` / `lakad`.
- Props really held (`props` + hand state), small extras (hat lift, wiping sweat, scratching the head), some topple and some sit when laughing, violet with anger.
- Rests: after "Lumingon kayo" and after "Ang tao, hindi" the camera slows down and the picture is calm, so that the wave and the hug are felt.
- Use the kalsada stage of the kit (`stage.js`, `tauhan.js`, `lakad`, `track`) as the base; only the place is new.

Never show anybody being caught by the water: the beach is empty when the wave comes.

## Facts used, and where they come from

- Hamaguchi Goryo burned sheaves of his newly harvested rice at Hiro, Japan, in the 1854 tsunami, and people reached high ground (news.un.org/en/story/2016/11/544422; en.wikipedia.org/wiki/The_Fire_of_Rice_Sheaves). Popular versions are dramatised, so the script says "hango sa totoong nangyari" and gives no number saved.
- Natural signs: strong shaking, sudden retreat or rise of the sea, a roar; any one is enough to leave at once (phivolcs.dost.gov.ph/tsunami).
- In about half of the cases the first arrival is a trough, otherwise the sea just rises; over 700 mph in the deepest ocean, 25-30 mph near the coast (rctwg.humboldt.edu/about-tsunamis/faq).
- The first wave may not be the largest; stay away until officials say it is safe (PHIVOLCS advisories; weather.gov/safety/tsunami-during).
- A sea floor thrown up by an earthquake lifts the water above it (usgs.gov/faqs/what-it-about-earthquake-causes-a-tsunami).
- Moro Gulf, 17 August 1976: first wave 2 to 5 minutes after the earthquake; 85 % of the deaths from the tsunami (phivolcs.dost.gov.ph/1976-august-17-moro-gulf-earthquake). Death tolls differ (5,000 to 8,000), so the script says "libo-libo".
