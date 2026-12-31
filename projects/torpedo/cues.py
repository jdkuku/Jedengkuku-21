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
# --- 1945 in toy blocks, the toy train comes in
X(12.38, 'm:002', -13, al='pk'); X(12.52, 'g:steam_whistle-2', -19, cut=.34, fade=.12, sp=1.7, pan=-.3); chug(12.5, 13.5, -25, .13, -.3, .1)
for i, (t0, p) in enumerate(((12.86, -.25), (13.40, -.08), (13.84, .08), (14.92, .25))): X(t0, 'g:impactWood_medium_00%d' % i, -7, cut=.25, fade=.1, pan=p); X(t0 + .02, 'g:impactWood_light_00%d' % i, -11, pan=p)
X(15.02, 'm:143', -14)
# --- the toy rail blows up; he pushes the handle
pas = w('pasabugin') + .14; X(15.68, 'm:003', -14, al='pk'); X(15.98, 'g:impactWood_light_003', -15); X(16.20, 'g:cloth1', -17); X(pas - .06, 'g:switch_001', -10, cut=.12, fade=.04)
X(pas, 'g:firework-2', -8, cut=.5, fade=.3); X(pas, 'm:021', -7); X(pas + .02, 'g:explosionCrunch_001', -11, cut=.6, fade=.3); X(pas + .12, 'g:gasp-1', -17, cut=.5, fade=.2, pan=.3)
for i in range(6): X(pas + .22 + .09 * i, 'g:impactWood_light_00%d' % (i % 5), -20, cut=.1, fade=.04, sp=1.3 + .08 * i, pan=-.3 + .12 * i)
# --- left behind on the beach
X(17.66, 'm:005', -14, al='pk'); X(17.95, 'g:swim-1', -21, cut=1.4, fade=.6, pan=.3); X(18.30, 'g:creak2', -19, cut=.5, fade=.2, pan=-.2); X(w('maiiwan'), 'm:117', -20, cut=.5, fade=.2); X(19.0, 'g:owl-1', -22, cut=.9, fade=.3, pan=-.4)
# --- nobody will do it: all step back but one
hi = w('hindi', 19) + .22; X(19.68, 'm:002', -14, al='pk')
for i in range(6): X(hi + .02 + .05 * i, 'g:footstep_concrete_00%d' % (i % 5), -12, cut=.3, fade=.08, pan=-.35 + .14 * i)
X(hi + .30, 'g:impactMetal_heavy_000', -15, cut=.4, fade=.2); X(hi + .62, 'm:117', -15, cut=.5, fade=.15); X(20.95, 'g:breath-1', -19, cut=.4, fade=.2)
# --- what if the train pushes it?
tr = w('tren', 22); pu = w('pumindot', 22); X(21.38, 'm:003', -15, al='pk'); X(tr - .30, 'm:009', -15); X(tr - .26, 'g:cloth1', -16); X(tr + .02, 'g:steam_whistle-2', -18, cut=.32, fade=.12, sp=1.7, pan=.1); X(pu + .26, 'g:switch_002', -9, cut=.15, fade=.05); X(pu + .30, 'g:impactWood_light_002', -9); X(pu + .36, 'm:143', -11)
X(23.32, 'm:001', -14, al='pk'); X(23.42, 'm:096', -17, cut=.5, fade=.2)
# --- the walnut under the toy rail
wn = w('walnut', 25); X(24.18, 'm:004', -14, al='pk')
for i in range(9): X(24.28 + i * .13, 'g:click_00%d' % (1 + i % 3), -21, cut=.06, fade=.02, sp=.8, pan=-.3 + .04 * i)
X(wn - .34, 'g:creak1', -14, cut=.32, fade=.08, sp=1.3); X(wn + .01, 'g:wood_chop-2', -7, cut=.3, fade=.12); X(wn + .02, 'g:impactWood_heavy_001', -9, cut=.3, fade=.12); X(wn + .03, 'm:049', -13)
for i in range(6): X(wn + .20 + .08 * i, 'g:impactWood_light_00%d' % (i % 5), -21, cut=.08, fade=.03, sp=1.5 + .06 * i, pan=-.3 + .12 * i)
X(wn + .55, 'm:144', -16)
# --- midnight, eight men row
def strokes(a, b, hz, u0=0, g=-15, p=0, k=1.0):  # the blade goes in at the start of every stroke, runs off at the end of it
    c = int(a * hz + u0) + 1
    while (c - u0) / hz < b:
        t0 = (c - u0) / hz; X(t0, 'g:splash-%d' % (2 + c % 4), g, cut=.36 * k, fade=.2 * k, sp=1.15 + .07 * (c % 3), pan=p); X(t0 + .10 / hz, 'g:creak%d' % (1 + c % 3), g - 7, cut=.3 * k, fade=.12, sp=1.1, pan=-p); X(t0 + .52 / hz, 'g:swim-1', g - 6, cut=.3 * k, fade=.2 * k, sp=1.2, pan=p); c += 1
