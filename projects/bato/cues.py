# sound cues of this film, run by ../bote/mix.py: s(time, sound, level dB, align, speed, cut, pan, fade); w(word, from) = when that word starts
X = lambda *a, **k: s(*a, **k) if 0 <= a[0] < D - .1 else None
def boing(t, g=-14): X(t, ('m:087', 'm:088', 'm:089', 'm:090')[int(t * 5) % 4], g)
def giggle(t, g=-14, p=.2): X(t, 'g:laugh-1', g, cut=1.4, fade=.4, pan=p); X(t + .35, 'g:laugh-2', g - 1, cut=1.6, fade=.5, pan=-p)
def fall(t, g=-9, p=0): X(t - .30, 'm:094', g - 6, cut=.45, fade=.08, pan=p); X(t, 'g:impactSoft_heavy_001', g, pan=p); X(t + .05, 'g:leaves-2', g - 7, cut=.35, fade=.1, pan=p)
def steps(a, b, g=-16, d=.36, p=0, k='grass'):
    for i in range(max(1, int((b - a) / d))): X(a + i * d, f'g:footstep_{k}_00{i % 5}', g - (i % 2), cut=.3, fade=.08, pan=p)
def grit(t, n=8, d=.055, g=-19, p=0):  # crumbs of stone pattering down
    for i in range(n): X(t + i * d + .02 * (i % 3), f'g:impactPlate_light_00{i % 5}', g - .8 * i, cut=.08, fade=.04, pan=p + (-1) ** i * .15, sp=1.5)
