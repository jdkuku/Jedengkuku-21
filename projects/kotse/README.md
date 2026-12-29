# Long form: "Bakit sa Kotse Siya Tumakbo?"

16:9, 1920x1080, 30 fps, about 5:45. Same cast and realistic look as `../palayok`. `script.txt` is the exact narration (about 805 words); the voice recording must match it word for word. Waiting for the voiceover.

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

- `web/` three.js world: `actor.js` (hands with fingers, planted feet, bending spine, eyes that lead the head), `cast3.js` (Mang Nestor with his hat and glasses), `things.js` (towel, basket, lightning), `car.js`, `bukid.js` (fields, tree, road), `light.js`.
- `remotion/` puts the film together and renders it. See its README.
- `test/` the acting test: 18.5 s, one unbroken shot.
