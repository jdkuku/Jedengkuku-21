# sound cues of this film, run by ../bote/mix.py: s(time, sound, level dB, align, speed, cut, pan, fade); w(word, from) = when that word starts
X = lambda *a, **k: s(*a, **k) if 0 <= a[0] < D - .1 else None
def giggle(t, g=-14, p=.2): X(t, 'g:laugh-1', g, cut=1.4, fade=.4, pan=p); X(t + .35, 'g:laugh-2', g - 1, cut=1.6, fade=.5, pan=-p)
def steps(a, b, g=-19, d=.48, p=0):
    for i in range(max(1, int((b - a) / d))): X(a + i * d, f'g:footstep_concrete_00{i % 5}', g - (i % 2), cut=.3, fade=.08, pan=p)
def window(t, g=-15, p=0, up=0):  # an electric window: a small motor that runs, a rubber stop
    X(t, 'g:spaceEngineSmall_002', g - 3, cut=.42, fade=.10, pan=p, sp=1.45 if up else 1.25); X(t + .02, 'g:switch_002', g + 1, cut=.12, fade=.04, pan=p); X(t + .42, 'g:impactSoft_medium_001', g + 1, cut=.2, fade=.08, pan=p)
def puff(t, g=-10, p=0, c=1.2): X(t, 'g:whoosh-4', g, cut=c, fade=c * .4, pan=p); X(t + .02, 'g:hiss-1', g - 3, cut=c, fade=c * .5, pan=p); X(t + .04, 'g:thrusterFire_001', g - 9, cut=c * .7, fade=c * .4, pan=p, sp=.8)
# --- 0 s: he pushes the button, the roof pops up and slides, the heat bursts out
su = w('sunroof'); bi = w('bintana'); ko = w('kotse')
X(.10, 'g:breath-1', -15, cut=.5, fade=.2); X(.34, 'm:005', -15, al='pk'); X(su - .16, 'g:switch_001', -9, cut=.15, fade=.05); X(su, 'g:impactMetal_light_002', -13, cut=.2, fade=.08); X(su, 'm:021', -11); X(su + .04, 'g:spaceEngineSmall_001', -15, cut=.45, fade=.15, sp=1.2); puff(su + .02, -7, c=1.5)
X(1.55, 'm:006', -15, al='pk')
for i, p in enumerate((.25, .3, -.3, -.35)): X(bi + i * .1, 'g:spaceEngineSmall_002', -17 - i, cut=.45, fade=.12, pan=p, sp=1.25 + .04 * i); X(bi + i * .1 + .42, 'g:impactSoft_medium_001', -15 - i, cut=.2, fade=.08, pan=p)
puff(bi + .08, -11, .2, 1.0); X(bi + .45, 'g:cloth1', -16); X(ko - .02, 'g:glass_002', -17, cut=.2, fade=.08); X(ko + .30, 'm:144', -15)
# --- the street melts
X(3.08, 'm:003', -13, al='pk'); X(w('oven') - .02, 'g:frying_sizzle-2', -22, cut=.8, fade=.3); ini = w('init', 4.2)
X(4.40, 'm:002', -15, al='pk'); X(ini - .20, 'g:pop-2', -13, cut=.2, fade=.08); X(ini + .02, 'g:impactSoft_medium_002', -9); X(ini + .03, 'g:frying_sizzle-1', -10, cut=1.25, fade=.25); X(ini + .40, 'g:laugh-2', -18, cut=.8, fade=.3, pan=-.4)
X(5.76, 'm:005', -14, al='pk'); X(5.95, 'g:cloth2', -16, pan=.3); X(6.5, 'g:cloth1', -17, pan=.3); steps(5.9, 7.5, p=-.2); X(6.7, 'g:breath-1', -17, cut=.5, fade=.2, pan=.3)
# --- Nilo laughs
ti = w('tinawanan'); ni = w('nilo', 8.6); X(7.58, 'm:003', -14, al='pk'); giggle(ti - .05, -15, -.2); X(ni - .55, 'm:007', -17, al='pk'); X(9.40, 'm:001', -14, al='pk'); giggle(9.5, -13, 0)
for i in range(4): X(9.60 + i * .242, 'g:impactSoft_heavy_00%d' % (i % 5), -13, cut=.2, fade=.08)
sa = w('sasakyan', 9.9); ka = w('katabing'); X(ka + .55, 'm:094', -17, cut=.42, fade=.08, pan=.1); X(ka + 1.0, 'g:impactSoft_heavy_001', -11); X(sa - .22, 'm:093', -17, cut=.45, fade=.1, pan=-.4); X(sa + .24, 'g:impactMetal_heavy_002', -9, cut=.6, fade=.3, pan=-.4); X(sa + .25, 'g:impactSoft_heavy_002', -8, pan=-.4); X(sa + .34, 'g:bicycle_bell-1', -20, cut=.6, fade=.3, pan=-.4)
# --- "Hoy, Paolo!"
ho = w('hoy'); X(11.28, 'm:002', -15, al='pk'); window(11.34, -12); X(ho - .10, 'g:cloth1', -14); X(ho - .02, 'g:impactSoft_medium_003', -13); X(w('paolo', 11.9) - .06, 'm:001', -17, al='pk'); X(w('bakit', 12.5), 'g:cloth2', -17); X(w('binubuksan') - .2, 'm:002', -16, al='pk'); giggle(w('binubuksan') + .35, -18, 0)
ai = w('aircon', 15); X(14.26, 'm:004', -14, al='pk'); X(ai - .10, 'g:whoosh-2', -14, cut=.8, fade=.4, pan=-.1); X(ai + .1, 'm:145', -19)
# --- "Hintayin mo lang"
hi = w('hintayin'); la = w('lang', 16.5); X(15.88, 'm:003', -14, al='pk'); X(hi - .08, 'g:cloth1', -15); X(la - .12, 'g:cloth2', -16); X(la + .04, 'g:glass_002', -15, cut=.2, fade=.08); X(la + .38, 'm:143', -13); X(w('mas', 17), 'm:006', -18, al='pk'); X(w('kaysa'), 'm:001', -16, al='pk')
na = w('nakasara'); X(18.96, 'm:004', -13, al='pk'); window(na - .02, -11, 0, 1); X(na + .42, 'g:impactMetal_light_001', -14, cut=.2, fade=.08); X(na + .5, 'g:campfire-2', -19, cut=1.0, fade=.4); X(na + .55, 'm:138', -22, cut=.9, fade=.2)
# --- the light turns green, off they go
gr = 20.98; X(20.62, 'm:003', -15, al='pk'); X(gr, 'g:switch_003', -10, cut=.15, fade=.05); X(gr + .02, 'm:135', -20, cut=.3, fade=.1); X(gr + .12, 'g:whoosh-2', -14, cut=.5, fade=.2)
X(21.36, 'g:car_start-1', -14, cut=1.0, fade=.4); X(21.6, 'g:spaceEngineLow_002', -20, cut=1.6, fade=.6, sp=1.3); X(22.10, 'm:004', -13, al='pk')
hn = w('hinayaan'); X(hn - .1, 'g:wind-2', -16, cut=1.5, fade=.6); X(hn, 'g:cloth1', -17); puff(w('nakabukas', 23.5) - .1, -14, .3, 1.0)
ka = w('kalahating'); mi = w('minuto'); b2 = w('bintana', 25.5); X(24.40, 'm:002', -15, al='pk'); X(ka - .1, 'g:pop-3', -11, cut=.2, fade=.08); X(ka - .08, 'g:impactMetal_light_003', -14, cut=.2, fade=.08)
for i in range(10): X(ka + .08 + i * (b2 - ka) / 10, 'g:click_001' if i % 2 else 'g:click_002', -15 + .4 * i, cut=.08, fade=.03)
X(b2 + .16, 'g:bell-2', -10, cut=.8, fade=.4)
i2 = w('isinara', 27); X(26.56, 'm:005', -15, al='pk')
for i, p in enumerate((.3, .25, -.3, -.3)): window(i2 - .18 + i * .07, -15 - i, p, 1)
X(i2 + .48, 'g:impactMetal_heavy_003', -13, cut=.3, fade=.12); X(i2 + .49, 'g:doorClose_002', -9)
pa = w('pinaandar'); ac = w('aircon', 28.5); X(27.96, 'm:003', -15, al='pk'); X(pa + .13, 'g:switch_001', -6, cut=.15, fade=.05); X(pa + .16, 'm:136', -18, cut=.25, fade=.08); X(pa + .2, 'g:hiss-2', -14, cut=1.3, fade=.6); X(pa + .2, 'g:wind-1', -20, cut=1.4, fade=.6); X(ac, 'm:143', -15)
# --- the secret
si = w('sikreto', 29.5); X(29.68, 'm:002', -16, al='pk'); X(si - .1, 'g:cloth2', -16); X(si + .1, 'g:breath-1', -17, cut=.4, fade=.2); X(30.78, 'm:138', -17, al='pk', cut=.9)
he = w('heat', 30.5); pu = w('purge')
for i in range(4): X(he - .06 + i * .05, f'g:pop-{i + 1}', -14, cut=.12, fade=.05)
X(he, 'm:021', -7); X(he + .02, 'g:impactSoft_heavy_001', -8); X(pu - .02, 'm:022', -4); X(pu, 'g:ground_slam-2', -8, cut=.8, fade=.4); puff(he, -8, 0, 1.6); X(pu + .02, 'g:impactMetal_heavy_002', -12, cut=.5, fade=.25)
# --- why: the sun, the hot air rises and is trapped
da = w('dahil'); ar = w('araw', 33); ku = w('nakulong'); um = w('umaakyat'); n2 = w('init', 35.5); lo = w('loob', 36.8)
X(31.95, 'm:004', -15, al='pk'); X(da + .1, 'm:145', -15); X(w('nakabilad'), 'g:campfire-2', -21, cut=1.6, fade=.5); X(ar - .1, 'm:006', -16, al='pk'); X(33.65, 'm:002', -14, al='pk'); X(ku, 'g:doorClose_3', -13, cut=.3, fade=.1)
X(um - .1, 'm:139', -17, cut=1.9, fade=.3)
for i in range(9): X(um + i * .17, 'g:pop-4', -20, cut=.1, fade=.04, sp=1.0 + .06 * i)
X(n2, 'g:hiss-3', -17, cut=1.0, fade=.4); X(n2 + .1, 'g:campfire-3', -19, cut=2.0, fade=.6); X(w('hangin', 36), 'm:087', -19); X(lo, 'g:impactSoft_heavy_003', -14)
# --- shut at once: the cooler loses
i3 = w('isinara', 38.2); hr = w('hirap'); a2 = w('aircon', 40); hu = w('malahurnong'); X(37.90, 'm:003', -15, al='pk'); window(i3 - .06, -11, 0, 1); X(i3 + .36, 'g:doorClose_001', -9); X(i3 + .56, 'g:switch_001', -10, cut=.15, fade=.05); X(39.5, 'm:001', -15, al='pk')
X(39.6, 'g:spaceEngineSmall_003', -18, cut=1.6, fade=.3, sp=.9); X(hr, 'g:hiss-4', -15, cut=.5, fade=.2); X(a2 + .1, 'm:091', -19, cut=.6, fade=.2, sp=.8); X(a2 + .75, 'm:088', -17); X(41.22, 'm:004', -14, al='pk'); X(hu, 'g:thrusterFire_002', -15, cut=1.3, fade=.6, sp=.8); X(hu + .02, 'g:frying_sizzle-3', -15, cut=1.3, fade=.5); X(w('loob', 41.8), 'g:bell-3', -14, cut=.6, fade=.3)
# --- the wind of driving throws it out
lb = w('pinalabas', 43); h2 = w('hangin', 44.7); by = w('biyahe'); X(42.58, 'm:006', -13, al='pk'); X(42.7, 'g:spaceEngineLow_002', -21, cut=3.0, fade=.8, sp=1.3); puff(lb - .1, -9, -.1, 1.6); X(w('gamit', 44), 'g:wind-2', -13, cut=1.9, fade=.7); puff(h2, -12, .2, 1.3); X(by - .1, 'm:007', -16, al='pk')
ma = w('mabilis', 46); te = w('temperatura'); X(45.86, 'm:002', -15, al='pk'); X(45.9, 'g:pop-3', -13, cut=.2, fade=.08); X(ma, 'm:092', -15, cut=1.2, fade=.3); X(te + .34, 'g:glass_002', -12, cut=.25, fade=.1); X(te + .36, 'm:144', -14)
ti = w('tipid'); ga = w('gasolina'); X(48.30, 'm:003', -16, al='pk'); X(ti - .1, 'g:pop-2', -12, cut=.2, fade=.08); X(ga - .1, 'g:impactMetal_light_001', -14, cut=.2, fade=.08); X(ga, 'g:bell-1', -14, cut=.8, fade=.4); X(ga + .1, 'm:143', -15)
# --- "Teka..."
tk = w('teka'); pw = w('pawisan'); ak = w('ako', 53.5); X(50.28, 'm:005', -14, al='pk'); X(tk - .12, 'g:cloth1', -15); X(tk, 'g:impactSoft_medium_003', -14); X(w('presko', 51.5) - .05, 'm:001', -17, al='pk'); X(52.95, 'm:002', -14, al='pk'); X(pw, 'm:021', -12); X(pw + .04, 'g:cloth2', -13); X(pw + .5, 'g:cloth1', -13)
for i in range(8): X(53.05 + i * .15, 'g:pop-5', -21, cut=.07, fade=.03, sp=1.3 + .1 * (i % 3), pan=-.1)
X(ak + .1, 'm:089', -18)
pi = w('pinalabas', 54.3); n3 = w('init', 55.3); nl = w('nilabanan'); a4 = w('aircon', 57); X(54.24, 'm:003', -15, al='pk'); X(pi - .1, 'g:ice-1', -15, cut=.4, fade=.2); X(pi + .15, 'g:whoosh-3', -14, cut=.8, fade=.4); X(n3, 'g:hiss-1', -18, cut=.6, fade=.3); X(56.10, 'm:001', -16, al='pk'); X(w('hindi', 56), 'g:cloth2', -17)
for i in range(3): X(nl + .02 + i * .15, 'm:00%d' % (i % 3 + 1), -15, al='pk'); X(nl + .04 + i * .15, 'g:impactSoft_medium_00%d' % i, -13, cut=.15, fade=.05)
X(a4 + .36, 'g:glass_002', -15, cut=.2, fade=.08); X(a4 + .72, 'g:drink-2', -15, cut=.7, fade=.2); X(a4 + .75, 'g:ice-2', -17, cut=.4, fade=.2)
# --- the other lane: full power
kb = w('kabilang'); td = w('todomax'); n5 = w('nilo', 61.3); tg = w('tagaktak'); X(kb + .25, 'm:004', -12, al='pk'); X(kb + .1, 'g:sipol' if 0 else 'm:145', -20); X(59.93, 'm:002', -15, al='pk')
for i in range(6): X(td - .03 + i * .16, 'g:switch_00%d' % (i % 5 + 1), -10, cut=.12, fade=.04); X(td + i * .16, 'm:135', -22 + i, cut=.12, fade=.05, sp=.9 + .08 * i)
X(td + .1, 'g:spaceEngineLarge_001', -19, cut=2.3, fade=.5, sp=1.3); X(td + .2, 'g:wind-4', -13, cut=2.3, fade=.6); X(61.03, 'm:003', -13, al='pk'); X(n5, 'g:cloth1', -13); X(n5 + .3, 'g:cloth2', -14); X(62.28, 'm:005', -15, al='pk')
for i in range(14): X(tg - .1 + i * .12, 'g:pop-5', -20 - (i % 3), cut=.07, fade=.03, sp=1.2 + .13 * (i % 4), pan=(-1) ** i * .15)
X(tg, 'g:pour-1', -20, cut=1.4, fade=.6); X(w('pawis', 63), 'm:090', -19)
# --- chill
ch = w('chill'); po = w('paolo', 66); X(64.10, 'm:006', -15, al='pk'); X(ch - .1, 'g:glass_002', -14, cut=.2, fade=.08); X(ch, 'm:143', -14); X(64.3, 'g:hiss-2', -21, cut=1.8, fade=.8); X(ch + .4, 'g:drink-3', -17, cut=.6, fade=.2); X(65.63, 'm:002', -16, al='pk'); X(po, 'm:144', -13); X(po + .05, 'g:ice-3', -17, cut=.4, fade=.2)
# --- the next hot noon: roof after roof
ky = w('kaya'); tr = w('tirik'); X(67.03, 'm:004', -14, al='pk'); X(ky + .1, 'm:145', -15); X(tr + .1, 'm:006', -14, al='pk'); X(w('araw', 68.4) + .1, 'g:frying_sizzle-2', -20, cut=.8, fade=.3); X(69.23, 'm:005', -14, al='pk')
for t0, p in ((69.22, .1), (69.50, -.3), (69.80, .2), (70.05, -.1), (70.28, .35)): puff(t0, -9, p, 1.0); X(t0, 'm:021', -14); X(t0 + .02, 'g:impactMetal_light_002', -15, cut=.2, fade=.08, pan=p)
X(70.84, 'g:doorClose_000', -15, cut=.3, fade=.1); X(71.05, 'm:006', -16, al='pk')
# --- the dog who rides along, and the other small things of the story
def bark(t, g=-14, p=0, n=1, sp=1.25):
    for i in range(n): X(t + i * .24, f'g:dog-{i % 5 + 1}', g + 5 - i, cut=.3, fade=.08, pan=p, sp=sp + .05 * (i % 2))
