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
# beds: (film start, film end, file, start in file, level, fade in, fade out)
M = [(0, D, 'wagon-wheels.ogg', .15, -20.5, .03, .05), (0, D, 'g:forest-1', .3, -31, .2, .2)]
