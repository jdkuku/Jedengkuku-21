# sound cues of this film, run by ../bote/mix.py: s(time, sound, level dB, align, speed, cut, pan, fade); w(word, from) = when that word starts
X = lambda *a, **k: s(*a, **k) if 0 <= a[0] < D - .1 else None
_n = [0]
def cut_(t, g=-14):  # the picture changes: six different whooshes in turn
    X(t, 'm:00%d' % (1 + _n[0] * 2 % 7), g, al='pk'); _n[0] += 1
def chug(a, b, g=-19, d=.20, p=0, p1=None, g1=None):  # a steam engine at work: four beats to the turn, the first one harder
    n = int((b - a) / d)
    for i in range(n): X(a + i * d, 'g:thrusterFire_00%d' % (i % 3), g + ((g1 - g) * i / n if g1 is not None else 0) - (0 if i % 4 == 0 else 2.5), cut=d * .8, fade=d * .5, sp=1.5, pan=p if p1 is None else p + (p1 - p) * i / n)
def clank(a, b, g=-16, d=.38, p=0):  # wheels over the joints of the rail
    n = int((b - a) / d)
    for i in range(n): X(a + i * d, 'g:impactMetal_medium_00%d' % (i % 5), g, cut=.14, fade=.06, pan=p); X(a + i * d + .07, 'g:impactMetal_heavy_00%d' % (i % 5), g - 3, cut=.14, fade=.06, pan=p)
def steps(a, b, g=-19, d=.30, p=0, k='concrete', p1=None):
    n = max(1, int((b - a) / d))
    for i in range(n): X(a + i * d, f'g:footstep_{k}_00{i % 5}', g - (i % 2), cut=.3, fade=.08, pan=p if p1 is None else p + (p1 - p) * i / n)
def ping(t, g=-20, p=0): X(t, 'm:135', g, cut=.5, fade=.35, sp=.72, pan=p); X(t + .28, 'm:135', g - 8, cut=.4, fade=.3, sp=.72, pan=-p)
def strokes(a, b, hz, u0=0, g=-15, p=0, k=1.0):  # the blade goes in at the start of every stroke, runs off at the end of it
    c = int(a * hz + u0) + 1
    while (c - u0) / hz < b:
        t0 = (c - u0) / hz; X(t0, 'g:splash-%d' % (2 + c % 4), g, cut=.36 * k, fade=.2 * k, sp=1.15 + .07 * (c % 3), pan=p); X(t0 + .10 / hz, 'g:creak%d' % (1 + c % 3), g - 7, cut=.3 * k, fade=.12, sp=1.1, pan=-p); X(t0 + .52 / hz, 'g:swim-1', g - 6, cut=.3 * k, fade=.2 * k, sp=1.2, pan=p); c += 1
def tik(a, b, d=.5, g=-20, p=0):
    for i in range(int((b - a) / d)): X(a + i * d, 'g:metalClick', g - 2 * (i % 2), cut=.06, fade=.03, sp=1.5 - .2 * (i % 2), pan=p)
def sulat(a, b, g=-20, p=0):  # chalk
    for i in range(int((b - a) / .11)): X(a + i * .11, 'g:click_00%d' % (1 + i % 3), g - (i % 3), cut=.06, fade=.03, sp=.8 + .1 * (i % 2), pan=p)
