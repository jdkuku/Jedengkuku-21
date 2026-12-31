# Init: "Heat Purge" (Short, 9:16, 71.39 s)

Paolo opens the roof and the windows of his car at blazing noon, Nilo in the next lane laughs. The hot air rises and is trapped; half a minute of driving with everything open throws it out, only then the cooler goes on. The end leads back into the first sentence (loop): the last camera is the first one.

Flat "Karton" people in the realistic world (`../karton`), 30 fps, 2142 frames.

| file | what it holds |
|---|---|
| `web/awto.js` | the hatchback: glossy paint, seats, dash with a working climate panel, four windows, sliding roof glass, a side that comes off (cutaway) |
| `web/bukid.js`, `web/kalsada.js` | the avenue: asphalt and pavement skins, kerbs, crossing, traffic light, the 42 °C board, noon light, air that trembles |
| `web/tauhan2.js` | Paolo (dark glasses he can push up), Nilo (wet shirt, loose tie, towel), two more drivers; people sitting in a car with an arm outside; umbrella, fan, handkerchief, iced drink |
| `web/gamit5.js` | camera keys, hot and cool air, ribbons, sparkles, big letters, thermometer, stopwatch, fuel gauge, the egg on the bonnet |
| `web/dagdag.js` | the running gag and small details: the dog that rides with Nilo, melts and leaps to Paolo's car; people on the pavement; temperature tags; rolls baking on the dash; two fuel gauges; papers in the wind |
| `web/b1.js` - `web/b3.js` | the shots, every gesture on its spoken word |
| `web/story.js` | picks the shot for a moment (`&ch=1,2,3`) |
| `web/sheet.js`, `cast_sheet.py` | cast sheet |
| `cues.py` | sound effects and music, mixed by `../bote/mix.py` |

`web/timing.json` (word times) and the voice are not in the repository.

```
./render_all.sh frames 0-2141 1080 "&mode=story&ch=1,2,3"         # 4 browsers, continues where it stopped
python3 ../karton/labo.py frames blurred 0-92,...                 # motion blur, one range per shot
PROJ=. python3 ../bote/mix.py voice.mp3 sfx music mix.wav 71.39
PROJ=. LUT=grade.cube ../bote/finish.sh blurred mix.wav init.mp4 71.39   # grade, captions, sound, -14 LUFS
```

Cast sheet: `./render_all.sh dir 0-9 1080 "&mode=sheet"`, then `cast_sheet.py dir out.png`.

Note: the contact-shadow (AO) pass in `../karton/web/gfx.js` reads depth at texel centres (`VQ`); without it smooth car sides get fine upright ribs. Use a new, empty frames folder for every full render: finished files are skipped, whatever their size.

## Thumbnails
`web/thumb.js` (`&mode=thumb`, frames 0-3) holds the poster scenes; render them at 2160 px wide twice, once plain and once with `&wala=1` (no people). `thumb.py <with> <without> <out.jpg> <42|66|aso>` finds the outline of the people from the two, adds light, sparks and snow, and sets the headline behind the heads.

Music: "Tailwind", FreeCol soundtrack by Alexander Zhelanov and Stian Grenborgen, CC BY 4.0 (credit wherever the video is published); effects CC0.
