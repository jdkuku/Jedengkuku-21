# sound cues of this film, run by ../bote/mix.py: s(time, sound, level dB, align, speed, cut, pan, fade); w(word, from) = when that word starts
X = lambda *a, **k: s(*a, **k) if 0 <= a[0] < D - .1 else None
def boing(t, g=-14): X(t, ('m:087', 'm:088', 'm:089', 'm:090')[int(t * 5) % 4], g)
def giggle(t, g=-14, p=.2): X(t, 'g:laugh-1', g, cut=1.4, fade=.4, pan=p); X(t + .35, 'g:laugh-2', g - 1, cut=1.6, fade=.5, pan=-p)
def fall(t, g=-9, p=0): X(t - .30, 'm:094', g - 6, cut=.45, fade=.08, pan=p); X(t, 'g:impactSoft_heavy_001', g, pan=p); X(t + .05, 'g:leaves-2', g - 7, cut=.35, fade=.1, pan=p)
def steps(a, b, g=-16, d=.36, p=0, k='grass'):
    for i in range(max(1, int((b - a) / d))): X(a + i * d, f'g:footstep_{k}_00{i % 5}', g - (i % 2), cut=.3, fade=.08, pan=p)
def grit(t, n=8, d=.055, g=-19, p=0):  # crumbs of stone pattering down
    for i in range(n): X(t + i * d + .02 * (i % 3), f'g:impactPlate_light_00{i % 5}', g - .8 * i, cut=.08, fade=.04, pan=p + (-1) ** i * .15, sp=1.5)