X(26.28, 'm:007', -13, al='pk'); X(26.5, 'g:owl-2', -21, cut=1.0, fade=.4, pan=.4); strokes(26.3, 28.15, .9, 0, -14, .15); strokes(26.3, 28.15, .9, .5, -19, -.35)
la = w('lata'); at_ = w('atsara'); X(28.16, 'm:004', -14, al='pk'); strokes(28.2, 31.2, .95, .15, -17, -.2); X(w('bombang') + .05, 'm:020', -13); X(la - .02, 'g:metalPot1', -13, cut=.4, fade=.2); X(at_, 'g:metalPot2', -17, cut=.35, fade=.2); X(at_ + .12, 'm:095', -19, cut=.5, fade=.2)
# --- up the tower
X(31.24, 'm:006', -14, al='pk')
for i in range(7): X(31.36 + i * .27, 'g:footstep_wood_00%d' % (i % 5), -12 - (i % 2), cut=.25, fade=.1, pan=.12 if i % 2 else -.12)
X(31.95, 'g:creak2', -18, cut=.4, fade=.15); X(32.75, 'g:creak3', -18, cut=.4, fade=.15)
ka = w('kalaban'); X(33.24, 'm:002', -14, al='pk'); X(33.52, 'm:050', -12); X(33.60, 'g:snore-1', -18, cut=.9, fade=.3, pan=-.3); X(ka - .06, 'g:gasp-2', -11, cut=.6, fade=.2, pan=.25); X(ka, 'm:021', -10)
# --- the guard sleeps
X(34.92, 'm:005', -16, al='pk'); X(35.05, 'g:snore-2', -14, cut=1.15, fade=.3, pan=-.15); X(w('suwerte') + .30, 'g:breath-2', -17, cut=.5, fade=.2, pan=.2)
for i in range(2): X(36.02 + i * .44, 'g:footstep_wood_00%d' % (i + 1), -17, cut=.2, fade=.08, pan=.2); X(36.05 + i * .44, 'g:creak%d' % (1 + i), -20, cut=.3, fade=.12, pan=.2)
X(36.30, 'g:snore-3', -16, cut=.6, fade=.12, pan=-.15); X(36.95, 'g:pop-1', -5, cut=.2, fade=.08, pan=-.1); X(36.98, 'g:gasp-3', -14, cut=.35, fade=.12, pan=.25)
# --- they dig; the ground shakes
yu = w('yumanig'); X(37.30, 'm:003', -13, al='pk')
for c in range(39, 42):
    for i in (0, 1):
        t1 = (c + (.98 if i else .46)) / 1.05
        if 37.35 < t1 - .22 and t1 < yu: X(t1 - .20, 'g:dig-1', -10, cut=.35, fade=.12, sp=1.05 + .1 * i, pan=.25 if i else -.25); X(t1 + .28, 'g:impactSoft_medium_00%d' % (i + 1), -18, cut=.2, fade=.08)
