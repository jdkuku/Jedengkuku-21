# sound cues of this film, run by ../bote/mix.py: s(time, sound, level dB, align, speed, cut, pan, fade); w(word, from) = when that word starts
X = lambda *a, **k: s(*a, **k) if 0 <= a[0] < D - .1 else None
Q = w
def loop(a, b, f, n, g, x=1.0): b = min(b, D); return [(a + i * (n - x), min(b, a + i * (n - x) + n), f, 0, g, x if i else .4, x) for i in range(80) if a + i * (n - x) < b - x - .7]
def pops(t, n=3, d=.12, g=-13):
    for i in range(n): X(t + i * d, f'g:pop-{i % 5 + 1}', g, pan=(-.35, .35, 0)[i % 3])
def steps(a, b, g=-16, d=.36, p=0, k='grass'):
    for i in range(max(1, int((b - a) / d))): X(a + i * d, f'g:footstep_{k}_00{i % 5}', g - (i % 2), cut=.3, fade=.08, pan=p)
def takbo(a, b, g=-11):  # the whole village running: four people out of step with each other
    for i, (d, p) in enumerate(((.17, 0), (.19, -.4), (.185, .4), (.21, .15))): steps(a + i * .05, b, g - i * 1.2, d, p)
def dagat(a, b, g=-25):  # small waves on the beach
    t, i = a, 0
    while t < b - .5: X(t, f'g:ocean_wave-{(1, 4, 1, 3)[i % 4]}', g - (i % 2), al='pk', pan=(-.3, .3, 0)[i % 3], fade=.6); t += 2.7 + .4 * (i % 3); i += 1
def tawag(t, g=-15, p=.3): X(t, 'g:seagull-3', g, pan=p, cut=1.4, fade=.3)
# --- 1: the last sheaf
steps(0, .55, -13, .19, -.2); X(.30, 'g:cloth1', -14); X(.90, 'g:impactSoft_heavy_001', -7); X(.90, 'g:leaves-2', -9, cut=.6, fade=.2)
for q in (1.10, 1.30): X(q, 'g:impactSoft_medium_001', -13, cut=.2, fade=.08); X(q, 'g:leaves-1', -16, cut=.25, fade=.1)
X(1.62, 'g:cloth2', -15); X(Q('pagod') - .05, 'g:breath-2', -12, cut=.6, fade=.2); X(2.62, 'm:010', -17, al='pk'); X(2.95, 'm:036', -16); tawag(3.2, -17)
# --- 2: the match
for i in range(4): X(4.12 + i * .075, 'g:matchstick-5', -17 + i, cut=.10, fade=.04, sp=1.15)
X(4.70, 'g:matchstick-1', -5, cut=1.3, fade=.4); X(4.72, 'g:matchstick-3', -9, cut=1.4, fade=.5); X(5.05, 'm:115', -18, cut=.8, fade=.3); X(5.40, 'm:009', -17, al='pk')
f0 = Q('ito', 5) + .10; X(f0 + .02, 'g:impactSoft_heavy_002', -7); X(f0 + .04, 'g:thrusterFire_000', -9, cut=1.5, fade=.7); X(f0 + .10, 'm:005', -8, al='pk'); X(f0 + .06, 'g:ground_slam-2', -12, cut=1.1, fade=.5); X(6.62, 'g:gasp-1', -16)
# --- 3: SUNOG!
su = Q('sunog'); X(su - .20, 'm:002', -12, al='pk'); X(su - .02, 'g:gasp-2', -11, pan=-.3); X(su + .04, 'g:scream-1', -18, cut=1.0, fade=.4, pan=.35); X(su + .02, 'm:020', -10)
X(8.50, 'm:001', -9, al='pk', pan=.2); X(8.72, 'g:thrusterFire_001', -15, cut=.7, fade=.3); X(9.42, 'm:003', -9, al='pk', pan=-.2); na = Q('nababaliw'); X(na - .05, 'm:021', -10); X(na + .10, 'g:hiss-1', -12, cut=1.3, fade=.5)
for i in range(4): X(na + .15 + i * .24, 'm:009', -20, al='pk', sp=1.2)
X(Q('mang', 10) - .02, 'g:impactSoft_heavy_001', -10); X(Q('mang', 10) + .05, 'm:088', -16)
# --- 4: up the hill
um = Q('umakyat'); X(11.60, 'm:006', -13, al='pk'); takbo(11.55, 17.35); X(um + .3, 'g:crowd-1', -17, cut=5.4, fade=.4)
ti = Q('timba'); X(ti - .24, 'm:002', -14, al='pk'); X(ti - .02, 'g:impactMetal_medium_001', -8, cut=.5, fade=.2)
for i in range(3): X(ti - .10 + i * .30, f'g:splash-{(4, 1, 4)[i]}', -11 - i, pan=(.2, -.1, .1)[i])
for i in range(12): X(11.8 + i * .46, f'g:impactMetal_light_00{i % 5}', -19, cut=.2, fade=.08, pan=(-.3, .3)[i % 2])
tb = Q('tabo'); X(tb - .30, 'm:003', -14, al='pk'); X(tb, 'm:010', -11, al='pk'); X(tb + .02, 'g:pop-2', -12)
ga = Q('galit'); X(ga - .12, 'm:001', -12, al='pk'); X(ga - .06, 'g:ground_slam-2', -9, cut=1.2, fade=.5); X(ga + .06, 'g:hiss-1', -11, cut=1.2, fade=.5); X(Q('galit', ga + .2) - .02, 'm:022', -9)
# --- 5: the bucket rolls, everybody hugs
X(17.40, 'g:impactMetal_heavy_001', -8, cut=.8, fade=.4)
for i in range(4): X(17.72 + i * .34, f'g:impactMetal_light_00{i}', -15 - i, cut=.3, fade=.12)
X(18.9, 'm:007', -17, al='pk'); X(20.75, 'g:cloth1', -12)
for t, n, p in ((19.0, 1, -.3), (19.9, 2, .3), (20.9, 3, -.2), (21.7, 1, .25)): X(t, f'g:breath-{n}', -15, cut=.5, fade=.2, pan=p, sp=1.1)
X(Q('kanya', 21) + .05, 'm:145', -15)
# --- 6: what did he see?
X(22.40, 'm:006', -16, al='pk'); X(23.08, 'g:cloth2', -13); X(24.10, 'g:gasp-1', -9); X(24.12, 'm:113', -14, cut=.8, fade=.3); X(24.95, 'm:005', -10, al='pk')
# --- 7: an hour earlier, the dive
i0 = Q('isang', 26); X(i0 - .10, 'm:011', -11, al='pk'); X(i0 - .05, 'm:145', -14); X(28.1, 'm:007', -10, al='pk'); X(28.0, 'g:wind-1', -17, cut=1.6, fade=.6); X(29.3, 'm:004', -13, al='pk'); X(29.5, 'g:applause-1', -17, cut=2.0, fade=.6); X(28.6, 'g:crowd-1', -16, cut=3.0, fade=.8)
X(Q('banderitas') - .02, 'g:wing_flap-1', -14, cut=.5, fade=.15); lc = Q('lechon', 30); X(lc - .18, 'm:006', -14, al='pk'); X(lc - .4, 'g:frying_sizzle-1', -14, cut=1.35, fade=.4); X(lc + .12, 'm:037', -15)
# --- 8: Bong sings, nobody asked
X(31.66, 'm:003', -13, al='pk'); X(Q('bong', 31) + .10, 'm:144', -15); ku = Q('kumakanta'); X(ku + .76, 'm:020', -9); X(33.48, 'm:001', -10, al='pk', pan=-.3)
X(33.74, 'g:chicken-2', -10, cut=.5, fade=.15); X(33.98, 'g:impactSoft_medium_001', -9); X(34.24, 'm:003', -11, al='pk', pan=.3); X(34.36, 'm:036', -14); X(34.45, 'g:clap-1', -15, pan=.3)
X(34.72, 'm:009', -12, al='pk', pan=.3); X(35.08, 'g:impactPlank_medium_001', -8); X(35.30, 'g:impactSoft_medium_001', -14); X(34.90, 'g:gasp-1', -15)

