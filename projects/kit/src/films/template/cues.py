# The sound of this film, read by engine/mix.py. Names are in sounds/SOUNDS.md.
# s(time, sound, level in dB below the voice, align, speed, cut, pan, fade)   w('word', from second) = when that word starts   D = length of the film
# align 'on' = the attack falls on the time, 'pk' = the loudest moment falls on it (for whooshes)
tawa = w('biglang'); hoy = w('hoy!'); mt = w('mang', hoy); sal = w('salakot')
for i in range(int((tawa - .1) / .42)): s(.12 + i * .42, f'g:footstep_grass_00{i % 5}', -15, cut=.3, fade=.08)      # walking
s(.9, 'g:chicken-1', -13, cut=.7, fade=.2, pan=.1)
s(tawa - .10, 'm:002', -12, 'pk'); s(tawa + .05, 'g:laugh-1', -12, cut=1.4, fade=.4, pan=.2); s(tawa + .40, 'g:laugh-2', -13, cut=1.6, fade=.5, pan=-.2)
s(tawa + .66, 'g:impactSoft_heavy_001', -9, pan=-.2); s(tawa + .88, 'g:impactSoft_heavy_002', -11, pan=.3)                 # one falls, one sits
s(hoy - .06, 'm:098', -13); s(hoy, 'g:impactSoft_medium_001', -14); s(w('anong') + .05, 'g:cloth1', -14)
s(mt - .06, 'm:004', -14, 'pk'); s(w('may', mt), 'g:cloth2', -14); s(sal + .05, 'g:chicken-2', -10, cut=.8, fade=.2); s(sal + .1, 'g:wing_flap-1', -13, cut=.5, fade=.1)
# music and long beds: (from, to, file in sounds/music or a sound name, start inside the file, level, fade in, fade out)
M = [(0, D, 'wagon-wheels.ogg', .15, -20.5, .03, .4), (0, min(D, 14), 'g:forest-1', .1, -31, .2, .5)]
