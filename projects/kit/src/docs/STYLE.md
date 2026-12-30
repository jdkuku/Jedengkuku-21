# House style

## Look
- White round heads, black ink eyes and brows, rosy cheeks for some, thin dark limbs, thick even outlines, bright clothes with a drawn pattern. No necks, no noses.
- The world is the opposite: realistic materials (mud, wood, rusted roofs, stones, puddles), soft shadows, haze in the distance, a warm bright grade. This contrast IS the style; do not make the world flat or the people realistic.
- Filipino village life: sari-sari store, washing on the line, tricycle, hens, palms, rice fields, hills.
- Light tells the mood: `UMAGA` (morning, most scenes), `HAPON` (low warm sun), `WX.dim`, `WX.dark`, `WX.storm`, `WX.after`.

## Story (Short, 40-70 s)
1. **0-2 s**: the strangest or most striking picture, already moving, together with a claim that makes one ask "why?".
2. **2-10 s**: who, where, the bet or the quarrel. Somebody laughs at the hero.
3. **10-30 s**: it goes wrong for the one who laughed, right for the hero; show, do not tell.
4. **30-45 s**: why it works, in one picture: a cut-away, two things side by side, a big board with the term. One idea only, and it must be true.
5. **last 10 s**: the turn: everybody copies the hero, or the joker gets what he asked for. The last picture runs into the first one, so that the film loops. No call to action.

Long-form (4-8 min, 16:9): the same shape per chapter, 8-9 chapters, a question left open at the end of each.

Scripts are spoken Tagalog/Taglish, short sentences, dialogue in quotes, about 150 words per minute. Numbers are written out in words.

## Acting
- Everything has three parts: a small move the other way, the move, the settling. `ring()` after a hit, `ease 'b'` (goes a bit too far and comes back).
- Order of a reaction: eyes, head, chest, hand. `look` keys come first, `E` (expression) 1-3 frames later, hands last.
- One clear gesture per phrase, held long enough to read (0.4 s or more). Do not change pose on every word.
- Weight: a heavy thing bends the knees (`hip: [0, .07, 0]`), lifts the shoulders (`sh`), leans the body against it (`lean`).
- Talking: `talk: [[from, to]]` moves the mouth with the loudness of the voice. Only the one who speaks talks.
- Comedy: hold a still face for 6-10 frames before the reaction. A look into the camera is a joke; use it once or twice.
- Anger: `rage`/`roar` + `mad` up in 0.2 s, back to 0 in 0.3-0.5 s, body shakes a little (`shake: 1`).

## Camera
- Always a little alive (hand-held breathing is built in, `hh` sets how much), and with one clear intention per shot: go in, go along, rise, circle, look past somebody.
- Start and end keys differ clearly (at least 10 % in size or 10 degrees), but nobody should notice the move before the story.
- Lens (`v`, vertical degrees): 28-36 close faces, 38-46 normal, 48-56 wide. In 9:16 use 40-50 for two people.
- 9:16: heads in the upper half; faces never under y = 60 % of the height; captions sit at 68 %. Keep the right edge and the bottom 18 % free of anything important (buttons of the apps).
- 16:9: captions at 90 %; put people on the thirds, let the world show.
- A cut goes on a word or on a hit, never in the middle of a gesture that is still unread. Do not jump across the line between two people who talk.
- `shake` only on real impacts, 0.01-0.03.

## Captions, sound
- 9:16: 1-2 words at a time, white, thick black outline; dialogue in capitals. 16:9: one line, the spoken word yellow.
- Music starts at once, -20 to -21 dB under the voice, no pause without reason. Effects: whoosh on cuts (-13 to -15 dB, align `pk`), contacts loud (-5 to -9 dB), cloth and steps soft (-14 to -18 dB). Real recordings from `sounds/` only.

## Thumbnail
- One idea, two faces at most, a face with an extreme expression takes a third of the picture, the thing the story is about beside it.
- Two lines of 1-3 words, a riddle and not a summary ("BUMIGAT PERO GUMAAN?!"), readable at the size of a stamp, one arrow at most. The headline must be true for the film.