# ======== the rest of the film ========
def P(phrase, frm=0):  # start of the first word of a phrase
    q = [nz(x) for x in phrase.split() if nz(x)]; L = [nz(k['w']) for k in W]; return next(W[i]['s'] for i in range(len(L) - len(q) + 1) if W[i]['s'] >= frm - .01 and L[i:i + len(q)] == q)
def wh(t, n='010', g=-15, **k): X(t, f'm:{n}', g, al='pk', **k)  # movement of the camera or of an arm
def bug(t, g=-10, n='heavy_001', **k): X(t, f'g:impactSoft_{n}', g, **k)  # a body or a soft thing lands
def halak(t, g=-14):  # the village laughs
    X(t, 'g:laugh-1', g - 2, pan=-.3, cut=2.2, fade=.6); X(t + .12, 'g:laugh-2', g, pan=.3, cut=2.4, fade=.7); X(t + .05, 'm:083', g - 3, cut=2.4, fade=.8)
def lindol(a, b, g=-15):  # rattling cups and a deep rumble
    t, i = a, 0
    while t < b: X(t, ('g:impactGlass_light_00%d', 'g:impactPlate_light_00%d', 'g:impactWood_light_00%d')[i % 3] % (i % 5), g - (i % 3) * 2, cut=.22, fade=.08, pan=(-.35, .3, 0)[i % 3]); t += .17 + .05 * (i % 3); i += 1
