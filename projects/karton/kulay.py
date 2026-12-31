#!/usr/bin/env python3
"""kulay.py <out.cube>: the measured grade as a 3D LUT (deep blacks, darker middle, warm light, slightly violet shadows). ffmpeg: -vf lut3d=out.cube"""
import sys
import numpy as np
N = 33
# brightness before -> after (sRGB values), from the medians of the studied pictures
X = [0, .06, .21, .40, .55, .75, .92, 1]; Y = [.012, .030, .112, .305, .462, .700, .905, .980]
b, g, r = np.meshgrid(*[np.linspace(0, 1, N)] * 3, indexing='ij'); C = np.stack([r, g, b], -1); W = np.array([.2126, .7152, .0722])
L = C @ W; L2 = np.interp(L, X, Y); out = C * (L2 / np.maximum(L, 1e-4))[..., None]; out[L < 1e-4] = Y[0]
# colours that would leave the range keep their hue
m = out.max(-1, keepdims=True); out = np.where(m > 1, L2[..., None] + (out - L2[..., None]) * ((1 - L2[..., None]) / np.maximum(m - L2[..., None], 1e-4)), out)
s = 1.24 - .20 * np.clip((L2 - .75) / .25, 0, 1); out = L2[..., None] + (out - L2[..., None]) * s[..., None]
hi = np.clip((L2 - .45) / .4, 0, 1)[..., None]; hi = hi * hi * (3 - 2 * hi); lo = np.clip(1 - L2 / .35, 0, 1)[..., None]
out = np.clip(out + hi * [.024, .006, -.030] + lo * [.004, -.007, .010], 0, 1)
open(sys.argv[1], 'w').write('LUT_3D_SIZE %d\n' % N + '\n'.join('%.5f %.5f %.5f' % tuple(v) for v in out.reshape(-1, 3)) + '\n')
