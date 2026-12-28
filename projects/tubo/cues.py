# sound cues of this film, run by ../bote/mix.py: s(time, sound, level dB, align, speed, cut, pan, fade); w(word, from) = when that word starts
una, ula, hab, nag, lah, aga, tin, bon, mul, kab = w('unang'), w('ulan'), w('habang'), w('nag-iipon'), w('lahat'), w('agad'), w('tinawanan'), w('bong'), w('mula'), w('kabilang')
hoy, say, ul2, bki, pin, iba, tub, hin, mas, mal, kay, yo = w('hoy'), w('sayang'), w('ulan', 11), w('bakit'), w('pinapadiretso'), w('ibabang'), w('tubo'), w('hintayin'), w('mas', 15), w('malinis'), w('kaysa'), w("'yo")
s(.02, 'g:thunder-1', -15, cut=2.6, fade=.8); s(.03, 'g:water_flow-2', -15, cut=1.5, fade=.3, pan=.3); s(.04, 'm:050', -12); s(w('nestor') - .05, 'm:052', -11)
for i in range(6): s(una - .10 + i * .20, f'g:clock_tick-{i % 2 + 1}', -11, cut=.18)
s(w('limang'), 'm:036', -10); s(ula - .02, 'g:leaves-1', -12, cut=.9, fade=.2); s(ula + .10, 'g:water_flow-3', -15, cut=.8, fade=.2)
s(hab + .05, 'm:126', -15, cut=.8, fade=.3)
for i, t in enumerate((hab + .12, hab + .60, hab + 1.08, hab + 1.50)): s(t, f'g:splash-{i % 4 + 1}', -14, cut=.6, fade=.15, pan=(-.4, .4, 0)[i % 3])
for i in range(3): s(w('tuwang-tuwang') + i * .30, f'g:pop-{i + 1}', -14, pan=(-.4, .4, 0)[i])
s(lah - .02, 'm:088', -13); s(lah, 'g:crowd-1', -16, cut=.7, fade=.25); s(lah + .36, 'g:splash-5', -11, cut=.7, fade=.2)
s(5.56, 'm:049', -12); s(tin + .02, 'g:laugh-2', -15, cut=1.5, fade=.4, pan=-.2); s(bon - .05, 'm:053', -8); s(bon, 'm:029', -11)
s(kab + .02, 'g:frog-2', -13, cut=.7, fade=.1); s(w('bakod') + .25, 'm:096', -14)
s(hoy, 'm:098', -10); s(hoy + .01, 'g:impactPlank_medium_001', -10); s(ul2 - .02, 'g:pour-1', -13, cut=1.0, fade=.25, pan=-.2); s(ul2, 'm:051', -12)
s(pin, 'm:092', -15, cut=.8, fade=.2); s(iba - .04, 'g:water_flow-1', -13, cut=1.3, fade=.3); s(tub - .02, 'm:045', -11); s(tub + .02, 'g:drum-1', -14, cut=.5, fade=.2)
s(hin - .02, 'g:chime-1', -16, cut=1.0, fade=.4); s(hin + .05, 'm:052', -12); s(mas - .04, 'm:010', -13); s(mal, 'm:143', -11); s(mal + .02, 'g:impactMetal_light_001', -14)
s(kay + .14, 'g:splash-3', -8, cut=.7, fade=.2, pan=-.2); s(kay + .16, 'm:087', -13); s(kay + .32, 'g:frog-1', -9, cut=.7, fade=.1, pan=-.2); s(yo + .04, 'g:gasp-1', -12)
# a soft air pass under each fast camera move (peak on the middle of the move)
mv = [una + .07, ula + .05, hab + .17, lah - .16, 5.63, aga + .05, bon + .05, mul + .29, hoy + .01, say + .11, bki + .11, iba - .03, hin + .04, mas + .08, kay + .09]
for i, t in enumerate(mv): s(t, ('m:001', 'm:008', 'm:002', 'm:005', 'm:009', 'm:003')[i % 6], -15 if i % 3 else -13, al='pk', pan=(-.35, .35)[i % 2])
# beds: (film start, film end, file, start in file, level, fade in, fade out); music in one piece, a real rain recording looped under it
M = [(0, D, 'rainy-day.ogg', 6.0, -20.5, .03, .05)] + [(i * 9.4, min(D, i * 9.4 + 10.6), 'g:rain-2', .1, -24, .03 if i == 0 else 1.2, 1.2 if i * 9.4 + 10.6 < D else .05) for i in range(8) if i * 9.4 < D - .5]
