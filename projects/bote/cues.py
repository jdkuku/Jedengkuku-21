# sound cues of this film, run by mix.py: s(time, sound, level dB, align, speed, cut, pan, fade); w(word, from) = when that word starts
# --- opening
s(.05, 'g:creak1', -10); s(.02, 'g:rooster-2', -15, cut=1.6, fade=.4); s(w('nagulat'), 'g:gasp-1', -9); s(w('nagulat'), 'm:088', -13); s(w('bote') + .02, 'g:drip-2', -8); s(w('bote') + .10, 'm:170', -14)
s(w('pinto') + .1, 'g:creak2', -13); s(w('nakatali'), 'g:handleSmallLeather', -9); s(w('makapal'), 'm:020', -10); s(w('pisi'), 'm:095', -13); s(w('pisi') + .35, 'm:096', -15)
for i in range(4): s(w('agad') + .12 + i * .24, f'g:footstep0{i + 1}', -13)
s(w('humalakhak') + .05, 'g:laugh-1', -11, cut=1.7, fade=.4); s(w('labas') + .2, 'g:chicken-1', -16); s(w('hoy') - .02, 'm:098', -11); s(w('nagpapainom') + .45, 'g:water_flow-1', -13, cut=1.4, fade=.3); s(w('malunod'), 'g:bubbles-1', -11, cut=1.0); s(w('mo', 19), 'g:laugh-2', -13, cut=1.1, fade=.3)
# --- "hintayin mo lang"
s(19.98, 'g:doorOpen_1', -9); s(w('mas', 21), 'm:087', -12); s(w('masipag'), 'm:041', -14); s(w('masipag') + .45, 'g:squish-1', -15); s(w('masipag') + .95, 'g:squish-2', -15); s(w('magsara'), 'm:048', -12); s(w('magsara') + .1, 'g:gasp-3', -13); s(w('ngumiti') + .32, 'm:036', -15)
# --- making it
for i, t in enumerate((28.62, 29.02, 29.42, 29.82)): s(t, f'g:hammer-{i % 5 + 1}', -7)
s(w('nagkabit'), 'g:metalClick', -10); s(w('maliit') + .1, 'm:102', -15, cut=.9); s(w('eye-hook') + .25, 'g:wrench-1', -11, cut=1.0); s(w('hamba') + .2, 'm:029', -10); s(w('pinadaan') + .05, 'g:cloth1', -8); s(w('pinadaan') + .45, 'g:cloth3', -9); s(w('matibay'), 'g:creak3', -11); s(w('matibay') + .5, 'g:laugh-2', -16, cut=.8); s(w('itinali'), 'g:clothBelt', -8); s(w('dulo', 37), 'g:handleSmallLeather2', -7); s(w('pinto', 38), 'm:030', -11)
s(w('bote', 40.3), 'g:pour-1', -9, cut=1.0, fade=.15); s(w('bote', 40.3) + .45, 'm:160', -13, cut=.9); s(w('tubig', 41.3) + .12, 'g:wrench-2', -13, cut=.35); s(w('tubig', 41.3) + .42, 'm:052', -9)
# --- arms full
for i in range(9): s(42.35 + i * .40, f'g:footstep0{i % 8}', -14)
s(w('dumaan') + .2, 'g:chicken-2', -13, cut=1.2); s(w('maraming') + .1, 'g:chicken-4', -12, cut=1.0); s(47.40, 'm:021', -4); s(47.42, 'g:impactWood_heavy_001', -4); s(47.55, 'g:doorOpen_2', -7); s(47.62, 'g:chicken-3', -10, cut=1.1); s(w('nanlaki'), 'g:gasp-2', -8); s(w('nanlaki') + .02, 'm:019', -9)
s(50.75, 'g:creak1', -9, sp=.80); s(51.75, 'g:creak2', -10, sp=.85); s(52.75, 'g:creak3', -11, sp=.85); s(53.84, 'm:065', -5); s(53.98, 'm:097', -13)
# --- the secret
s(w('ang', 54.3) + .30, 'g:chain-1', -13, cut=.7); s(w('sikreto') + .1, 'm:143', -14); s(w('gravity', 55), 'g:ground_slam-1', -6); s(w('counterweight'), 'g:ground_slam-2', -5); s(w('counterweight') + .1, 'g:tambourine-2', -14); s(w('binubuksan'), 'g:doorOpen_1', -9); s(58.6, 'g:creak1', -12); s(60.0, 'm:091', -14, cut=1.2); s(w('pataas'), 'm:049', -11)
s(w('mabigat') + .1, 'g:creak2', -11, sp=.7); s(w('bitawan'), 'm:051', -8); s(w('bitawan') + .05, 'm:093', -13, cut=1.1); s(w('hinihila', 64), 'm:020', -9); s(w('gravity', 64), 'm:026', -10); s(w('pababa'), 'm:094', -13, cut=.9); s(w('kusa', 67), 'm:050', -12); s(67.8, 'g:creak3', -12, sp=.8); s(69.35, 'm:065', -6); s(69.45, 'g:clap-1', -13)
s(w('spring') + .12, 'm:045', -10); s(w('spring') + .45, 'm:090', -9); s(w('door', 71) + .15, 'm:047', -9); s(w('closer'), 'm:102', -13, cut=.8)
# --- why so soft?
s(w('teka'), 'm:098', -11); s(74.0, 'g:creak2', -11, sp=.85); s(75.62, 'm:064', -6); s(w('bumalabag') + .15, 'm:096', -14); s(w('tubig', 77.9) - .10, 'm:051', -10); s(w('tubig', 77.9), 'm:042', -16); s(79.0, 'g:pour-2', -9, cut=1.15, fade=.2); s(w('dagdagan') + .02, 'g:squish-3', -10); s(80.22, 'g:doorOpen_2', -11); s(81.05, 'g:doorClose_4', 0); s(81.05, 'g:impactWood_heavy_000', -1); s(81.06, 'g:ground_slam-3', -6); s(81.45, 'm:099', -7); s(81.62, 'g:bird-1', -15, cut=.9, fade=.3)
# --- the storm at Jomar's
s(82.35, 'g:wind-1', -12, cut=7.2, fade=.8); s(88.8, 'g:wind-3', -17, cut=7.4, fade=.6); s(82.5, 'g:owl-1', -15, cut=1.3); s(84.35, 'g:chicken-3', -11, cut=1.3); s(83.15, 'g:leaves-1', -15); s(86.25, 'g:creak1', -18)
for i, (t, g) in enumerate(((87.42, 1), (88.18, 2), (89.95, -6), (90.72, -7), (91.50, -7), (92.60, -11), (93.55, -12), (94.60, -14), (95.50, -14))): s(t, f'g:doorClose_{i % 4 + 1}', g); s(t, f'g:impactWood_heavy_00{i % 5}', g - 1); s(t + .01, f'g:ground_slam-{i % 5 + 1}', g - 6)
s(88.75, 'g:creak2', -13); s(90.05, 'g:gasp-1', -12); s(92.15, 'g:bee-1', -13, sp=1.7, cut=2.2, fade=.3, pan=-.5); s(92.9, 'g:bee-2', -12, sp=1.8, cut=2.8, fade=.4, pan=.5); s(94.5, 'g:bee-3', -16, sp=1.8, cut=1.6, fade=.3); s(95.25, 'm:048', -14)
# --- the quiet house
s(96.4, 'g:crickets-1', -17, cut=9.6, fade=.8); s(97.78, 'g:doorOpen_1', -13); s(98.50, 'g:drink-1', -7, cut=.9); s(99.55, 'g:porcelain-2', -13); s(101.15, 'g:drink-3', -14, cut=.8); s(102.35, 'g:snore-1', -12, cut=1.5, fade=.3); s(w('nakasilip') - .1, 'g:leaves-2', -14); s(w('jomar', 104.8), 'm:096', -14); s(104.3, 'g:bee-2', -18, sp=1.8, cut=1.8, fade=.4); s(w('bintana'), 'g:gasp-3', -12)
# --- everyone has one
s(106.7, 'g:crowd-1', -19, cut=2.3, fade=.3); s(106.72, 'g:clap-2', -17); s(106.60, 'g:tambourine-3', -15)
for i in range(6): s(106.95 + i * .27, ('m:064', 'm:065', 'g:doorClose_2')[i % 3], -16, pan=(-.5, .5, 0)[i % 3])
s(108.72, 'g:creak1', -15)
# --- a soft air pass under each fast camera move (peak on the middle of the move)
mv = [w('nagulat') - .13, w('may') + .13, w('bote') + .01, w('mang') + .1, w('gamit') + .3, w('pisi') + .12, w('hoy') + .05, w('malunod') + .1, 20.1, w('mas', 21) + .03, w('kaysa') + .46, w('ngumiti') + .05, w('nagkabit') + .06, w('eye-hook') + .16, w('pinadaan') + .06, w('itinali') + .08, w('kabilang') + .1, w('maya-maya') + .2, w('at', 48.6) + .05, w('dahan-dahang', 50.8) + .1, w('ang', 54.3) + .22, w('gravity', 55) + .02, w('kapag', 57) + .1, w('mabigat') + .1, w('hinihila', 64) + .1, w('walang', 69.8) + .08, 72.2, 72.55, w('hindi', 75) + .06, w('sakto') + .06, w('dagdagan') + .1, w('kinagabihan') + .1, w('malakas', 83) + .14, 89.45, w('bukas') - .05, w('kaya', 94) + .06, w('samantala') + .16, 98.3, w('tahimik', 99) + .1, w('habang', 103) + .1, 106.45, 108.62]
for i, t in enumerate(mv): s(t, ('m:001', 'm:008', 'm:002', 'm:005', 'm:009', 'm:003')[i % 6], -15 if i % 3 else -13, al='pk', pan=(-.35, .35)[i % 2])
# --- music: (film start, film end, file, start in file, level, fade in, fade out)
M = [(0, 53.80, 'free-colonist.ogg', 8.0, -20, .03, .10), (55.80, 81.02, 'free-colonist.ogg', 96.0, -19, .03, .04), (82.35, 96.25, 'lost-city.ogg', 6.0, -19, .5, .35), (96.45, 106.45, 'musicbox.ogg', 1.0, -18, .25, .25), (106.55, D, 'free-colonist.ogg', 203.0, -19, .05, .03)]