def yabag(a, b, g=-17, d=.52, p=0): steps(a, b, g, d, p)
def tubig(t, n=4, g=-12, **k): X(t, f'g:splash-{n}', g, **k)
def pisil(t, g=-14, p=0): X(t, 'g:pop-2', g, pan=p)
# --- k2: the third plate, the shell, the judge
wh(35.80, '003', -14); t = P('nakatatlong'); X(t - .02, 'g:impactPlate_medium_001', -11, cut=.4, fade=.15); X(t + .42, 'g:eat-2', -14, cut=.6, fade=.2); X(P('na.', 37.3) + .02, 'g:impactPlate_light_002', -12, cut=.35, fade=.12); X(37.86, 'g:burp-1', -13, cut=.7, fade=.2)
wh(38.25, '006', -14); X(39.10, 'g:dig-1', -16, cut=.6, fade=.2); t = P('kabibe.', 39); X(t, 'm:036', -13); X(t + .25, 'm:144', -16, cut=.8, fade=.3); tubig(40.35, 1, -17, cut=.7, fade=.3); tawag(39.6, -19)
wh(40.75, '002', -14); X(P('hurado') - .02, 'g:gavel-1', -10, cut=.5, fade=.2); X(P('kantahan.') + .05, 'm:047', -15, cut=.7, fade=.25); X(43.45, 'g:cloth2', -13); X(P('tainga.') - .03, 'm:050', -11); X(44.5, 'm:117', -17, cut=.8, fade=.3)
wh(45.05, '007', -15); X(45.2, 'g:bird-2', -19, cut=1.8, fade=.5, pan=.3); X(47.1, 'g:leaves-2', -13, cut=.5, fade=.2); bug(47.62, -12); X(47.64, 'g:leaves-4', -14, cut=.4, fade=.2); X(48.35, 'g:cloth1', -15); X(48.55, 'g:breath-2', -15, cut=.6, fade=.2)
wh(49.45, '001', -13); X(P('Mang Tonio!', 49), 'm:009', -17, al='pk'); X(P('Buntot') - .02, 'm:088', -13); X(P('lechon!', 52) - .02, 'm:050', -12); X(52.95, 'g:laugh-1', -17, cut=.9, fade=.3)
wh(53.50, '010', -15); yabag(53.7, 54.7, -19, .34); X(P('Ang palay, hindi') - .02, 'g:leaves-1', -14, cut=.5, fade=.2); X(P('maghintay!', 56), 'g:clap-1', -15); X(56.95, 'g:leaves-3', -15, cut=.5, fade=.2)
# --- the earthquake
q = P('Biglang umuga'); X(q - .10, 'm:128', -13, cut=1.0, fade=.4); X(q + .05, 'g:impactGlass_light_000', -13, cut=.4, fade=.2); X(P('umuga', 58) - .05, 'g:ground_slam-2', -9, cut=1.4, fade=.6); X(58.5, 'g:crow-1', -17, cut=1.0, fade=.3)
lindol(58.3, 67.2, -17); wh(59.55, '002', -13); X(P('Hindi mahina') + .1, 'm:020', -12); X(60.2, 'g:gasp-2', -13, pan=-.3); X(60.5, 'g:scream-1', -19, cut=1.0, fade=.4, pan=.3); X(P('Hindi sandali') + .1, 'm:022', -12); X(61.4, 'g:impactWood_heavy_001', -12, cut=.5, fade=.2)
wh(62.05, '003', -14); t = P('mesa.', 62); X(t - .05, 'g:impactWood_heavy_002', -7, cut=.8, fade=.3); X(t + .06, 'm:031', -13, cut=.9, fade=.3)
for i in range(5): X(t + .10 + i * .13, f'g:impactPlate_{("medium", "light")[i % 2]}_00{i}', -12 - i, cut=.35, fade=.12, pan=(-.4, .4)[i % 2])
t = P('Bong.', 64); wh(63.55, '010', -15); bug(t, -7, 'heavy_002'); X(t + .02, 'm:020', -11); X(t + .12, 'm:088', -14); X(P('Lumipad') - .05, 'm:091', -12, cut=1.3, fade=.3); wh(65.15, '004', -12); X(65.8, 'g:pig-2', -14, cut=.6, fade=.2); wh(66.2, '006', -14); bug(P('nasalo') + .10, -8); X(P('nasalo') + .13, 'g:leaves-2', -15, cut=.4, fade=.2); X(P('Lola Puring!', 67) + .02, 'm:037', -13)
X(P('Tapos…', 68) - .25, 'g:creak1', -15); X(68.75, 'g:impactPlate_light_004', -14, cut=.6, fade=.3); X(69.35, 'g:impactMetal_light_002', -17, cut=.6, fade=.4); tawag(69.9, -20, -.4)
# --- k3: laughter, then the sea goes away
t = P('lechon!', 71); wh(70.5, '002', -14); X(t, 'm:191', -17, cut=1.2, fade=.4); X(72.10, 'g:clap-1', -14, pan=.3); X(72.45, 'm:009', -17, al='pk'); halak(73.2, -16); halak(P('Tawanan') - .05, -12); bug(75.35, -12); bug(75.85, -14, 'medium_002', pan=-.3); X(P('tugtugan.') - .02, 'g:drum-2', -12); X(77.2, 'g:applause-1', -18, cut=1.0, fade=.4)
wh(77.9, '007', -14); X(78.3, 'g:wind-1', -19, cut=2.6, fade=.9); X(79.9, 'g:cloth1', -16); X(81.2, 'm:114', -18, cut=1.2, fade=.5); wh(82.2, '006', -15)
wh(83.15, '012', -14); X(83.5, 'g:ocean_wave-3', -13, fade=.6); X(P('umuurong.') - .1, 'm:142', -13, cut=1.4, fade=.5); wh(85.75, '003', -13); X(P('tubig!', 86) - .02, 'm:021', -13); X(87.2, 'g:gasp-1', -14); wh(87.9, '010', -15)
wh(88.6, '005', -15); X(P('bato.') - .05, 'g:drip-2', -13, cut=.7, fade=.3); X(P('Ang mga kabibe') + .1, 'm:144', -14, cut=.9, fade=.3); pops(90.55, 3, .2, -14)
for i in range(7): X(91.9 + i * .31, f'g:squish-{i % 2 + 1}', -15 - (i % 3), cut=.3, fade=.1, pan=(-.35, .3, 0)[i % 3])
wh(93.95, '001', -13); X(P('ulam!') - .02, 'm:037', -12); X(P('ulam!') + .05, 'm:145', -15, cut=.9, fade=.3)
wh(95.45, '002', -13); steps(95.6, 97.6, -13, .17, 0, 'grass'); X(P('batya.') - .02, 'g:impactMetal_heavy_002', -10, cut=.7, fade=.3); X(97.45, 'g:impactMetal_light_001', -14, cut=.4, fade=.2); steps(97.8, 99.2, -13, .18, .3); takbo(99.1, 100.85, -13); X(99.3, 'g:crowd-1', -17, cut=1.6, fade=.3)
t = P('HUWAG!'); X(t - .30, 'm:138', -19, cut=.32, fade=.04); X(t - .02, 'm:022', -7); wh(t - .04, '001', -11); X(P('UMAKYAT', 101) - .02, 'm:020', -9); X(P('KAYO!') - .02, 'm:021', -9); X(102.7, 'g:crow-1', -20, cut=.9, fade=.3)
wh(103.0, '007', -15); X(103.3, 'g:breath-1', -14, cut=.6, fade=.2)
# --- k4: nobody hears; the fire
wh(104.55, '010', -15); X(P('Opo!') - .02, 'm:036', -13); tubig(106.3, 4, -15, cut=.6, fade=.2); X(P('isda!', 107) - .05, 'g:squish-1', -14, cut=.3, fade=.1); wh(107.95, '006', -14); X(108.9, 'g:wind-1', -18, cut=1.6, fade=.6); wh(109.55, '003', -15); X(P('tugtog.') - .02, 'g:drum-3', -14)
wh(111.5, '009', -17); X(112.0, 'g:heartbeat-1', -11, cut=2.6, fade=.4); wh(113.05, '009', -17); X(113.4, 'g:leaves-5', -14, cut=.7, fade=.3); X(P('Pambayad') + .1, 'g:page_turn-2', -13, cut=.6, fade=.2); X(P('utang.') - .02, 'm:046', -16, cut=.7, fade=.25); X(116.2, 'g:dishes-2', -17, cut=.7, fade=.3); X(P('pamilya.') + .05, 'm:145', -18, cut=1.0, fade=.4)
wh(117.7, '007', -15); X(118.6, 'g:heartbeat-1', -11, cut=2.2, fade=.4); X(120.4, 'm:114', -18, cut=1.0, fade=.3)
a = P('Apoy.'); X(a - .32, 'g:matchstick-1', -8, cut=1.0, fade=.3); X(a - .05, 'g:impactSoft_heavy_002', -9); X(a + .02, 'g:thrusterFire_000', -9, cut=1.2, fade=.5); wh(122.0, '003', -11); X(P('SUNOG SA') - .02, 'm:020', -9); X(P('BUROL!', 122) - .02, 'm:022', -8); X(123.1, 'g:gasp-2', -13, pan=-.3)
wh(123.7, '010', -15); X(P('Nabitawan') + .25, 'm:116', -14, cut=.7, fade=.2); t = P('isda.', 124); X(t - .02, 'g:squish-2', -11, cut=.35, fade=.1); X(t + .25, 'g:squish-1', -15, cut=.3, fade=.1)
wh(125.5, '001', -12); X(126.0, 'g:hiss-1', -12, cut=1.5, fade=.5); X(P('niya!') - .02, 'm:020', -9); X(P("Sino'ng") - .02, 'm:021', -9); X(P('niyan?!') - .02, 'm:022', -9)
for w0, sn in (('Timba!', 'g:impactMetal_heavy_001'), ('Tabo!', 'g:impactMetal_light_002'), ('Takbo!', 'g:ground_slam-2')): X(P(w0, 128) - .02, sn, -9, cut=.7, fade=.3); wh(P(w0, 128) - .06, '010', -14)
takbo(130.7, 134.4, -13); X(131.0, 'g:crowd-1', -18, cut=3.2, fade=.4); wh(131.2, '002', -14); X(P('yakap pa') + .15, 'g:pig-1', -16, cut=.6, fade=.2); X(133.3, 'm:087', -16)
wh(134.05, '005', -13); X(134.6, 'g:campfire-2', -13, cut=2.2, fade=.6); X(P('humarang') - .02, 'g:footstep_grass_002', -9); wh(P('humarang') - .05, '001', -13); X(P('Hayaan') - .02, 'm:020', -12); X(P('masunog!') - .02, 'm:022', -10); X(P('ANO?!') - .02, 'm:021', -7); X(139.05, 'm:096', -15, cut=.8, fade=.3); X(139.6, 'g:hiss-1', -13, cut=1.2, fade=.4); X(140.3, 'g:gasp-1', -14)
wh(140.9, '006', -16); X(141.4, 'g:campfire-2', -16, cut=2.4, fade=.8)
for i, c in enumerate((142.5, 142.95, 143.4, 143.8)): X(c, f'm:07{2 + i}', -15)
# --- k5: Kiko; the great wave
t = P('Kiko?!', 145); X(P('Si Kiko…', 143) - .1, 'm:020', -13); wh(145.0, '002', -13); X(t - .02, 'm:022', -8); X(t + .05, 'g:gasp-2', -13); X(146.3, 'g:heartbeat-2', -11, cut=2.2, fade=.3); steps(146.4, 147.9, -13, .19); t = P('nadapa'); wh(t - .05, '010', -14); bug(t + .12, -8); X(t + .15, 'g:footstep_grass_003', -11); X(148.6, 'm:128', -16, cut=.9, fade=.3)
wh(149.1, '001', -13); X(P('Hinila') + .05, 'g:cloth2', -10); steps(149.6, 151.4, -13, .20); X(150.6, 'g:breath-3', -13, cut=.6, fade=.2)
u0 = P('Isang ugong'); X(u0 - .35, 'g:lowFrequency_explosion_000', -11, cut=2.8, fade=1.0); X(u0 + .1, 'm:128', -15, cut=1.4, fade=.6); t = P('truck,'); X(t - .15, 'g:lowFrequency_explosion_001', -10, cut=2.4, fade=.9); X(154.5, 'g:drip-3', -14, cut=.6, fade=.3); X(155.2, 'g:drip-1', -15, cut=.6, fade=.3)
wh(156.75, '007', -17); X(159.3, 'g:gasp-1', -12, pan=-.2); X(P('Nakatayo') - .15, 'm:138', -19, cut=1.4, fade=.3); X(P('dagat.', 160) - .05, 'm:023', -9, cut=2.2, fade=.9)
n = P('Nilamon'); X(n - .1, 'g:ocean_wave-1', -5, al='pk', fade=.7); X(n + .4, 'm:034', -12, cut=2.0, fade=.9); X(P('entablado.') - .05, 'g:explosionCrunch_001', -10, cut=1.2, fade=.5); X(P('entablado.') + .1, 'g:impactWood_heavy_003', -9, cut=.8, fade=.3); t = P('Ang mga mesa'); X(t + .3, 'g:impactWood_heavy_001', -10, cut=.7, fade=.3); X(t + .6, 'g:impactPlank_medium_002', -11, cut=.6, fade=.3); tubig(t + .1, 1, -9); t = P('Ang mismong'); X(t, 'g:ocean_wave-4', -7, al='pk', fade=.7); tubig(t + .9, 4, -11); X(P('kanina.', 166) - .1, 'g:ocean_wave-3', -9, al='pk', fade=.8)
X(168.2, 'g:wind-1', -18, cut=2.2, fade=.8); X(170.2, 'g:cloth1', -15); t = P('timba.', 171); X(t + .02, 'g:impactMetal_light_003', -12, cut=.6, fade=.3); tubig(t + .05, 4, -19, cut=.5, fade=.2); X(172.6, 'g:breath-1', -15, cut=.7, fade=.3)
wh(175.25, '009', -18); X(P('naitatanim') - .05, 'g:leaves-1', -14, cut=.6, fade=.2); X(176.75, 'm:144', -18, cut=1.0, fade=.4); X(P('hindi.', 180) + .4, 'm:040', -18, cut=1.6, fade=.8); X(181.5, 'g:cloth2', -12); X(181.9, 'g:cloth1', -13, pan=-.3); X(182.2, 'g:cloth2', -14, pan=.3); wh(182.6, '006', -15)
# --- k6: under the sea
wh(183.6, '010', -16); X(P('nalaman?'), 'm:095', -15, cut=.7, fade=.2); bub = lambda t, g=-13: X(t, 'g:bubbles-2', g, cut=1.6, fade=.5)
wh(185.05, '005', -11); tubig(185.15, 1, -10); bub(185.4, -12); X(P('dalawang dambuhalang') + .05, 'm:022', -13); X(P('plato.', 187) - .05, 'g:impactMining_001', -10); wh(188.55, '002', -13); X(P('Rico!', 188) - .02, 'g:impactPlate_medium_002', -10, cut=.4, fade=.2); X(189.0, 'g:laugh-1', -16, cut=.9, fade=.3); wh(190.0, '006', -14); X(P('Plato ng') + .3, 'm:145', -16, cut=1.0, fade=.4)
t = P('Isinisiksik'); X(t, 'g:lowFrequency_explosion_001', -13, cut=2.4, fade=1.0); X(t + .1, 'g:creak2', -12); X(P('sa ilalim ng isa') - .1, 'g:impactMining_003', -12); bub(193.4, -15); t = P('Naiipit.'); X(t - .02, 'g:impactMining_002', -9); X(t + .15, 'g:creak3', -10); t = P('Nababaluktot.'); X(t, 'g:creak1', -9); X(t + .45, 'g:creak2', -11); X(P('Hanggang isang') + .1, 'm:138', -17, cut=1.45, fade=.06)
t = P('KUMALAS!'); X(t - .02, 'm:034', -6, cut=2.2, fade=.9); X(t - .02, 'm:022', -7); X(t + .02, 'g:impactMining_004', -7); X(t + .3, 'g:ground_slam-2', -9, cut=1.4, fade=.6); wh(P('Tumalon') - .05, '011', -11); X(200.6, 'g:impactMining_000', -13); bub(200.9, -12); wh(P('itinulak') + .1, '005', -11); X(P('pataas') - .1, 'm:115', -16, cut=1.0, fade=.4); X(P('ibabaw.', 204) - .1, 'g:ocean_wave-1', -11, al='pk', fade=.7)
wh(205.4, '003', -13); X(206.2, 'g:airplane-1', -14, cut=2.6, fade=.8, pan=-.2); wh(207.3, '004', -11); X(208.6, 'g:creak3', -17); X(209.2, 'g:splash-4', -17, cut=.6, fade=.3); X(P('mapapansin.') + .2, 'g:breath-1', -17, cut=.7, fade=.3)
wh(210.45, '007', -14); X(P('bumabagal') + .05, 'm:117', -14, cut=1.0, fade=.4); X(P('Ang likuran') - .1, 'g:ocean_wave-3', -13, al='pk', fade=.7); wh(P('tulak') - .05, '010', -13); wh(P('tulak') + .55, '009', -14)
for i, x in enumerate(('Kaya tumataas.', 'Tumataas.', 'Tumataas!')): t = P(x, (214, 217, 218)[i]) + (.45 if i == 0 else 0); X(t - .05, f'm:{113 + i}', -15 + i, cut=1.0, fade=.3); X(t, 'g:ocean_wave-4', -13 + 2 * i, al='pk', fade=.7)
X(219.3, 'g:gasp-2', -13); wh(219.8, '010', -15); X(P('dagat?', 221) - .02, 'm:096', -14, cut=.7, fade=.2); wh(222.05, '006', -15); X(223.3, 'm:141', -16, cut=1.1, fade=.4); X(P('hinihigop') - .1, 'm:011', -10, al='pk'); X(P('hinihigop') + .1, 'g:drink-2', -15, cut=.7, fade=.3); X(227.4, 'g:ocean_wave-3', -13, al='pk', fade=.7)
t = P('Pero mag-ingat!'); X(t - .02, 'g:bell-2', -12, cut=1.0, fade=.4); wh(t - .05, '001', -12); X(229.6, 'm:050', -14); X(P('hindi muna') - .02, 'm:046', -14, cut=.6, fade=.2); X(P('Dumarating na') - .1, 'g:ocean_wave-1', -8, al='pk', fade=.7); X(235.0, 'g:gasp-1', -14)
# --- k7: Lola's paper theatre
wh(235.55, '006', -15); t = P('totoong'); X(t - .15, 'g:creak1', -12); X(t + .15, 'g:doorOpen_1', -13, cut=.7, fade=.2); X(237.2, 'm:145', -16, cut=1.0, fade=.4); X(P('Japan,') - .1, 'm:013', -12); X(P('1854.') - .05, 'g:drum-1', -11, cut=1.2, fade=.5); X(239.2, 'g:paper-1', -15, cut=.6, fade=.2)
t = P('Pagkatapos ng malakas', 241); wh(t - .15, '015', -13); X(242.0, 'g:ground_slam-2', -11, cut=1.4, fade=.6); lindol(242.0, 243.1, -18); t = P('sinunog ni'); X(t - .15, 'g:matchstick-1', -8, cut=1.0, fade=.3); X(t + .3, 'g:thrusterFire_000', -11, cut=1.2, fade=.5); X(P('ani.', 245) - .05, 'g:campfire-1', -12, cut=2.0, fade=.6); X(P('Sinundan') - .1, 'm:014', -13)
for i in range(11): X(246.8 + i * .19, f'g:card-place-{i % 4 + 1}', -17, cut=.2, fade=.08, pan=(-.3, .3)[i % 2])
X(P('paakyat,', 248) - .05, 'm:114', -17, cut=1.0, fade=.4); X(P('nakaligtas.') - .02, 'm:144', -14, cut=1.2, fade=.5); X(250.3, 'g:breath-1', -17, cut=.7, fade=.3)
wh(250.9, '009', -17); X(P('Pilipinas?') - .02, 'm:095', -17, cut=.7, fade=.2); X(P('Moro Gulf,') - .15, 'm:016', -12); X(P('1976.') - .05, 'g:bong-1', -14, cut=2.2, fade=1.0)
for i in range(6): X(256.0 + i * .36, f'g:clock_tick-{i % 2 + 1}', -11, cut=.2, fade=.06)
X(P('lindol,', 257) - .05, 'g:ground_slam-2', -13, cut=1.2, fade=.5); X(P('dumating ang alon', 258) + .1, 'g:ocean_wave-4', -11, al='pk', fade=.8)
X(259.75, 'm:179', -19, cut=3.2, fade=1.6); X(261.5, 'g:ocean_wave-3', -19, al='pk', fade=.8); X(263.6, 'g:wind-1', -20, cut=2.0, fade=.8)
# --- k8: soap and a car
wh(265.5, '003', -12); X(265.75, 'g:chicken-1', -15, cut=.8, fade=.3); tubig(266.0, 4, -12, cut=.7, fade=.3); X(266.3, 'g:bubbles-1', -14, cut=1.0, fade=.4); X(266.95, 'g:bubbles-3', -16, cut=.7, fade=.3)
t = P('umuga ulit', 267); X(t - .05, 'g:ground_slam-2', -10, cut=1.2, fade=.5); lindol(t, 268.3, -16); X(268.0, 'm:050', -13); t = P('TSUNAMI!'); X(t - .02, 'm:022', -7); X(t + .02, 'g:scream-1', -17, cut=.9, fade=.3); wh(t - .05, '001', -11); X(t + .1, 'g:impactMetal_medium_002', -11, cut=.5, fade=.2)
wh(269.4, '002', -13); steps(269.5, 273.6, -12, .16, 0); X(269.8, 'g:chicken-3', -16, cut=.7, fade=.2); pops(P('may sabon', 270), 4, .14, -14); X(P('ulo,', 271) - .02, 'm:088', -13); X(272.2, 'g:squish-1', -15, cut=.3, fade=.1); X(P('tsinelas.', 272) - .02, 'm:099', -12); X(273.0, 'g:breath-2', -14, cut=.6, fade=.2)
t = P('Paglingon niya'); X(t - .05, 'm:174', -17, cut=.5, fade=.15); wh(t, '010', -13); X(t + .2, 'm:128', -15, cut=.8, fade=.2); t = P('kotse lang pala'); X(t - .1, 'g:car_start-1', -16, cut=1.8, fade=.5); X(t + .05, 'g:car_horn-1', -14, cut=.45, fade=.12); X(P('Mang Nestor.', 275) + .05, 'm:037', -15)
for i in range(16): X(276.3 + i * .14, ('g:impactMetal_light_00%d', 'g:impactTin_medium_00%d', 'g:impactMetal_medium_00%d')[i % 3] % (i % 5), -12 - (i % 4), cut=.2, fade=.08, pan=(-.3, .3, 0)[i % 3])
X(277.9, 'g:car_horn-1', -17, cut=.3, fade=.1); wh(278.5, '003', -13); halak(P('Humagalpak'), -10); halak(280.2, -13); t = P('Rico.', 281); wh(280.6, '010', -15); bug(t, -7, 'heavy_002'); X(t + .02, 'm:020', -11); X(t + .3, 'g:leaves-3', -15, cut=.4, fade=.2); X(281.9, 'm:087', -15); bug(P('Napaupo') + .35, -10, 'medium_001'); halak(282.3, -15)
t = P('Pero si Mang', 283); X(t - .15, 'm:117', -15, cut=.8, fade=.3); X(284.2, 'g:cloth2', -15); X(284.95, 'g:wind-1', -19, cut=1.4, fade=.6); X(P('Tama ang ginawa') - .02, 'g:impactSoft_medium_001', -14); wh(285.85, '006', -15); X(286.8, 'g:cloth1', -14)
t = P('sampung beses')
for i in range(6): X(t + i * .14, f'm:05{i % 3 + 3}', -15)
X(P('wala,', 288), 'm:046', -16, cut=.6, fade=.2); wh(289.85, '007', -14); X(P('isang beses', 290) - .02, 'm:021', -12); X(P('totoo.', 291) - .05, 'g:ocean_wave-4', -12, al='pk', fade=.8); X(292.0, 'm:023', -15, cut=1.0, fade=.5)
# --- k9: the three U's
wh(292.65, '010', -14); X(293.7, 'g:creak2', -17); t = P('tatlong U.')
for i in range(3): X(t - .02 + i * .19, 'g:impactWood_medium_00%d' % i, -9 - (i % 2), cut=.4, fade=.15, pan=(-.35, 0, .35)[i]); X(t + i * .19, f'm:03{7 + i}', -17)
for w0, sn in (('Uga.', 'g:ground_slam-2'), ('Urong.', 'm:142'), ('Ugong.', 'g:lowFrequency_explosion_000')): t = P(w0, 296); wh(t - .22, '009', -13); X(t - .03, 'g:impactWood_medium_001', -8, cut=.4, fade=.15); X(t + .05, sn, -13, cut=1.2, fade=.5)
lindol(297.35, 300.4, -16); X(297.4, 'g:impactWood_heavy_001', -13, cut=.5, fade=.2); X(297.9, 'g:gasp-2', -14); bug(299.35, -11); X(299.5, 'g:impactMetal_light_002', -15, cut=.5, fade=.2)
wh(301.85, '006', -14); X(P('bumaba', 301) - .05, 'm:116', -14, cut=.9, fade=.3); X(P('bumaba', 301) + .1, 'g:drink-2', -17, cut=.7, fade=.3); X(P('tumaas', 302) - .05, 'm:114', -14, cut=.9, fade=.3); X(P('tumaas', 302) + .1, 'g:ocean_wave-1', -11, al='pk', fade=.7); wh(305.35, '007', -15); X(P('dagundong') - .1, 'g:lowFrequency_explosion_001', -9, cut=2.0, fade=.9); X(306.7, 'g:crow-1', -18, cut=.9, fade=.3)
wh(307.6, '010', -14); X(P('Isa lang sa') + .02, 'm:050', -12); X(P('sapat', 308) - .02, 'm:042', -14); t = P('Huwag maghintay'); wh(t - .1, '003', -13); X(t + .02, 'm:046', -14, cut=.6, fade=.2); X(P('sirena.', 310) - .1, 'g:crickets-1', -15, cut=1.0, fade=.4)
t = P('Huwag mag-video'); X(t - .1, 'm:081', -13); X(t + .55, 'm:046', -14, cut=.6, fade=.2); wh(t + .5, '010', -13); X(312.6, 'g:hiss-1', -15, cut=.6, fade=.2); wh(312.85, '001', -13); takbo(312.95, 315.9, -14); X(P('lumayo', 314), 'm:006', -14, al='pk')
wh(315.95, '009', -15); X(P('huwag munang') - .02, 'g:footstep_grass_001', -11); X(P('bababa', 316) + .02, 'm:088', -14); X(317.15, 'g:cloth2', -13)
for i, c in enumerate((318.0, 318.7, 319.45)): X(c - .04, 'g:ocean_wave-%d' % (3, 4, 1)[i], -15 + 3 * i, al='pk', fade=.6); X(c, f'm:07{2 + i}', -14)
X(319.75, 'g:gasp-1', -13); wh(320.15, '006', -15); X(320.4, 'm:119', -17, cut=.7, fade=.2); X(321.05, 'm:135', -17, cut=.4, fade=.1); X(322.3, 'm:042', -15); X(322.75, 'g:clap-1', -16)
# --- k10: next year
wh(323.25, '005', -12); t = P('pista ulit'); X(t - .05, 'm:181', -12); X(t + .12, 'm:183', -14, pan=.3); X(323.6, 'g:crowd-1', -17, cut=2.0, fade=.5); wh(325.6, '007', -13); X(P('burol!', 327) - .02, 'm:182', -12); X(P('burol!', 327) + .15, 'g:applause-1', -17, cut=1.0, fade=.4)
wh(328.3, '010', -15); X(328.75, 'g:leaves-1', -14, cut=.4, fade=.2); X(329.0, 'g:leaves-2', -15, cut=.4, fade=.2); X(P('Tonio?', 329) + .05, 'g:cloth1', -15); X(329.5, 'm:036', -16)
wh(329.75, '006', -14)
for i in range(8): X(329.98 + i * .21, f'g:squish-{i % 2 + 1}', -14 - (i % 3), cut=.25, fade=.1, pan=(-.35, .3, 0)[i % 3])
tubig(330.6, 4, -17, cut=.6, fade=.3); tubig(331.2, 1, -18, cut=.6, fade=.3); wh(331.55, '003', -13)
for i in range(7): X(331.95 + i * .19, ('g:knifeSlice', 'g:knifeSlice2')[i % 2], -14 - (i % 3), cut=.3, fade=.1, pan=(-.3, .3, 0)[i % 3]); X(332.02 + i * .19, f'g:leaves-{i % 5 + 1}', -16, cut=.3, fade=.12)
steps(331.6, 333.3, -17, .2, .2); wh(333.4, '009', -15)
for q in (334.0, 334.38, 334.74, 335.06): X(q, f'g:breath-{(1, 3)[int(q * 10) % 2]}', -11, cut=.28, fade=.08, sp=1.3)
X(335.72, 'm:020', -12); X(335.75, 'g:gasp-2', -14); t = P('tumingin', 337)
for i in range(4): wh(t - .06 + i * .05, ('009', '010')[i % 2], -15 - i, pan=(-.4, .4, -.2, .2)[i])
X(P('Mang Tonio.', 337) - .05, 'm:117', -15, cut=.8, fade=.3); X(338.04, 'g:impactSoft_medium_002', -11); X(338.25, 'g:crickets-1', -15, cut=.5, fade=.2)
t = P('Hindi ako', 338); X(t - .05, 'm:021', -10); wh(t - .02, '001', -12); X(t + .1, 'm:088', -14); X(P('ako!', 339) - .02, 'm:020', -11); X(339.62, 'g:impactWood_light_002', -15, cut=.25, fade=.1)
X(P('Dahan-dahan silang') - .05, 'g:creak1', -14); X(340.45, 'g:creak3', -14); X(P('lumingon', 340), 'm:138', -20, cut=.75, fade=.06); t = P('Si Bong.', 341); X(t - .03, 'm:022', -10); wh(341.5, '003', -14); X(342.05, 'g:wing_flap-1', -15, cut=.5, fade=.2)
X(P('Nag-iihaw ng') - .1, 'g:frying_sizzle-2', -11, cut=1.9, fade=.5); X(342.9, 'm:009', -16, al='pk'); X(343.12, 'g:frying_sizzle-1', -12, cut=.8, fade=.3); wh(343.8, '007', -15); X(P('mismo…', 344) + .05, 'm:117', -15, cut=.8, fade=.3); X(345.35, 'g:matchstick-3', -12, cut=.9, fade=.3); X(345.55, 'm:114', -17, cut=.9, fade=.15)
t = P('BOOONG!', 346); X(t - .03, 'm:034', -10, cut=1.4, fade=.6); X(t - .03, 'm:022', -6); wh(t - .06, '001', -10); X(t + .05, 'g:hiss-1', -12, cut=1.0, fade=.4); X(t + .1, 'g:scream-1', -19, cut=.8, fade=.3); X(347.44, 'g:gasp-1', -11); X(347.55, 'm:087', -14); wh(347.72, '004', -12); tubig(347.86, 1, -5); tubig(347.90, 4, -8, pan=.2); X(348.24, 'g:squish-2', -8, cut=.3, fade=.1); X(348.27, 'm:099', -12)
# --- beds: (film start, film end, file, start in file, level, fade in, fade out)
M = [(0, 3.98, 'wagon-wheels.ogg', .15, -20.5, .03, .18), (6.02, 11.45, 'royal-troops.ogg', 20.0, -21, .10, .10), (11.45, 17.36, 'royal-troops.ogg', 25.4, -19, .05, .06), (18.2, 22.35, 'musicbox.ogg', 8.0, -20, .5, .4), (22.6, 26.10, 'lost-city.ogg', 5.0, -20.5, .5, .15), (26.30, ku + .80, 'settlers-routine.ogg', 58.0, -19.5, .30, .03), (34.36, 36.95, 'settlers-routine.ogg', 66.0, -20, .05, .10)]
M += [(f0 + .1, 7.18, 'g:campfire-1', .5, -14, .12, .10), (8.45, 9.45, 'g:campfire-1', 3.0, -21, .15, .15), (17.4, 22.35, 'g:campfire-1', 2.0, -25, .3, .3)] + loop(0, 26.2, 'g:wind-1', 6.0, -33)
dagat(7.2, 11.5, -22); dagat(24.9, 58.0, -24); tawag(25.3, -15, -.3); tawag(28.9, -17); X(29.9, 'g:seagull-1', -19, cut=2.5, fade=.8, pan=-.4)

