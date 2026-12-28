# sound cues of this film, run by ../bote/mix.py: s(time, sound, level dB, align, speed, cut, pan, fade); w(word, from) = when that word starts
# --- 0-18.6 s: the hook
gab, iba, lol, lik, pal, tah, tak, fla, at_, kan, gin, han, huk, bon, at2, nak, gul = w('gabi'), w('ibinabaon'), w('lola'), w('likod'), w('palihim'), w('tahimik'), w('takip'), w('flashlight'), w('at', 9), w('kanto'), w('ginto'), w('hanggang'), w('hinukay'), w('bong'), w('at', 15), w('nakita'), w('nakakagulat')
for i in range(4): s(.06 + i * .42, f'g:clock_tick-{i % 2 + 1}', -13, cut=.18, pan=.3)
s(.55, 'g:owl-1', -17, cut=1.6, fade=.5, pan=-.5); s(iba - .02, 'g:cloth2', -13); s(iba + .72, 'g:metalPot2', -14, cut=.5, fade=.2); s(iba + .74, 'g:impactSoft_medium_001', -10); s(iba + .06, 'm:050', -14)
for i in range(3): s(lik + .02 + i * .38, 'g:dig-1', -15 - i, sp=1.15, cut=.3, fade=.1)
s(pal - .10, 'm:008', -14, al='pk'); s(pal - .02, 'g:gasp-1', -13); s(pal, 'm:052', -14); s(pal + .42, 'm:010', -14, pan=.3)
s(tah - .04, 'g:jingles_PIZZI07', -15, cut=1.0, fade=.4); s(tah + .02, 'm:050', -14, pan=.2); s(tah + .62, 'g:cat-1', -13, cut=.8, fade=.2, pan=.5)
s(tak - .30, 'm:009', -14, al='pk'); s(tak, 'g:cloth1', -13); s(fla, 'm:066', -10); s(fla + .06, 'm:143', -16)
for i, (d, p) in enumerate(((-.10, -.3), (.10, 0), (.28, .35))): s(at_ + d + .08, f'g:pop-{i + 1}', -12, pan=p); s(at_ + d + .12, 'g:cloth3', -18, pan=p)
s(kan - .1, 'g:crowd-1', -19, cut=.8, fade=.3); s(gin - .75, 'm:138', -18, cut=.75, fade=.05); s(gin - .02, 'm:020', -11); s(gin, 'm:145', -11); s(gin + .04, 'm:107', -12, cut=1.2, fade=.4); s(gin + .10, 'g:jingles_STEEL02', -15, cut=1.1, fade=.4)
s(han - .10, 'm:003', -14, al='pk'); s(han + .1, 'g:crickets-2', -17, cut=1.6, fade=.5, pan=-.4)
for i, d in enumerate((-.55, -.12, .30, .72, 1.10)): s(huk + d, 'g:dig-1', -8 if i > 1 else -11, sp=(1, 1.08, .95, 1.04, .98)[i]); s(huk + d + .16, 'g:leaves-2', -17, cut=.35, fade=.1, pan=-.3)
s(bon - .05, 'm:029', -10); s(bon + .02, 'g:metalPot1', -12, cut=.6, fade=.2)
s(at2 - .10, 'm:001', -12, al='pk'); s(at2 + .10, 'g:metalPot3', -12, cut=.5, fade=.2); s(at2 + .3, 'g:drumroll-1', -18, cut=1.0, fade=.1); s(gul - .02, 'g:sting-1', -11, cut=1.6, fade=.5); s(gul, 'g:gasp-2', -10); s(gul + .02, 'm:021', -11)
# beds: (film start, film end, file, start in file, level, fade in, fade out)
def night(a, b): return [(a + i * 7.6, min(b, a + i * 7.6 + 8.6), f'g:crickets-{i % 2 + 1}', .1, -27, .1 if i == 0 and a == 0 else .9, .9) for i in range(20) if a + i * 7.6 < b - 1]
M = [(0, min(D, gin - .30), 'lost-city.ogg', 5.0, -20.5, .03, .25), (gin + .55, D, 'lost-city.ogg', 5.0 + gin + .55, -20.5, .5, .05)] + night(0, min(D, 18.6))
