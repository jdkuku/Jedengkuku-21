# sound cues of the test of joints and weight (no voice), run by ../../bote/mix.py with NOVO=1 PROJ=<this folder>: s(time, sound, level dB, align, speed, cut, pan, fade)
X = lambda *a, **k: s(*a, **k) if 0 <= a[0] < D - .05 else None
A2, A3, A4, A5 = 3.6, 5.6, 9.9, 13.0; TB = 3.416; LP = 1.02; LN = LP + .558
def cut(t, g=-18): X(t - .02, 'm:010', g, cut=.35, fade=.12)
# 1. a wave, a cap tip
for t, b in ((.2, 1), (2.7, 2)): X(t, f'g:bird-{b}', -23, cut=1.0, fade=.4, pan=(-1) ** b * .4)
X(.40, 'g:cloth1', -15, cut=.25, fade=.1, pan=-.3)
for i in range(3): X(.62 + i * .455, 'g:cloth3', -20, cut=.2, fade=.08, pan=-.3)
X(1.27, 'm:013', -17, cut=.25, fade=.1, pan=.3); X(1.40, 'g:cloth2', -14, cut=.25, fade=.1, pan=.3); X(2.05, 'g:cloth4', -17, cut=.25, fade=.1, pan=.3); X(2.15, 'g:laugh-2', -17, cut=.9, fade=.4, sp=.85, pan=.3)
# 2. a shrug
cut(A2); X(A2 + .62, 'm:004', -13, al='pk'); X(A2 + .64, 'g:cloth2', -13, cut=.25, fade=.1); X(A2 + 1.05, 'g:cloth3', -19, cut=.2, fade=.1, pan=-.5); X(A2 + 1.62, 'g:cloth1', -16, cut=.25, fade=.1)
# 3. the sack
cut(A3); X(A3 + .40, 'g:cloth1', -13, cut=.25, fade=.1); X(A3 + .55, 'g:creak2', -19, cut=.3, fade=.1); X(A3 + .98, 'g:creak2', -15, cut=.35, fade=.1, sp=.9); X(A3 + 1.32, 'g:cloth4', -11, cut=.3, fade=.1); X(A3 + 1.60, 'g:impactSoft_medium_002', -13, cut=.25, fade=.1)
for i, t in enumerate((2.18, 2.52, 2.86)): X(A3 + t, f'g:footstep_grass_00{i}', -9, cut=.25, fade=.1, sp=.8); X(A3 + t, f'g:impactSoft_medium_00{i}', -13, cut=.2, fade=.08)
X(A3 + TB, 'g:impactSoft_heavy_002', -4, cut=.5, fade=.2, sp=.8); X(A3 + TB, 'm:002', -12, al='pk'); X(A3 + TB + .02, 'g:gasp-3', -14, cut=.5, fade=.2, sp=1.25, pan=-.5); X(A3 + TB + .34, 'g:impactSoft_medium_001', -17, cut=.2, fade=.1, sp=1.25, pan=-.5); X(A3 + TB + .30, 'g:breath-1', -11, cut=.5, fade=.2)
# 4. run, duck, leap
cut(A4)
for i in range(6): X(A4 + .10 + i * .18, f'g:footstep_grass_00{i % 5}', -15 + i, cut=.2, fade=.08, sp=1.25, pan=-.6 + i * .1)
X(A4 + .62, 'm:013', -14, cut=.25, fade=.1, pan=-.4); X(A4 + .66, 'g:gasp-1', -14, cut=.5, fade=.2, sp=.85, pan=-.4); X(A4 + LP, 'm:004', -9, al='pk'); X(A4 + LP + .03, 'g:laugh-1', -13, cut=1.4, fade=.5, sp=1.3); X(A4 + LN, 'g:impactSoft_heavy_001', -9, cut=.35, fade=.12, pan=.2); X(A4 + LN, 'g:footstep_grass_003', -9, cut=.25, fade=.1, pan=.2); X(A4 + LN + .42, 'm:003', -14, al='pk', pan=.2)
# 5. the laugh that ends on the ground
cut(A5); X(A5 + .05, 'g:laugh-2', -8, cut=1.75, fade=.15, sp=.82); X(A5 + .15, 'g:laugh-1', -17, cut=1.6, fade=.2, sp=1.2, pan=.5); X(A5 + .96, 'g:impactSoft_medium_003', -13, cut=.2, fade=.08); X(A5 + 1.34, 'g:impactSoft_medium_004', -13, cut=.2, fade=.08)
X(A5 + 1.72, 'm:004', -12, al='pk', sp=.8); X(A5 + 2.02, 'g:impactSoft_heavy_002', -3, cut=.5, fade=.2, sp=.75); X(A5 + 2.02, 'm:002', -10, al='pk'); X(A5 + 2.04, 'g:gasp-2', -14, cut=.5, fade=.2, sp=1.2, pan=.5); X(A5 + 2.30, 'g:laugh-2', -9, cut=1.5, fade=.5, sp=.82); X(A5 + 2.65, 'g:laugh-1', -15, cut=1.2, fade=.4, sp=1.2, pan=.5)
M = [(0, D, 'wagon-wheels.ogg', 24.0, -13.5, .03, .35), (0, A3, 'g:wind-1', .5, -28, .2, .1)]