J = 'settlers-routine.ogg'; M += [(36.90, 45.10, J, 75.0, -20.5, .05, .12), (45.0, 49.5, 'musicbox.ogg', 8.0, -22, .3, .2), (49.45, P('Biglang umuga') + .25, J, 58.0, -20.5, .05, .03),
  (70.55, 73.3, 'fearless-sailors.ogg', 17.5, -20.5, .05, .2), (73.2, 77.95, J, 66.0, -19.5, .05, .25), (78.1, 87.95, 'lost-city.ogg', 5.0, -20.5, .6, .4), (87.9, 95.55, 'musicbox.ogg', 24.0, -20.5, .3, .1), (95.5, 100.98, 'fearless-sailors.ogg', 30.0, -19.5, .05, .03),
  (104.6, 107.95, J, 80.0, -23, .2, .4), (107.9, 121.0, 'lost-city.ogg', 18.0, -20.5, .5, .1), (121.95, 134.2, 'royal-troops.ogg', 20.0, -19.5, .04, .15), (134.15, 140.95, 'royal-troops.ogg', 36.0, -20.5, .05, .2), (141.0, 145.1, 'lost-city.ogg', 30.0, -22, .4, .2),
  (145.6, 152.6, 'royal-troops.ogg', 25.4, -19.5, .04, .5), (175.2, 184.9, 'sunrise.ogg', 4.0, -20.5, .8, .3), (185.1, 199.25, 'lost-city.ogg', 44.0, -20.5, .3, .03), (200.2, 210.5, 'lost-city.ogg', 60.0, -20.5, .3, .2), (210.4, 219.6, 'royal-troops.ogg', 40.0, -20.5, .2, .1), (219.8, 235.7, 'settlers-routine.ogg', 95.0, -21.5, .1, .4),
  (235.6, 250.9, 'rainy-day.ogg', 4.0, -21, .6, .4), (250.8, 265.45, 'musicbox.ogg', 8.0, -22.5, .8, .5), (265.5, 268.3, J, 58.0, -19.5, .05, .03), (268.6, 273.7, 'fearless-sailors.ogg', 17.5, -19, .04, .05), (274.75, 283.5, 'wagon-wheels.ogg', .15, -20, .05, .10), (285.0, 292.7, 'sunrise.ogg', 14.0, -21.5, .6, .3),
  (292.65, 323.2, 'wagon-wheels.ogg', 15.962, -21.5, .06, .25), (323.2, 333.45, 'fearless-sailors.ogg', 17.5, -19.5, .10, .25), (333.4, 335.6, J, 66.0, -23, .1, .05), (339.8, 341.55, 'lost-city.ogg', 5.0, -21, .2, .05), (341.55, P('BOOONG!', 346) - .06, 'musicbox.ogg', 30.0, -20.5, .1, .03), (347.4, D, J, 58.0, -20, .05, .25)]
