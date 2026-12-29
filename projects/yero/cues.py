# sound cues of this film, run by ../bote/mix.py: s(time, sound, level dB, align, speed, cut, pan, fade); w(word, from) = when that word starts
bag, yer, ila, mal, aga, tin, mul, kab = w('bagong-bagong'), w('yero'), w('ilang'), w('malakas'), w('agad'), w('tinawanan'), w('mula'), w('kabilang')
hoy, bak, sin, yr2, bin, bmo, hin, mat, kay, sol = w('hoy'), w('bakit'), w('sinisira'), w('yero', 13), w('bintana'), w('bakod', 15), w('hintayin'), w('matibay'), w('kaysa'), w('solid')
# --- the drill bites, the disc drops
s(.0, 'g:drill-1', -9, cut=1.22, fade=.06, pan=-.2); s(.02, 'g:electric-1', -17, cut=1.2, fade=.1, pan=-.2); s(1.22, 'g:impactMetal_medium_001', -8, pan=-.2); s(1.24, 'm:050', -14); s(1.86, 'g:impactMetal_light_001', -11, pan=-.1); s(2.02, 'g:impactMetal_light_003', -15, pan=-.1)
s(bag + .06, 'g:cloth2', -14); s(yer, 'm:143', -12); s(yer + .15, 'm:144', -15)
# --- through the hole to the storm
s(4.42, 'm:005', -11, al='pk'); s(4.42, 'g:drum-1', -15, cut=.5, fade=.2); s(4.62, 'g:wind-1', -14, cut=2.0, fade=.5); s(5.24, 'g:thunder-1', -12, cut=2.0, fade=.7); s(4.95, 'g:leaves-1', -16, cut=.8, fade=.2); s(5.55, 'g:wing_flap-1', -14, cut=.6, fade=.2, pan=-.2); s(6.05, 'g:wing_flap-2', -15, cut=.5, fade=.2, pan=.3); s(5.7, 'g:bird-3', -20, cut=.8, fade=.3)
# --- Toto
s(6.82, 'm:045', -11, pan=.2); s(tin - .02, 'g:laugh-2', -13, cut=1.7, fade=.4, pan=.2); s(tin, 'm:088', -14)
for i in range(4): s(tin + .10 + i * .42, f'g:impactSoft_medium_00{i}', -10, pan=.15)
s(mul + .42, 'm:002', -14, al='pk'); s(kab + .1, 'g:laugh-1', -17, cut=.7, fade=.25, pan=.3)
s(hoy, 'm:098', -11, pan=.1); s(bak, 'm:010', -14); s(sin + .02, 'g:impactMetal_light_002', -12, pan=-.3); s(yr2, 'g:laugh-1', -17, cut=.55, fade=.15, pan=.3)
s(bin - .03, 'm:051', -9); s(bin + .02, 'g:chime-1', -15, cut=.6, fade=.2); s(bin + .16, 'm:098', -14); s(w('mo', 15.2), 'g:laugh-2', -15, cut=.62, fade=.2, pan=.2)
# --- Mang Ramon answers
s(hin - .06, 'g:cloth1', -14); s(mat - .10, 'g:drill-2', -14, cut=.50, fade=.12); s(mat + .02, 'm:052', -13); s(kay - .02, 'm:003', -14, al='pk'); s(sol + .02, 'g:drill-2', -14, cut=.42, fade=.1, pan=.1); s(18.88, 'm:001', -15, al='pk'); s(19.26, 'g:impactMetal_light_002', -10, pan=.2); s(19.46, 'g:impactMetal_light_003', -10, pan=.2); s(19.20, 'g:wind-2', -13, cut=1.15 if D < 21 else 2.2, fade=.3)
for i in range(5): s(19.62 + i * .13, f'g:impactMetal_medium_00{i}', -17 + i * .7, cut=.25, fade=.1)
s(19.84, 'm:087', -13); s(19.90, 'g:gasp-1', -14)
# beds: (film start, film end, file, start in file, level, fade in, fade out)
M = [(0, D, 'tailwind.ogg', 65.9, -20.5, .03, .05), (0, D, 'g:wind-3', .1, -31, .3, .1)]
