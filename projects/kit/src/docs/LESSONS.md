# Faults that really happened, and what to do

| What was seen | Why | What to do |
|---|---|---|
| Something jumps for one frame | a value depended on the frame before, or a `key()` list was not in order of time | everything from `t`; sort the keys; `python kit.py check` finds it |
| The first or last frame of a shot looks wrong | a time in the shot lies before its cut | start `look`, `E`, `L`, `R` with a key at -1 or 0 |
| `no phrase ...` | the words are not in `script.txt` like that (dash, quote, comma belong to the word before) or the search starts after them | `at('kariton—', 57.5)`: copy the word with its sign; signs are ignored, letters are not |
| A hand floats beside the thing it holds | the thing was placed after the hands, or both were animated separately | place the thing in `props`, give the hand `w`/`M` from the same matrix |
| Person stands in the air or in the ground | another ground height | leave `flat` out; lying people need the small correction given in ENGINE.md |
| Feet slide | body moved without steps | `lakad` or `trip`, never a moving `at` |
| Face covered by hand, hat or handle | camera height or pose | lower the thing, raise the camera, use the other hand, tilt the head. Look at the frame itself |
| Pointing arm crosses the face | the hand on the far side was used | point with the hand nearer to the target |
| Captions cover the point of the picture | it lies at 60-76 % of the height (9:16) | move it up with the camera's `l`, or raise the camera |
| Somebody is cut by the edge | 9:16 is narrow: two people need lens 45-52 at 4-5 m | go back or widen `v`; shoulders over each other instead of side by side |
| Eyes flicker | two expression or look changes within 0.4 s | fewer keys; the engine already blinks at a change |
| A hold looks like a frozen film | nothing moves for more than 0.4 s | a slow camera move, people behind, wind |
| Text on a sign is cut or unreadable | too many letters | 1-2 words per board, 8 % of the picture height or more |
| Music or forest sound stops early | the file is shorter than its place | repeat it with overlaps (see `films/kariton/cues.py`) |
| Words are hard to hear | effects within 4 dB of the voice | `kit.py mix` lists them; lower by 3-5 dB or move them between words |
| Anger stays violet | `mad` without an end | bilog `win(t, from, to, .18, .4)`, karton `io(t, a, b) * (1 - io(t, c, d))` |
| Two laughing people fall into each other | both used the same side | turn them apart (`at` turn), 0.8 m between them, start 0.2 s apart |
| Render stops half way | a browser ran out of memory | run the same command again; with less than 8 GB use `-j 2` |
| Karton: an arm jumps in one frame | the pose changes with `t > x ? A : B` | fine for acting; `python kit.py kinis <film>` writes the in-betweens |
| Karton: a body jumps in one frame | position or `hip` switches | move it with `io(t, a, b)` or `lerp`; kinis repairs arms only |
| Karton: hand bends backwards | `a` too small or large | `a` is measured outward; hand to the own chest or mouth needs 2-3, hand away from the body 0-1 |
| Karton: pale haze, or a person is gone | a number became NaN (0/0, root of a negative) | `python kit.py dry <film>` names the shot |
| Karton: faces too dark on a phone | night or indoor light | light them in the scene first, then `python kit.py light <film>` |
| White smear next to a flash | blur ran over the flash frame | put the frame into `flash` in film.json; jumps inside a shot into `blur_cuts` |
| Lips do not fit | estimated letter times | use the speech model (`tools/timing.py --get-model`), then `timing` again |
| Long render is stopped by a time limit | cloud machines stop programs after some hours | start the same command again; finished frames are kept |
| No browser can be downloaded | the network blocks it | set `KIT_CHROME` to the program file of an installed Chrome, Edge or Chromium |
| The page does not load | a mistake in a chapter file | read the ERR line; test one chapter with `--query "&ch=k2"` |

## Before you say "done"
1. `python kit.py check <film>`; look at every place it names (shakes and lightning are fine).
2. A sheet of the whole film: `python kit.py stills <film> 0,15,30,...`, or frames taken from the finished MP4 with ffmpeg, so that the captions are in the picture.
3. The first and last frame side by side when the film should loop.
4. Length of the MP4 = length of the voice; 1080x1920 (or 1920x1080), 30 fps, sound there, about -14 LUFS (`ffmpeg -i film.mp4 -af ebur128 -f null -`).
5. Read every word on signs and in the headline aloud, letter by letter.
6. Tell the user what you could not check: you did not hear it.