def stone(t, g=-9, p=0, sp=1.0): X(t, f'g:impactMining_00{int(t * 10) % 5}', g, cut=.5, fade=.2, pan=p, sp=sp); X(t, 'g:impactSoft_heavy_002', g - 2, pan=p)
def fence(t, g=-13, p=.1): X(t, f'g:impactWood_light_00{int(t * 10) % 5}', g, cut=.2, fade=.08, pan=p); X(t + .03, f'g:impactPlank_medium_00{int(t * 7) % 5}', g - 4, cut=.2, fade=.08, pan=p)
# --- 0 s: two blows on the middle prop, the centering comes down
H1 = .44; H2 = w('suporta') - .03
X(H1 - .16, 'm:009', -12, al='pk'); X(H1, 'g:impactWood_heavy_001', -4); X(H1, 'm:021', -10); X(H1 + .02, 'g:impactMetal_medium_002', -13, cut=.3, fade=.15)
for i in range(3): X(H1 + .30 + i * .09, f'g:impactWood_light_00{i}', -15, cut=.12, fade=.05, pan=-.3)
X(H1 + .45, 'g:cloth1', -16); X(H2 - .30, 'g:breath-1', -14, cut=.35, fade=.1); X(H2 - .16, 'm:003', -11, al='pk'); X(H2, 'g:impactWood_heavy_002', -3); X(H2, 'm:022', -8); X(H2 + .01, 'g:impactPlank_medium_002', -7)
grit(H2 + .28); X(H2 + .42, 'g:impactWood_medium_001', -10, pan=-.4); X(H2 + .50, 'g:impactPlank_medium_004', -5); X(H2 + .50, 'g:impactWood_heavy_003', -7); X(H2 + .58, 'g:creak2', -13, cut=.42, fade=.1); X(H2 + 1.00, 'g:ground_slam-2', -8, cut=.9, fade=.4); X(H2 + 1.00, 'g:impactPlank_medium_001', -5); X(H2 + 1.06, 'g:leaves-3', -14, cut=.6, fade=.3)
X(w('niya') - .04, 'm:143', -14)
# --- no steel in it: the rods go flying
wa = w('walang'); ba = w('bakal'); X(3.44, 'm:004', -14, al='pk'); X(wa - .10, 'g:impactMetal_light_001', -13, cut=.3, fade=.1); X(wa + .06, 'g:chain-1', -16, cut=.35, fade=.12)
X(ba + .28, 'm:003', -12, al='pk', pan=-.2); X(ba + .40, 'm:094', -17, cut=.42, fade=.08, pan=-.4); X(ba + .86, 'g:impactMetal_heavy_001', -7, cut=.8, fade=.4, pan=-.5); X(ba + .87, 'g:clang-2', -12, cut=.7, fade=.3, pan=-.5)
for i in range(4): X(ba + 1.02 + i * .09, f'g:impactMetal_light_00{i}', -15 - i, cut=.2, fade=.08, pan=-.5)
lo = w('loob'); X(lo - .34, 'm:011', -17, al='pk'); X(lo - .16, 'g:impactPunch_medium_001', -14); stone(lo + .30, -11); grit(lo + .32, 5)
# --- over the fence: Dante laughs
ag = w('agad'); da = w('dante'); kb = w('kabilang'); X(ag - .14, 'm:002', -11, al='pk'); giggle(ag + .02, -13); X(w('tinawanan'), 'm:045', -15); X(da - .02, 'm:088', -14); giggle(da + .5, -15, -.2)
for i in range(6): fence(kb - .05 + i * .22, -13 - (i % 2))
fall(kb + .34, -9, .3); fall(kb + .72, -11, -.2); X(w('bakod') + .40, 'm:084', -17, cut=.9, fade=.45)
# --- "Hoy, Mang Celso! Babagsak 'yan!"
ho = w('hoy'); bb = w('babagsak'); yn = w("'yan"); X(ho - .42, 'm:006', -15, al='pk'); X(ho - .04, 'm:098', -14); fence(ho + .1, -15); X(bb - .10, 'm:003', -14, al='pk'); X(bb + .02, 'm:113', -17, cut=.5, fade=.1); X(yn - .12, 'm:117', -15, cut=.3, fade=.1); X(yn, 'g:impactSoft_heavy_001', -8); fence(yn + .02, -14); X(yn + .1, 'g:leaves-1', -15, cut=.4, fade=.15)
# --- "...patag?": he strokes his own flat hair
bi = w('bakit'); pt = w('patag', 14); X(bi - .14, 'm:005', -14, al='pk'); steps(bi - .10, bi + .75, -13, .24, .1); X(w('ginawang') - .10, 'm:008', -16, al='pk'); X(w('ginawang') + .12, 'm:144', -15); X(pt - .02, 'g:cloth2', -10, cut=.5, fade=.15); X(pt + .52, 'm:037', -16)
# --- "Hintayin mo lang"
hi = w('hintayin'); X(hi - .16, 'm:004', -14, al='pk'); X(hi + .34, 'g:cloth1', -14); X(w('lang', 15.6) + .14, 'm:143', -14); to = w("'to"); X(w('mas', 16.2) - .08, 'm:002', -15, al='pk')
for q in (0, .17): X(to - .02 + q, 'g:impactMining_002', -9, cut=.25, fade=.1); X(to - .02 + q, 'm:158' if False else 'g:impactSoft_medium_001', -9)
p2 = w('patag', 17); pi = w('pintuan', 18); X(p2 - .10, 'm:006', -14, al='pk'); X(p2 + .06, 'm:051', -15); X(pi + .02, 'm:021', -11); X(pi + .10, 'g:hiss-1', -12, cut=.7, fade=.2); X(pi + .14, 'm:115', -17, cut=.5, fade=.1)
for i in range(5): fence(pi + .14 + i * .13, -14, .2)
X(19.30, 'm:117', -15, cut=.35, fade=.1)
# beds: (film start, film end, file, start in file, level, fade in, fade out)
M = [(0, D, 'founders.ogg', 90.84, -20.5, .03, .12), *[(max(0, i * 13.8 - .5), min(D, (i + 1) * 13.8 + .5), 'g:forest-1', .1, -31, .5 if i else .2, .5 if (i + 1) * 13.8 < D else .2) for i in range(5) if i * 13.8 < D]]
