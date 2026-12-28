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
X = lambda *a, **k: s(*a, **k) if a[0] < D - .1 else None  # skips a cue behind the end when only a part is mixed
def pops(t, n=3, d=.12, g=-13):
    for i in range(n): X(t + i * d, f'g:pop-{i % 5 + 1}', g, pan=(-.35, .35, 0)[i % 3])
def digs(ts, g=-10):
    for i, t in enumerate(ts): X(t, 'g:dig-1', g, sp=(1, 1.08, .95, 1.04)[i % 4], pan=(-.2, .2)[i % 2])
def drips(t, n=3, d=.22, g=-13):
    for i in range(n): X(t + i * d, f'g:drip-{i % 4 + 1}', g, pan=(-.4, .4)[i % 2])
def ticks(t, n, d, g=-13):
    for i in range(n): X(t + i * d, f'g:clock_tick-{i % 2 + 1}', g, cut=.18, pan=.2)
def sign(t, g=-13): X(t, ('m:049', 'm:050', 'm:051', 'm:052')[int(t * 7) % 4], g)
def boing(t, g=-14): X(t, ('m:087', 'm:088', 'm:089', 'm:090')[int(t * 5) % 4], g)
if D > 19:
    # --- 18.6 s: Kiko sees it, the gossip
    k = w('kiko', 18.6); X(k, 'm:052', -13, pan=.4); X(w('nakakita', 19), 'g:gasp-3', -13, pan=.4); boing(w('nakakita', 19) + .1, -16)
    for i, a in enumerate((w('kagabi') - .25, w('kagabi') + .2)): digs([a], -12)
    X(w('isa', 22), 'g:metalPot2', -14, cut=.4, fade=.15); digs([w('naman', 22.5), w('ngayon')], -12)
    X(w('kinaumagahan') - .05, 'g:rooster-1', -14, cut=1.3, fade=.3, pan=-.3); X(w('kumalat'), 'g:crowd-1', -17, cut=1.4, fade=.4); sign(w('balita'))
    X(w('alahas') - .02, 'm:143', -11); X(w('alahas') + .08, 'g:chime-2', -15, cut=.9, fade=.3); X(w('tanghali') - .1, 'm:050', -14); X(w('ginto', 30), 'm:145', -11); X(w('ginto', 30) + .05, 'm:108', -13, cut=1.0, fade=.4)
    X(w('baul'), 'g:creak2', -12, cut=.8, fade=.2); X(w('baul') + .12, 'g:impactWood_heavy_001', -12); X(w('pirata'), 'm:021', -12); X(w('pirata') + .05, 'g:seagull-1', -15, cut=1.0, fade=.3, pan=.4)
    X(w('nestor', 34), 'm:010', -13); X(w('nakisali'), 'g:drink-1', -13, cut=.7, fade=.15); X(w('ngumiti'), 'g:ding-1', -15, cut=.8, fade=.3); X(w('may', 39.5) + .5, 'g:drink-3', -15, cut=.6, fade=.15); X(w('hayaan'), 'm:052', -15)
    # chairs on chairs
    n = w('nagpatong-patong')
    for i, a in enumerate((n, n + .36, n + .72, w('pa', 43), w('silya'))): X(a, f'g:impactWood_medium_00{i % 5}', -10 - (i == 0), sp=1 + .06 * i); X(a + .03, 'g:creak1', -18, cut=.35, fade=.1)
    X(w('makasilip'), 'g:creak3', -11, cut=1.0, fade=.2); X(w('bumagsak') - .28, 'm:094', -13, cut=.7, fade=.1); X(w('bumagsak') + .46, 'g:impactWood_heavy_003', -7); X(w('bumagsak') + .47, 'm:022', -10); X(w('bumagsak') + .60, 'g:chicken-2', -13, cut=.9, fade=.2, pan=.4)
    X(w('dalawang', 47) - .28, 'm:092', -14, cut=.6, fade=.1); X(w('beses') - .02, 'g:impactWood_heavy_004', -7); X(w('beses'), 'm:020', -10); X(w('beses') + .12, 'g:metalPot3', -12, cut=.6, fade=.2)
    # cannot sleep
    X(w('gabing') - .1, 'g:owl-2', -15, cut=1.2, fade=.4, pan=-.4); ticks(w('hindi', 49.5), 5, .42); X(w('makatulog'), 'g:breath-2', -13, cut=.8, fade=.2); X(w('gabi-gabi') - .02, 'm:052', -14); X(w('siguradong'), 'm:144', -14); X(w('mayaman'), 'g:handleCoins', -11); X(w('mayaman') + .3, 'm:109', -14, cut=1.0, fade=.3); X(w('lola', 54.5), 'm:100', -14, cut=.9, fade=.3)
    # --- 55.5 s: midnight
    X(w('hatinggabi') - .03, 'm:179', -14, cut=1.2, fade=.5)
    for i in range(3): X(w('gumapang') + i * .42, f'g:leaves-{i + 2}', -14, cut=.4, fade=.1, pan=-.3 + .2 * i); X(w('gumapang') + .15 + i * .42, 'g:cloth3', -17)
    X(w('bakod', 58) + .1, 'g:creak2', -15, cut=.5, fade=.1); X(w('pala'), 'g:impactMetal_medium_002', -12); X(w('kaldero') + .02, 'g:metalPot1', -7); X(w('kaldero') + .03, 'g:impactMetal_heavy_002', -13); boing(w('kaldero') + .16, -16)
    digs([w('hukay', 61), w('hukay', 61) + .42, w('hukay', 62), w('pa', 62.5) + .05]); X(w('tok') - .02, 'g:impactWood_heavy_000', -5); X(w('tok'), 'g:impactPlate_heavy_001', -9); X(w('tinamaan') - .05, 'g:gasp-1', -12); X(w('tinamaan'), 'm:143', -14)
    X(w('dahan-dahan', 65) + .1, 'm:138', -17, cut=1.6, fade=.1); X(w('binuksan'), 'g:porcelain-1', -13, cut=.8, fade=.2); X(w('nanginginig'), 'g:porcelain-3', -13, cut=.9, fade=.2)
    for i in range(3): X(w('kamay') - .1 + i * .42, 'g:heartbeat-1', -11, cut=.4, fade=.08)
    X(w('loob', 69) + .02, 'm:140', -14, cut=.78, fade=.03); X(w('tubig', 70) - .02, 'g:sting-2', -10, cut=1.0, fade=.4); X(w('tubig', 70), 'g:splash-2', -10, cut=.6, fade=.2); X(w('tubig', 70) + .35, 'g:drip-2', -11)
    X(w('bumukas') - .02, 'm:066', -7); X(w('bumukas'), 'g:electric-1', -17, cut=.5, fade=.2); X(w('nakatayo') + .05, 'm:023', -13, cut=1.4, fade=.5); X(w('hawak'), 'm:008', -14); X(w('tsinelas'), 'g:slap-1', -11); X(w('bong', 76) - .02, 'm:022', -9); X(w('bong', 76), 'g:drum-2', -11, cut=.7, fade=.2)
    X(w('hinuhukay'), 'g:drum-3', -15, cut=.5, fade=.1); X(w('pandilig', 79) - .02, 'm:095', -13); X(w('ilalim', 81), 'm:117', -15, cut=.7, fade=.2); X(w('ibabaw'), 'm:114', -15, cut=.7, fade=.2); X(w('halaman', 83), 'g:leaves-1', -14, cut=.6, fade=.2)
    X(w('tawang-tawa') - .02, 'g:laugh-1', -13, cut=1.3, fade=.3, pan=.3); X(w('tawang-tawa', 87), 'm:083', -15, cut=1.9, fade=.5); X(w('kanto', 88), 'g:laugh-2', -15, cut=.9, fade=.3, pan=-.4)
    X(w('nagdidilig', 90), 'g:pour-1', -13, cut=1.3, fade=.3); drips(w('lupa', 91) + .1, 2); X(w('sa', 92), 'm:117', -15, cut=.8, fade=.2); X(w('lupa', 93), 'g:squish-1', -12); X(w('hindi', 94), 'm:052', -14); X(w('hintayin'), 'g:clock_tick-1', -12, cut=.18); X(w('tag-init', 96), 'g:sting-4', -17, cut=1.0, fade=.4); X(w('iho'), 'g:ding-2', -15, cut=.8, fade=.3)
    # --- 97.8 s: the hot season
    X(w('dumating', 97.5), 'g:wind-2', -13, cut=2.0, fade=.6); X(w('tag-init', 98), 'g:frying_sizzle-1', -14, cut=1.3, fade=.4); X(w('buwan', 99), 'g:page_turn-1', -13); X(w('walang', 100), 'm:045', -14)
    for i in range(3): X(w('bitak-bitak') + i * .2, f'g:twig_snap-{i % 2 + 1}', -9, pan=(-.4, .4, 0)[i]); X(w('bitak-bitak') + .05 + i * .2, f'g:impactMining_00{i}', -13)
    X(w('rasyon') - .1, 'g:water_flow-3', -14, cut=1.0, fade=.2); X(w('dalawang', 104) - .02, 'g:impactMetal_light_003', -9); X(w('timba', 104.3), 'g:impactMetal_light_001', -9); X(w('lang', 104.6), 'm:020', -11); X(w('bahay', 105), 'g:crowd-1', -17, cut=.8, fade=.3); drips(w('bawat', 105), 3, .28)
    X(w('nalanta'), 'm:116', -13, cut=1.0, fade=.2); X(w('nalanta') + .1, 'g:leaves-4', -15, cut=.7, fade=.2); X(w('yumuko'), 'm:118', -13, cut=1.0, fade=.2); X(w('nestor', 109.5), 'g:creak1', -14, cut=.5, fade=.1)
    for i, q in enumerate((w('nagdidilig', 111.4), w('nagdidilig', 112.8), w('nagdidilig', 114.3))): X(q, 'g:splash-%d' % (i + 1), -10, cut=.7, fade=.2); X(q + .05, 'g:pour-2', -14, cut=.9, fade=.2); X(q - .16, f'm:00{i + 1}', -14, al='pk')
    X(w('umaga', 112), 'g:rooster-3', -15, cut=.7, fade=.2); X(w('tanghali', 113.5), 'g:frying_sizzle-2', -14, cut=.7, fade=.2); X(w('gabi', 115.2), 'g:owl-3', -14, cut=.7, fade=.2)
    X(w('ubos'), 'g:impactTin_medium_002', -10); X(w('timba', 116.8), 'g:impactTin_medium_004', -10); X(w('lanta', 117.5), 'm:116', -14, cut=.7, fade=.15); X(w('rin', 118.1), 'g:sting-3', -12, cut=.9, fade=.3); X(w('rin', 118.1) + .03, 'm:022', -11); X(w('rin', 118.1) + .12, 'g:hiss-1', -14, cut=.6, fade=.2)
    X(w('likod', 119), 'm:006', -14, al='pk'); X(w('puring', 120.2), 'm:139', -17, cut=.62, fade=.04); X(w('berde', 121) - .02, 'g:magic-1', -11, cut=1.3, fade=.5); X(w('berde', 121), 'g:jingles_STEEL02', -14, cut=1.1, fade=.4); X(w('berde', 121) + .2, 'g:bird-2', -14, cut=1.2, fade=.3, pan=.4)
    pops(w('mapupula'), 3, .28); X(w('talong', 123.7), 'g:leaves-2', -14, cut=.5, fade=.1); X(w('kasinlaki'), 'm:113', -14, cut=.9, fade=.15); X(w('braso'), 'm:036', -13); boing(w('kiko', 125.5) + .1)
    X(w('lola', 126.7), 'm:095', -14); X(w('duyan', 128), 'g:creak3', -14, cut=.9, fade=.2); X(w('nagpapaypay') + .1, 'g:cloth4', -13); X(w('nagpapaypay') + .55, 'g:cloth4', -14)
    X(w('kailan', 131), 'm:096', -14); X(w('noong', 132.5), 'g:clock_tick-3', -12, cut=.2); X(w('kalahating', 133.9), 'g:impactMetal_light_002', -11); X(w('kalahating', 133.9) + .1, 'g:pour-1', -15, cut=.8, fade=.2); X(w('natira', 135.5), 'm:052', -14); X(w('panlaba'), 'g:bubbles-2', -13, cut=1.0, fade=.2); X(w('panlaba') + .5, 'g:jingles_PIZZI07', -14, cut=1.0, fade=.4)
    # --- 137.5 s: how?
    X(w('paano', 137), 'm:097', -13); X(w("'yon", 138), 'g:pencil-1', -14, cut=.6, fade=.1); sign(w('dilig', 139.5)); X(w('pagbuhos') - .05, 'g:pour-1', -11, cut=2.2, fade=.4); X(w('umaagos'), 'g:water_flow-2', -13, cut=1.5, fade=.4); X(w('palayo'), 'm:009', -14, al='pk'); X(w('sinisipsip'), 'g:hiss-2', -13, cut=1.2, fade=.3); X(w('araw', 146.5), 'g:frying_sizzle-3', -14, cut=.7, fade=.2); drips(w('kaunti'), 3, .4); X(w('ugat', 148.5), 'm:117', -15, cut=.7, fade=.2)
    X(w('bumaba') - .02, 'm:006', -12, al='pk'); X(w('bumaba') + .1, 'g:lowDown', -17); digs([w('ilalim', 151)], -13); X(w('hardin'), 'g:chime-1', -16, cut=1.0, fade=.4); X(w('luwad'), 'g:porcelain-2', -13, cut=.7, fade=.2); X(w('buo', 155.4), 'g:impactPlate_light_001', -11); X(w('nilapitan') + .1, 'm:139', -16, cut=1.3, fade=.1); X(w('libo-libo'), 'g:magic-3', -14, cut=1.0, fade=.4); pops(w('butas', 160.2) - .05, 4, .1)
    X(w('napansin'), 'm:052', -14); X(w('banga'), 'g:porcelain-4', -13, cut=.6, fade=.2); drips(w('basa', 163.8), 3, .25); X(w('pinagpapawisan'), 'g:squish-2', -14); drips(w('pinagpapawisan') + .3, 2); X(w('iyon', 166.5), 'm:010', -14); X(w('lumalabas', 168.3), 'g:bubbles-3', -14, cut=1.2, fade=.3); X(w('ganoon'), 'm:051', -14); X(w('tumatagas') - .02, 'm:046', -13)
    X(w('tuyo', 175.1), 'm:045', -15); X(w('hinihila'), 'g:squish-4', -13); X(w('palabas'), 'g:bubbles-4', -12, cut=1.2, fade=.3); X(w('basa', 179.4), 'g:splash-4', -13, cut=.5, fade=.15); X(w('humihinto', 180.5) + .1, 'g:doorClose_2', -11); X(w('humihinto', 182.2) + .1, 'g:lever-1', -11)
    sign(w('tuyo', 183.9), -12); X(w('labas', 184.5), 'g:bubbles-1', -12, cut=.7, fade=.2); sign(w('basa', 185.4), -12); X(w('hinto', 186.1), 'g:gavel-1', -10)
    X(w('gripo') - .1, 'g:impactMetal_light_004', -13); X(w('gripo') + .02, 'm:047', -13); X(w('kuryente') - .1, 'g:zap1', -16, cut=.4, fade=.1); X(w('kuryente') + .02, 'm:048', -13); X(w('lupa', 189.4), 'm:088', -15); X(w('nag-uutos'), 'g:trumpet-1', -14, cut=1.0, fade=.3)
    X(w('ugat', 192.3), 'm:096', -14); X(w('tubig', 194.1), 'm:052', -13); X(w('gumagapang'), 'g:creak1', -15, cut=.8, fade=.2); X(w('palapit'), 'g:leaves-5', -15, cut=.8, fade=.2); X(w('niyayakap'), 'g:squish-3', -12)
    for i in range(3): X(w('niyayakap') + .25 + i * .22, f'g:pop-{i + 1}', -13)
    X(w('umiinom'), 'g:drink-2', -11, cut=1.0, fade=.2); X(w('gusto', 200.6), 'g:drink-5', -12, cut=.8, fade=.2); X(w('nakahiga'), 'g:creak3', -14, cut=.9, fade=.2); X(w('duyan', 203.2), 'g:snore-1', -13, cut=1.4, fade=.3)
    # --- 204.8 s: Bong copies it
    X(w('siyempre'), 'm:036', -13); boing(w('gumaya')); X(w('mas', 207.8), 'm:008', -14, al='pk'); X(w('maganda', 208), 'm:145', -12); X(w('bumili'), 'm:101', -12, cut=1.0, fade=.3); X(w('makintab'), 'm:143', -10); X(w('pula', 211), 'g:pop-2', -11); X(w('pula', 211) + .05, 'g:chime-3', -14, cut=.9, fade=.3); X(w('bulaklak', 212.5), 'm:144', -12)
    digs([w('ibinaon', 213.5) - .05, w('ibinaon', 213.5) + .38]); X(w('pinuno', 214.5), 'g:pour-2', -11, cut=.9, fade=.2); X(w('humiga', 215.5) + .1, 'g:cloth1', -13); X(w('duyan', 217), 'g:creak2', -13, cut=.8, fade=.2); X(w('duyan', 217) + .4, 'g:snore-2', -14, cut=1.0, fade=.3)
    for i in range(4): X(w('pagkalipas') + i * .33, 'm:072' if i % 2 else 'm:073', -13); X(w('pagkalipas') + .05 + i * .33, 'g:card-slide-%d' % (i + 1), -15)
    X(w('linggo', 219.5), 'g:rooster-2', -15, cut=.8, fade=.2); X(w('lanta', 220.3), 'm:117', -13, cut=.8, fade=.2); X(w('naman', 221), 'g:sting-3', -12, cut=.8, fade=.3); X(w('naman', 221) + .03, 'm:021', -11); X(w('naman', 221) + .1, 'g:hiss-3', -14, cut=.6, fade=.2)
    digs([w('hinukay', 221.7), w('hinukay', 221.7) + .45], -9); X(w('palayok', 222.6), 'g:porcelain-5', -12, cut=.6, fade=.2); X(w('punong-puno'), 'g:splash-5', -11, cut=.7, fade=.2); X(w('tubig', 224.5), 'g:gasp-2', -12); X(w('nabawasan'), 'm:046', -13); X(w('patak', 227), 'g:drip-3', -8)
    X(w('sira', 229), 'g:glass_004', -13); X(w('ko', 230.1), 'g:sting-1', -16, cut=.8, fade=.3); X(w('tiningnan'), 'm:096', -14); X(w('hindi', 232.4), 'm:052', -14); X(w('barado', 234) - .02, 'm:029', -8); X(w('barado', 234), 'g:impactPlank_medium_002', -10); X(w('tinakpan'), 'g:squish-5', -11); X(w('pintura', 235.5), 'g:slime_000', -12)
    for i in range(4): X(w('lahat', 236.2) + i * .16, 'g:close_00%d' % (i + 1), -13)
    X(w('maganda', 237.7), 'm:145', -13); X(w('labas', 238.4), 'g:chime-4', -15, cut=.8, fade=.3); X(w('wala', 239.4), 'm:118', -14, cut=.8, fade=.2); X(w('lumalabas', 240), 'g:gate-2', -11, cut=.6, fade=.15); X(w('lumalabas', 240) + .7, 'g:crow-1', -13, cut=1.0, fade=.3, pan=.4)
    # --- 242.1 s: Lola's three rules
    X(w('kaya', 242), 'g:bell-2', -14, cut=1.0, fade=.4); X(w('tatlo', 243.5), 'm:165', -12, cut=.6, fade=.1); X(w('tandaan'), 'm:166', -12, cut=.8, fade=.15)
    for q in ('una', 'pangalawa', 'pangatlo'): X(w(q, 245.4), 'm:030', -11); X(w(q, 245.4) + .02, 'm:037', -15)
    X(w('luwad', 246.5), 'g:impactPlate_medium_001', -12); X(w('pintura', 247.8), 'm:045', -12); X(w('kintab', 249), 'm:047', -13); X(w('ibaon', 250.6), 'g:dig-1', -11); X(w('leeg', 251.5), 'm:050', -12); X(w('itanim', 252.3), 'g:leaves-2', -12, cut=.6, fade=.15); X(w('dangkal', 254.2), 'g:zipper-1', -14, cut=.6, fade=.1); X(w('malayo', 255.3), 'm:117', -14, cut=.8, fade=.2); X(w('aabutin', 256.4), 'm:048', -13)
    X(w('takpan', 258.6) + .1, 'g:porcelain-2', -10, cut=.6, fade=.2); X(w('matuyo', 260), 'g:frying_sizzle-4', -14, cut=.8, fade=.2)
    X(w('at', 261), 'g:bee-1', -13, cut=1.4, fade=.2, pan=-.3)
    for i in range(3): X(w('at', 261) + .48 + i * .33, 'g:impactPlate_light_00%d' % (i + 1), -13)
    X(w('lamok', 262.3), 'm:046', -11); X(w('silipin', 264) - .05, 'g:porcelain-3', -12, cut=.7, fade=.2); X(w('silipin', 264) + .1, 'g:pop-1', -13); X(w('tuwing', 265), 'g:page_turn-2', -13); X(w('araw', 265.6), 'm:041', -14)
    X(w('kalahati', 266.6) - .1, 'm:118', -14, cut=1.0, fade=.2); X(w('punuin', 268.1), 'g:pour-1', -11, cut=1.0, fade=.2); X(w('ulit', 268.6), 'm:042', -14); digs([w('buhaghag', 270.5), w('lupa', 271.2)], -12)
    X(w('pag-aaral', 272.5), 'g:pencil-2', -14, cut=.8, fade=.15); X(w('makatipid', 273.7), 'g:bubbles-5', -14, cut=1.2, fade=.3); X(w('kalahati', 274.8), 'm:069', -14); X(w('dilig', 277.2), 'm:052', -14); X(w('imbento', 278.8), 'm:095', -13)
    X(w('mahigit', 279.6) - .05, 'g:bookOpen', -10); X(w('libong', 280.6), 'g:bookFlip2', -11); X(w('taon', 281), 'm:180', -15, cut=1.6, fade=.6); X(w('nakasulat', 281.5), 'm:167', -14, cut=.8, fade=.15); X(w('aklat', 283), 'm:015', -13); X(w('tsina', 284.2), 'g:jingles_PIZZI07', -14, cut=1.1, fade=.4)
    # --- 286.2 s: one more question
    X(w('tanong', 286.8), 'm:096', -13); X(w('gabi', 291), 'g:owl-1', -14, cut=1.0, fade=.3); digs([w('ibinabaon', 291.3), w('ibinabaon', 291.3) + .45], -12); X(w('palihim', 292.7), 'm:010', -13); X(w('palihim', 292.7) + .1, 'g:gasp-3', -14)
    ticks(w('tumingin', 293.6), 7, .44, -12); X(w('kaliwa', 294.5) - .1, 'g:cloth2', -13, pan=-.4); X(w('kanan', 295.8) - .1, 'g:cloth2', -13, pan=.4); X(w('mainit', 298) - .02, 'm:029', -10); X(w('mainit', 298), 'g:frying_sizzle-1', -14, cut=.8, fade=.2); X(w('umaga', 298.7), 'g:rooster-5', -14, cut=.9, fade=.2); X(w('umaga', 298.7) + .1, 'g:drum-4', -13, cut=.5, fade=.1)
    for i in range(4): X(299.95 + i * .30, 'g:crickets-3', -11)
    X(300.55, 'g:crow-1', -15, cut=.7, fade=.2, pan=.4)
    for i in range(3): X(w('napakamot') + .05 + i * .28, 'g:scratch_00%d' % (i + 1), -13)
    X(w('ilang', 303.2) - .1, 'g:owl-2', -15, cut=.9, fade=.3); ticks(w('ilang', 303.2), 5, .42, -13); X(w('nakatulog', 304.3), 'g:breath-3', -13, cut=.8, fade=.2); X(w('dahil', 305.4) + .02, 'm:093', -13, cut=.55, fade=.08); X(w('dahil', 305.4) + .55, 'g:impactSoft_heavy_001', -6); X(w('dahil', 305.4) + .56, 'm:022', -10); X(w('dahil', 305.4) + .72, 'g:laugh-2', -14, cut=1.4, fade=.4, pan=-.3); X(306.85, 'g:laugh-1', -16, cut=1.0, fade=.4, pan=.3)
    # --- 308.1 s: a green street
    X(w('pagsapit', 308), 'g:bird-1', -14, cut=1.4, fade=.4, pan=-.4); X(w('berde', 310), 'g:magic-1', -12, cut=1.2, fade=.4); X(w('kanto', 311), 'g:crowd-1', -15, cut=.9, fade=.3); X(w('kamatis', 312.1), 'm:051', -13); X(w('bintana', 313), 'g:creak1', -14, cut=.5, fade=.1); X(w('okra', 314.4), 'm:052', -13); X(w('gulong', 315.4), 'g:impactSoft_medium_003', -11)
    X(w('alas-nuwebe', 316.6), 'g:bell-3', -14, cut=1.3, fade=.5); X(w('pala', 319.1) - .16, 'm:003', -13, al='pk')
    for i in range(4): X(w('pala', 319.1) + i * .05, f'g:impactMetal_medium_00{i}', -12, pan=(-.5, -.2, .2, .5)[i]); X(w('palayok', 321) + i * .05, f'g:impactPlate_light_00{i}', -12, pan=(-.5, -.2, .2, .5)[i])
    X(w('palayok', 321) - .1, 'm:002', -13, al='pk'); X(w('kabilang', 322), 'g:dog-1', -16, cut=.8, fade=.2, pan=.5); X(w('nakasilip', 324.3) - .05, 'g:cloth1', -11); X(w('nakasilip', 324.3) + .1, 'g:gasp-1', -14); X(w('psst', 326), 'g:phone_ring-1', -17, cut=.5, fade=.15); X(w('ginto', 327.8), 'm:145', -11); X(w('ginto', 327.8) + .05, 'm:107', -12, cut=1.1, fade=.4)
    X(w('nagtawanan') - .02, 'm:084', -14, cut=2.4, fade=.6); X(w('lahat', 330), 'g:laugh-2', -16, cut=.9, fade=.3, pan=.4); X(w('pati', 330.6), 'g:laugh-1', -14, cut=1.2, fade=.4)
    # --- 332.0 s: one more pot
    X(w('naglabas', 333.6) - .04, 'g:cloth2', -13); X(w('naglabas', 333.6) + .5, 'g:porcelain-1', -13, cut=.6, fade=.2); X(w('maliit', 336), 'm:052', -14); X(w('dahan-dahan', 336.9), 'g:porcelain-3', -13, cut=1.0, fade=.2); X(w('dahan-dahan', 336.9) + .1, 'm:138', -15, cut=1.4, fade=.08); X(w('binuksan', 338.1) - .02, 'g:magic-2', -10, cut=1.6, fade=.6); X(w('binuksan', 338.1), 'm:145', -12); X(w('binuksan', 338.1) + .3, 'g:handleCoins2', -14); X(w('kumikinang', 340.2), 'm:143', -11); X(w('ssshhh', 341.2) + .05, 'g:jingles_PIZZI07', -14, cut=1.2, fade=.4)
    # a soft air pass under most of the camera cuts (its loudest point on the cut)
    for i, q in enumerate((('isang', 20), ('kinaumagahan', 23), ('pagdating', 28), ('pagdating', 31), ('nestor', 34), ('pero', 41), ('gabing', 49), ('gumapang', 56), ('hukay', 61), ('dahan-dahan', 65), ('biglang', 71), ('pandilig', 79), ('kinabukasan', 86), ('si', 89), ('pero', 93), ('bitak-bitak', 101), ('may', 102.5), ('nalanta', 106), ('yumuko', 108), ('si', 110.6), ('pero', 118.8), ('mapupula', 121), ('ang', 123.5), ('at', 126.4), ('noong', 132), ('tingnan', 138.5), ('ang', 144.9), ('kaunti', 147), ('ang', 152.8), ('pero', 156), ('napansin', 161), ('laging', 163), ('ganoon', 170), ('kapag', 174.8), ('kaya', 182), ('walang', 186.9), ('at', 191.8), ('umiinom', 198), ('habang', 201), ('pero', 206.8), ('bumili', 209), ('ibinaon', 213.5), ('humiga', 215.5), ('hinukay', 221.7), ('punong-puno', 223), ('lola', 228.3), ('tiningnan', 230.8), ('tinakpan', 235), ('maganda', 237.7), ('pero', 239.2), ('una', 245.4), ('pangalawa', 249.8), ('kapag', 255), ('pangatlo', 257.8), ('pagkatapos', 263), ('kapag', 266.3), ('at', 269.2), ('ayon', 272), ('mahigit', 279.6), ('bakit', 290.3), ('bakit', 292.3), ('napakamot', 301.2), ('may', 311.9), ('at', 314), ('at', 316.2), ('sa', 321.8), ('pero', 332))):
        X(w(*q) - .13, ('m:001', 'm:008', 'm:002', 'm:005', 'm:009', 'm:003')[i % 6], -16 if i % 3 else -14, al='pk', pan=(-.35, .35)[i % 2])
