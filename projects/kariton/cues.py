# sound cues of this film, run by ../bote/mix.py: s(time, sound, level dB, align, speed, cut, pan, fade); w(word, from) = when that word starts
X = lambda *a, **k: s(*a, **k) if 0 <= a[0] < D - .1 else None
def pops(t, n=3, d=.12, g=-13):
    for i in range(n): X(t + i * d, f'g:pop-{i % 5 + 1}', g, pan=(-.35, .35, 0)[i % 3])
def boing(t, g=-14): X(t, ('m:087', 'm:088', 'm:089', 'm:090')[int(t * 5) % 4], g)
def giggle(t, g=-14, p=.2): X(t, 'g:laugh-1', g, cut=1.4, fade=.4, pan=p); X(t + .35, 'g:laugh-2', g - 1, cut=1.6, fade=.5, pan=-p)
def fall(t, g=-9, p=0): X(t - .30, 'm:094', g - 6, cut=.45, fade=.08, pan=p); X(t, 'g:impactSoft_heavy_001', g, pan=p); X(t + .05, 'g:leaves-2', g - 7, cut=.35, fade=.1, pan=p)
def wood(a, b, g=-16, d=.24, p=0):  # a wooden wheel rolling: soft knocks and creaks from a to b
    n = max(1, int((b - a) / d))
    for i in range(n): X(a + i * d, f'g:impactWood_light_00{i % 5}', g - (i % 2) * 1.5, cut=.16, fade=.06, pan=p)
    X(a, 'g:creak1', g + 1, cut=min(1.0, b - a), fade=.2, pan=p)
def steps(a, b, g=-16, d=.36, p=0, k='grass'):
    for i in range(max(1, int((b - a) / d))): X(a + i * d, f'g:footstep_{k}_00{i % 5}', g - (i % 2), cut=.3, fade=.08, pan=p)