M += [(58.2, 67.6, 'g:wind-4', 3.0, -20, .3, .6)] + loop(60.0, 100.9, 'g:wind-1', 6.0, -34) + [*loop(121.3, 144.2, 'g:campfire-1', 15.0, -24), (144.1, 156.8, 'g:campfire-1', 2.0, -28, .3, .5), (152.5, 160.9, 'g:wind-4', 4.0, -21, 1.6, .3), (160.8, 168.6, 'g:rain-1', 6.0, -19, .3, 1.6), *loop(168.4, 183.6, 'g:wind-1', 6.0, -30)]
M += loop(185.1, 205.4, 'g:bubbles-4', 5.0, -30) + loop(210.5, 235.6, 'g:wind-1', 6.0, -34) + loop(235.6, 265.5, 'g:crickets-2', 15.0, -33) + [(243.4, 247.2, 'g:campfire-1', 1.0, -21, .2, .5), (274.8, 278.5, 'g:generator-1', 1.0, -24, .2, .3), *loop(283.8, 292.6, 'g:wind-1', 6.0, -31), (305.4, 307.7, 'g:wind-4', 4.0, -21, .4, .4), (341.55, 346.4, 'g:campfire-1', .5, -23, .1, .05)]
dagat(70.7, 78.0, -25); dagat(87.9, 104.0, -26); dagat(156.9, 159.4, -30); dagat(175.0, 183.0, -29); dagat(205.6, 210.4, -20); dagat(259.8, 265.4, -25); dagat(292.7, 323.0, -31); dagat(325.6, 329.5, -27); tawag(76.4, -19); tawag(98.3, -19, -.3); tawag(206.0, -18, .3); tawag(293.4, -19); tawag(326.2, -17, -.3)
