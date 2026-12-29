# sound of the acting test, run by ../../bote/mix.py with NOVO=1: s(time, sound, level dB, align, speed, cut, pan, fade)
walk = [.10, .39, .85, 1.31, 1.77, 2.23, 2.69, 3.15, 3.57]; turn = [5.08, 5.38, 5.64]; run = [13.54, 13.77, 14.01, 14.24, 14.47, 14.71, 14.95, 15.18, 15.39]; stand = [15.62, 15.82, 16.26, 16.54, 16.80]
for i, t in enumerate(walk): s(t, f'g:footstep_grass_00{i % 5}', -17 + i * .5, pan=-.35 + i * .04)
for i, t in enumerate(turn): s(t, f'g:footstep_grass_00{(i + 2) % 5}', -17)
for i, t in enumerate(run): s(t, f'g:footstep_grass_00{i % 5}', -10, pan=-.2 + i * .05); s(t + .01, f'g:footstep_concrete_00{i % 5}', -19, pan=-.2 + i * .05)
for i, t in enumerate(stand): s(t, f'g:footstep_grass_00{(i + 1) % 5}', -15, pan=.1)
s(.30, 'g:bird-1', -20, cut=1.6, fade=.4, pan=-.4); s(2.30, 'g:bird-3', -22, cut=1.4, fade=.4, pan=.4)
# basket on the bonnet: wood on tin, the old springs answer
s(4.16, 'g:impactWood_light_001', -10, pan=.15); s(4.17, 'g:impactMetal_light_002', -17, pan=.15); s(4.22, 'g:creak2', -17, cut=.6, fade=.2, pan=.15)
s(5.30, 'g:breath-1', -15, cut=.9, fade=.3)
# towel, hat up, three wipes, hat down
s(5.88, 'g:cloth1', -14); s(6.26, 'm:008', -18, al='pk', pan=.15); s(6.60, 'g:cloth3', -17, pan=.1)
for i, t in enumerate([6.66, 6.92, 7.20]): s(t, f'g:cloth{i % 2 + 2}', -13, cut=.28, fade=.10, pan=(-.1, .1, -.1)[i])
s(7.74, 'm:009', -20, al='pk', pan=.1); s(7.96, 'g:impactSoft_medium_001', -15, pan=.1); s(8.02, 'g:cloth4', -17, pan=.1)
# glasses: off, wiped, held to the light
s(8.80, 'g:metalClick', -20); s(8.92, 'm:010', -20, al='pk')
for i in range(6): s(9.66 + i * .2167, f'g:cloth{i % 4 + 1}', -16 - (i % 2) * 2, cut=.17, fade=.06, sp=1.15, pan=-.1 if i < 3 else .1)
s(11.28, 'm:143', -15, pan=.1); s(11.40, 'g:chime-1', -20, cut=.9, fade=.4, pan=.1)
# the flash first, the thunder later: it is far away
s(12.14, 'g:gasp-1', -12); s(12.96, 'g:metalClick', -17); s(12.98, 'g:thunder-1', -8, cut=4.6, fade=1.6); s(13.10, 'g:cloth2', -15); s(13.40, 'g:impactSoft_medium_002', -16)
for i in range(4): s(13.62 + i * .47, f'g:cloth{i % 4 + 1}', -19, cut=.2, fade=.08)
# handle, latch, old hinges
s(15.70, 'g:metalClick', -12, pan=.1); s(15.88, 'g:metalLatch', -9, pan=.1); s(15.98, 'm:147', -10, pan=.1); s(16.14, 'g:creak1', -13, cut=.6, fade=.2, pan=.1); s(16.66, 'g:creak3', -19, cut=.4, fade=.15, pan=.1)
for i in range(3): s(17.02 + i * .571, f'm:0{(8, 9, 10)[i]:02d}', -20, al='pk', pan=.2)
s(17.10, 'g:thunder-1', -13, cut=1.4, fade=.5, pan=-.3)
# beds: (film start, film end, file, start in file, level, fade in, fade out)
M = [(0, 12.4, 'settlers-routine.ogg', 0, -13, .4, 1.0), (12.95, D, 'fearless-sailors.ogg', 17.5, -12, .15, 1.0), (5.0, 10.6, 'g:wind-1', .3, -30, 2.5, 1.2), (9.2, 14.8, 'g:wind-1', .3, -26, 1.4, 1.4), (13.2, D, 'g:wind-1', .5, -21, 1.2, .8)]