# --- 0 s: the giant wheel comes rolling
wood(0, 2.4, -12, .22, -.1); steps(.1, 2.4, -14, .40, .2); X(w('kariton'), 'm:050', -15); X(w('dalawang'), 'm:009', -15, al='pk')
X(w('higanteng') - .02, 'g:creak2', -12, cut=.5, fade=.1); g0 = w('gulong') - .02; X(g0, 'g:impactMetal_heavy_001', -5, cut=.9, fade=.4); X(g0, 'g:impactWood_heavy_002', -7); X(g0 + .01, 'g:clang-2', -11, cut=.7, fade=.3); boing(g0 + .10, -15)
X(g0 + .42, 'm:010', -14, al='pk')
for i in range(5): X(g0 + .50 + i * .085, f'g:impactWood_light_00{i}', -17 + i * .3, cut=.12, fade=.05, pan=.1)
# --- over the cart to the road
X(4.56, 'm:006', -14, al='pk'); wood(4.48, 5.3, -14, .2); X(5.02, 'g:cloth2', -13); X(w('malubak') - .05, 'm:005', -13, al='pk'); X(w('kalsada'), 'm:019', -14); X(w('kalsada') + .1, 'g:crow-1' if False else 'g:bird-3', -17, cut=.9, fade=.3, pan=-.3)
# --- Rico laughs
X(w('agad') - .14, 'm:002', -11, al='pk'); giggle(w('agad') + .02, -13); X(w('tinawanan'), 'm:045', -15); X(w('rico', 8) - .02, 'm:088', -13); giggle(w('rico', 8) + .5, -15, -.2); fall(w('tabi') + .30, -9, .3); fall(w('daan', 9.8) + .28, -11, -.3); X(10.35, 'm:084', -17, cut=1.0, fade=.5)
# --- "Hoy, Mang Tonio!"
steps(11.2, 12.6, -13, .34, 0); X(w('hoy') - .04, 'm:098', -13); X(w('mas', 12.6) - .08, 'm:003', -14, al='pk'); yn = w("'yan")
for q in (0, .19): X(yn - .02 + q, 'g:impactMetal_medium_001', -10, cut=.4, fade=.15, pan=-.2)
X(w('baka') + .20, 'g:breath-1', -13, cut=.7, fade=.2, pan=.1); mp = w('mapagod'); wood(mp + .28, mp + .75, -13, .10); X(mp + .32, 'm:091', -12, cut=.55, fade=.1); X(mp + .52, 'g:gasp-1', -14); steps(mp + .40, mp + .75, -11, .11)
# --- "Hintayin mo lang"
X(w('hintayin') - .10, 'g:cloth1', -13); X(w('lang', 16.3) - .05, 'm:143', -13); X(w('mas', 17) - .02, 'm:009', -15, al='pk'); X(w('magaan'), 'g:impactWood_medium_001', -13); X(w('magaan') + .22, 'g:impactWood_medium_002', -14); wood(w('itulak') - .15, 18.5, -14, .20, -.1); X(w('itulak') + .3, 'm:145', -17)
X(w('kaysa') - .02, 'm:002', -14, al='pk'); X(18.72, 'g:chicken-1', -11, cut=.7, fade=.2, pan=.2); X(w('maliit') + .05, 'g:pepSound1' if False else 'm:051', -14); X(w('gulong', 19) - .06, 'm:003', -13, al='pk'); X(w('gulong', 19) + .02, 'm:021', -12); X(w('gulong', 19) + .10, 'g:hiss-1', -11, cut=.6, fade=.2); X(w('gulong', 19) + .05, 'g:chicken-2', -14, cut=.6, fade=.2, pan=.3); X(20.05, 'm:117', -15, cut=.35, fade=.1)
# --- the same load: two sacks fly and land
q0 = w('kargang', 20) + .16; q1 = w('mabibigat', 21) + .18; X(20.31, 'm:003', -15, al='pk'); X(q0 - .20, 'g:breath-1', -13, cut=.5, fade=.2, pan=-.3)
for q, p in ((q0, -.3), (q1, .3)): X(q + .04, 'm:009', -13, al='pk', pan=p); X(q + .34, 'g:impactSoft_heavy_002', -7, pan=p); X(q + .35, 'g:impactPlank_medium_001', -11, pan=p); X(q + .37, 'g:creak1', -13, cut=.4, fade=.15, pan=p)
for k in range(2): X((q0, q1)[k] + .41, f'm:0{49 + k}', -14, pan=(-.3, .3)[k])
X(w('sako', 22) + .04, 'm:037', -15)
# --- the stones wait
X(23.18, 'm:005', -14, al='pk'); wood(23.3, 25.3, -14, .23, -.25); steps(23.4, 25.3, -16, .36, .2)
for i, q in enumerate((23.92, 24.30, 24.66, 25.02)): X(q, f'g:impactSoft_medium_00{i % 4}', -17, cut=.2, fade=.1, pan=.2)
# --- a high wall grows out of the stone, then shrinks again
u0 = w('mataas', 25) - .16; X(25.43, 'm:002', -15, al='pk'); X(u0 + .02, 'g:ground_slam-2', -8, cut=1.0, fade=.4); X(u0 + .05, 'm:113', -15, cut=.7, fade=.2)
for i in range(6): X(u0 + .08 + i * .095, f'g:impactPlate_medium_00{i % 2 + 1}' if False else f'g:impactSoft_heavy_00{i % 4}', -11, cut=.25, fade=.1, pan=(-1) ** i * .2)
X(w('pader', 26) + .10, 'g:gasp-1', -12, pan=-.3); d0 = w('bato', 26.9) + .02; X(d0, 'm:117', -14, cut=.4, fade=.1); X(d0 + .18, 'g:impactSoft_heavy_001', -9)
# --- TOK
k0 = w('gulong', 28) + .02; wood(27.75, k0, -13, .17); X(k0, 'g:impactPlank_medium_002', -5); X(k0, 'm:021', -9); X(k0 + .01, 'g:impactPlate_heavy_001', -11, cut=.4, fade=.2); boing(k0 + .08, -16)
# --- dive, over the bar, stuck
sb = w('sumusubsob', 29.5); X(29.25, 'g:breath-1', -13, cut=.5, fade=.2, pan=.2); steps(29.55, 30.1, -13, .15, .1); X(sb + .04, 'g:impactPlank_medium_001', -6); X(sb + .04, 'm:020', -9); X(sb + .10, 'm:092', -14, cut=.6, fade=.1); X(sb + .26, 'g:gasp-2', -13); X(sb + .30, 'g:cloth2', -11); X(sb + .40, 'g:creak2', -12, cut=.6, fade=.2)
f = w('bumabara', 30.5) - .34; X(f, 'g:impactSoft_heavy_002', -9)
for i in range(4): X(f + .42 + i * .24, f'g:creak{i % 3 + 1}', -12, cut=.22, fade=.08, pan=.15)
steps(f + .45, 32.05, -13, .13, .2); wood(30.6, 32.1, -18, .24, -.4)
# --- "Ang sikreto?"
si = w('sikreto', 32); X(si - .36, 'm:006', -13, al='pk'); X(si - .30, 'g:cloth1', -14); X(si + .05, 'm:143', -13); X(si + .52, 'm:096', -15)
# --- three boards
X(33.36, 'm:002', -14, al='pk'); wood(33.4, 35.4, -17, .22, -.2)
for i, (n, q) in enumerate((('lower', 33), ('rolling', 33), ('resistance', 34))):
    a = w(n, q); X(a - .02, 'm:008', -15, al='pk', pan=.4); X(a + .10, f'g:impactWood_heavy_00{i + 1}', -6); X(a + .11, f'g:impactMetal_light_00{i}', -14); X(a + .16, ('m:036', 'm:038', 'm:040')[i], -17)
