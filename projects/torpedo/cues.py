# sound cues of this film, run by ../bote/mix.py: s(time, sound, level dB, align, speed, cut, pan, fade); w(word, from) = when that word starts
X = lambda *a, **k: s(*a, **k) if 0 <= a[0] < D - .1 else None
def chug(a, b, g=-19, d=.20, p=0, p1=None):  # a steam engine at work: four beats to the turn, the first one harder
    n = int((b - a) / d)
    for i in range(n): X(a + i * d, 'g:thrusterFire_00%d' % (i % 3), g - (0 if i % 4 == 0 else 2.5), cut=d * .8, fade=d * .5, sp=1.5, pan=p if p1 is None else p + (p1 - p) * i / n)
def steps(a, b, g=-19, d=.30, p=0):
    for i in range(max(1, int((b - a) / d))): X(a + i * d, f'g:footstep_concrete_00{i % 5}', g - (i % 2), cut=.3, fade=.08, pan=p)
def ping(t, g=-20, p=0): X(t, 'm:135', g, cut=.5, fade=.35, sp=.72, pan=p); X(t + .28, 'm:135', g - 8, cut=.4, fade=.3, sp=.72, pan=-p)
# --- 0 s: at the periscope; the fist
pa = w('pabagsakin'); i1 = w('isang'); tr = w('tren'); ga = w('gamit'); su = w('submarine')
ping(.02, -17, -.3); X(.22, 'g:creak1', -19, cut=.5, fade=.2); X(.86, 'g:cloth1', -15); X(.98, 'm:009', -17); X(pa + .09, 'g:impactPunch_heavy_001', -5); X(pa + .10, 'm:021', -11); X(pa + .16, 'g:cloth2', -15, pan=.3); X(i1 + .10, 'g:cloth1', -17); X(i1 + .18, 'g:metalClick', -15)
# --- the train in the glass
X(2.10, 'm:002', -14, al='pk'); X(tr - .03, 'g:steam_whistle-1', -11, cut=1.1, fade=.45, pan=.1); chug(2.16, 3.40, -15, .17, -.2, .2); X(ga - .12, 'm:133', -16, cut=.35, fade=.1); X(ga + .16, 'g:switch_002', -13, cut=.12, fade=.04)
# --- up out of the sea
X(3.38, 'm:004', -12, al='pk'); X(3.42, 'g:splash-1', -5); X(3.50, 'g:splash-3', -7, pan=-.3); X(3.46, 'm:022', -8); X(3.52, 'g:ocean_wave-1', -11, cut=1.3, fade=.5); X(3.70, 'g:water_flow-1', -15, cut=1.0, fade=.4, pan=.2); X(3.90, 'm:049', -12); chug(3.6, 4.6, -24, .17, .3); X(su + .54, 'm:010', -15); X(4.24, 'g:seagull-1', -19, cut=.6, fade=.2, pan=-.4)
# --- the torpedo climbs the beach, slips, tries again, gives up
to = w('torpedo'); X(4.64, 'm:003', -14, al='pk'); X(4.80, 'g:splash-2', -9, cut=.8, fade=.3); X(4.74, 'g:spaceEngineSmall_001', -13, cut=1.70, fade=.05, sp=1.35); X(5.00, 'm:087', -15, cut=.4, fade=.15, pan=-.3); X(5.16, 'g:dig-1', -10, cut=.5, fade=.2)
for i in range(6): X(5.06 + i * .07, 'm:07%d' % (2 + i % 4), -20, cut=.05, fade=.02, sp=1.4, pan=-.3)
X(5.46, 'm:117', -19, cut=.3, fade=.1); X(5.82, 'g:dig-1', -9, cut=.45, fade=.15, sp=1.12); X(6.02, 'g:impactSoft_heavy_002', -13); X(to, 'm:128', -11, cut=.6, fade=.2); X(to + .04, 'g:hiss-2', -13, cut=.6, fade=.35); X(to + .30, 'm:098', -14, cut=.3, fade=.1)
# --- his jaw drops
X(6.85, 'm:001', -14, al='pk'); X(6.95, 'm:020', -9); X(7.02, 'g:hiss-1', -11, cut=.5, fade=.2); X(7.02, 'g:steam_whistle-2', -19, cut=.38, fade=.12, sp=1.5)
# --- who has an idea?
X(7.44, 'm:006', -14, al='pk'); ma = w('may', 8); is2 = w('isang', 9); ku = w('tripulante'); X(7.64, 'g:cloth1', -16, pan=-.2)
for i in range(5): X(7.70 + i * .16, 'g:cloth2', -23, cut=.09, fade=.03, sp=1.5, pan=-.35)
ping(8.02, -22, .3); X(ma - .08, 'm:050', -11); X(ma + .06, 'g:cloth2', -14, pan=-.3); X(ma + .12, 'g:cloth1', -16, pan=.3); X(8.9, 'm:145', -22); steps(is2, ku + .4, -15, .24, .1); X(ku + .55, 'g:cloth1', -15, pan=.1)
# --- the walnut
g2 = w('gamit', 10); wa = w('walnut'); X(10.60, 'm:005', -14, al='pk'); X(g2 + .10, 'm:113', -17, cut=.5, fade=.2)
for i in range(4): X(g2 + .10 + i * .06, 'g:pop-%d' % (i + 1), -20, cut=.08, fade=.03)
X(wa - .02, 'g:impactWood_light_001', -10); X(wa + .02, 'm:143', -9); X(wa + .45, 'm:144', -16)
# --- music; the hum of the boat, the sea
M = [(0, D, 'fearless-sailors.ogg', 17.5, -20, .03, .05), (0, 2.12, 'g:spaceEngineLow_000', 0, -31, .05, .06), (2.12, 7.46, 'g:ocean_wave-2', .3, -27, .05, .10), (7.46, min(D, 12.45), 'g:spaceEngineLow_000', 0, -31, .08, .05)]
