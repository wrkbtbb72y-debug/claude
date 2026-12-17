import sys, json, numpy as np
from PIL import Image
from scipy import ndimage as ndi
ADD=450; OV=100
def ink(a):
    a=a.astype(float); return a[...,3]/255*(1-a[...,:3].mean(-1)/255)
def vseam(cost):
    h,w=cost.shape; M=cost.copy(); B=np.zeros((h,w),int)
    for y in range(1,h):
        p=M[y-1]; l=np.r_[np.inf,p[:-1]]; r=np.r_[p[1:],np.inf]
        st=np.stack([l,p,r]); a=st.argmin(0); M[y]+=st[a,np.arange(w)]; B[y]=np.arange(w)+a-1
    xs=np.zeros(h,int); xs[-1]=M[-1].argmin()
    for y in range(h-1,0,-1): xs[y-1]=B[y,xs[y]]
    return xs
def cost_of(A,B):
    c=ink(A)+ink(B)+2*np.abs(ink(A)-ink(B))+1e-3
    return ndi.gaussian_filter(c,1.5)
def join_h(L,R,ov):
    """L,R same height; last ov cols of L overlap first ov cols of R"""
    c=cost_of(L[:,-ov:],R[:,:ov]); s=vseam(c)
    cols=np.arange(ov)[None,:]; take=(cols>=s[:,None])[...,None]
    mid=np.where(take,R[:,:ov],L[:,-ov:])
    return np.concatenate([L[:,:-ov],mid,R[:,ov:]],1)
def join_v(T,Bm,ov):
    c=cost_of(T[-ov:],Bm[:ov]).T; s=vseam(c)
    rows=np.arange(ov)[:,None]; take=(rows>=s[None,:])[...,None]
    mid=np.where(take,Bm[:ov],T[-ov:])
    return np.concatenate([T[:-ov],mid,Bm[ov:]],0)
def src_block(a,y0,y1,x0,x1,dy):
    H,W=a.shape[:2]; out=np.zeros((y1-y0,x1-x0,4),a.dtype)
    ys=np.arange(y0,y1)-dy; ok=(ys>=0)&(ys<H)
    out[ok]=a[ys[ok]][:,x0:x1]; return out
def run(inp,out,Xc,segs,vov=80):
    a=np.array(Image.open(inp).convert('RGBA')); H,W=a.shape[:2]
    # band including overlaps on both sides: width ADD+2*OV
    parts=[]
    for i,(y0,y1,k,dy) in enumerate(segs):
        ya=max(0,y0-(vov if i>0 else 0)); 
        b=src_block(a,ya,y1,Xc-k-OV,Xc-k+ADD+OV,dy); parts.append(b)
    band=parts[0]
    for p in parts[1:]: band=join_v(band,p,vov)
    assert band.shape[0]==H, band.shape
    left=a[:,:Xc]; right=a[:,Xc:]
    res=join_h(join_h(left,band,OV),right,OV)
    assert res.shape[1]==W+ADD, res.shape
    Image.fromarray(res).save(out)
if __name__=="__main__":
    cfg=json.load(open(sys.argv[1]))
    for c in cfg: run(c['in'],c['out'],c['Xc'],c['segs']); print('ok',c['out'],flush=True)
