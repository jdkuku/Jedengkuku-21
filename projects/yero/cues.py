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
if D > 21:
    but, sir, sik, wnd, prs, rel, yum, mab, dum, baw, tek, nak, tum, pin, hdi, tuw, mtb, man = w('butas'), w('sira'), w('sikreto'), w('wind', 30), w('pressure'), w('relief'), w('yumanig'), w('mabuwal'), w('dumadaloy'), w('bawas'), w('teka'), w('nakatayo'), w('tumba'), w('pinadaan'), w('hindi', 52), w('tuwid'), w('matibay', 59), w('mang', 60)
    # --- 20 s: a chalk line, two slots, then panel after panel
    s(20.42, 'g:impactMetal_light_004', -16, pan=-.1); s(20.74, 'm:165', -12, cut=.60, fade=.1)
    s(21.80, 'g:drill-3', -13, cut=.50, fade=.06); s(21.80, 'g:electric-1', -18, cut=.5, fade=.06); s(22.31, 'm:049', -15); s(22.42, 'g:drill-1', -13, sp=1.12, cut=.46, fade=.06); s(22.42, 'g:electric-1', -18, cut=.46, fade=.06); s(22.89, 'm:050', -15)
    for i, q in enumerate([but - .02, 23.68, w('panel') - .02]):
        s(q - .02, 'g:drill-2', -13, cut=.30, fade=.06, pan=(i - 1) * .3); s(q + .03, f'g:impactMetal_medium_00{i + 1}', -11, pan=(i - 1) * .3); s(q + .08, f'm:05{i}', -14, pan=(i - 1) * .3)
        for k in range(3): s(q + .44 + k * .09, f'g:impactMetal_light_00{(i + k) % 5}', -17 + k, pan=(i - 1) * .3)
    s(24.60, 'm:002', -15, al='pk'); s(sir - .10, 'm:009', -14, pan=-.2); s(sir + .10, 'm:046', -14, cut=.5, fade=.15, pan=-.2); s(25.4, 'g:leaves-1', -18, cut=1.1, fade=.3)
    # --- 27 s: the typhoon arrives
    s(26.62, 'm:005', -12, al='pk'); s(26.66, 'g:wind-1', -13, cut=2.8, fade=.8); s(27.20, 'g:thunder-1', -10, cut=2.8, fade=.9); s(28.12, 'm:146', -14, cut=1.5, fade=.5); s(28.37, 'g:gasp-2', -14, pan=.2); s(29.14, 'g:impactMetal_heavy_002', -13, cut=.4, fade=.1, pan=.3)
    for i in range(7): s(28.20 + i * .14, f'g:impactMetal_medium_00{i % 5}', -19 + i * .5, cut=.2, fade=.08, pan=.3)
    # --- 29.5 s: the secret
    s(29.50, 'm:008', -15); s(sik - .08, 'm:143', -14); s(wnd - .04, 'm:029', -9, pan=-.1); s(prs - .04, 'm:030', -9, pan=.1); s(rel - .04, 'm:029', -8); s(rel, 'g:drum-1', -13, cut=.6, fade=.2); s(rel + .12, 'g:chime-2', -15, cut=1.0, fade=.4)
    # --- 32 s: a solid fence is a sail
    s(32.36, 'm:002', -15, al='pk'); s(32.55, 'g:wind-2', -14, cut=1.8, fade=.5, pan=.2); s(32.74, 'm:051', -13); s(32.95, 'm:113', -17, cut=.75, fade=.2); s(33.22, 'g:creak2', -14); s(33.70, 'g:impactMetal_medium_003', -14, cut=.4, fade=.1); s(34.18, 'g:creak3', -14)
    s(34.40, 'm:006', -14, al='pk'); s(34.42, 'g:ocean_wave-1', -14, cut=4.05, fade=.4); s(34.70, 'g:seagull-1', -19, cut=1.2, fade=.4, pan=-.3); s(35.42, 'g:creak1', -14); s(36.18, 'g:wing_flap-1', -13, cut=.5, fade=.15); s(36.24, 'g:wind-1', -12, cut=2.2, fade=.4); s(36.40, 'g:gasp-1', -13); s(37.02, 'g:creak2', -14); s(37.44, 'g:splash-1', -13); s(38.02, 'g:splash-2', -14)
    s(38.50, 'm:003', -14, al='pk'); s(39.02, 'g:thunder-1', -13, cut=1.4, fade=.5)
    for i in range(10): s(38.86 + i * .085, f'g:impactMetal_medium_00{i % 5}', -17 + i * .5, cut=.2, fade=.08, pan=.1)
    s(39.62, 'g:creak3', -11); s(mab - .16, 'm:116', -14, cut=.36, fade=.08); s(40.10, 'g:car_crash-2', -8, cut=.9, fade=.3); s(40.10, 'g:ground_slam-2', -8); s(40.10, 'g:impactMetal_heavy_001', -7); s(40.14, 'g:splash-1', -10); s(40.40, 'm:087', -10); s(40.50, 'g:bird-4', -16, cut=.5, fade=.2)
    # --- 41 s: a fence with holes lets it through
    s(40.70, 'm:008', -16)
    for k, q in enumerate([w('maliliit', 41), w('na', 41.8), w('puwang', 42), w('puwang', 42) + .12]): s(q, f'm:0{49 + k}', -14)
    s(42.60, 'm:005', -14, al='pk'); s(42.62, 'g:wind-2', -13, cut=1.7, fade=.4); s(dum + .30, 'm:007', -16, al='pk', pan=.2); s(43.50, 'm:006', -17, al='pk', pan=-.2); s(44.28, 'm:002', -16, al='pk'); s(44.36, 'm:051', -15); s(44.62, 'm:117', -15, cut=.6, fade=.2); s(baw + .06, 'm:041', -12, cut=.9, fade=.3); s(45.78, 'm:144', -15)
    # --- 46.5 s: over the fallen fence
    s(46.50, 'g:impactTin_medium_001', -15, pan=.1); s(46.68, 'm:095', -12, cut=.6, fade=.2, pan=.2); s(47.28, 'm:003', -15, al='pk'); s(nak, 'm:088', -15, pan=.2); s(48.93, 'm:139', -15, cut=.5, fade=.1); s(49.32, 'g:hiss-1', -16, cut=.7, fade=.2); s(tum, 'g:impactSoft_heavy_001', -9); s(tum + .02, 'g:impactTin_medium_002', -11); s(50.32, 'm:128', -15, cut=.55, fade=.2)
    s(50.60, 'm:006', -16, al='pk'); s(pin, 'g:wind-2', -17, cut=1.8, fade=.5, pan=-.2); s(52.22, 'm:009', -16); s(hdi - .06, 'g:cloth2', -14, pan=-.2); s(53.05, 'm:118', -17, cut=.7, fade=.3, pan=.2)
    # --- 54 s: the morning after
    s(53.70, 'g:rooster-1', -11, cut=1.7, fade=.3); s(54.62, 'm:007', -18, al='pk'); s(56.20, 'g:impactTin_medium_003', -15, pan=-.3); s(57.32, 'm:008', -17); s(57.94, 'g:breath-2', -13, cut=.7, fade=.2, pan=.2); s(58.12, 'm:010', -17); s(58.76, 'g:impactMetal_medium_002', -12, cut=.5, fade=.2, pan=-.1); s(59.00, 'g:impactMetal_medium_004', -12, cut=.5, fade=.2, pan=-.1); s(tuw + .04, 'm:143', -17); s(59.26, 'g:drink-1', -15, cut=.75, fade=.15, pan=.1); s(man, 'm:145', -15)
    # --- 61 s: every fence on the street gets its holes, and round again
    s(61.36, 'm:002', -15, al='pk')
    for q, n, c, p in [(61.40, 1, .55, .3), (62.02, 3, .5, -.2), (62.62, 2, .45, .3), (63.12, 1, .5, .1), (63.62, 3, .3, -.3), (64.55, 2, .35, .2), (64.95, 1, .45, -.3)]: s(q, f'g:drill-{n}', -18, cut=c, fade=.08, pan=p)
    for k, q in enumerate([61.92, 62.5, 63.05, 63.58, 64.90]): s(q, f'g:impactMetal_light_00{k}', -15, pan=(-1) ** k * .25)
    s(63.80, 'm:005', -15, al='pk'); s(64.00, 'g:laugh-1', -18, cut=.9, fade=.3); s(64.22, 'g:thunder-1', -15, cut=1.3, fade=.5); s(65.46, 'm:050', -15); s(65.46, 'g:drill-1', -11, cut=.92, fade=.03, pan=-.2)
# beds: (film start, film end, file, start in file, level, fade in, fade out)
M = [(0, D, 'tailwind.ogg', 65.9, -20.5, .03, .05), (0, D, 'g:wind-3', .1, -31, .3, .1)]
if D > 21:  # the last bed ends exactly where the first one begins, so the music runs on when the film loops; rain and wind recordings under the storm
    M = [(0, 27.15, 'tailwind.ogg', 65.9, -20.5, .03, .5), (26.70, 54.15, 'fearless-sailors.ogg', 17.5, -20.5, .5, .4), (53.80, D, 'tailwind.ogg', 65.9 - (D - 53.80), -20.5, .35, .01), (26.9, 37.6, 'g:rain-2', .1, -26, .9, 1.2), (36.4, 47.0, 'g:rain-2', .1, -26, 1.2, 1.2), (45.8, 54.1, 'g:rain-2', .1, -26, 1.2, .5), (26.7, 41.3, 'g:wind-4', .2, -27, .8, 1.4), (39.9, 54.1, 'g:wind-4', .2, -27, 1.4, .6), (53.9, 61.6, 'g:forest-1', .5, -29, .5, .4)]
