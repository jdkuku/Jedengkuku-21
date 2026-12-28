# at every cut: does the picture jump again one frame later, or one frame before it?
import sys, os; import numpy as np; from multiprocessing import Pool; from PIL import Image
d,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); C=[int(x) for x in open(sys.argv[4]).read().split(',')]; C=sorted(set(c for c in C if a<c<b))
def rd(f):
    p=f'{d}/f{f:04d}.jpg'
    if not os.path.exists(p): return None
    im=Image.open(p); im.draft('RGB',(480,270)); return np.asarray(im.convert('RGB').resize((192,108),Image.BOX),dtype=np.int16)
def bl(x,y): e=np.abs(x-y).mean(2)[:108,:192]; return e.reshape(9,12,16,12).mean((1,3))
def one(c):
    X=[rd(c+k) for k in (-3,-2,-1,0,1,2)]
    if any(x is None for x in X): return (c,None)
    J=[bl(X[i],X[i+1]).max() for i in range(5)]
    return (c,[round(float(v),1) for v in J])
if __name__=='__main__':
    with Pool(3) as P: R=P.map(one,C,chunksize=4)
    print('no picture:',[c for c,j in R if j is None])
    # J = before-before, before, the cut, after, after-after
    late=sorted([(j[3],c,j) for c,j in R if j and j[3]>22 and j[3]>1.8*j[4]],reverse=True); early=sorted([(j[1],c,j) for c,j in R if j and j[1]>22 and j[1]>1.8*j[0]],reverse=True)
    weak=[(c,j[2]) for c,j in R if j and j[2]<25]
    print('jump one frame AFTER the cut:',[(c,j) for _,c,j in late]); print('jump one frame BEFORE the cut:',[(c,j) for _,c,j in early]); print('no visible cut here:',weak)
