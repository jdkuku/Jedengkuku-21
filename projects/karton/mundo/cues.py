# sound cues of the world test (no voice), run by ../../bote/mix.py with NOVO=1 PROJ=<this folder>: s(time, sound, level dB, align, speed, cut, pan, fade)
X = lambda *a, **k: s(*a, **k) if 0 <= a[0] < D - .05 else None
A2, A3, A4, A5 = 3.4, 6.7, 9.6, 12.9
def cut(t, g=-17): X(t - .02, 'm:010', g, cut=.35, fade=.12)
# 1. whistle, brakes, nose dip and rebound
for i in range(4): X(.02 + i * .55, 'm:091', -16, cut=.26, fade=.07, sp=1.55)
X(.82, 'g:tire_skid-2', -9, fade=.2, pan=.2); X(1.30, 'g:tire_skid-1', -15, sp=.85, pan=.2); X(1.95, 'g:impactSoft_heavy_002', -7, sp=.8); X(1.97, 'g:impactMetal_medium_002', -13, cut=.5, fade=.25); X(2.02, 'g:hiss-1', -14, fade=.3, pan=.3); X(2.12, 'g:creak2', -17, cut=.3, fade=.1); X(2.30, 'g:creak1', -20, cut=.3, fade=.1)
X(2.38, 'm:004', -11, al='pk'); X(2.62, 'g:footstep_grass_002', -14, cut=.2); X(2.82, 'm:036', -13, cut=.7, fade=.3)
# 2. goggles, quick tilt, three blows
cut(A2); X(A2 + .14, 'm:013', -17, cut=.25, fade=.1); X(A2 + .44, 'g:click_003', -8); X(A2 + .46, 'g:impactGlass_light_001', -19, cut=.2, fade=.1); X(A2 + .80, 'm:005', -12, al='pk'); X(A2 + 1.12, 'g:impactWood_light_001', -11, cut=.2); X(A2 + 1.52, 'm:006', -14, al='pk')
for i, h in enumerate((1.92, 2.40, 2.88)): X(A2 + h - .06, 'm:001', -17, al='pk'); X(A2 + h, f'g:impactMetal_heavy_00{i}', -3, cut=.75, fade=.35, pan=-.2); X(A2 + h, 'g:impactMetal_light_002', -9, sp=1.2, cut=.3, fade=.1, pan=-.2)
X(A2 + 1.98, 'g:electric-1', -21, cut=.25, fade=.12); X(A2 + 2.92, 'g:electric-1', -18, cut=.35, fade=.12)
for h in (.2, 1.1, 2.1): X(A2 + h, 'g:hiss-2', -22, fade=.3, pan=-.4)
# 3. rain: one splash for every step, a big one in the puddle
X(A3 + .02, 'm:146', -7, cut=2.7, fade=1.0)
for n in range(1, 13): X(A3 + n * .2148, f'g:splash-{(1, 2, 4, 5)[n % 4]}', -13 - n % 2 * 2, sp=1.15, cut=.35, fade=.12, pan=-.2 + .03 * n)
X(A3 + 2.26, 'g:splash-3', -6, cut=.6, fade=.25)
for i in range(4): X(A3 + .25 + i * .7, 'g:creak3', -24, cut=.2, fade=.08, sp=1.5, pan=.3)
# 4. night: steps, a clank, the beam jumps to it, whisper into the radio
cut(A4, -19)
for i, a in enumerate((.25, .62, 1.02)): X(A4 + a, f'g:footstep_grass_00{i}', -13, cut=.22, fade=.08)
X(A4 + 1.00, 'g:impactMetal_medium_001', -7, cut=.6, fade=.3, pan=.5); X(A4 + 1.15, 'm:004', -10, al='pk'); X(A4 + 1.20, 'm:021', -13, cut=.8, fade=.4); X(A4 + 1.75, 'm:072', -19); X(A4 + 2.05, 'm:072', -19); X(A4 + 2.27, 'm:013', -18, cut=.2, fade=.1); X(A4 + 2.40, 'g:switch_003', -9); X(A4 + 2.46, 'g:hiss-3', -21, cut=.5, fade=.2); X(A4 + 2.55, 'g:owl-1', -17, cut=.7, fade=.3, pan=.6)
# 5. everybody rides past
cut(A5); X(A5 + .30, 'g:car_horn-1', -10, pan=-.2); X(A5 + .62, 'g:car_horn-1', -11, pan=-.1); X(A5 + 1.75, 'm:011', -13, al='pk', cut=1.6, fade=.4); X(A5 + 1.05, 'g:laugh-1', -13, cut=1.2, fade=.4); X(A5 + 1.35, 'g:laugh-2', -15, cut=1.1, fade=.4, pan=.3)
for i in range(7): X(A5 + .35 + i * .31, ('g:impactMetal_light_001', 'g:creak2', 'g:impactWood_light_001')[i % 3], -20, cut=.2, fade=.08, pan=(-1) ** i * .3)
X(A5 + 2.15, 'g:impactSoft_heavy_001', -13)
M = [(0, D, 'wagon-wheels.ogg', 8.0, -13.5, .03, .30), (0, 1.95, 'g:spaceEngineLarge_000', .2, -13, .02, .25), (1.90, A2, 'g:spaceEngineLow_001', .2, -21, .2, .1), (A2, A3, 'g:spaceEngineLow_001', 1.0, -25, .1, .1), (A3, A4 + .05, 'g:rain-1', 1.0, -11.5, .05, .12), (A3, A4, 'g:spaceEngineLow_001', .5, -24, .1, .1), (A4 - .05, A5, 'g:crickets-2', 1.0, -17, .12, .12), (A5, A5 + 1.85, 'g:spaceEngineLarge_000', .3, -11.5, 1.2, .05), (A5 + 1.80, D, 'g:spaceEngineLarge_000', 2.4, -10.5, .05, .55)]
