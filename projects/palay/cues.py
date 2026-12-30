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
# --- beds: (film start, film end, file, start in file, level, fade in, fade out)
M = [(0, 3.98, 'wagon-wheels.ogg', .15, -20.5, .03, .18), (6.02, 11.45, 'royal-troops.ogg', 20.0, -21, .10, .10), (11.45, 17.36, 'royal-troops.ogg', 25.4, -19, .05, .06), (18.2, 22.35, 'musicbox.ogg', 8.0, -20, .5, .4), (22.6, 26.10, 'lost-city.ogg', 5.0, -20.5, .5, .15), (26.30, ku + .80, 'settlers-routine.ogg', 58.0, -19.5, .30, .03), (34.36, D, 'settlers-routine.ogg', 66.0, -20, .05, .5)]
M += [(f0 + .1, 7.18, 'g:campfire-1', .5, -14, .12, .10), (8.45, 9.45, 'g:campfire-1', 3.0, -21, .15, .15), (17.4, 22.35, 'g:campfire-1', 2.0, -25, .3, .3)] + loop(0, 26.2, 'g:wind-1', 6.0, -33)
dagat(7.2, 11.5, -22); dagat(24.9, D, -23); tawag(25.3, -15, -.3); tawag(28.9, -17); X(29.9, 'g:seagull-1', -19, cut=2.5, fade=.8, pan=-.4)