def pant(t, n=5, g=-24, p=0):
    for i in range(n): X(t + i * .17, 'g:breath-%d' % (i % 3 + 1), g + 4 - (i % 2), cut=.12, fade=.05, pan=p, sp=1.9)
bark(9.72, -17, -.15, 2); pant(10.3, 4, -25, -.15); pant(23.0, 5, -26, .1)
ak2 = w('umaakyat'); X(ak2 + .12, 'g:pop-1', -13, cut=.2, fade=.08); X(ak2 + .14, 'm:144', -20); X(ak2 + .42, 'g:pop-3', -14, cut=.2, fade=.08); pant(35.4, 6, -24, .25)
X(41.40, 'g:dishes-2', -19, cut=.4, fade=.15, pan=-.2); X(hu - .05, 'g:cooking-2', -19, cut=1.2, fade=.4, pan=-.2)
for i in range(4): X(hu + .10 + i * .16, f'g:pop-{i + 1}', -19, cut=.12, fade=.05, sp=.85 + .06 * i, pan=-.2)
X(ti + .28, 'g:pop-2', -13, cut=.2, fade=.08, sp=.85, pan=.15)
for i in range(4): X(ga + .10 + i * .24, 'm:135', -21, cut=.12, fade=.04, sp=1.25, pan=.15)
bark(53.5, -23, .2, 1, 1.1)
for i in range(4): X(61.05 + i * .28, 'g:paper-%d' % (i + 1), -17, cut=.35, fade=.12, pan=(-.2, .2)[i % 2])
window(62.95, -16, .25); bark(63.22, -15, .25, 1); X(63.48, 'g:spring-2', -15, cut=.4, fade=.15, pan=.2); X(63.52, 'g:whoosh-5', -6, cut=.65, fade=.25, pan=.1); bark(63.66, -11, 0, 2)
X(64.40, 'g:impactSoft_heavy_001', -8, cut=.25, fade=.1, pan=.2); X(64.42, 'g:cloth1', -16, pan=.2); X(ch + .02, 'g:pop-3', -15, cut=.2, fade=.08, pan=.2); X(ch + .06, 'm:144', -19, pan=.2)
bark(66.7, -17, -.2, 1); pant(68.2, 4, -26, -.1); bark(69.0, -18, -.1, 1)
# --- music, the street
M = [(0, D, 'tailwind.ogg', 65.9, -20.5, .03, .05), *[(max(0, i * 9 - .5), min(D, (i + 1) * 9 + .5), 'g:traffic-3', .1, -33, .5 if i else .2, .5 if (i + 1) * 9 < D else .1) for i in range(9) if i * 9 < D]]