def cheer(t, g=-15): X(t, 'g:laugh-1', g, cut=1.1, fade=.5, pan=-.25); X(t + .12, 'g:laugh-2', g - 2, cut=1.1, fade=.5, pan=.25)
def boom(t, g=-6, n=1.4): X(t, 'm:034', g - 1, cut=n, fade=n * .6); X(t, 'g:lowFrequency_explosion_001', g, cut=n * 1.3, fade=n * .8); X(t + .01, 'g:explosionCrunch_003', g - 4, cut=n, fade=n * .6)
# ======== 1. the hook ========
su = w('sumabog'); T0 = su - .03
X(.05, 'g:owl-2', -22, cut=.9, fade=.3, pan=.4); chug(.1, 2.6, -24, .21, .2, .05, -16); X(1.15, 'g:steam_whistle-1', -14, cut=1.3, fade=.5, sp=.95, pan=.15)
for i in range(7): X(1.5 + i * .15, 'm:07%d' % (2 + i % 4), -19, cut=.05, fade=.02, sp=.8 + .05 * i, pan=-.3 + .1 * i)
cut_(2.62, -13); chug(2.66, T0 - .1, -14, .13, -.1, .1); clank(2.75, T0 - .1, -14, .34); X(2.7, 'g:thrusterFire_004', -15, cut=1.9, fade=.3, sp=.65); X(T0 - .34, 'g:creak1', -11, cut=.3, fade=.06, sp=.62); X(T0 - .12, 'g:switch_001', -7, cut=.1, fade=.03)
boom(T0, -3, 2.0); X(T0 + .05, 'g:ground_slam-3', -9, cut=1.6, fade=.9)
for i in range(9): X(T0 + .8 + i * .21, 'g:impactMetal_heavy_00%d' % (i % 5), -16 - i * .5, cut=.3, fade=.15, sp=.8 + .05 * (i % 4), pan=-.3 + .07 * i)
for i in range(4): X(T0 + 1.3 + i * .38, 'g:splash-%d' % (2 + i), -17, cut=.5, fade=.25, pan=.3 - .2 * i)
cut_(8.15); X(8.45, 'g:water_flow-1', -17, cut=1.1, fade=.4); X(8.64, 'g:creak3', -15, cut=.4, fade=.12, sp=1.2); X(9.05, 'm:050', -14); X(9.5, 'm:133', -18, cut=.35, fade=.1)
cut_(9.72, -13); X(9.8, 'm:022', -12); ping(w('submarine', 9) + .02, -14, -.25); X(10.3, 'g:bubbles-1', -16, cut=.9, fade=.3, pan=.25) ; ping(w('dagat', 10) + .06, -18, .3)
to = w('torpedo', 13); cut_(11.92); X(12.0, 'g:splash-2', -10, cut=.8, fade=.3); X(12.0, 'g:spaceEngineSmall_001', -14, cut=1.8, fade=.1, sp=1.35); X(12.35, 'g:dig-1', -11, cut=.5, fade=.2); X(13.15, 'g:dig-1', -10, cut=.45, fade=.15, sp=1.12); X(13.4, 'g:impactSoft_heavy_002', -13)
X(to, 'm:128', -11, cut=.6, fade=.2); X(to + .04, 'g:hiss-2', -13, cut=.6, fade=.35); X(to + .34, 'm:098', -14, cut=.3, fade=.1)
cut_(14.67); X(14.7, 'g:ocean_wave-1', -16, cut=1.4, fade=.6)
for i in range(8): X(15.24 + i * .29, 'g:pop-%d' % (1 + i % 4), -15, cut=.1, fade=.04, sp=.9 + .06 * i, pan=-.35 + .1 * i)
X(17.5, 'g:cloth1', -17); X(17.95, 'm:117', -18, cut=.5, fade=.2); X(18.66, 'g:splash-1', -9, cut=.9, fade=.4, pan=.2); X(18.72, 'g:gasp-1', -14, cut=.5, fade=.2, pan=.2); X(18.95, 'm:143', -12); cheer(19.05, -18)
# ======== 2. the boldest boat ========
cut_(20.18)
for i, t0 in enumerate((20.5, 21.2, 21.95, 22.6)): X(t0, 'g:impactWood_medium_00%d' % i, -9, cut=.25, fade=.1, pan=-.25 + .17 * i); X(t0 + .02, 'g:impactWood_light_00%d' % i, -13, pan=-.25 + .17 * i)
MK = w('ikalabindalawa', 23) + .10; cut_(23.33); sulat(MK - .15, MK + .30, -14); X(MK, 'm:050', -14); hu = w('huling', 24); X(hu - .05, 'g:cloth1', -15); X(hu + .46, 'g:metalClick', -14); X(hu + .5, 'm:143', -17)
cut_(26.35, -12); X(26.42, 'g:splash-1', -7); X(26.50, 'g:splash-3', -9, pan=-.3); X(26.45, 'm:022', -10); X(26.6, 'g:ocean_wave-1', -12, cut=1.8, fade=.7); X(27.0, 'g:water_flow-1', -16, cut=1.3, fade=.5, pan=.2); X(w('barb', 28), 'm:049', -14)
cut_(29.15); X(29.9, 'g:cloth1', -16); X(30.05, 'g:metalClick', -17); lu = w('lucky', 31); X(lu + .05, 'm:145', -14); X(lu + .1, 'm:144', -17); X(lu + .62, 'g:cloth2', -16)
cut_(32.62); X(32.7, 'g:spaceEngineSmall_001', -19, cut=2.5, fade=.5, sp=.8); X(33.3, 'g:splash-1', -8, cut=.9, fade=.4); X(33.35, 'g:ocean_wave-1', -12, cut=1.5, fade=.6); X(34.5, 'g:splash-2', -12, cut=.8, fade=.3, pan=.3)
cut_(35.32); X(35.95, 'g:splash-1', -6, cut=.9, fade=.4); X(35.98, 'g:splash-3', -9, cut=.8, fade=.35, pan=.25); cheer(36.42, -15); X(36.9, 'g:cloth2', -18)
boom(37.66, -7, 1.3); cut_(37.55, -12); X(38.2, 'g:creak1', -14, cut=.9, fade=.3, sp=.5); X(38.9, 'g:water_flow-1', -15, cut=1.1, fade=.4); X(39.3, 'g:bubbles-1', -16, cut=.8, fade=.3)
cut_(40.16); nl = w('naglunsad', 40)
for i in range(6): X(nl + .05 + i * .22, 'm:087', -12, cut=.35, fade=.15, sp=1.0 + .05 * (i % 3), pan=.35 - .12 * i); X(nl + .05 + i * .22, 'g:thrusterFire_00%d' % (i % 3), -15, cut=.5, fade=.3, sp=1.2, pan=.35 - .12 * i)
for i in range(5): X(nl + 1.9 + i * .24, 'g:explosionCrunch_00%d' % (i % 4), -13 - i % 2, cut=.6, fade=.35, pan=-.1 - .08 * i); X(nl + 1.9 + i * .24, 'm:021', -15)
cut_(43.95, -12); X(44.0, 'g:firework-2', -12, cut=.6, fade=.3); cheer(44.1, -13); cheer(45.3, -17); steps(44.2, 46.9, -17, .24, -.2, 'wood'); X(44.9, 'g:impactSoft_heavy_001', -11, cut=.3, fade=.1, pan=.2); X(45.6, 'g:impactWood_light_002', -14, pan=-.2); X(46.4, 'g:laugh-2', -17, cut=.9, fade=.4)
# ======== 3. trains without end ========
cut_(47.49); X(47.6, 'g:seagull-1', -18, cut=.8, fade=.3, pan=-.4); chug(47.7, 49.2, -20, .17, -.3, .3); X(48.5, 'g:steam_whistle-2', -19, cut=.5, fade=.2, pan=.2)
cut_(49.30); ka = w('karafuto', 49); X(ka, 'm:050', -15); X(w('hapon', 50), 'g:click_001', -15, cut=.1, fade=.04); sk = w('sakhalin', 52); X(sk - .05, 'g:cloth1', -14); X(sk + .20, 'g:impactWood_light_001', -11); X(sk + .22, 'm:143', -14)
cut_(53.72); ping(53.95, -18, -.3); X(54.2, 'g:creak1', -19, cut=.5, fade=.2); X(w('periscope', 54), 'm:133', -16, cut=.35, fade=.1); X(w('problema', 56) + .05, 'm:117', -16, cut=.5, fade=.2)
for a, b, p in ((56.42, 58.18, -.3), (58.18, 59.98, .3), (59.98, 61.82, -.2)): cut_(a); chug(a + .05, b - .05, -15, .14, p, -p); clank(a + .2, b - .1, -18, .36, p / 2)
X(56.6, 'g:steam_whistle-1', -15, cut=.8, fade=.3, pan=-.2); X(58.4, 'g:steam_whistle-2', -16, cut=.6, fade=.25, pan=.2); X(60.2, 'g:steam_whistle-1', -18, cut=.8, fade=.35, sp=.9)
cut_(61.82); X(61.95, 'g:seagull-1', -18, cut=.7, fade=.3, pan=.4); steps(62.0, 65.2, -18, .28, -.2, 'wood')
for i in range(4): X(62.5 + i * .68, 'g:impactWood_heavy_00%d' % i, -14, cut=.3, fade=.1, pan=.3 - .15 * i); X(62.3 + i * .68, 'g:creak%d' % (1 + i % 3), -19, cut=.35, fade=.12, pan=.2)
cut_(65.43); X(65.5, 'g:cloth2', -18); hh = w('hihintaying', 67); X(hh + .1, 'g:cloth1', -17); X(hh + .2, 'g:creak2', -18, cut=.3, fade=.1)
ba = w('barko', 68.3); cut_(68.58); X(ba + .2, 'g:impactWood_light_000', -15); pt = w('patigilin', 69); X(pt + .08, 'g:impactWood_heavy_001', -8, cut=.3, fade=.1); X(pt + .10, 'm:021', -14); X(w('tren', 70.5), 'm:145', -15); X(71.5, 'g:cloth1', -18)
# ======== 4. but how? ========
pa = w('paano', 72); cut_(71.84)
for i in range(5): X(pa + .28 + i * .07, 'g:cloth%d' % (1 + i % 2), -18, cut=.25, fade=.1, pan=-.35 + .17 * i)
X(pa + .9, 'm:098', -18, cut=.3, fade=.1); cut_(73.90); bo_ = w('bomba', 74.5); X(bo_ - .02, 'g:impactWood_medium_001', -11, cut=.25, fade=.1); X(w('riles', 75), 'g:metalClick', -15)
mw = w('maiwan', 76.5); cut_(76.98)
for i in range(6): X(mw + .22 + .05 * i, 'g:footstep_concrete_00%d' % (i % 5), -14, cut=.3, fade=.08, pan=-.35 + .14 * i)
X(w('pumindot', 78), 'g:switch_002', -11, cut=.15, fade=.05); X(w('detonator', 78), 'm:117', -17, cut=.5, fade=.15); X(79.3, 'g:breath-1', -18, cut=.5, fade=.2)
cut_(79.98); X(80.1, 'g:ocean_wave-1', -17, cut=1.4, fade=.6); X(w('taong', 81) + .2, 'g:breath-2', -18, cut=.5, fade=.2); cut_(82.54); X(82.9, 'g:bubbles-1', -15, cut=1.0, fade=.4, pan=.2); X(83.4, 'g:water_flow-1', -16, cut=1.4, fade=.6); X(84.0, 'g:creak2', -17, cut=.5, fade=.2, sp=.6)
# ======== 5. a hand goes up; the three spoken lines ========
cut_(85.28); steps(85.4, 86.7, -19, .33, -.3, 'concrete', .2); X(86.5, 'g:cloth1', -19); X(86.95, 'g:breath-1', -17, cut=.6, fade=.25, pan=.25); sulat(87.2, 87.8, -22, .3)
cut_(88.0); X(88.35, 'g:switch_003', -14, cut=.12, fade=.05); bi = w('billy', 90); X(bi, 'g:metalClick', -14); X(bi + .05, 'm:145', -19); ta = w('nagtaas', 91); X(ta + .03, 'g:cloth2', -13); X(ta + .12, 'm:050', -12); X(ta + .4, 'g:gasp-2', -19, cut=.4, fade=.2, pan=-.3)
X(w('pumindot', 94.2) + .1, 'g:switch_002', -17, cut=.12, fade=.04); X(95.29, 'g:cloth1', -18); X(97.02, 'g:impactWood_light_001', -17)
for i in range(9): X(97.9 + i * .13, 'g:click_00%d' % (1 + i % 3), -23, cut=.06, fade=.02, sp=.8, pan=-.3 + .05 * i)
mg = w('magpapasabog', 98); X(mg + .25, 'g:pop-2', -17, cut=.15, fade=.06); wl = w('walnut', 101); X(wl - .02, 'g:wood_chop-2', -14, cut=.3, fade=.12); X(wl + .02, 'g:impactWood_light_003', -17); X(102.75, 'm:144', -17)
# ======== 6. a golden day long ago ========
cut_(103.11, -16); X(103.15, 'm:036', -19, cut=1.2, fade=.6); steps(103.2, 104.7, -17, .19, -.3, 'grass', .2); X(103.5, 'g:bird-1', -21, cut=.9, fade=.3, pan=.4); X(104.05, 'g:dog-1', -19, cut=.35, fade=.12, pan=-.3)
cut_(104.91); X(w('pagitan', 106), 'g:impactWood_light_000', -13); X(w('kahoy', 107), 'g:impactWood_light_002', -14); X(w('ilalim', 109) + .1, 'g:dig-1', -17, cut=.35, fade=.12); X(w('bakal', 110), 'g:impactMetal_light_001', -14, cut=.35, fade=.18); X(w('riles', 111), 'g:bird-1', -22, cut=.8, fade=.3, pan=-.4)
ma = w('matigas', 112.5); cut_(112.11); X(ma - .05, 'g:impactMetal_medium_001', -11, cut=.35, fade=.18); X(ma + .42, 'g:impactMetal_medium_002', -11, cut=.35, fade=.18); hi = w('hindi', 113); X(hi + .03, 'g:impactMetal_heavy_002', -9, cut=.4, fade=.2); X(hi + .05, 'm:098', -14, cut=.3, fade=.1); X(hi + .35, 'g:gasp-3', -14, cut=.4, fade=.15)
for i in range(4): X(hi + .55 + i * .26, 'g:footstep_wood_00%d' % i, -17, cut=.2, fade=.08)
cut_(115.08); X(115.2, 'g:steam_whistle-1', -12, cut=1.0, fade=.4, pan=-.2); chug(115.1, 118.1, -14, .125, -.3, .3); X(115.8, 'g:thrusterFire_004', -15, cut=2.3, fade=.8, sp=.65); clank(116.0, 118.0, -15, .33)
CR = w('mabasag', 121) + .04; cut_(118.13); clank(118.3, CR - .3, -15, .42); X(118.3, 'g:thrusterFire_004', -17, cut=2.9, fade=.8, sp=.6); X(w('bumabaluktot', 118), 'g:creak1', -10, cut=.6, fade=.15, sp=.62); X(w('pababa', 119), 'g:creak3', -12, cut=.5, fade=.12, sp=.7); X(CR - .36, 'g:creak2', -11, cut=.35, fade=.06, sp=.85)
X(CR, 'g:wood_chop-4', -5, cut=.35, fade=.15); X(CR, 'g:impactWood_heavy_003', -7, cut=.35, fade=.15); X(CR + .02, 'm:021', -12)
for i in range(6): X(CR + .18 + .07 * i, 'g:impactWood_light_00%d' % (i % 5), -20, cut=.08, fade=.03, sp=1.5 + .05 * i, pan=-.35 + .12 * i)
cut_(121.92); X(122.15, 'm:145', -16); X(122.35, 'g:eat-2', -12, cut=.3, fade=.1); X(122.55, 'g:dog-1', -18, cut=.3, fade=.1, pan=-.3)
# ======== 7. the plan ========
cut_(122.79); X(w('hatfield', 123), 'g:impactWood_light_001', -14); X(w('sapat', 124) + .1, 'g:cloth1', -16); pi = w('pindutin', 125); X(pi + .12, 'g:switch_002', -9, cut=.15, fade=.05)
cut_(126.34); T1 = w('microswitch', 126.5)
for i in range(6): X(T1 - .5 + i * .12, 'g:click_00%d' % (1 + i % 3), -22, cut=.06, fade=.02, sp=.8)
X(T1 + .35, 'g:switch_001', -10, cut=.12, fade=.04); ku = w('kuryente', 128); X(ku, 'm:136', -14, cut=.3, fade=.1); X(ku + .02, 'm:145', -14)
ch = w('charge', 132) + .05; cut_(129.53); steps(129.6, 131.4, -13, .42, -.3, 'concrete', .1); X(130.3, 'g:breath-3', -16, cut=.6, fade=.2); X(131.45, 'g:creak2', -16, cut=.5, fade=.15); X(ch, 'g:impactMetal_heavy_001', -7, cut=.5, fade=.25); X(ch + .01, 'm:021', -10); X(ch + .12, 'g:metalPot3', -15, cut=.4, fade=.2, pan=.3); X(ch + .2, 'g:gasp-1', -18, cut=.4, fade=.2, pan=.3)
cut_(133.10)
for i in range(5): X(133.2 + i * .22, 'g:pop-%d' % (1 + i % 4), -18, cut=.1, fade=.04, sp=.8 + .05 * i); X(133.28 + i * .22, 'g:splash-%d' % (2 + i % 4), -22, cut=.18, fade=.08, sp=1.6)
la = w('lata', 135); X(la + .22, 'g:metalPot1', -9, cut=.5, fade=.25); X(w('atsara', 135.3) + .05, 'm:145', -16)
cut_(136.56)
for i in range(4): X(136.9 + i * .36, 'g:gasp-%d' % (1 + i % 3), -15, cut=.4, fade=.18, sp=.95 + .08 * i, pan=-.35 + .23 * i); X(136.92 + i * .36, 'g:cloth%d' % (1 + i % 2), -17, cut=.25, fade=.1, pan=-.35 + .23 * i)
cut_(138.72); lo = w('lohika', 139); sulat(138.9, lo + .1, -19, -.1); X(lo + .2, 'g:impactWood_light_002', -12); X(w('pisika', 139.9) + .05, 'm:143', -13)
cut_(140.99); pu = w('pumayag', 141); X(pu - .2, 'g:cloth1', -15); X(pu + .03, 'g:impactPunch_medium_001', -10, cut=.25, fade=.1); X(w('fluckey', 141.5) + .1, 'm:144', -15); cheer(142.1, -19)
si = w('siyamnapu\'t', 142.5); po = w('porsiyento', 143.5); cut_(142.80)
for i in range(7): X(si + i * .11, 'g:click_00%d' % (1 + i % 3), -17, cut=.06, fade=.02, sp=.9 + .05 * i)
X(po - .1, 'm:050', -12); da = w('dalawang', 146); X(da - .05, 'm:145', -14); X(w('madilim', 147), 'g:wind-1', -17, cut=1.1, fade=.4); X(w('swerte', 148.9), 'm:144', -13); X(w('swerte', 148.9) + .2, 'g:breath-2', -18, cut=.5, fade=.2)
# ======== 8. the right night ========
cut_(149.90); X(w('dalawa', 152.3), 'g:click_001', -15, cut=.1, fade=.04); dt = w('tatlo', 153.5); X(dt - .25, 'g:cloth1', -11, cut=.4, fade=.12); X(dt + .05, 'g:impactWood_light_001', -12); X(dt + .08, 'm:143', -15)
cut_(154.92); tik(155.0, 157.8, .5, -13); cut_(157.90); X(158.0, 'g:wind-1', -14, cut=2.2, fade=.7, pan=-.2); X(159.9, 'g:wind-2', -14, cut=2.0, fade=.8, pan=.2)
um = w('umangat', 163) - .15; cut_(162.06); ping(162.3, -18, .2); X(um, 'g:splash-1', -5, cut=1.2, fade=.5); X(um + .1, 'g:splash-3', -7, cut=1.0, fade=.4, pan=-.3); X(um + .05, 'm:022', -9); X(um + .2, 'g:ocean_wave-1', -11, cut=2.0, fade=.8); X(um + .5, 'g:water_flow-1', -15, cut=1.3, fade=.5, pan=.2)
mg = w('mga', 165); cut_(165.42); X(mg - .02, 'm:050', -14)
for i in range(7): X(mg + .1 + i * .13, 'g:pop-%d' % (1 + i % 4), -19, cut=.08, fade=.03, sp=.9 + .06 * i)
cut_(168.82); X(169.6, 'g:cloth1', -17, pan=-.2); X(170.0, 'g:impactSoft_heavy_001', -12, cut=.3, fade=.1, pan=-.2); X(171.5, 'g:impactSoft_heavy_002', -12, cut=.3, fade=.1, pan=.2); X(171.55, 'g:splash-4', -16, cut=.5, fade=.2, pan=.2); steps(168.9, 172.6, -18, .31, -.3, 'concrete', .3)
cut_(173.09); bm = w('bomba', 174); X(bm - .05, 'g:metalPot1', -11, cut=.4, fade=.2, pan=.2); X(bm + .1, 'g:breath-3', -17, cut=.5, fade=.2, pan=.2); pl = w('pala', 175); X(pl, 'g:impactMetal_light_002', -12, cut=.4, fade=.2); wi = w('wire', 176); X(wi, 'g:cloth2', -13, pan=-.2); X(wi + .1, 'm:145', -18)
cut_(177.23); steps(177.3, 178.3, -17, .32); X(w('biro', 179), 'm:096', -18, cut=.5, fade=.2); X(w('kaba', 180) + .1, 'g:breath-1', -17, cut=.5, fade=.2); cut_(181.64); X(182.7, 'g:cloth1', -16); X(183.1, 'm:050', -18)
cut_(183.91); X(184.0, 'g:wind-2', -12, cut=2.6, fade=.9); X(186.3, 'g:wind-1', -14, cut=2.1, fade=.7); steps(184.0, 188.4, -16, .27, -.3, 'snow', .2); X(w('siberia', 185) + .05, 'g:impactWood_heavy_001', -11, cut=.3, fade=.12, pan=.2); X(w('isang', 186.9), 'm:117', -17, cut=.5, fade=.2)
cut_(188.55); X(189.18, 'g:drink-3', -9, cut=.4, fade=.15)
# ======== 9. the landing, the house, the tower ========
hit = w('sinalubong', 192); cut_(189.96); strokes(190.0, hit, .9, 0, -15, -.2); strokes(190.0, hit, .9, .3, -19, .3); X(hit, 'g:impactSoft_heavy_003', -7, cut=.4, fade=.15, pan=-.15); X(hit + .02, 'm:021', -12); X(hit + .05, 'g:splash-1', -9, cut=.8, fade=.35, pan=-.15); X(hit + .1, 'g:gasp-1', -13, cut=.5, fade=.2, pan=-.2)
fal = w('maliliit', 193) + .1; X(fal, 'g:gasp-3', -13, cut=.4, fade=.15, pan=.2); X(fal + .32, 'g:splash-2', -6, cut=.9, fade=.4, pan=.2); X(fal + .8, 'g:splash-4', -12, cut=.6, fade=.3, pan=.2); X(fal + 1.05, 'm:098', -17, cut=.3, fade=.1, pan=.2)
cut_(194.80); strokes(194.9, 196.8, 1.1, 0, -19, 0); X(w('naligaw', 195), 'm:117', -15, cut=.5, fade=.2)
cut_(196.88); steps(197.0, 199.4, -18, .30, -.3, 'grass', 0); X(w('limampung', 197.5), 'm:050', -16); ho = w('bahay', 199.5); X(ho, 'm:021', -10); X(ho + .02, 'g:gasp-2', -11, cut=.6, fade=.2); X(ho + .05, 'g:impactWood_light_001', -13); X(ho + .45, 'g:dog-1', -15, cut=.4, fade=.15, pan=.4)
cut_(200.68)
for i in range(8): X(201.3 + i * .44, 'g:footstep_wood_00%d' % (i % 5), -14 - (i % 2), cut=.25, fade=.1, pan=.12 if i % 2 else -.12)
X(202.4, 'g:creak2', -17, cut=.4, fade=.15); X(204.1, 'g:creak3', -18, cut=.4, fade=.15); cut_(204.82)
for i in range(4): X(205.0 + i * .36, 'g:footstep_wood_00%d' % (i % 5), -13, cut=.25, fade=.1)
na = w('natigilan', 207.3); X(na - .2, 'm:050', -11); X(na - .18, 'g:gasp-3', -12, cut=.4, fade=.15); X(na + .2, 'm:117', -17, cut=.5, fade=.2)
cut_(208.56); X(w('tangke', 209.5), 'g:metalPot3', -17, cut=.4, fade=.2); oc = w('occupied', 211.5); X(w('isa', 211) - .2, 'g:creak1', -15, cut=.7, fade=.2, sp=.8); X(oc, 'm:021', -8); X(oc + .02, 'g:gasp-2', -13, cut=.6, fade=.2, pan=.2); X(w('lookout', 212.5), 'g:snore-1', -17, cut=.9, fade=.3, pan=-.15)
cut_(214.29); X(214.4, 'g:snore-2', -14, cut=1.15, fade=.3, pan=-.15); gu = w('guwardiya', 216); X(215.75, 'g:snore-3', -15, cut=.8, fade=.15, pan=-.15); X(216.9, 'g:pop-1', -9, cut=.2, fade=.08, pan=-.1); X(216.95, 'g:gasp-3', -16, cut=.35, fade=.12, pan=.25)
cut_(217.79)
for i in range(6): X(217.9 + i * .22, 'g:footstep_wood_00%d' % (i % 5), -19, cut=.15, fade=.06)
X(219.15, 'g:creak2', -12, cut=.35, fade=.12); X(219.2, 'g:gasp-1', -17, cut=.35, fade=.12); X(220.4, 'g:footstep_grass_001', -14, cut=.3, fade=.1)
# ======== 10. the ground trembles ========
cut_(221.47)
for i in range(7): X(221.7 + i * .58, 'g:dig-1', -11, cut=.35, fade=.12, sp=1.05 + .08 * (i % 3), pan=.25 if i % 2 else -.25); X(221.98 + i * .58, 'g:impactSoft_medium_00%d' % (1 + i % 3), -18, cut=.2, fade=.08)
X(w('bomba', 225), 'g:metalPot1', -14, cut=.4, fade=.2); nr = w('naramdaman', 228); cut_(226.09)
for i in range(3): X(226.3 + i * .6, 'g:dig-1', -12, cut=.35, fade=.12, pan=.2 - .2 * i)
X(nr - .02, 'm:021', -8); X(nr, 'g:ground_slam-3', -12, cut=2.4, fade=1.0)
for i in range(22): X(nr + .15 + i * .14, 'm:07%d' % (2 + i % 4), -19, cut=.05, fade=.02, sp=.8 + .03 * (i % 7), pan=-.35 + .032 * i)
X(229.7, 'g:lowFrequency_explosion_001', -20, cut=1.9, fade=.8); cut_(231.72); clank(232.0, 234.6, -19, .36, -.3); X(w('malayo', 233.8), 'g:steam_whistle-1', -16, cut=1.0, fade=.4, sp=.92, pan=-.4); X(233.3, 'g:gasp-1', -17, cut=.4, fade=.15)
te = w('tren', 235.5); cut_(235.03); X(w('may', 235), 'g:gasp-2', -13, cut=.5, fade=.2); X(te, 'm:021', -8); X(te + .05, 'g:steam_whistle-1', -10, cut=1.0, fade=.4, pan=-.3)
cut_(236.55); steps(236.7, 237.7, -12, .15, -.2, 'grass', .3); X(237.75, 'g:dig-1', -11, cut=.3, fade=.1, pan=.3); steps(238.0, 238.7, -13, .14, .3, 'grass', 0); chug(236.6, 238.8, -20, .16, -.45, -.35)
du = w('dumapa', 238.5); cut_(238.78)
for i in range(8): X(du + .1 + i * .09, 'g:impactSoft_heavy_00%d' % (i % 5), -11 - i * .5, cut=.3, fade=.12, pan=-.35 + .1 * i); X(du + .12 + i * .09, 'g:leaves-%d' % (1 + i % 4), -16, cut=.5, fade=.25, pan=-.35 + .1 * i)
chug(239.9, 243.0, -20, .15, -.45, -.3, -14); X(241.3, 'g:breath-3', -17, cut=.5, fade=.2)
cut_(243.07, -12); X(243.3, 'g:steam_whistle-1', -9, cut=1.3, fade=.5, pan=-.2); chug(243.1, 247.9, -11, .115, -.3, .3); clank(243.3, 251.6, -13, .34); X(243.2, 'g:thrusterFire_004', -11, cut=2.6, fade=.9, sp=.65); X(245.4, 'g:thrusterFire_004', -11, cut=2.6, fade=.9, sp=.6); X(244.3, 'g:hiss-1', -12, cut=1.2, fade=.5); X(244.0, 'g:wind-2', -14, cut=3.0, fade=1.0)
cut_(247.95); X(247.9, 'g:thrusterFire_004', -13, cut=3.0, fade=1.0, sp=.6); pg = w('pulgada', 248); X(pg, 'm:050', -12); X(w('butas', 250.6), 'g:metalPot3', -18, cut=.3, fade=.15)
cut_(251.80); clank(251.9, 253.3, -20, .36, .2); X(252.3, 'g:breath-3', -11, cut=1.1, fade=.5, sp=.72) ; cut_(253.48); chug(253.5, 255.2, -21, .15, .3, .45); X(254.5, 'g:breath-1', -11, cut=.6, fade=.25); X(254.6, 'g:breath-2', -14, cut=.6, fade=.25, pan=.3)
# ======== 11. the switch goes in ========
cut_(255.36)
for i in range(6): X(255.5 + i * .08, 'g:leaves-%d' % (1 + i % 4), -14, cut=.45, fade=.2, pan=-.35 + .14 * i)
steps(256.4, 257.8, -14, .19, -.3, 'grass', .2); cut_(257.96); ms = w('microswitch', 258.8); X(ms - .1, 'g:cloth1', -16); X(w('ilalim', 259.7), 'g:dig-1', -14, cut=.35, fade=.12); X(w('riles', 260.4), 'g:impactMetal_light_001', -14, cut=.3, fade=.12); ik = w('ikinabit', 261); X(ik + .1, 'g:switch_003', -8, cut=.15, fade=.05); X(ik + .12, 'g:impactWood_light_001', -12); X(w('bomba', 262), 'g:metalPot1', -15, cut=.35, fade=.15); X(w('bomba', 262) + .3, 'm:145', -18)
tp = w('tapos', 263); cut_(263.10); X(tp + .1, 'g:cloth2', -15); X(tp + .25, 'm:144', -14); X(264.2, 'g:breath-2', -17, cut=.5, fade=.2)
cut_(264.96, -12); steps(265.0, 267.1, -12, .13, -.35, 'grass', .1); steps(265.07, 267.1, -15, .14, -.2, 'concrete', .3); X(w('tumakbo', 266.4) + .1, 'g:splash-2', -9, cut=.7, fade=.3, pan=.2); X(266.95, 'g:splash-3', -11, cut=.7, fade=.3, pan=.3)
cut_(267.60); strokes(267.7, 272.5, 1.15, 0, -14, -.2); strokes(267.7, 272.5, 1.15, .4, -18, .3); X(269.4, 'g:breath-3', -17, cut=.5, fade=.2)
cut_(272.58); strokes(272.6, 276.3, .9, 0, -17, 0); X(w('submarine', 275.8), 'g:owl-1', -20, cut=.9, fade=.3, pan=-.4)
nn = w('narinig', 276.8); cut_(276.94); X(nn + .3, 'g:steam_whistle-1', -15, cut=1.4, fade=.6, sp=.9, pan=-.4); X(w('tunog', 279), 'g:gasp-1', -14, cut=.5, fade=.2); X(w('tunog', 279) + .1, 'm:021', -12)
t2 = w('tren', 280.7); cut_(280.42); X(t2 - .05, 'g:steam_whistle-1', -9, cut=1.2, fade=.5, pan=-.2); chug(280.5, 285.2, -18, .135, -.4, .1, -12); cut_(282.42); clank(282.5, 285.0, -14, .33); X(282.5, 'g:thrusterFire_004', -13, cut=2.6, fade=.9, sp=.65)
# ======== 12. thirteen minutes to two ========
cut_(285.20, -12); strokes(285.25, 288.1, 2.0, 0, -11, -.15, .7); strokes(285.25, 288.1, 2.1, .7, -14, .3, .7); X(286.3, 'g:breath-3', -14, cut=.5, fade=.2); X(287.1, 'g:breath-3', -14, cut=.5, fade=.2, sp=1.1)
cut_(288.14); tik(288.3, 292.0, .5, -11); X(w('ala-una', 288.5), 'm:050', -14); cut_(292.10); chug(292.2, 297.1, -19, .135, -.4, 0, -13); X(293.0, 'g:owl-2', -21, cut=.9, fade=.3, pan=.4); X(294.5, 'g:steam_whistle-1', -14, cut=1.3, fade=.5, pan=-.2); X(295.5, 'g:thrusterFire_004', -16, cut=1.8, fade=.6, sp=.65)
cut_(297.15, -12); chug(297.2, 300.2, -13, .125, -.1, .1); clank(297.3, 300.2, -12, .34); X(297.3, 'g:thrusterFire_004', -12, cut=2.9, fade=.8, sp=.6); X(w('microswitch', 298.8), 'm:133', -14, cut=.35, fade=.1)
bu = w('bumaluktot', 300); cut_(300.21); X(300.3, 'g:thrusterFire_004', -15, cut=2.8, fade=.6, sp=.55); clank(300.4, 302.9, -14, .46); X(bu + .05, 'g:creak1', -7, cut=.7, fade=.15, sp=.55); X(w('kaunti', 300.9), 'g:creak3', -9, cut=.6, fade=.15, sp=.6); X(w('riles', 302), 'g:creak2', -10, cut=.6, fade=.15, sp=.6)
pm = w('pumindot', 303); sw = w('switch', 303.5); cut_(303.06, -15); X(pm + .15, 'g:creak3', -10, cut=.4, fade=.08, sp=.7); X(sw + .02, 'g:switch_001', -2, cut=.14, fade=.05); X(sw + .04, 'm:135', -14, cut=.2, fade=.08); X(sw + .25, 'm:136', -15, cut=.6, fade=.2)
# ======== 13. the blast ========
T = w('isang', 305.2) - .06; boom(T, -1, 2.6); X(T + .02, 'g:ground_slam-3', -6, cut=2.2, fade=1.2); X(T + .9, 'm:034', -10, cut=1.2, fade=.7, sp=.8); X(T + .1, 'g:gasp-1', -14, cut=.5, fade=.2, pan=-.3)
for i in range(7): X(T + .9 + i * .2, 'g:splash-%d' % (2 + i % 4), -16, cut=.5, fade=.25, pan=.35 - .1 * i)
gm = w('gumising', 307); cut_(307.42); X(gm, 'g:pop-3', -12, cut=.15, fade=.06); X(gm + .05, 'g:gasp-2', -11, cut=.5, fade=.2); X(gm + .2, 'g:dog-1', -12, cut=.4, fade=.15, pan=.3); X(gm + .6, 'g:dog-1', -14, cut=.4, fade=.15, sp=1.05, pan=.3); cut_(308.42); X(308.5, 'g:snore-3', -15, cut=.4, fade=.08); X(308.9, 'g:impactWood_heavy_001', -9, cut=.3, fade=.12); X(308.92, 'g:gasp-3', -11, cut=.4, fade=.15); X(309.0, 'g:metalPot2', -14, cut=.5, fade=.25, pan=-.2)
cut_(309.24); sulat(309.5, 311.1, -19, .1); cut_(311.38); X(311.45, 'm:087', -11, cut=.6, fade=.25); X(312.0, 'g:wind-2', -14, cut=2.2, fade=.9); X(w('dalawang', 312.2), 'm:050', -13)
for i in range(6): X(313.6 + i * .42, 'g:impactMetal_heavy_00%d' % (i % 5), -15, cut=.4, fade=.2, sp=.75 + .07 * (i % 4), pan=-.3 + .12 * i)
cut_(316.74); X(w('car', 317.5), 'm:050', -15); lk = w('lokomotibo', 319)
X(lk, 'g:steam_whistle-2', -15, cut=.4, fade=.15, pan=-.3); X(lk + .02, 'g:impactMetal_medium_001', -12, cut=.25, fade=.1, pan=-.3)
lb = w('labindalawang', 320)
for i in range(12): X(lb + .05 + i * .165, 'g:impactMetal_medium_00%d' % (i % 5), -14, cut=.14, fade=.06, sp=.95 + .03 * i, pan=-.25 + .035 * i)
d2 = w('dalawang', 322.3); X(d2 + .2, 'g:impactMetal_heavy_001', -12, cut=.25, fade=.1, pan=.2); X(d2 + .6, 'g:impactMetal_heavy_002', -12, cut=.25, fade=.1, pan=.25); X(w('mail', 324.5), 'g:impactMetal_heavy_003', -11, cut=.25, fade=.1, pan=.3); X(w('car', 324.9) + .1, 'm:145', -15)
ng = w('nagkagulo', 325.5); cut_(325.62, -12); X(ng, 'g:impactMetal_heavy_000', -7, cut=.6, fade=.3); X(ng + .02, 'g:ground_slam-3', -9, cut=1.4, fade=.7); X(ng + .3, 'g:impactMetal_heavy_003', -10, cut=.6, fade=.3, pan=.25); X(ng + .6, 'g:metalPot3', -14, cut=.5, fade=.25, pan=-.25); nl = w('nagliyab', 326.4)
for i in range(3): X(nl - .1 + .22 * i, 'm:087', -12, cut=.6, fade=.3, sp=.8 + .1 * i, pan=-.2 + .2 * i)
# ======== 14. all eight are back ========
cut_(328.80); tik(329.0, 331.1, .25, -14); X(w('ala-una', 331), 'm:145', -12); tik(331.5, 334.2, .5, -16); nk = w('nakasakay', 334); cut_(334.32); X(nk + .1, 'g:splash-4', -12, cut=.6, fade=.3, pan=-.2); X(nk + .7, 'g:footstep_wood_001', -9, cut=.3, fade=.1, pan=-.1); lg = w('ligtas', 335); X(lg + .2, 'g:splash-5', -13, cut=.6, fade=.3, pan=.2); X(lg + .85, 'g:footstep_wood_003', -9, cut=.3, fade=.1, pan=.1)
la = w('lahat', 335.6)
for i in range(8): X(la + .10 + i * .26, 'g:pop-%d' % (1 + i % 4), -13, cut=.1, fade=.04, sp=.85 + .07 * i, pan=-.35 + .1 * i)
X(la + 2.2, 'm:144', -13); cheer(w('barb', 338) - .1, -13)
cut_(339.13); X(339.2, 'g:creak1', -14, cut=.5, fade=.2, sp=.8); X(339.25, 'g:impactMetal_heavy_001', -14, cut=.4, fade=.2)
for i in range(6): steps(339.3 + .42 * i, 340.5 + .42 * i, -18, .26, .3, 'wood', -.3 + .1 * i)
cheer(w('panoorin', 342) + .2, -14); X(343.4, 'm:034', -19, cut=1.2, fade=.7, sp=.7, pan=-.2)
cut_(345.18); ping(345.4, -18, -.3); X(345.9, 'g:creak1', -19, cut=.5, fade=.2); X(w('periscope', 348), 'm:133', -16, cut=.35, fade=.1); cut_(348.92); ping(w('tunog', 349) + .1, -14, .2); X(w('torpedo', 349.3) + .1, 'm:034', -17, cut=.9, fade=.5, sp=.75)
ns = w('nasaksihan', 351); cut_(351.14); X(ns + .05, 'g:gasp-1', -15, cut=.6, fade=.25); X(ns + .3, 'g:gasp-2', -18, cut=.6, fade=.25, pan=.3); X(352.5, 'g:cloth1', -16); X(353.2, 'g:cloth2', -17); cut_(354.24); cheer(354.5, -15); X(w('submarine', 355), 'm:049', -14); X(355.5, 'g:ocean_wave-1', -15, cut=1.0, fade=.4)
# ======== 15. the strange sign on the flag ========
cut_(356.44); X(w('kakaibang', 357.5), 'm:050', -16)
for i in range(10): X(356.7 + i * .476, 'g:cloth%d' % (1 + i % 2), -19, cut=.22, fade=.1, sp=1.3, pan=-.1 + .02 * i)
X(w('nakatahi', 358.6), 'm:145', -16); cut_(361.66); X(361.7, 'g:wind-1', -13, cut=2.2, fade=.8)
for i in range(6): X(361.9 + i * .55, 'g:cloth%d' % (1 + i % 2), -13 - i * .6, cut=.35, fade=.15, sp=.75, pan=-.2 + .08 * i)
X(w('gitnang-ibaba', 361.6), 'g:footstep_wood_002', -15, cut=.25, fade=.1); tl = w('tren', 366); X(tl, 'g:steam_whistle-2', -14, cut=.45, fade=.18); X(tl + .05, 'm:144', -12)
# ======== 16. his own weight against him ========
cut_(367.31, -12); X(367.5, 'g:ocean_wave-1', -14, cut=2.0, fade=.8); X(w('malalaking', 368.8), 'g:spaceEngineLow_001', -12, cut=1.2, fade=.4); X(w('makina', 369.3), 'g:steam_whistle-1', -15, cut=.6, fade=.25, sp=.6, pan=.2); cut_(370.10); sulat(370.2, 371.6, -14); X(371.5, 'm:098', -14, cut=.3, fade=.1)
ide = w('ideya', 372.6); cut_(371.96); X(ide, 'm:145', -9); X(ide + .02, 'm:143', -12); X(ide + .3, 'g:dog-1', -16, cut=.35, fade=.12, pan=-.3); wb = w('walnut', 375); cut_(374.42); X(wb - .2, 'g:creak2', -12, cut=.35, fade=.06, sp=.85); X(wb + .16, 'g:wood_chop-4', -6, cut=.35, fade=.15); X(wb + .17, 'g:impactWood_heavy_003', -8, cut=.35, fade=.15); clank(374.5, 377.2, -18, .42)
for i in range(5): X(wb + .36 + .07 * i, 'g:impactWood_light_00%d' % (i % 5), -20, cut=.08, fade=.03, sp=1.5 + .05 * i, pan=-.3 + .12 * i)
cut_(377.32); hn = w('hindi', 378); X(377.5, 'g:seagull-1', -19, cut=.7, fade=.3, pan=-.4)
for i in range(6): X(377.5 + i * .09, 'm:07%d' % (2 + i % 4), -20, cut=.05, fade=.02, sp=1.4, pan=.3)
X(hn, 'm:117', -15, cut=.5, fade=.2); sd = w('sandata', 379.4)
for q in (.05, .60): X(sd + q, 'm:128', -12, cut=.5, fade=.2); X(sd + q + .03, 'g:hiss-2', -14, cut=.5, fade=.3)
cut_(381.26); X(381.45, 'g:metalPot2', -13, cut=.5, fade=.25, pan=-.2); X(382.66, 'g:impactMetal_medium_001', -9, cut=.4, fade=.2, pan=.2); X(382.7, 'g:creak1', -14, cut=.5, fade=.15, pan=.1); lb = w('laban', 385.6); X(w('bigat', 384.4), 'm:050', -15); X(lb - .1, 'g:creak3', -11, cut=.35, fade=.1); X(lb, 'm:006', -11, al='pk'); X(lb + .10, 'g:steam_whistle-2', -13, cut=.4, fade=.15, sp=1.3, pan=.2); X(lb + .54, 'g:impactWood_heavy_002', -7, cut=.35, fade=.15, pan=.25); X(lb + .56, 'g:metalPot3', -13, cut=.4, fade=.2, pan=.25); X(lb + .7, 'm:144', -13); cheer(lb + .8, -19)
cut_(387.39); X(387.5, 'g:seagull-1', -18, cut=.7, fade=.3, pan=.4); X(388.2, 'g:cloth1', -16, pan=-.3)
for i in range(4): X(w('pinaka-hindi', 389.2) + i * .25, 'g:cloth%d' % (1 + i % 2), -18, cut=.25, fade=.1, pan=-.3 + .2 * i)
X(390.6, 'g:laugh-2', -18, cut=.9, fade=.4, pan=.3); cut_(392.60, -15); X(393.62, 'g:cloth2', -17); X(394.55, 'g:impactWood_light_001', -14, cut=.12, fade=.05, pan=.2); X(395.5, 'g:impactWood_light_002', -13, cut=.12, fade=.05, pan=.2); X(395.80, 'm:145', -13)
# ======== music and the sound of the places ========
F, L, E, R_, FO, FC, MB, RD, SR_, SU, TW, WW = [x + '.ogg' for x in ('fearless-sailors', 'lost-city', 'el-dorado', 'royal-troops', 'founders', 'free-colonist', 'musicbox', 'rainy-day', 'settlers-routine', 'sunrise', 'tailwind', 'wagon-wheels')]
_a = [(0, T0 - .05, L, 5, -21, .3, .04), (7.9, 20.3, F, 17.5, -20, .3, .3), (20.15, 32.65, R_, 20.0, -20.5, .2, .15), (32.55, 47.45, F, 30.0, -19.5, .1, .3), (47.4, 56.5, L, 19.1, -20.5, .5, .2), (56.4, 65.5, SR_, 58.0, -20.5, .1, .3), (65.4, 71.9, L, 44, -21, .4, .05), (73.85, 85.2, RD, 6.0, -21, .5, .6), (85.2, 93.1, SR_, 95.0, -22, .4, .3),
  (100.0, 103.1, MB, 8.0, -24, .6, .2), (103.0, 115.1, SU, 50.0, -20.5, .4, .25), (115.0, CR - .30, SU, 68.0, -20, .2, .05), (121.7, 136.55, SR_, 66.0, -20.5, .2, .1), (138.6, 149.95, SR_, 107.0, -20.5, .2, .5), (149.9, 168.85, L, 5.0, -20.5, .5, .3), (168.8, 183.9, F, 75.0, -21, .3, .15), (183.9, 189.1, RD, 30.0, -21, .2, .1),
  (189.95, 199.6, WW, 14.0, -21, .2, .05), (200.6, 207.1, L, 30.0, -20.5, .3, .03), (208.5, 211.8, L, 44.0, -22, .4, .04), (214.2, 221.5, MB, 30.0, -21, .5, .3), (221.4, 228.3, L, 16.0, -20, .1, .04), (236.5, 243.1, L, 44.0, -20, .05, .2), (255.3, 264.9, L, 26.0, -20.5, .3, .1), (264.9, 276.9, F, 17.5, -19.5, .05, .1), (280.4, 288.15, F, 100.0, -19.5, .1, .15), (288.1, 303.0, L, 44.0, -21, .2, .25),
  (309.2, 325.7, R_, 40.0, -20.5, .5, .15), (328.75, 334.4, L, 19.1, -22, .5, .2), (334.3, 345.3, F, 17.5, -19, .15, .3), (345.2, 351.2, MB, 24.0, -22, .3, .2), (351.1, 356.5, SU, 65.0, -20, .4, .3), (356.4, 367.3, FO, 90.84, -20.5, .3, .15), (367.25, 377.35, TW, 65.9, -20, .1, .2), (377.3, 381.3, SR_, 58.0, -21, .1, .1), (381.25, 387.4, TW, 79.0, -20.5, .1, .1), (387.35, D, F, 17.5, -18.5, .10, .25),
  (0, 2.62, 'g:crickets-1', 0, -27, .1, .1), (4.9, 8.2, 'g:ocean_wave-2', .3, -25, .3, .2), (8.1, 9.75, 'g:ocean_wave-2', .3, -24, .1, .1), (9.7, 11.95, 'g:spaceEngineLow_000', 0, -28, .1, .1), (11.9, 20.2, 'g:ocean_wave-2', .3, -27, .1, .2), (23.3, 26.35, 'g:spaceEngineLow_000', 0, -31, .1, .1), (26.3, 43.95, 'g:ocean_wave-2', .3, -26, .1, .2), (47.45, 49.35, 'g:ocean_wave-2', .3, -26, .1, .1), (53.7, 56.45, 'g:spaceEngineLow_000', 0, -30, .1, .1), (56.4, 65.45, 'g:ocean_wave-2', .3, -28, .1, .2), (65.4, 79.98, 'g:spaceEngineLow_000', 0, -31, .2, .1), (79.9, 85.3, 'g:ocean_wave-2', .3, -24, .1, .2), (85.2, 103.1, 'g:spaceEngineLow_000', 0, -31, .2, .1),
  (103.1, 122.8, 'g:forest-1', .1, -26, .3, .2), (122.8, 157.95, 'g:spaceEngineLow_000', 0, -31, .2, .2), (157.9, 183.9, 'g:ocean_wave-2', .3, -25, .2, .1), (188.5, 200.7, 'g:ocean_wave-2', .3, -25, .1, .3), (200.6, 236.0, 'g:crickets-1', 0, -28, .2, .3), (236.5, 243.1, 'g:crickets-2', 0, -29, .2, .3), (252.0, 264.9, 'g:crickets-2', 0, -28, .5, .3), (264.9, 288.2, 'g:ocean_wave-2', .3, -25, .3, .1), (292.1, 297.2, 'g:crickets-1', 0, -28, .2, .2), (304.0, T - .05, 'g:crickets-1', 0, -30, .2, .03), (307.4, 309.3, 'm:036', 0, -30, .2, .2),
  (325.6, 328.85, 'g:campfire-1', .1, -24, .3, .3), (328.8, 345.2, 'g:ocean_wave-2', .3, -25, .2, .2), (345.15, 351.2, 'g:spaceEngineLow_000', 0, -30, .1, .1), (351.1, 356.5, 'g:ocean_wave-2', .3, -25, .1, .2), (356.4, 361.7, 'g:spaceEngineLow_000', 0, -32, .1, .1), (361.6, 370.1, 'g:ocean_wave-2', .3, -26, .1, .1), (371.9, 377.3, 'g:forest-1', .1, -27, .1, .1), (377.3, 381.3, 'g:ocean_wave-2', .3, -25, .1, .1), (381.2, 387.4, 'g:spaceEngineLow_000', 0, -32, .1, .1), (387.35, D, 'g:ocean_wave-2', .3, -25, .2, .2)]
import subprocess as _sp
def _len(f): return float(_sp.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', (glob.glob(f'{SFX}/game-sound-effects/**/{f[2:]}.mp3', recursive=True) if f[0] == 'g' and f[1] == ':' else glob.glob(f'{SFX}/media-cut-workbench-sounds-sfx/**/{f[2:]}-*.wav', recursive=True) if f[1] == ':' else glob.glob(f'{MUS}/**/{f}', recursive=True))[0]], capture_output=True, text=True).stdout)
M = []
for a, b, f, s0, g, fi, fo in _a:  # a short recording is laid end to end, each piece over the tail of the last
    b = min(b, D); n = _len(f)
    while a < b - .06: e = min(b, a + n - s0 - .02); M.append((a, e, f, s0, g, min(fi, (e - a) / 3), min(max(fo, .12) if e < b else fo, (e - a) / 3))); fi = .12; a = e - .12 if e < b else b; s0 = min(s0, .3) if f[1:2] == ':' else s0
