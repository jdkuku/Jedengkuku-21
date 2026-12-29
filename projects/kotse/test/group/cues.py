# sound of the cast test, run by ../sound.sh: s(time, sound, level dB, align, speed, cut, pan, fade)
s(.45, 'm:008', -20, al='pk', pan=-.2); s(.80, 'm:049', -16, pan=-.2)
for i, t in enumerate([2.44, 2.92, 3.52]): s(t, f'g:footstep_grass_00{i}', -11, pan=-.1); s(t - .42, 'm:087' if i == 0 else 'm:088', -20, cut=.35, fade=.1, pan=-.1)
s(2.05, 'g:laugh-1', -20, cut=1.1, fade=.4, pan=-.1); s(2.30, 'g:paper-1', -16, pan=-.1)
for i in range(3): s(3.20 + i * .40, f'm:0{(8, 9, 10)[i]:02d}', -23, al='pk')
s(4.12, 'g:creak2', -19, cut=.5, fade=.2, pan=.1); s(4.30, 'm:143', -18, pan=.1)
s(5.20, 'm:009', -18, al='pk', pan=.2); s(6.42, 'g:impactSoft_medium_001', -15, pan=.2)
# the flash first, the thunder later
s(6.80, 'g:gasp-1', -12, pan=-.1); s(6.92, 'g:gasp-2', -15, pan=.1); s(7.95, 'g:thunder-1', -9, cut=2.05, fade=.9)
s(7.48, 'm:045', -15, pan=-.3)
for i in range(3): s(7.15 + i * .55, 'm:053', -15, pan=.3)
M = [(0, D, 'settlers-routine.ogg', 12.4, -13, .2, 1.0), (4.0, D, 'g:wind-1', .1, -28, 2.5, .8)]
