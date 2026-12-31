# tunay.py <folder of the asset packages> <out dir>: the 16 scanned surfaces of kt_tunay.js, 1024 x 1024: <name>_c.webp colour, <name>_p.webp normal x, normal y, roughness, <name>_h.webp height, cavity.
# Everything is CC0 (Poly Haven, ambientCG), see web/tunay/LISENSIYA.md. Heights that the set does not have are worked out from its normals.
import sys, os, glob, cv2, numpy as np
B, O = sys.argv[1].rstrip('/') + '/', sys.argv[2].rstrip('/') + '/'; M, A = B + 'mavro/package/Textures/', B + 'aframe/package/asset/'; N = 1024; os.makedirs(O, exist_ok=True)
L = [('lupa', A + 'forrest_ground_03_2k_jpg'), ('graba', M + 'PolyHaven/rocky_trail'), ('gilid', M + 'PolyHaven/brown_mud_leaves_01'), ('damo', M + 'PolyHaven/leafy_grass'), ('buhangin', M + 'PolyHaven/coast_sand_01'), ('palitada', M + 'PolyHaven/plaster_grey_04'), ('pintura', M + 'ambientCG/PaintedPlaster004'), ('semento', M + 'ambientCG/Concrete034'), ('hulma', M + 'ambientCG/Concrete008'), ('ladrilyo', M + 'ambientCG/Bricks060'), ('tabla', A + 'brown_planks_04_2k_jpg'), ('kahoy', M + 'ambientCG/PaintedWood009C'), ('balat', A + 'bark_brown_02_2k_jpg'), ('bato', A + 'rock_05_2k_jpg'), ('yero', M + 'ambientCG/Metal032'), ('lumot', M + 'PolyHaven/mossy_rock')]
def one(d, *k):
    for f in sorted(glob.glob(d + '/*')):
        if not f.endswith('.meta') and any(x in os.path.basename(f).lower() for x in k): return f
def rd(f, c=1):
    a = cv2.imread(f, cv2.IMREAD_UNCHANGED if c == 4 else cv2.IMREAD_COLOR if c == 3 else cv2.IMREAD_GRAYSCALE)
    if a.shape[0] * 2 == a.shape[1]: a = np.vstack([a, a])
    return cv2.resize(a, (N, N), interpolation=cv2.INTER_AREA).astype(np.float32)
def taas(nx, ny):   # Frankot-Chellappa: slopes -> height, tileable
    f = np.fft.fftfreq(N) * 2 * np.pi; u, v = np.meshgrid(f, f); q = u * u + v * v; q[0, 0] = 1; H = (-1j * u * np.fft.fft2(-nx) - 1j * v * np.fft.fft2(ny)) / q; H[0, 0] = 0; return np.real(np.fft.ifft2(H))
def norm(h, lo=.5, hi=99.5): a, b = np.percentile(h, [lo, hi]); return np.clip((h - a) / (b - a), 0, 1)
for n, d in L:
    c, nm = rd(one(d, 'diff', 'color'), 3), rd(one(d, 'nor_gl', 'normalgl', '_nor_', 'normal'), 3) / 127.5 - 1; nx, ny, nz = nm[..., 2], nm[..., 1], np.maximum(nm[..., 0], .15); q, r = one(d, 'metallicsmoothness', 'mask_1k'), one(d, 'rough'); z = rd(q, 4) if q else None
    R = rd(r) if r else 255 - z[..., 3]; ao = one(d, '_ao_', 'ambientocclusion'); mk = q and 'mask' in q; C = rd(ao) if ao else z[..., 1] if mk else None; dp = one(d, '_disp_')
    if dp: H = norm(rd(dp))
    elif mk: H = norm(z[..., 0])
    else: h = taas(nx / nz, ny / nz); H = norm(h - cv2.GaussianBlur(np.tile(h, (3, 3)).astype(np.float32), (0, 0), 90)[N:2 * N, N:2 * N])
    if C is None: g = cv2.GaussianBlur(np.tile(H, (3, 3)).astype(np.float32), (0, 0), 9)[N:2 * N, N:2 * N]; C = 255 * np.clip(1 - 1.6 * np.maximum(g - H, 0), 0, 1)
    w = lambda s, a, k: cv2.imwrite(O + f'{n}_{s}.webp', np.clip(a, 0, 255).astype(np.uint8), [cv2.IMWRITE_WEBP_QUALITY, k])
    w('c', c, 90); w('p', np.dstack([R, ny * 127.5 + 127.5, nx * 127.5 + 127.5]), 93); w('h', np.dstack([C, C, H * 255]), 90); print(n, 'rough %.2f' % (R.mean() / 255), 'height', 'file' if dp or mk else 'from normals', 'slope %.3f' % np.abs(nx / nz).mean(), 'mean colour', (c.reshape(-1, 3).mean(0)[::-1] / 255).round(2))
