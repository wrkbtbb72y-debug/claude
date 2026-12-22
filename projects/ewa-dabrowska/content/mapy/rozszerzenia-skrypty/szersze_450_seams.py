import os, sys, json, numpy as np
from PIL import Image
from scipy import ndimage as ndi
sys.path.insert(0,'os.path.dirname(os.path.abspath(__file__))'); from szersze_450_helpers import ink
def find_seams(E,k,spread=6.0):
    H,W=E.shape; idx=np.tile(np.arange(W),(H,1)); E=E.copy(); seams=[]
    for n in range(k):
        h,w=E.shape; M=E.copy(); B=np.zeros((h,w),np.int32)
        for y in range(1,h):
            p=M[y-1]; l=np.r_[np.inf,p[:-1]]; r=np.r_[p[1:],np.inf]
            st=np.stack([l,p,r]); a=st.argmin(0); M[y]+=st[a,np.arange(w)]; B[y]=np.arange(w)+a-1
        xs=np.zeros(h,np.int32); xs[-1]=M[-1].argmin()
        for y in range(h-1,0,-1): xs[y-1]=B[y,xs[y]]
        seams.append(idx[np.arange(h),xs].copy())
        keep=np.ones((h,w),bool); keep[np.arange(h),xs]=False
        # raise energy of neighbours so next seams spread
        for d in (-1,1):
            xx=np.clip(xs+d,0,w-1); E[np.arange(h),xx]+=spread
        E=E[keep].reshape(h,w-1); idx=idx[keep].reshape(h,w-1)
    return seams
def run(inp,out,x0,x1,add=450,sigma=2.5,spread=0.02):
    a=np.array(Image.open(inp).convert('RGBA')); H,W=a.shape[:2]
    I=ink(a); E=ndi.gaussian_filter(I,sigma)+0.5*I
    reg=E[:,x0:x1]
    seams=find_seams(reg,add,spread)
    # count duplicates per (y, x)
    cnt=np.zeros((H,x1-x0),np.int32)
    for s in seams: cnt[np.arange(H),s]+=1
    out_rows=[]
    af=a.astype(np.float32)
    res=np.zeros((H,W+add,4),np.float32)
    for y in range(H):
        rowreg=af[y,x0:x1]; c=cnt[y]
        rep=np.repeat(rowreg,c+1,axis=0)
        res[y]=np.concatenate([af[y,:x0],rep,af[y,x1:]],0)
    Image.fromarray(np.clip(res,0,255).astype(np.uint8)).save(out)
if __name__=="__main__":
    for c in json.load(open(sys.argv[1])):
        run(c['in'],c['out'],c['x0'],c['x1'],spread=c.get('spread',0.02)); print('ok',c['out'],flush=True)
