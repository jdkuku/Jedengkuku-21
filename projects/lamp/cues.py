# sound cues of this film, run by ../bote/mix.py: s(time, sound, level dB, align, speed, cut, pan, fade); w(word, from) = when that word starts
iha, hin, mam = w('nagpapa-ihaw'), w('hindi', 14), w('mamaya')
s(.02, 'g:crickets-2', -21, cut=6.9, fade=.5); s(.03, 'm:143', -11)
s(w('nagtaka') + .02, 'g:gasp-1', -10); s(w('nagtaka') + .10, 'm:095', -13); s(w('makita') + .02, 'm:088', -12)
s(w('makintab'), 'm:145', -9); s(w('likod') - .06, 'm:049', -10); s(w('maliit'), 'g:spring-2', -14, cut=.6); s(w('led'), 'm:050', -10); s(w('led') + .05, 'm:038', -13); s(w('lito') - .04, 'm:052', -10)
s(7.42, 'g:frying_sizzle-1', -14, cut=1.0, fade=.3); s(7.60, 'g:card-fan-1', -14)
for i in range(3): s(w('agad') + .02 + i * .22, f'g:footstep_concrete_00{i}', -11)
s(w('tinawanan') + .05, 'g:laugh-1', -13, cut=1.5, fade=.4); s(w('aling') + .05, 'm:083', -15, cut=1.2, fade=.4)
s(w('hoy'), 'm:098', -10)
for i in range(3): s(iha + .06 + i * .14, f'g:pop-{i + 1}', -12, pan=-.5 + i * .5)
s(iha + .10, 'g:frying_sizzle-2', -12, cut=1.45, fade=.25); s(iha + .38, 'm:029', -10)
s(w('lamp', 13) - .02, 'm:053', -8); s(w('lamp', 13) + .02, 'm:036', -12)
s(hin + .16, 'g:impactMetal_heavy_001', -8); s(hin + .20, 'g:cat-1', -13, cut=.8); s(w('oven') - .02, 'g:ding-1', -11, cut=.7); s(w('oven') + .04, 'm:045', -10)
s(w('hintayin') - .02, 'g:chime-1', -16, cut=1.1, fade=.4); s(w('mas') - .02, 'm:138', -17, cut=1.4, fade=.2); s(w('maliwanag') + .10, 'm:144', -10); s(mam, 'm:097', -13)
# --- 19 s: making the reflector
alu, foil, pak, ipi, lik, mal, sin, dum, ila, pag, swi, big, lum, dob, lib = w('aluminum'), w('foil'), w('pakurbang'), w('ipinuwesto'), w('likod', 23), w('malamig', 23), w('siniguradong'), w('dumidikit'), w('ilaw', 27.5), w('pagkapindot'), w('switch'), w('biglang'), w('lumiwanag'), w('doble'), w('libro')
s(w('binalot') + .02, 'm:163', -13, cut=.7, fade=.2); s(alu, 'g:paper-1', -12, cut=.8, fade=.2); s(foil, 'm:144', -12); s(pak + .02, 'g:spring-1', -13, cut=.6); s(ipi + .10, 'm:010', -12); s(lik, 'g:impactPlank_medium_001', -9)
s(mal, 'g:ice-1', -13, cut=.9, fade=.2); s(mal + .10, 'm:143', -16); s(sin + .04, 'm:052', -12); s(ila, 'm:041', -14)
# --- the switch
s(pag + .1, 'g:heartbeat-1', -13, cut=.9, fade=.2); s(swi, 'm:064', -5); s(swi + .01, 'g:switch1', -7); s(big, 'm:125', -13, cut=1.0, fade=.3); s(lum, 'g:magic-1', -13, cut=1.1, fade=.3); s(lum + .10, 'g:gasp-2', -13); 
s(dob, 'm:068', -13, cut=1.0, fade=.3)
# --- how the light bounces
s(w('light', 33.4), 'm:051', -11); s(w('light', 33.4) + .06, 'g:chime-2', -16, cut=1.0, fade=.4)
for i, t in enumerate((34.66, 34.98, 35.34, 35.62, 35.92)): s(t, f'g:pop-{i % 5 + 1}', -13, pan=(-.4, .4)[i % 2])
s(w('tumatalbog'), 'm:088', -14); s(w('pabalik'), 'm:089', -14); s(w('harap'), 'm:036', -14)
s(w('dati'), 'm:116', -15, cut=.9, fade=.2)
for i, t in enumerate((37.58, 37.92, 38.26)): s(t, f'g:squish-{i + 1}', -14, pan=-.3)
s(w('nasasayang') + .04, 'm:048', -14); s(w('pader') - .06, 'g:frog-1', -14, cut=.6, fade=.1)
s(w('nang', 39) - .06, 'm:049', -12); s(w('dagdag'), 'm:100', -12, cut=1.0, fade=.3); s(w('kuryente') + .05, 'g:snore-1', -15, cut=1.0, fade=.3)
# --- only for cold LED lamps
s(w('malamig', 41), 'm:042', -14); s(w('led', 42), 'm:143', -14); s(w('ilayo') - .04, 'g:frying_sizzle-2', -12, cut=1.9, fade=.3); s(w('ilayo'), 'm:045', -11); s(w('ilayo') + .08, 'g:gasp-1', -14); s(w('mainit'), 'g:hiss-1', -14, cut=.8, fade=.2); s(w('bumbilya', 44), 'm:029', -8); s(w('bumbilya', 44) + .03, 'm:046', -13)
# --- did you change the bulb?
s(w('teka'), 'm:098', -10); s(w('mas', 47) - .04, 'm:092', -16, cut=.6, fade=.15); s(w('malakas') + .02, 'm:087', -14)
s(w('same'), 'm:050', -12); s(w('tinuruan') + .02, 'g:pencil-1', -13, cut=.5, fade=.1); s(w('tumingin') + .15, 'm:133', -14, cut=.8, fade=.2); s(w('tamang'), 'm:036', -13); s(w('direksiyon'), 'm:069', -14, cut=.9, fade=.3)
# --- the night
kin, nak, hab, fla, sam, chi, nag, kay, ntk = w('kinagabihan'), w('nakapikit-pikit'), w('habang'), w('flashlight'), w('samantalang'), w('chill'), w('nagbabasa'), w('kaya'), w('nagtaka', 61)
s(kin - .10, 'g:crickets-1', -17, cut=8.2, fade=.7); s(kin + .10, 'g:owl-1', -15, cut=1.1, fade=.3); s(w('rosa', 54), 'g:page_turn-1', -15); s(hab - .06, 'm:065', -8); s(hab + .05, 'g:switch2', -10); s(w('bibig'), 'g:squish-2', -13)
s(chi, 'm:052', -12); s(chi + .15, 'g:ice-2', -15, cut=.6, fade=.1); s(nag + .10, 'm:014', -11); s(w('lito', 60) + .28, 'g:drink-1', -11, cut=.6, fade=.1)
# --- the whole kanto
s(kay - .02, 'g:crowd-1', -17, cut=2.0, fade=.25); s(kay + .06, 'm:126', -15, cut=.9, fade=.3)
for i in range(3): s(kay + .06 + i * .14, f'g:pop-{i + 1}', -14, pan=(-.4, .4, 0)[i])
s(ntk + .02, 'g:drum-1', -10, cut=.6, fade=.2); s(ntk + .06, 'g:firework-1', -11, cut=1.1, fade=.25, pan=-.4); s(ntk + .42, 'g:firework-2', -12, cut=.9, fade=.25, pan=.4); s(ntk + .30, 'g:clap-2', -16, cut=.9, fade=.2)
# a soft air pass under each fast camera move (peak on the middle of the move)
mv = [1.09, 3.51, 5.29, 6.61, 7.52, 8.43, 10.66, 11.81, 13.37, 15.53, 18.16, 19.07, pak + .05, ipi + .1, mal + .07, sin + .1, w('mismong') - .1, pag + .05, big + .04, dob + .05, w('dahil') + .1, w('tumatalbog') + .08, w('ilaw', 36) + .03, w('nasasayang') + .15, w('nang', 39) + .1, w('para') + .07, w('ilayo') + .05, w('teka') + .04, w('pinalitan') + .12, w('mas', 47) + .1, w('same') + .04, w('tinuruan') + .08, w('tumingin') + .1, kin + .07, nak + .09, hab + .13, sam + .08, nag + .1, kay + .06, ntk + .2, 62.80]
for i, t in enumerate(mv): s(t, ('m:001', 'm:008', 'm:002', 'm:005', 'm:009', 'm:003')[i % 6], -15 if i % 3 else -13, al='pk', pan=(-.35, .35)[i % 2])
# music: (film start, film end, file, start in file, level, fade in, fade out); one track kept in time, silent for "TEKA!", softer at night
M = [(0, w('teka') - .10, 'sunrise.ogg', 4.6, -20, .03, .06)] + [(a, b, 'sunrise.ogg', 4.6 + a, g, fi, fo) for a, b, g, fi, fo in ((w('pinalitan') - .08, kin, -20, .06, .30), (kin - .30, sam + .20, -24, .30, .40), (sam - .20, D, -20, .40, .05))]