# beds: (film start, film end, file, start in file, level, fade in, fade out); the music stops for the jokes
def night(a, b, g=-27): return [(a + i * 7.6, min(b, a + i * 7.6 + 8.6), f'g:crickets-{i % 2 + 1}', .1, g, .1 if i == 0 and a == 0 else .9, .9) for i in range(60) if a + i * 7.6 < b - 1]
E1 = min(D, 18.6) if D <= 19 else 23.5; M = [(0, min(D, gin - .30), 'lost-city.ogg', 5.0, -20.5, .03, .25), (gin + .55, E1, 'lost-city.ogg', 5.0 + gin + .55, -20.5, .5, .05 if D <= 19 else .5)] + night(0, E1)
if D > 19:
    Q = lambda x, f: w(x, f)
    M += [(23.6, Q('gabing', 49) - .45, 'settlers-routine.ogg', 58.0, -20.5, .25, .4), (Q('gabing', 49) - .2, Q('tubig', 70) - .75, 'lost-city.ogg', 20.0, -21, .8, .25), (Q('bong', 76) + .75, Q('dumating', 97.5) - .35, 'musicbox.ogg', 8.0, -21, .5, .5), (Q('dumating', 97.5) - .1, Q('rin', 118) - .15, 'wagon-wheels.ogg', 14.0, -20.5, .5, .15), (Q('berde', 121) - .05, Q('paano', 137) - .25, 'sunrise.ogg', 50.0, -20.5, .05, .5), (Q('paano', 137), Q('siyempre', 204) - .5, 'founders.ogg', 0.5, -21.5, .3, .9), (Q('siyempre', 204) - .1, Q('naman', 221) - .1, 'settlers-routine.ogg', 78.0, -20.5, .15, .12), (Q('hinukay', 221) + .1, Q('kaya', 242) - .5, 'musicbox.ogg', 30.0, -21.5, .6, .6), (Q('kaya', 242) - .15, Q('mahigit', 279.6) - .3, 'tailwind.ogg', 8.0, -21, .3, .5), (Q('mahigit', 279.6) - .1, Q('pero', 286) - .4, 'el-dorado.ogg', 22.0, -20.5, .25, .6), (Q('pero', 286) - .1, Q('tumingin', 293.6) - .1, 'settlers-routine.ogg', 95.0, -21.5, .2, .15), (Q('mainit', 298) + .05, 299.70, 'settlers-routine.ogg', 107.0, -20, .05, .12), (Q('napakamot', 301) - .1, Q('dahil', 305) + .5, 'settlers-routine.ogg', 111.0, -21, .2, .06), (307.35, Q('psst', 326) - .15, 'free-colonist.ogg', 94.4, -20.5, .5, .25), (Q('psst', 326), Q('nagtawanan', 329) - .1, 'lost-city.ogg', 8.0, -21, .2, .12), (Q('nagtawanan', 329), Q('pero', 332) - .1, 'free-colonist.ogg', 118.0, -20.5, .05, .4), (Q('pero', 332) - .1, D, 'lost-city.ogg', 5.0, -20.5, .4, .25)]
    loop = lambda a, b, f, n, g: [(a + i * (n - 1), min(b, a + i * (n - 1) + n), f, 0, g, .8, .8) for i in range(40) if a + i * (n - 1) < b - 1.7]
    M += night(49.0, 86.0, -28) + night(299.8, 301.2, -22) + night(316.3, D, -28) + loop(23.6, 48.8, 'g:forest-1', 14.9, -31) + loop(97.9, 118.6, 'g:wind-1', 6.1, -29) + loop(121.0, 137.3, 'g:forest-2', 14.9, -30) + loop(149.6, 160.0, 'g:forest-1', 14.9, -32) + loop(205.0, 242.5, 'g:forest-2', 14.9, -32) + loop(286.3, 316.0, 'g:forest-1', 14.9, -32)