X(w('resistance', 34) + .5, 'm:145', -15)
# --- cut-away: 31 against 57 degrees
g3 = w('gulong', 36.3); ak = w('attack', 38); X(35.47, 'm:007', -13, al='pk'); wood(35.55, g3 + .18, -12, .19); X(g3 + .20, 'g:impactWood_medium_001', -9); X(w('mababa', 37) - .22, 'g:pencil-1', -12, cut=.7, fade=.15); X(w('angle', 38), 'm:041', -14)
X(ak - .42, 'm:002', -14, al='pk'); X(ak - .10, 'g:impactPlank_medium_002', -7); X(ak - .10, 'm:019', -12); X(ak + .06, 'g:pencil-2', -13, cut=.4, fade=.1); X(ak + .32, 'm:045', -15); X(w('bawat', 39) - .08, 'm:006', -15, al='pk')
# --- hit and stop
bm = w('bumangga', 40.8) + .03; X(40.50, 'm:003', -14, al='pk'); wood(40.52, bm, -13, .14); steps(40.52, bm, -12, .15, -.1); X(bm, 'g:impactPlank_medium_001', -5); X(bm, 'm:022', -8); X(bm + .02, 'g:impactPlate_heavy_001', -11, cut=.4, fade=.2); X(bm + .10, 'g:gasp-2', -14, pan=-.2)
steps(bm + .45, 42.4, -11, .12, -.2); X(bm + .5, 'g:creak2', -12, cut=.8, fade=.2); X(w('tumigil', 41.4) + .3, 'g:breath-2', -14, cut=.6, fade=.2)
# --- slow motion: the big wheel climbs
X(42.40, 'm:007', -12, al='pk'); X(42.45, 'g:wind-1', -20, cut=3.4, fade=.6); X(w('gumugulong', 43), 'g:creak1', -11, cut=1.1, fade=.3, sp=.8); X(w('paakyat', 43.8) - .05, 'm:114', -17, cut=1.0, fade=.3); X(w('ibabaw', 44.4) + .28, 'g:impactSoft_medium_001', -12, sp=.8); X(w('bato', 45) + .02, 'm:144', -13); X(w('bato', 45) + .06, 'g:impactWood_medium_002', -13, sp=.85)
# --- "Teka..."
tk = w('teka', 45.8); X(tk - .12, 'm:009', -14, al='pk'); X(tk - .02, 'm:088', -14); wood(45.95, 48.9, -18, .27, -.4); steps(46, 48.9, -18, .42, -.4); X(w('bakit', 46.5) - .05, 'g:cloth1', -15)
ik = w('isang', 47); X(ik - .10, 'm:004', -14, al='pk')
for i in range(3): X(ik + .06 + i * .15, f'g:impactWood_light_00{i}', -13, cut=.14, fade=.05, pan=.1)
gm = w('gamit', 48); X(gm - .06, 'm:171', -16); X(gm + .16, 'g:drink-1', -12, cut=.6, fade=.15); X(gm + .62, 'm:037', -17)
# --- "Hindi lang sa bigat..."
hl = w('hindi', 49); X(hl - .14, 'm:003', -14, al='pk'); wood(49.1, 50.5, -18, .27); X(hl + .02, 'm:009', -16, al='pk'); X(hl + .24, 'm:010', -17, al='pk'); X(w('bigat', 49.6) - .04, 'g:cloth2', -14); X(w('bigat', 49.6) + .32, 'm:144', -15)
# --- effort: red against green
mk = w('mas', 50.5); pw = w('pwersa', 51); X(mk - .12, 'm:006', -14, al='pk'); X(mk + .10, 'm:050', -14, pan=-.3); X(mk + .18, 'm:051', -14, pan=.3); wood(50.6, 53.5, -18, .27, -.4); X(pw - .06, 'm:115', -14, cut=.5, fade=.1, pan=.3); X(pw - .02, 'm:118', -16, cut=.4, fade=.1, pan=-.3); X(pw + .02, 'g:hiss-1', -12, cut=1.5, fade=.4, pan=.3); steps(50.6, 53.4, -13, .16, .35)
for i in range(4): X(50.8 + i * .62, f'g:creak{i % 3 + 1}', -14, cut=.4, fade=.12, pan=.3)
X(w('malubak', 52) - .02, 'm:020', -15)
# --- the middle of the road: PLOK
ks = w('kalsada', 54.5) - .06; X(53.60, 'm:005', -13, al='pk'); X(53.8, 'g:bird-3', -17, cut=.9, fade=.3, pan=-.3); wood(53.7, ks, -15, .21, .1); steps(53.7, ks, -15, .30, .1); X(ks, 'g:splash-2', -7, cut=.9, fade=.3); X(ks, 'm:020', -10); X(ks + .03, 'g:squish-1', -10); X(ks + .15, 'g:gasp-1', -13)
# --- out of breath, and down
nb = w('nabalaho', 57) + .02
for i in range(4): X(55.68 + i * .34, f'g:breath-{i % 3 + 1}', -11 if i else -10, cut=.32, fade=.1)
X(55.60, 'm:004', -15, al='pk'); X(56.5, 'g:chicken-1', -14, cut=.6, fade=.2, pan=.2); X(nb - .04, 'm:094', -14, cut=.42, fade=.06); X(nb + .33, 'g:splash-3', -8, cut=.8, fade=.3); X(nb + .33, 'g:impactSoft_heavy_001', -8); X(nb + .36, 'g:squish-2', -11)
X(nb + .62, 'g:chicken-2', -11, cut=.7, fade=.2, pan=.2); X(nb + .95, 'g:breath-3', -12, cut=.5, fade=.2)
# --- smooth all the way
sw = w('swabe', 58.8); mt = w('mang', 60.5); X(58.46, 'm:006', -13, al='pk'); wood(58.5, 61.85, -16, .24, -.1); steps(58.5, 61.85, -17, .46, .1); X(sw, 'm:145', -15); X(sw + .5, 'g:wing_flap-1', -13, cut=.4, fade=.1, pan=-.2); X(sw + .55, 'g:chicken-1', -15, cut=.5, fade=.15, pan=-.2)
X(w('tuloy-tuloy', 59.5), 'm:086', -17, cut=2.1, fade=.7); X(mt - .16, 'g:cloth1', -12); X(mt + .32, 'm:144', -14); X(mt + .1, 'g:crowd-1', -17, cut=1.2, fade=.5)
# --- everybody has giant wheels
ky = w('kaya', 61.8); X(ky - .13, 'm:002', -13, al='pk'); wood(61.9, 63.3, -12, .12, 0); steps(61.9, 63.3, -15, .2, .1); giggle(ky + .05, -15, -.3); X(ky + .35, 'm:088', -15); X(w('nagtaka', 62.4), 'm:050', -16); X(w('nagtaka', 62.4) + .25, 'm:051', -16, pan=-.3); X(D - .90, 'm:009', -14, al='pk'); wood(D - .88, D, -12, .22, -.1)
# beds: (film start, film end, file, start in file, level, fade in, fade out); the music is spliced once at 31.27 s and ends where it began
M = [(0, 31.31, 'wagon-wheels.ogg', .15, -20.5, .03, .08), (31.23, D, 'wagon-wheels.ogg', 15.962, -20.5, .08, .05), *[(max(0, i * 13.8 - .5), min(D, (i + 1) * 13.8 + .5), 'g:forest-1', .1, -31, .5 if i else .2, .5 if (i + 1) * 13.8 < D else .2) for i in range(5) if i * 13.8 < D]]
