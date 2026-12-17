import sys, numpy as np
from PIL import Image
from scipy import ndimage as ndi
sys.path.insert(0,__import__('os').path.dirname(__file__)); from pelz_v10_thin import load
rng=np.random.default_rng(int(sys.argv[3]) if len(sys.argv)>3 else 7)
v=load(sys.argv[1]); H,W=v.shape
D=(255-v)/255.0
def patch(y0,y1,x0,x1,scale=1.0,flip=False):
    p=Image.fromarray(np.clip(v[y0:y1,x0:x1],0,255).astype(np.uint8))
    if scale!=1: p=p.resize((int(p.width*scale),int(p.height*scale)),Image.LANCZOS)
    if flip: p=p.transpose(Image.FLIP_LEFT_RIGHT)
    return (255-np.array(p).astype(float))/255.0
def vseam(cost):  # min-cost top-to-bottom path, returns x per row
    h,w=cost.shape; M=cost.copy(); B=np.zeros((h,w),int)
    for y in range(1,h):
        prev=M[y-1]; l=np.r_[np.inf,prev[:-1]]; r=np.r_[prev[1:],np.inf]
        st=np.stack([l,prev,r]); a=st.argmin(0); M[y]+=st[a,np.arange(w)]; B[y]=np.arange(w)+a-1
    xs=np.zeros(h,int); xs[-1]=M[-1].argmin()
    for y in range(h-1,0,-1): xs[y-1]=B[y,xs[y]]
    return xs
def band(src, sc, y_top, h_band, ov=160):
    """horizontal strip of meadow tiles joined along min-cost seams"""
    L=np.zeros((h_band,W)); x=-int(rng.integers(0,300)); i=0; filled=None
    order=rng.permutation(len(src)*4)%len(src)
    while x<W:
        y0,y1,x0,x1=src[order[i%len(order)]]
        p=patch(y0,y1,x0,x1,sc,flip=bool(rng.integers(0,2)))
        dy=int(rng.integers(0,max(1,p.shape[0]-h_band)))
        p=p[dy:dy+h_band]
        if p.shape[0]<h_band: p=np.pad(p,((0,h_band-p.shape[0]),(0,0)))
        w=p.shape[1]; xs0,xe0=max(0,x),min(W,x+w); pp=p[:,xs0-x:xe0-x]
        if filled is None:
            L[:,xs0:xe0]=pp; filled=xe0
        else:
            o0=xs0; o1=min(filled,xe0)
            cost=L[:,o0:o1]+pp[:,:o1-o0]+1e-3
            cost=ndi.gaussian_filter(cost,2)
            s=vseam(cost)
            cols=np.arange(o0,o1)[None,:]
            take=cols>=(o0+s)[:,None]
            L[:,o0:o1]=np.where(take,pp[:,:o1-o0],L[:,o0:o1])
            L[:,o1:xe0]=pp[:,o1-o0:]
            filled=xe0
        x+=w-ov; i+=1
    return L
src=[(1330,1590,1850,2950),(1380,1600,2050,2900),(1340,1590,1900,2700),(1360,1600,2300,3000)]
E=np.zeros_like(D)
b1=band(src,1.10,1460,230); b2=band(src,1.22,1650,260)
E[1460:1690]=b1
# join b2 under b1 along a min-cost horizontal seam in their 40px overlap
ov0=1650; ov1=1690
cost=ndi.gaussian_filter(E[ov0:ov1]+b2[:ov1-ov0]+1e-3,2).T
s=vseam(cost)  # per column, row index
rows=np.arange(ov0,ov1)[:,None]
take=rows>=(ov0+s)[None,:]
E[ov0:ov1]=np.where(take,b2[:ov1-ov0],E[ov0:ov1]); E[ov1:1910]=b2[ov1-ov0:]
# foreground features (darker wins)
def feat(y0,y1,x0,x1,sc,flip,y,x,f=30):
    p=patch(y0,y1,x0,x1,sc,flip); h,w=p.shape
    wy=np.minimum(1,np.minimum(np.arange(h)+1,h-np.arange(h))/f); wx=np.minimum(1,np.minimum(np.arange(w)+1,w-np.arange(w))/f)
    p=p*np.outer(wy,wx); ys,ye,xs,xe=y,min(H,y+h),x,min(W,x+w)
    E[ys:ye,xs:xe]=np.maximum(E[ys:ye,xs:xe],p[:ye-ys,:xe-xs])
feat(1420,1625,1615,1870,1.30,True , 1600, 120)
feat(1420,1625,1615,1870,1.15,False, 1640,2380)
feat(1450,1560, 950,1160,1.25,False, 1665, 640)
feat(1450,1560, 950,1160,1.20,True , 1690,1650)
feat(1450,1500, 180, 260,1.4 ,False, 1730,1150)
feat(1440,1480,1890,1930,1.4 ,True , 1750,2050)
yy=np.arange(H)[:,None].astype(float); xx=np.arange(W)[None,:].astype(float)
n2=ndi.gaussian_filter1d(rng.normal(0,1,W),25); n2=n2/np.abs(n2).max()
top=np.clip((yy-1460)/70,0,1)
bot=np.clip((1880+22*n2[None,:]-yy)/45,0,1)
right=np.clip((3200-xx)/320,0,1)**1.3
E=E*top*bot*right
out=np.maximum(D,E)
Image.fromarray(np.clip(255-out*255,0,255).astype(np.uint8)).save(sys.argv[2])
