# sound cues of the walk and run test (no voice), run by ../../bote/mix.py with NOVO=1 PROJ=<this folder>. Every step sounds when that foot lands: yapak.json comes from yapak.mjs
X = lambda *a, **k: s(*a, **k) if 0 <= a[0] < D - .05 else None
T2, T3, T4, T5 = 3.9, 7.1, 11.3, 13.5; LAKAS = {'tasyo': -10, 'bebang': -14, 'amboy': -19, 'isko': -11, 'luz': -15, 'berto': -12, 'dodong': -9, 'junjun': -11}; PAN = {'tasyo': 0, 'bebang': .3, 'amboy': .25, 'luz': -.4, 'isko': 0, 'berto': .4, 'dodong': .1, 'junjun': -.25}
def cut(t, g=-17): X(t - .02, 'm:010', g, cut=.35, fade=.12)
n = 0
for t, who, run, x, z in json.load(open(PROJ + '/yapak.json')):
    if T2 < t < T3 and who == 'junjun' and not -13.4 < z < -2.6: continue
    n += 1; X(t, f'g:footstep_grass_00{n % 5}', LAKAS[who] + 2.5 * run - n % 2, cut=.22, fade=.08, pan=PAN[who], sp={'junjun': 1.25, 'luz': 1.15, 'berto': .85, 'dodong': .95}.get(who, 1))
    if run > .8 and who == 'dodong': X(t, 'g:impactSoft_medium_00' + str(n % 5), -15, cut=.2, fade=.08, pan=PAN[who])
# 1. morning, the hat goes up and down again
for t, b in ((.3, 1), (1.6, 2), (2.9, 4)): X(t, f'g:bird-{b}', -23, cut=1.0, fade=.4, pan=(-1) ** b * .4)
X(1.56, 'm:013', -17, cut=.25, fade=.1); X(1.74, 'g:cloth1', -14, cut=.25, fade=.1); X(1.86, 'g:cloth3', -17, cut=.25, fade=.1, pan=-.3); X(2.60, 'g:cloth2', -15, cut=.25, fade=.1); X(3.3, 'g:rooster-2', -25, cut=1.4, fade=.5, pan=.4)
for i in range(5): X(.30 + i * .74, 'g:impactWood_light_001', -23, cut=.15, fade=.06, pan=.25)
# 2. the boy runs through
cut(T2); X(T2 + 1.40, 'g:gasp-1', -14, cut=.6, fade=.2, pan=-.4); X(T2 + 1.25, 'g:laugh-1', -14, cut=1.3, fade=.5, sp=1.3); X(T2 + 2.05, 'm:002', -9, al='pk', pan=-.4); X(T2 + 1.64, 'm:004', -14, al='pk'); X(T2 + 2.25, 'g:laugh-2', -14, cut=.95, fade=.4, sp=.85, pan=.4)
# 3. horn, jump, off he goes
cut(T3); X(T3 + .92, 'g:car_horn-1', -8, cut=.5, fade=.15, pan=-.35); X(T3 + 1.19, 'm:004', -9, al='pk'); X(T3 + 1.22, 'g:gasp-3', -13, cut=.5, fade=.2); X(T3 + 1.40, 'g:impactSoft_heavy_002', -11, cut=.3, fade=.1); X(T3 + 1.66, 'm:003', -13, al='pk'); X(T3 + 2.16, 'm:013', -17, cut=.25, fade=.1); X(T3 + 2.5, 'g:car_horn-1', -17, cut=.4, fade=.15, pan=.4)
# 4. behind the jeepney
cut(T4); X(T4 + .5, 'g:impactMetal_light_001', -19, cut=.2, fade=.08); X(T4 + 1.1, 'g:creak2', -20, cut=.25, fade=.1); X(T4 + 1.3, 'g:car_horn-1', -20, cut=.4, fade=.15)
# 5. they stop, pant, one wipes the sweat
cut(T5, -20); X(T5 + 1.34, 'g:impactSoft_medium_001', -13, cut=.25, fade=.1); X(T5 + 1.50, 'g:cloth4', -14, cut=.25, fade=.1)
for i, b in enumerate((1, 2, 3)): X(T5 + 1.62 + i * .55, f'g:breath-{b}', -11 - i, cut=.5, fade=.2, pan=.2)
X(T5 + 1.78, 'g:gasp-2', -16, cut=.4, fade=.15, sp=1.3, pan=-.4); X(T5 + 2.46, 'g:cloth2', -14, cut=.3, fade=.1, pan=.2); X(T5 + 2.95, 'm:072', -20)
M = [(0, D, 'wagon-wheels.ogg', 24.0, -13.5, .03, .35), (0, T3, 'g:wind-1', .5, -27, .2, .1), (T3 + .55, T3 + 2.1, 'g:spaceEngineLarge_000', .2, -12, .6, .5), (T3 + 2.0, T4, 'g:spaceEngineLow_001', .2, -17, .2, .1), (T4, T5, 'g:spaceEngineLarge_000', 1.2, -13, .05, .4), (T5 - .3, T5 + 1.6, 'g:spaceEngineLow_001', .8, -21, .2, .9)]
