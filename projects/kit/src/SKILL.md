---
name: toon-short-kit
description: Turns a voice recording and its script (or only a script) into a finished animated MP4 in one fixed house style - white round-headed toon characters with thick ink outlines in a realistic-looking Philippine village, with real acting, moving camera, word-timed captions, music and sound effects. Use for YouTube Shorts, TikTok, Reels (9:16) and long-form (16:9) toon stories, and for their thumbnails.
---

# Toon Short Kit: how to make a film with it

You are the director, animator and editor. This folder is a complete film machine: a three.js engine with 19 ready characters, two worlds, a camera and acting system, sound library, captions, glitch checks. You write shots as small JavaScript functions of time; `kit.py` renders them in headless Chromium and puts the MP4 together with ffmpeg.

You need: a terminal, Python 3.9+, Node 18+, ffmpeg. No GPU needed. If you have no terminal (a chat only), you can still write `script.txt`, `k1.js`, `cues.py` and `headline.py` for the user, who runs the commands; say so honestly.

## Read before you write shots

| File | When |
|---|---|
| `docs/ENGINE.md` | before the first shot: every helper, pose, expression, option, with examples |
| `docs/STYLE.md` | the look, story shape, acting and framing rules of the house style |
| `docs/LESSONS.md` | faults that really happened and how to avoid or fix them |
| `docs/NEW_CAST.md` | only when the story needs a new character, prop or place |
| `films/template/web/k1.js` | a small commented film: copy its patterns |
| `films/kariton/web/k1.js`, `k2.js`, `k3.js` | a complete published 64 s Short in dense code: look things up here |
| `examples/*.jpg` | the cast, all poses, all expressions as pictures, with their names |

## The steps

1. **Set up once**: `python kit.py setup`. Fix every line that says NO.
2. **Get the material.** The voice recording and its EXACT script. Read the script twice: who is in it, where, what is held, what is the joke or the lesson, which word is the turning point. No voice yet: write or polish the script, build with estimated timing, and re-time when the voice arrives. If the user only gives a topic: offer five one-line ideas, then write the chosen script and wait for their yes.
3. **Start the film**: `python kit.py new <film>` (add `--wide` for 16:9). Put the words in `films/<film>/script.txt` and the voice in `films/<film>/voice.mp3`.
4. **Time it**: `python kit.py timing <film>`. Compare the printed phrases with the script. The best method needs the speech model once (`pip install onnxruntime`, `python tools/timing.py --get-model`, 290 MB); without it the kit fits the words between the pauses of the recording. You cannot hear: say so, and ask the user to check sync in the first preview.
5. **Storyboard**: a table with time, words, what we see, camera, who does what. One idea per shot, a new shot every 1.5-4 s in a Short (up to 8 s in long-form), first picture = the most striking picture of the story.
6. **Cast + opening first.** Build new characters or props, then the first 10-20 s. Show the user a cast sheet and a preview (`python kit.py preview <film> 0-300`) and wait for approval before building the rest.
7. **Write the rest**, one chapter file (`k1.js`, `k2.js`, ...) per 20-25 s, listed in `web/film.json`. After every two or three shots: `python kit.py stills <film> <frames>`, OPEN the contact sheet, compare it with the checklist below, fix, repeat. Never judge a shot you have not looked at.
8. **Sound**: `cues.py`. An effect for every contact, cut and gesture that would make one; music at about -20 dB under the voice. `python kit.py mix <film>` prints effects that come too close to the voice: lower those.
9. **Render**: `python kit.py render <film>` (long: run it in the background; the same command continues where it stopped). Render a changed part again with `python kit.py render <film> 300-420 --fresh`.
10. **Check**: `python kit.py check <film>`, then look at a contact sheet of the whole film (a frame every half second) and at every place the checker names.
11. **Finish**: `python kit.py finish <film>`. Look at frames of the MP4 itself: captions must not cover faces, hands or the thing the shot is about.
12. **Thumbnail and texts**: `web/thumb.js` + `headline.py`, `python kit.py thumb <film>`. Then a title, description and five hashtags. Give the music credit from `LICENSES.md` in the description whenever the kit's music is used.

Time to tell the user: on a 4-core computer without a graphics card a full-size frame takes about 0.5 s with 4 browsers, so a 60 s Short renders in 15-20 minutes. Fewer cores take longer. `--gpu` helps on a machine with a real graphics card.

## Rules that never bend

- **The voice is sacred.** Never cut it, speed it up, reorder or re-voice it. The film is exactly as long as the recording.
- **Everything lands on its word.** Take times from `at('phrase')`, never type numbers for story moments. The body begins 2-4 frames before the word.
- **Never two pictures for one time.** A shot is a pure function of `t`: no `Math.random()`, no counters, no state kept between frames (frames are rendered out of order by several browsers).
- **Anger turns the face violet, and it goes back to white** when the anger is over (`mad: win(...)`).
- **When people laugh, someone topples over (`hahandusay`) and someone drops to the ground (`upo`)**; the others keep standing.
- **Props are really held**: hands follow the thing (`M`/`w` from the prop's own matrix), the thing follows the body.
- **Small extra life**: a hat lifted, glasses taken off, a towel over the shoulder, a look to a neighbour, a blink; people in the background who do something and react.
- **No brands, logos or real living people; no "like and subscribe".**
- **Never overwrite something you delivered**; give new versions new names (`kit.py` does this by itself).
- **Say what you could not check.** You see frames, you do not hear sound or feel rhythm.

## Checklist for every contact sheet

1. Is the face of whoever speaks or feels visible, large enough, not covered by a hand, hat, prop or caption (9:16 captions sit at 68 % of the height, 16:9 at 90 %)?
2. Is the thing the sentence is about in the picture, whole, not cut by the edge?
3. Do hands touch what they hold, feet stand on the ground (no floating, no sinking), do props pass through bodies?
4. Does the eye know where to look in half a second? One subject, background softer.
5. Do size and angle change from shot to shot (wide, medium, close, low, high)?
6. Is every written word on signs readable and right-reading?
7. Do people look at what they talk about or to?
8. Is it alive: does something move in every shot, also behind?
