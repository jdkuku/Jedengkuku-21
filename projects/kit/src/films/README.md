# The films in this kit

| Folder | Style, format | What it shows |
|---|---|---|
| `karton_template` | karton, 9:16, 15 s | start here: walk, lip-sync, laughing, anger, rain, running, two people talking |
| `heat_purge` | karton, 9:16, 71 s | two cars on a hot avenue, sweat, heat in the air, a model of the car |
| `torpedo` | karton, 9:16, 60 s | night, rubber boats, a tower, a train, the inside of a submarine |
| `walnut` | karton, 16:9, 6½ minutes | a whole long-form film with lip-synced dialogue; uses chapters of `torpedo` as well |
| `template`, `kariton`, `bukid_16x9` | bilog | the older style: small start, a whole Short, a 16:9 piece |

- The voices are not here, so these films have no sound of their own; `web/timing.json` keeps the times of the words. Use them to look things up, or render stills.
- `walnut/cues.py` uses eight more pieces of the FreeCol soundtrack that are left out because of their size. Put them into `sounds/music/` if you want to mix it, or change the names.
- Posters: `python kit.py poster heat_purge 42` (or `66`, `aso`), `python kit.py poster torpedo walnut` (or `pindot`, `tren`).
