# smudge.py dir a b: wide soft colour patches that exist for one frame only (bloom of a stray pixel); works on interpolated neighbours
import sys,os,numpy as np; from PIL import Image; from multiprocessing import Pool
D,A,B=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
def rd(f):
    p=f'{D}/f{f:04d}.jpg'
    if not os.path.exists(p): return None
    im=Image.open(p); im.draft('RGB',(270,480)); return np.asarray(im.convert('RGB').resize((54,96),Image.BOX),np.float32)
if __name__=='__main__':
    with Pool(3) as P: X=P.map(rd,range(A,B+1),8)
    out=[]
    for i in range(1,len(X)-1):
        p,c,n=X[i-1:i+2]
        if p is None or c is None or n is None: continue
        if np.abs(c-p).mean()>14 or np.abs(c-n).mean()>14: continue
        lo,hi=np.minimum(p,n),np.maximum(p,n); ex=np.maximum(np.maximum(lo-c,c-hi),0); chroma=(ex.max(2)-ex.min(2)); k=np.lib.stride_tricks.sliding_window_view(chroma,(4,4)).mean((2,3)); y,x=np.unravel_index(k.argmax(),k.shape); out.append((round(float(k.max()),1),A+i,int(x*20),int(y*20)))
    print(sorted(out,reverse=True)[:14])