X(yu - .02, 'm:021', -8); X(yu + .02, 'g:ground_slam-3', -12, cut=1.2, fade=.6)
for i in range(9): X(yu + .08 + i * .12, 'm:07%d' % (2 + i % 4), -20, cut=.05, fade=.02, sp=.8 + .03 * i, pan=-.3 + .07 * i)
X(w('biglang') + .52, 'g:metalPot3', -19, cut=.3, fade=.15); X(w('lupa') + .02, 'g:steam_whistle-1', -21, cut=.8, fade=.3, sp=.92, pan=-.45)
# --- flat in the grass, the train goes by
du = w('dumapa'); X(40.36, 'm:001', -13, al='pk')
for i, t0 in enumerate((40.88, 40.92, 40.98, 41.04)): X(t0, 'g:impactSoft_heavy_00%d' % i, -9 - i, cut=.3, fade=.12, pan=(-.2, 0, .25, .35)[i]); X(t0 + .02, 'g:leaves-%d' % (i + 1), -14, cut=.5, fade=.25, pan=(-.2, 0, .25, .35)[i])
X(41.62, 'g:steam_whistle-1', -14, cut=1.0, fade=.4, pan=-.3); chug(41.2, 44.15, -13, .115, -.4, .4); X(41.75, 'g:thrusterFire_004', -12, cut=2.4, fade=.9, sp=.7); X(42.05, 'g:wind-2', -15, cut=2.0, fade=.8)
for i in range(10): X(42.30 + i * .19, 'g:impactMetal_medium_00%d' % (i % 5), -15, cut=.14, fade=.06, pan=-.2 + .05 * i); X(42.36 + i * .19, 'g:impactMetal_heavy_00%d' % (i % 5), -18, cut=.14, fade=.06, pan=-.2 + .05 * i)
# --- the switch goes under the rail
ik = w('ikinabit'); X(44.14, 'm:007', -15, al='pk'); X(ik - .05, 'g:cloth1', -16); X(ik + .35, 'g:metalClick', -16); X(45.75, 'g:impactMetal_light_001', -15, cut=.2, fade=.08); X(w('maliit') + .1, 'm:145', -20); X(46.55, 'g:cloth2', -17)
X(w('ilalim') + .42, 'g:switch_003', -7, cut=.15, fade=.05); X(w('ilalim') + .44, 'g:impactWood_light_001', -11); X(w('ilalim') + .58, 'm:143', -14); X(47.75, 'g:dig-1', -19, cut=.3, fade=.1)
# --- the weight of the train bends the rail
bu = w('bumabaluktot'); X(48.16, 'm:002', -14, al='pk'); X(48.30, 'g:thrusterFire_004', -16, cut=2.8, fade=.8, sp=.6); chug(48.3, 51.2, -22, .30, .1)
for i, t0 in enumerate((48.40, 49.05, 49.75, 50.05)): X(t0, 'g:impactMetal_heavy_00%d' % i, -11, cut=.35, fade=.15); X(t0 + .03, 'g:impactSoft_heavy_00%d' % i, -11, cut=.25, fade=.1)
X(bu - .02, 'g:creak1', -9, cut=.55, fade=.15, sp=.62); X(bu + .02, 'm:117', -15, cut=.7, fade=.2); X(50.10, 'g:creak3', -11, cut=.35, fade=.1, sp=.7); X(50.42, 'g:switch_001', -4, cut=.15, fade=.05); X(50.44, 'm:136', -17, cut=.25, fade=.1)
# --- like the walnut
na = w('nababasag'); X(51.26, 'm:003', -14, al='pk'); X(w('walnut', 51) + .02, 'm:050', -15); X(51.86, 'g:creak2', -11, cut=.38, fade=.08, sp=.85); X(na - .01, 'g:wood_chop-4', -5, cut=.35, fade=.15); X(na, 'g:impactWood_heavy_003', -7, cut=.35, fade=.15); X(na + .02, 'm:021', -11)
for i in range(7): X(na + .18 + .07 * i, 'g:impactWood_light_00%d' % (i % 5), -20, cut=.08, fade=.03, sp=1.5 + .05 * i, pan=-.35 + .12 * i)
X(na + .10, 'm:088', -19, cut=.4, fade=.15, pan=.3); X(na + .34, 'g:cloth2', -15, pan=.2); X(na + .72, 'm:036', -17, cut=.6, fade=.3)
# --- half way back; the whistle
ma = w('marinig'); X(53.16, 'm:006', -14, al='pk'); strokes(53.2, ma + .06, .8, 0, -15, -.1); strokes(53.2, ma + .06, .8, .3, -19, .3)
X(ma, 'g:steam_whistle-1', -8, cut=1.5, fade=.6, sp=.95, pan=.3); X(ma + .10, 'g:gasp-1', -14, cut=.5, fade=.2, pan=-.2); X(ma + .16, 'g:gasp-3', -17, cut=.5, fade=.2, pan=.2); X(ma + .22, 'm:002', -17, al='pk'); chug(55.3, 56.7, -23, .2, .4, .3); X(56.15, 'g:steam_whistle-2', -19, cut=.6, fade=.25, sp=.9, pan=.35)
# --- row for your lives
to = w('todo'); X(56.62, 'm:004', -12, al='pk'); strokes(56.7, 58.52, 2.0, 0, -10, -.15, .7); strokes(56.7, 58.52, 2.1, .7, -14, .3, .7); X(to - .02, 'g:splash-1', -8, cut=.7, fade=.3); chug(56.7, 58.55, -22, .16, .4, .3)
# --- the rail bends, the button goes in, and there it goes
X(58.53, 'm:002', -13, al='pk'); X(58.56, 'g:thrusterFire_004', -13, cut=.9, fade=.2, sp=.6); X(58.72, 'g:impactMetal_heavy_001', -10, cut=.3, fade=.12); X(58.86, 'g:creak1', -8, cut=.36, fade=.06, sp=.62); X(59.24, 'g:switch_001', -3, cut=.12, fade=.04); X(59.26, 'm:135', -14, cut=.16, fade=.05)
X(59.43, 'm:034', -9, cut=.68, fade=.25); X(59.43, 'g:lowFrequency_explosion_001', -7, cut=.68, fade=.25); X(59.44, 'g:explosionCrunch_003', -12, cut=.6, fade=.3); X(59.52, 'g:laugh-1', -19, cut=.45, fade=.2, pan=-.3)
# --- music: the crew's march; a quieter tune for the raid, silent when the bubble bursts and when the ground shakes; the march again for the escape. The hum of the boat, the sea, the night
_a = [(0, 26.30, 'fearless-sailors.ogg', 17.5, -20, .03, .35), (26.20, 36.93, 'lost-city.ogg', 8, -20, .3, .03), (37.34, 39.16, 'lost-city.ogg', 19.1, -20, .05, .05), (44.10, 54.86, 'lost-city.ogg', 26, -20, .4, .05), (56.60, D, 'fearless-sailors.ogg', 17.5, -18, .04, .03),
  (0, 2.12, 'g:spaceEngineLow_000', 0, -31, .05, .06), (2.12, 7.46, 'g:ocean_wave-2', .3, -27, .05, .10), (7.46, 12.45, 'g:spaceEngineLow_000', 0, -31, .08, .05), (12.38, 17.70, 'g:spaceEngineLow_000', 0, -32, .05, .05), (19.70, 26.24, 'g:spaceEngineLow_000', 0, -32, .05, .05),
  (17.66, 19.72, 'g:ocean_wave-1', .2, -24, .06, .08), (26.24, 31.28, 'g:ocean_wave-2', .3, -25, .1, .1), (31.24, 40.4, 'g:crickets-1', 0, -29, .15, .3), (44.2, 48.2, 'g:crickets-2', 0, -29, .4, .3), (53.16, 58.55, 'g:ocean_wave-2', .3, -25, .1, .1)]
import subprocess as _sp
def _len(f): return float(_sp.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', (glob.glob(f'{SFX}/game-sound-effects/**/{f[2:]}.mp3', recursive=True) if f[1:2] == ':' else glob.glob(f'{MUS}/**/{f}', recursive=True))[0]], capture_output=True, text=True).stdout)
M = []
for a, b, f, s0, g, fi, fo in _a:  # a short recording is laid end to end, each piece over the tail of the last
    b = min(b, D); n = _len(f)
    while a < b - .06: e = min(b, a + n - s0 - .02); M.append((a, e, f, s0, g, min(fi, (e - a) / 3), min(max(fo, .12) if e < b else fo, (e - a) / 3))); fi = .12; a = e - .12 if e < b else b; s0 = min(s0, .3) if f[1:2] == ':' else s0
