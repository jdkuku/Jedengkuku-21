# The sound of this film, read by engine/mix.py. Names are in sounds/SOUNDS.md.
# s(time, sound, level in dB below the voice, align, speed, cut, pan, fade)   w('word', from second) = when that word starts   D = length of the film
lolo = w('lolo!', 2); nat = w('natawa'); hindi = w('hindi'); tum = w('tumingala'); big = w('biglang'); bum = w('bumuhos!'); l2 = w('lolo…', bum)
for i in range(int((lolo - .1) / .34)): s(.10 + i * .34, f'g:footstep_grass_00{i % 5}', -16, cut=.3, fade=.08)          # his small steps
s(lolo - .10, 'm:002', -13, 'pk'); s(w('ulan!') - .05, 'g:cloth1', -14)
s(nat - .05, 'm:004', -13, 'pk'); s(nat + .05, 'g:laugh-1', -12, cut=1.5, fade=.4, pan=.2); s(nat + .30, 'g:laugh-2', -13, cut=1.5, fade=.5, pan=-.2); s(nat + .45, 'g:impactSoft_heavy_001', -9, pan=-.2)
s(hindi, 'm:098', -13); s(tum - .05, 'g:cloth2', -14); s(big - .05, 'm:002', -11, 'pk'); s(l2 - .05, 'm:004', -14, 'pk')
M = [(0, D, 'wagon-wheels.ogg', .15, -20.5, .03, .4), (0, big, 'g:forest-1', .1, -31, .2, .3)]
