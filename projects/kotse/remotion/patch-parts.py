# patch-parts.py <parts dir> <new parts dir>: copies the parts and swaps in the pictures of <new parts dir>/png (named by film frame)
import os, subprocess, sys
W, O = sys.argv[1:3]; w, h = 1920, 1080; n = w * h * 3 // 2; new = {int(f[:-4]) for f in os.listdir(O + '/png') if f.endswith('.png')}; tag = ['-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv']
yuv = lambda f: subprocess.run(['ffmpeg', '-v', 'error', '-i', '%s/png/%05d.png' % (O, f), '-vf', 'scale=out_color_matrix=bt709:out_range=tv:flags=accurate_rnd+full_chroma_int,format=yuv420p', '-f', 'rawvideo', '-'], stdout=subprocess.PIPE, check=True).stdout
for l in open(W + '/parts.txt'):
    a, b = map(int, l.split()); name = 's%05d-%05d.mp4' % (a, b); src, dst = W + '/' + name, O + '/' + name; mine = [f for f in range(a, b + 1) if f in new]
    if os.path.lexists(dst): continue
    if not mine: os.symlink(src, dst); continue
    r = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', src, '-f', 'rawvideo', '-pix_fmt', 'yuv420p', '-'], stdout=subprocess.PIPE)
    e = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'yuv420p', '-s', f'{w}x{h}', '-r', '30', *tag, '-i', '-', '-c:v', 'libx264', '-preset', 'fast', '-crf', '10', *tag, '-video_track_timescale', '90000', dst + '.tmp.mp4'], stdin=subprocess.PIPE)
    for f in range(a, b + 1):
        d = r.stdout.read(n); assert len(d) == n, (name, f); e.stdin.write(yuv(f) if f in new else d)
    assert not r.stdout.read(1); e.stdin.close(); assert e.wait() == 0 and r.wait() == 0; os.rename(dst + '.tmp.mp4', dst); print(name, len(mine), flush=True)
open(O + '/parts.txt', 'w').write(open(W + '/parts.txt').read())
