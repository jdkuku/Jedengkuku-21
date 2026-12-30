# The sound of this film, read by engine/mix.py. Names: sounds/SOUNDS.md. Worked examples: films/template/cues.py, films/kariton/cues.py
# s(time, sound, level in dB below the voice, align, speed, cut, pan, fade)   w('word', from second) = when that one word starts   D = length of the film
s(.40, 'g:cloth1', -14)
for t0 in (D / 2,): s(t0 - .08, 'm:002', -14, 'pk')
# music and long beds: (from, to, file in sounds/music or a sound name, start inside the file, level, fade in, fade out); wagon-wheels.ogg is 57 s long, so it is repeated with small overlaps
M = [(i * 56, min(D, i * 56 + 56.5), 'wagon-wheels.ogg', .15, -20.5, .5 if i else .03, .5) for i in range(int((D - 1) // 56) + 1)]
