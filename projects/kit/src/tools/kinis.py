#!/usr/bin/env python3
"""In-betweens for arms that change their pose in a single frame.
kinis.py <dir with the recorded joints> <first frames of the shots, comma> <out kinis.json> [list.txt]   (run it with  python kit.py kinis <film>)
Finds the frames where an arm jumps (and the frame before and after do not), lets it travel there in three frames
(shoulder first, then elbow, then hand) and writes the joints of those frames; story.js plays them back."""
import sys, json, glob, math
D, CUTS, OUT = sys.argv[1:4]
wrap = lambda a: math.atan2(math.sin(a), math.cos(a))
arms = {}
for p in glob.glob(D + '/*.txt'):
    for l in open(p, encoding="utf-8"):
        for f, k, s, *J in json.loads(l): arms.setdefault((k, s), {})[f] = J          # a0 a1 t1 t2 l1 l2 ha hand
cuts = {int(c) for c in CUTS.split(',')}
def e(J): return (J[0] + math.cos(J[2]) * J[4] + math.cos(J[3]) * J[5], J[1] + math.sin(J[2]) * J[4] + math.sin(J[3]) * J[5])
def k_(J): return (J[0] + math.cos(J[2]) * J[4], J[1] + math.sin(J[2]) * J[4])
def m(A, B):                                                                          # how far an arm moves between two frames; 1 = a lot
    a, b, c, d = e(A), e(B), k_(A), k_(B)
    return max(math.hypot(a[0] - b[0], a[1] - b[1]) / .15, math.hypot(c[0] - d[0], c[1] - d[1]) / .13, abs(wrap(B[6] - A[6])) / .75 if (A[7] == B[7]) else 0)
U = [(.30, .18, .10), (.74, .60, .46), (.95, .90, .82)]
out, rep = {}, []
for (k, s), F in sorted(arms.items()):
    fr, last = sorted(F), None
    shown = dict(F); hit = []
    for f in fr:
        if f - 1 not in F or f in cuts: continue
        v = m(F[f - 1], F[f])
        if v <= 1: continue
        p = m(F[f - 2], F[f - 1]) if f - 2 in F and f - 1 not in cuts else 0; n = m(F[f], F[f + 1]) if f + 1 in F and f + 1 not in cuts else 0
        if v > 2.0 * max(p, n): hit.append((f, v))
    for f, v in hit:
        A = shown[f - 1]; c = 0
        for i, (u, w, h) in enumerate(U):
            g = f + i
            if g not in F or (i and g in cuts) or (i and any(x == g for x, _ in hit)): break
            B = F[g]; t1 = A[2] + wrap(B[2] - A[2]) * u; b0, b1 = wrap(A[3] - A[2]), wrap(B[3] - B[2]); t2 = t1 + b0 + (b1 - b0) * w; h0, h1 = wrap(A[6] - A[3]), wrap(B[6] - B[3])
            L = lambda a, b, q: a + (b - a) * q
            J = [L(A[0], B[0], u), L(A[1], B[1], u), t1, t2, L(A[4], B[4], u), L(A[5], B[5], w), t2 + h0 + wrap(h1 - h0) * h, A[7] if i == 0 else B[7]]
            shown[g] = J; out[f'{g} {k} {s}'] = [round(x, 4) for x in J[:7]] + [J[7]]; c += 1
        rep.append((f, k, s, round(v, 2), c, F[f - 1][7], F[f][7]))
json.dump(out, open(OUT, 'w'), separators=(',', ':'))
rep.sort(); print(len(rep), 'jumps,', len({x.split()[0] for x in out}), 'frames changed')
if len(sys.argv) > 4: open(sys.argv[4], 'w').write('\n'.join(' '.join(map(str, r)) for r in rep))