def stone(t, g=-9, p=0, sp=1.0): X(t, f'g:impactMining_00{int(t * 10) % 5}', g, cut=.5, fade=.2, pan=p, sp=sp); X(t, 'g:impactSoft_heavy_002', g - 2, pan=p)
def fence(t, g=-13, p=.1): X(t, f'g:impactWood_light_00{int(t * 10) % 5}', g, cut=.2, fade=.08, pan=p); X(t + .03, f'g:impactPlank_medium_00{int(t * 7) % 5}', g - 4, cut=.2, fade=.08, pan=p)
# --- 0 s: two blows on the middle prop, the centering comes down
H1 = .44; H2 = w('suporta') - .03
X(H1 - .16, 'm:009', -12, al='pk'); X(H1, 'g:impactWood_heavy_001', -4); X(H1, 'm:021', -10); X(H1 + .02, 'g:impactMetal_medium_002', -13, cut=.3, fade=.15)
for i in range(3): X(H1 + .30 + i * .09, f'g:impactWood_light_00{i}', -15, cut=.12, fade=.05, pan=-.3)
X(H1 + .45, 'g:cloth1', -16); X(H2 - .30, 'g:breath-1', -14, cut=.35, fade=.1); X(H2 - .16, 'm:003', -11, al='pk'); X(H2, 'g:impactWood_heavy_002', -3); X(H2, 'm:022', -8); X(H2 + .01, 'g:impactPlank_medium_002', -7)
grit(H2 + .28); X(H2 + .42, 'g:impactWood_medium_001', -10, pan=-.4); X(H2 + .50, 'g:impactPlank_medium_004', -5); X(H2 + .50, 'g:impactWood_heavy_003', -7); X(H2 + .58, 'g:creak2', -13, cut=.42, fade=.1); X(H2 + 1.00, 'g:ground_slam-2', -8, cut=.9, fade=.4); X(H2 + 1.00, 'g:impactPlank_medium_001', -5); X(H2 + 1.06, 'g:leaves-3', -14, cut=.6, fade=.3)
X(w('niya') - .04, 'm:143', -14)
# --- no steel in it: the rods go flying
wa = w('walang'); ba = w('bakal'); X(3.44, 'm:004', -14, al='pk'); X(wa - .10, 'g:impactMetal_light_001', -13, cut=.3, fade=.1); X(wa + .06, 'g:chain-1', -16, cut=.35, fade=.12)
X(ba + .28, 'm:003', -12, al='pk', pan=-.2); X(ba + .40, 'm:094', -17, cut=.42, fade=.08, pan=-.4); X(ba + .86, 'g:impactMetal_heavy_001', -7, cut=.8, fade=.4, pan=-.5); X(ba + .87, 'g:clang-2', -12, cut=.7, fade=.3, pan=-.5)
for i in range(4): X(ba + 1.02 + i * .09, f'g:impactMetal_light_00{i}', -15 - i, cut=.2, fade=.08, pan=-.5)
lo = w('loob'); X(lo - .34, 'm:011', -17, al='pk'); X(lo - .16, 'g:impactPunch_medium_001', -14); stone(lo + .30, -11); grit(lo + .32, 5)
# --- over the fence: Dante laughs
ag = w('agad'); da = w('dante'); kb = w('kabilang'); X(ag - .14, 'm:002', -11, al='pk'); giggle(ag + .02, -13); X(w('tinawanan'), 'm:045', -15); X(da - .02, 'm:088', -14); giggle(da + .5, -15, -.2)
for i in range(6): fence(kb - .05 + i * .22, -13 - (i % 2))
fall(kb + .34, -9, .3); fall(kb + .72, -11, -.2); X(w('bakod') + .40, 'm:084', -17, cut=.9, fade=.45)
# --- "Hoy, Mang Celso! Babagsak 'yan!"
ho = w('hoy'); bb = w('babagsak'); yn = w("'yan"); X(ho - .42, 'm:006', -15, al='pk'); X(ho - .04, 'm:098', -14); fence(ho + .1, -15); X(bb - .10, 'm:003', -14, al='pk'); X(bb + .02, 'm:113', -17, cut=.5, fade=.1); X(yn - .12, 'm:117', -15, cut=.3, fade=.1); X(yn, 'g:impactSoft_heavy_001', -8); fence(yn + .02, -14); X(yn + .1, 'g:leaves-1', -15, cut=.4, fade=.15)
# --- "...patag?": he strokes his own flat hair
bi = w('bakit'); pt = w('patag', 14); X(bi - .14, 'm:005', -14, al='pk'); steps(bi - .10, bi + .75, -13, .24, .1); X(w('ginawang') - .10, 'm:008', -16, al='pk'); X(w('ginawang') + .12, 'm:144', -15); X(pt - .02, 'g:cloth2', -10, cut=.5, fade=.15); X(pt + .52, 'm:037', -16)
# --- "Hintayin mo lang"
hi = w('hintayin'); X(hi - .16, 'm:004', -14, al='pk'); X(hi + .34, 'g:cloth1', -14); X(w('lang', 15.6) + .14, 'm:143', -14); to = w("'to"); X(w('mas', 16.2) - .08, 'm:002', -15, al='pk')
for q in (0, .17): X(to - .02 + q, 'g:impactMining_002', -9, cut=.25, fade=.1); X(to - .02 + q, 'm:158' if False else 'g:impactSoft_medium_001', -9)
p2 = w('patag', 17); pi = w('pintuan', 18); X(p2 - .10, 'm:006', -14, al='pk'); X(p2 + .06, 'm:051', -15); X(pi + .02, 'm:021', -11); X(pi + .10, 'g:hiss-1', -12, cut=.7, fade=.2); X(pi + .14, 'm:115', -17, cut=.5, fade=.1)
for i in range(5): fence(pi + .14 + i * .13, -14, .2)
X(19.30, 'm:117', -15, cut=.35, fade=.1)
# --- the camera goes wide over both doors, and again before he gets angry
X(kb - .20, 'm:006', -15, al='pk'); X(w('kaysa') - .16, 'm:005', -15, al='pk'); X(pi - .16, 'm:003', -14, al='pk')
# --- carefully, one stone left, one stone right
ma = w('maingat'); L1 = w('pinagtabi-tabi') + .04; R1 = w('hugis-kalso') - .30; X(ma - .18, 'm:005', -14, al='pk'); X(ma + .06, 'g:breath-1', -15, cut=.4, fade=.15); X(ma + .1, 'g:cloth1', -16)
for q, p in ((L1, -.3), (R1, .3)): stone(q, -8, p); grit(q + .06, 6, p=p)
X(L1 + .16, 'g:cloth2', -15); X(R1 - .40, 'g:impactMining_004', -17, cut=.25, fade=.1, pan=.2)
# --- the wedge
hk = w('hugis-kalso'); bt = w('bato', 22); X(hk - .18, 'm:003', -13, al='pk'); X(hk + .04, 'm:143', -14); X(hk + .24, 'm:113', -18, cut=.5, fade=.15); X(bt - .06, 'g:breath-2', -11, cut=.4, fade=.12); grit(bt + .08, 5, g=-20)
# --- the last two, then the heavy one goes up
hn = w('hanggang'); mk = w('maikabit'); pk_ = w('pinakahuling'); X(hn - .22, 'm:006', -14, al='pk'); stone(hn + .06, -9, -.2); stone(mk - .06, -8, .2); grit(mk, 5); X(mk + .18, 'g:breath-3', -13, cut=.4, fade=.12); X(mk + .30, 'g:impactMining_001', -15, cut=.4, fade=.15, sp=.8); X(pk_ - .12, 'g:gasp-1', -15, pan=.3)
# --- the keystone
b2 = w('bato', 24); gt = w('gitna', 25); ks = w('keystone') + .24; X(pk_ + .02, 'm:004', -14, al='pk'); X(pk_ + .3, 'g:creak1', -17, cut=.5, fade=.15); X(b2 + .05, 'g:impactMining_003', -17, cut=.4, fade=.2, sp=.75); X(gt + .02, 'm:114', -18, cut=1.0, fade=.2)
stone(ks, -5); X(ks, 'm:021', -9); grit(ks + .05, 9); X(ks + .24, 'g:impactMining_002', -10, cut=.3, fade=.1); X(ks + .46, 'g:impactMining_004', -9, cut=.3, fade=.1); X(ks + .50, 'm:145', -12); X(ks + .54, 'g:chime-1', -17, cut=1.0, fade=.4)
# --- "Ang sikreto? Arch Compression!"
si = w('sikreto', 27); ar = w('arch', 28); co = w('compression'); X(si - .26, 'm:003', -13, al='pk'); X(si - .16, 'g:cloth1', -14); X(si + .05, 'm:143', -14); X(si + .52, 'm:096', -15); X(ar - .24, 'm:006', -14, al='pk')
for q, n in ((ar + .20, 1), (co + .20, 2)): X(q - .18, 'm:009', -15, al='pk'); X(q, f'g:impactWood_heavy_00{n}', -6); X(q + .05, 'g:chain-1', -17, cut=.35, fade=.12)
X(ar + .24, 'm:036', -16); X(co + .24, 'm:040', -15); X(co + .45, 'm:145', -16)
# --- the little flat door under a heavy stone
fl = w('flat', 30); mb = w('mabigat', 31); ib = w('ibabaw', 31); dn = mb + .16; X(w('kapag', 30) - .20, 'm:005', -14, al='pk'); X(fl + .02, 'g:impactWood_medium_001', -8); X(fl + .04, 'g:impactPlate_light_001', -14); X(mb - .32, 'g:breath-1', -13, cut=.4, fade=.12, pan=.3); stone(dn, -6); X(dn + .02, 'g:impactPlank_medium_002', -10); X(ib - .02, 'm:117', -15, cut=.4, fade=.1); X(ib + .24, 'm:050', -16); X(w('pintuan', 32), 'm:037', -17)
# --- it bends, cracks, collapses
md = w('madali'); cr = w('mabiak') + .02; lu = w('lumubog'); lb = lu + .24; g2 = w('gitna', 35); X(md - .20, 'm:004', -14, al='pk'); X(md + .02, 'g:creak2', -12, cut=.7, fade=.15); X(cr - .02, 'g:impactMining_003', -8, cut=.3, fade=.1); X(cr, 'g:wood_chop-1', -9, cut=.4, fade=.15); X(cr + .03, 'g:gasp-2', -13, pan=.3); grit(cr + .04, 7, g=-17)
X(lu, 'm:094', -17, cut=.26, fade=.05); X(lb, 'g:impactPlank_medium_001', -6); stone(lb, -7); X(lb, 'm:022', -10); grit(lb + .06, 9, g=-16); X(lb + .20, 'm:047', -16); X(g2 + .1, 'm:128', -19, cut=.6, fade=.2)
# --- the same stone on the little arch
pe = w('pero', 36); pg = w('pabilog'); hh = w('hinahati'); d2 = hh - .14; ku = w('kurba'); bg = w('bigat', 39); X(pe - .18, 'm:003', -13, al='pk'); X(pg - .05, 'm:092', -16, cut=.62, fade=.1); X(w('arko', 36.5) + .3, 'm:143', -16); X(hh - .52, 'g:breath-1', -14, cut=.35, fade=.1, pan=.3); stone(d2, -6); X(d2 + .06, 'm:036', -15)
for i in range(5): X(hh + .02 + i * .13, f'm:0{49 + i % 4}', -18, pan=(-1) ** i * .4)
for i in range(4): X(ku + .12 + i * .30, f'g:creak{i % 3 + 1}', -15, cut=.24, fade=.08, pan=.2)
X(bg + .05, 'g:hiss-1', -14, cut=.6, fade=.2, pan=.3)
# --- out and down into two posts
it = w('itinutulak'); pl = w('palabas'); pb = w('pababa'); a3 = w('dalawang', 43) + .04; X(it - .26, 'm:006', -13, al='pk')
for i in range(6): X(it + .02 + i * .14, f'm:0{49 + i % 4}', -18, pan=(-1) ** i * .5)
X(pl - .06, 'm:002', -12, al='pk', pan=-.3); X(pl, 'm:010', -14, al='pk', pan=.3); X(pb - .06, 'm:116', -15, cut=.6, fade=.15); X(pb, 'm:004', -14, al='pk'); X(a3, 'g:ground_slam-1', -9, cut=.8, fade=.3); stone(a3, -8); X(a3 + .06, 'm:145', -16)
# --- more and more on top
for i in range(5): X(w('kaya', 44) + .06 * i, f'g:impactMining_00{i}', -10, cut=.3, fade=.1, pan=(-1) ** i * .3)
fi = w('kaya', 44) - .06; bu = w('bumibigat'); np_ = w('nakapatong', 45); X(fi - .12, 'm:003', -13, al='pk');  X(fi + .36, 'g:impactMining_002', -8, cut=.4, fade=.15); X(fi + .10, 'm:115', -18, cut=1.2, fade=.3)
for q, p in ((bu - .02, -.3), (bu + .16, .3), (np_ - .04, -.3), (np_ + .10, .3)): X(q, 'g:impactSoft_heavy_002', -8, pan=p); X(q + .01, 'g:cloth2', -13, pan=p)
stone(bu + .42, -5); X(bu + .42, 'g:ground_slam-2', -10, cut=.7, fade=.3); X(np_ + .06, 'm:094', -17, cut=.26, fade=.05, pan=-.2); X(np_ + .32, 'g:impactSoft_heavy_001', -7, pan=-.3); boing(np_ + .34, -14); X(np_ + .46, 'g:impactSoft_heavy_003', -8, pan=.3); boing(np_ + .50, -16); X(bu + .02, 'g:gasp-1', -14, pan=.3)
# --- the middle gets tighter
ll = w('lalo', 46); q1 = w('humihigpit') - .02; q2 = w('tumitibay') - .02; q3 = w('gitna', 49); X(ll - .16, 'm:005', -13, al='pk'); X(ll + .05, 'm:138', -20, cut=2.6, fade=.3)
for q, g in ((q1, -8), (q2, -7), (q3 - .04, -6)): X(q + .02, 'g:creak3', -14, cut=.3, fade=.1); stone(q + .10, g)
X(q1 + .14, 'm:036', -17); X(q2 + .14, 'm:038', -16); X(q3 + .04, 'm:145', -11); X(q3 + .06, 'g:chime-2', -15, cut=1.0, fade=.4); grit(q1 + .12, 6)
# --- "Teka... bakit nakatayo pa rin?"
tk = w('teka'); nt = w('nakatayo', 50); kh = w('kahit', 51); n2 = w('nakapatong', 52); X(tk - .18, 'm:004', -14, al='pk'); X(tk - .04, 'm:088', -15); steps(tk - .3, tk + .7, -13, .22, .2, 'concrete' if False else 'grass'); X(nt - .06, 'g:drink-1', -14, cut=.5, fade=.15, pan=-.3)
for q in (0, .22, .44): X(nt - .02 + q, 'g:impactMining_002', -9, cut=.22, fade=.08, pan=.1); X(nt - .02 + q, 'g:impactSoft_medium_001', -10)
X(nt + .9, 'm:170', -17, pan=-.3); X(kh - .06, 'm:002', -15, al='pk'); X(n2 - .02, 'm:021', -12); X(n2 + .04, 'm:089', -15)
# --- "Pinapadaan ko lang sa gilid": and one bag slips
pd = w('pinapadaan'); gi = w('gilid', 55); hs = w('hindi', 56); hu = w('gitna', 57) + .10; X(pd - .22, 'm:006', -14, al='pk'); X(pd + .02, 'g:cloth1', -14); X(gi - .16, 'm:002', -13, al='pk'); X(gi + .10, 'm:143', -15); X(hs - .06, 'm:008', -15, al='pk'); X(hs + .2, 'm:010', -17, al='pk')
X(hu - .50, 'g:gasp-2', -14, pan=.3); X(hu - .46, 'm:094', -13, cut=.42, fade=.06, pan=.2); X(hu, 'g:impactSoft_heavy_001', -5); X(hu, 'm:098', -9); X(hu + .04, 'g:cloth2', -10); boing(hu + .10, -14); giggle(hu + .14, -10, -.3); fall(hu + .52, -11, -.3); fall(hu + .62, -13, .3)
# --- months go by
pp = w('paglipas'); nc = w('nagka-crack'); X(pp - .12, 'm:007', -13, al='pk'); X(pp + .28, 'g:rain-1', -17, cut=.85, fade=.4); X(pp + .44, 'g:thunder-1', -17, cut=.9, fade=.4)
for i in range(6): X(pp - .02 + i * .24, f'm:0{13 + i % 4}', -14, pan=(-1) ** i * .3)
X(pp + 1.15, 'g:bird-3', -17, cut=.7, fade=.2)
# --- the flat door cracks and comes down on him
b3 = w('bagong', 60); B1 = w('flat', 61) + .12; B2 = w('pintuan', 61) + .18; B3 = w('dante', 62) + .12; X(nc - .12, 'm:003', -14, al='pk'); X(nc + .02, 'g:impactMining_003', -7, cut=.35, fade=.12); X(nc + .03, 'g:wood_chop-2', -10, cut=.4, fade=.15); grit(nc + .06, 9, g=-16); X(nc + .5, 'g:gasp-1', -13); X(b3 + .10, 'g:creak2', -12, cut=.7, fade=.2)
for q, g in ((B1, -7), (B2, -6), (B3, -5)): stone(q, g); X(q, 'g:impactPlank_medium_001', g - 3); grit(q + .06, 6, g=-17); X(q + .10, 'g:creak1', -14, cut=.3, fade=.1)
X(B2 + .12, 'g:breath-1', -12, cut=.4, fade=.12); boing(B3 + .06, -15); X(B3 + .3, 'm:047', -17)
# --- and the arch stands
hb = w('habang', 62.9); mt = w('matatag'); mc = w('mang', 65); X(hb - .14, 'm:006', -13, al='pk'); X(hb + .3, 'g:bird-3', -16, cut=.8, fade=.3, pan=-.3); steps(hb, hb + 2.2, -16, .20, -.1); X(w('buo', 63) + .05, 'g:drink-2', -14, cut=.5, fade=.15); X(mt - .06, 'm:005', -15, al='pk'); X(mt + .1, 'm:143', -14); X(mc + .04, 'g:cloth1', -13); X(mc + .30, 'm:145', -14)
# --- nobody is surprised any more; and back to the first picture
ky = w('kaya', 66); ng = w('nagtaka'); kt = w('kanto', 67); X(ky - .13, 'm:002', -13, al='pk'); X(ky + .10, 'g:crowd-1', -18, cut=1.5, fade=.5); X(w('hindi', 66), 'm:050', -16); X(ng + .22, 'g:cloth2', -14); X(ng + .30, 'm:009', -15, al='pk'); X(kt + .05, 'g:applause-1', -20, cut=.6, fade=.3); X(D - .74, 'm:004', -14, al='pk'); X(D - .30, 'g:breath-1', -14, cut=.28, fade=.1)
# beds: (film start, film end, file, start in file, level, fade in, fade out)
M = [(0, D, 'founders.ogg', 90.84, -20.5, .03, .12), *[(max(0, i * 13.8 - .5), min(D, (i + 1) * 13.8 + .5), 'g:forest-1', .1, -31, .5 if i else .2, .5 if (i + 1) * 13.8 < D else .2) for i in range(5) if i * 13.8 < D]]
