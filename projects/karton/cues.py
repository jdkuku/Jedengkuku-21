# sound cues of the acting test (no voice), run by ../bote/mix.py with NOVO=1: s(time, sound, level dB, align, speed, cut, pan, fade)
X = lambda *a, **k: s(*a, **k) if 0 <= a[0] < D - .05 else None
def steps(a, b, g=-16, d=.18, p=0, k='grass'):
    for i in range(max(1, int((b - a) / d))): X(a + i * d, f'g:footstep_{k}_00{i % 5}', g - (i % 2), cut=.22, fade=.08, pan=p + (-1) ** i * .2)
def thump(t, g=-8, p=0): X(t, f'g:ground_slam-{int(t * 10) % 3 + 1}', g, cut=.7, fade=.35, pan=p); X(t, f'g:impactSoft_heavy_00{int(t * 7) % 5}', g + 1, pan=p)
T2, T3, T4, T5, T6, TR = 3.1, 5.55, 8.75, 12.55, 14.05, 2.25
# 1. the street
for i in range(3): X(.10 + i * .9, 'm:091', -17, cut=.30, fade=.08, sp=1.5)   # the whistle
steps(.1, 2.2, -21, .30); X(.2, 'g:bird-1', -22, cut=1.2, fade=.3); X(.9, 'g:chicken-1', -21, cut=.8, fade=.2, pan=-.4)
thump(TR, -5); X(TR - .05, 'm:020', -9); X(TR + .12, 'g:gasp-1', -13); 
for i in range(8): X(TR + .10 + i * .05, ('m:049', 'm:050', 'm:051', 'm:052')[i % 4], -17 - (i % 3), pan=(-1) ** i * .35)
X(TR + .4, 'g:dishes-1', -19, cut=.4, fade=.2)
# 2. the tyre and Mang Isko
X(T2 + .02, 'm:002', -12, al='pk'); X(T2 + .1, 'm:138', -19, cut=2.0, fade=.4)
for i in range(3): X(T2 + .06 + i * .40, 'm:092', -16, cut=.26, fade=.08, sp=1.5)
for i in range(8): thump(T2 + .14 + i * .292, -17 + i * 1.5)
X(T2 + 1.12, 'm:008', -12); X(T2 + 1.22, 'g:gasp-2', -11); X(T2 + 1.25, 'm:088', -10); X(T2 + 1.80, 'm:174', -19, cut=.4, fade=.15); steps(T2 + 1.80, T3, -9, .15, 0, 'concrete')
# 3. everybody runs
X(T3, 'm:003', -11, al='pk'); steps(T3 + .02, T4, -9, .085, 0, 'grass'); steps(T3 + .05, T4, -13, .11, .1, 'concrete')
for i in range(4): thump(T3 + .35 + i * .72, -7 + .5 * i)
for i in range(6): X(T3 + .2 + i * .5, f'g:dishes-{i % 4 + 1}', -20, cut=.25, fade=.1, pan=-.4)
X(T3 + .62, 'm:125', -17, cut=.9, fade=.3); X(T3 + 2.32, 'm:001', -8, al='pk')
# 4. hide
X(T4, 'm:004', -13, al='pk'); steps(T4, 10.0, -12, .10, 0, 'grass'); X(9.05, 'm:087', -11, pan=-.5); X(9.05, 'm:089', -13, pan=.5); X(9.50, 'g:impactMetal_heavy_001', -8, cut=.7, fade=.3, pan=-.5); X(9.95, 'g:impactMetal_medium_002', -9, cut=.5, fade=.25, pan=-.5)
X(9.12, 'g:creak2', -16, cut=.3, fade=.1, pan=-.2); X(9.62, 'g:impactWood_medium_001', -9, pan=-.2); X(9.44, 'g:impactPlank_medium_001', -12, pan=-.3); X(9.86, 'g:impactPlank_medium_003', -14, pan=-.3); X(9.58, 'g:impactSoft_heavy_002', -10, pan=.4); X(9.98, 'g:impactMining_001', -14, pan=.5, cut=.3, fade=.1); X(10.15, 'm:113', -17, cut=.4, fade=.1, pan=.3); X(10.60, 'g:clap-1', -17, cut=.2, fade=.1)
J = 10.72; X(J + .10, 'm:005', -7, al='pk'); X(J, 'm:140', -18, cut=.7, fade=.2); thump(J + .83, -2); X(J + .83, 'm:023', -8, cut=1.0, fade=.5); X(J + 1.16, 'm:006', -11, al='pk'); thump(J + 1.51, -7); thump(J + 1.93, -14); thump(J + 2.25, -20)
# 5. one by one
X(T5 + .18, 'g:impactMetal_light_001', -15, cut=.2, fade=.1, pan=-.3); X(T5 + .20, 'm:049', -13, pan=-.3); X(T5 + .50, 'g:creak1', -17, cut=.3, fade=.1); X(T5 + .52, 'm:050', -13); X(T5 + .77, 'm:051', -14, pan=.2); X(T5 + .97, 'm:052', -14, pan=.3)
for i in range(3): X(T5 + .55 + i * .30, 'm:072', -20)
# 6. Lolo; the laugh
X(T6 + .16, 'm:096', -14, cut=.6, fade=.15); X(T6 + .30, 'm:090', -9); X(T6 + .62, 'm:009', -13); X(T6 + .95, 'g:impactWood_medium_003', -12, pan=-.4); X(T6 + 1.12, 'g:impactSoft_heavy_001', -10)
X(T6 + .74, 'g:laugh-1', -8, cut=1.3, fade=.3); X(T6 + .90, 'g:laugh-2', -10, cut=1.15, fade=.3, pan=.3); X(T6 + .85, 'm:083', -15, cut=1.2, fade=.35)
M = [(0, D, 'wagon-wheels.ogg', .15, -10.5, .03, .35)]
