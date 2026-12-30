import numpy as np, json, sys
from shapely.geometry import LineString, Polygon
from shapely.ops import unary_union
def cr(P,n=14):
    P=np.array(P,float);Q=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]);o=[]
    for i in range(1,len(Q)-2):
        p0,p1,p2,p3=Q[i-1:i+3]
        for t in np.linspace(0,1,n,endpoint=False): o.append(.5*((2*p1)+(p2-p0)*t+(2*p0-5*p1+4*p2-p3)*t*t+(3*p1-p0-3*p2+p3)*t**3))
    o.append(P[-1]);return np.array(o)
def rs(L,n):
    d=np.r_[0,np.cumsum(np.hypot(*np.diff(L,axis=0).T))];d/=d[-1];u=np.linspace(0,1,n)
    return np.c_[np.interp(u,d,L[:,0]),np.interp(u,d,L[:,1])]
A=dict(b=[(65,305),(110,280),(165,270),(215,278),(265,305),(320,345),(370,390),(430,428),(510,452),(600,466),(690,468),(775,461)],
 f=[(65,305),(120,292),(170,293),(210,315),(238,355),(252,410),(252,470),(237,533)],g=[(237,533),(330,528),(430,512),(540,492),(650,475),(775,461)])
B=dict(b=[(738,225),(780,215),(830,224),(875,253),(915,295),(960,325),(1010,345),(1080,353),(1140,352),(1208,344)],
 f=[(738,225),(785,229),(825,248),(850,282),(865,322),(864,398)],g=[(864,398),(940,390),(1020,376),(1100,361),(1208,344)])
C=dict(b=[(1250,142),(1310,126),(1370,121),(1440,132),(1500,163),(1560,207),(1630,245),(1710,272),(1800,286),(1900,286),(2000,278)],
 f=[(1250,142),(1330,143),(1400,166),(1445,197),(1465,245),(1465,305),(1447,370)],g=[(1447,370),(1560,361),(1680,338),(1800,310),(1900,293),(2000,278)])
CFG=dict(cut=0,round=.7,droop=0)
def tip(b,f,H):
    c=CFG['cut']*H
    if CFG['droop']:
        R=.75*H
        def bend(L):
            d=np.r_[0,np.cumsum(np.hypot(*np.diff(L,axis=0).T))]; k=np.clip(1-d/R,0,1)**2
            return L+np.c_[k*H*CFG['droop']*.35,k*H*CFG['droop']]
        b,f=bend(b),bend(f)
    if not c: return b,f
    def trim(L):
        d=np.r_[0,np.cumsum(np.hypot(*np.diff(L,axis=0).T))]
        p=np.array([np.interp(c,d,L[:,0]),np.interp(c,d,L[:,1])]); q=np.array([np.interp(c+3,d,L[:,0]),np.interp(c+3,d,L[:,1])])
        return np.vstack([p,L[d>c+1]]),(p-q)/np.hypot(*(p-q))
    b2,tb=trim(b);f2,tf=trim(f);w=np.hypot(*(b2[0]-f2[0]));h=w*CFG['round']
    t=np.linspace(0,1,24)[:,None];p0,p3=f2[0],b2[0];p1,p2=p0+tf*h,p3+tb*h
    cap=(1-t)**3*p0+3*(1-t)**2*t*p1+3*(1-t)*t*t*p2+t**3*p3
    L=np.vstack([f2[::-1],cap[1:-1],b2]); n=int(LineString(L).length/.25); L=rs(L,n)
    m0=int(LineString(f2).length/.25)+int(LineString(cap).length/.5)
    sg=.045*H/.25; k=np.arange(-int(3*sg),int(3*sg)+1); g=np.exp(-k**2/2/sg**2); g/=g.sum(); pad=len(k)//2
    S=np.c_[[np.convolve(np.pad(L[:,j],pad,mode='edge'),g,'valid') for j in (0,1)]].T
    w=np.clip(1.6-np.abs(np.arange(n)-m0)*.25/(.35*H),0,1)[:,None]
    L=L*(1-w)+S*w
    return L[m0:],L[:m0+1][::-1]
def make(S,x,y,sx,sy,ribs,rot=0):
    o=np.array(S['b'][0],float)
    c,s=np.cos(rot),np.sin(rot)
    def T(P):
        P=(np.array(P,float)-o)*[sx,sy]; return P@np.array([[c,s],[-s,c]])+[x,y]
    N=160
    b,f,g=[cr(T(S[k])) for k in 'bfg']
    B_,F_=rs(b,N),rs(f,N);G=rs(g,201);u=np.linspace(0,1,N)[:,None]
    out=[]
    for t,a,e in ribs:
        L=F_*(1-t)+B_*t; tgt=G[int(t**1.35*200)] ; L=L+(tgt-L[-1])*u**2.2
        out.append(L[int(a*N):int(e*N)])
    H=np.ptp(f[:,1]); b,f=tip(b,f,H)
    return dict(b=b,f=f,g=g,r=out,poly=Polygon(np.vstack([b,g[::-1],f[::-1]])).buffer(0))
def path(L,step=6):
    L=(np.array(L)-[187,181])*.888+[186.5,178]; step=min(step,.9) if CFG['cut'] and step==6 else step; n=max(3,int(LineString(L).length/step)+1); P=rs(L,n)
    Q=np.vstack([P[0],P,P[-1]]);d=f"M{P[0][0]:.1f} {P[0][1]:.1f}"
    for i in range(1,n):
        a=Q[i]+(Q[i+1]-Q[i-1])/6;b=Q[i+1]-(Q[i+2]-Q[i])/6
        d+=f"C{a[0]:.1f} {a[1]:.1f} {b[0]:.1f} {b[1]:.1f} {Q[i+1][0]:.1f} {Q[i+1][1]:.1f}"
    return d
def cut(L,m):
    r=LineString(L).difference(m); gs=getattr(r,'geoms',[r]); return [np.array(q.coords) for q in gs if q.length>4]
def run(out_name):
    rb=[(.14,.38,.96),(.33,.28,.97),(.52,.40,.94),(.70,.22,.96),(.86,.36,.88)]
    rs_=[(.24,.42,.95),(.52,.32,.95),(.78,.42,.88)]
    big=make(C,72,144,.338,.47,rb)
    L_=make(A,40,177,.150,.21,rs_)
    R_=make(B,226,122,.215,.30,rs_)
    out=[]
    def P(L,w,o=None,st=6): out.append(f'<path stroke-width="{w}"'+(f' opacity="{o}"' if o else '')+f' d="{path(L,st)}"/>')
    halo=lambda s,d:s['poly'].buffer(d)
    for s,w,m in [(L_,1.62,halo(big,5)),(R_,1.62,halo(big,5)),(big,1.89,Polygon())]:
        for r in s['r']:
            for q in cut(r,m): P(q,1.35,.7)
        for k in 'bfg':
            for q in cut(s[k],m): P(q,w)
    allm=unary_union([halo(big,4),halo(L_,4),halo(R_,4)])
    # hills (Babia Gora) and slope
    hill=cr([(40,150),(62,141),(84,128),(104,117),(120,113),(138,118),(156,115),(176,124),(200,134),(224,143),(250,147),(280,143),(306,134),(334,127)])
    for h in (hill,):
        for q in cut(h,allm): P(q,1.35,.55,9)
    grounds=[[(40,217),(54,215.5),(66,214)],[(100,252.5),(118,252),(136,250.5)],[(229,177),(238,175),(247,173)],[(300,232),(318,227),(334,222)],[(96,236),(116,238.5),(134,250)][:0],[(330,204),(334,203.5)][:0]]
    for g in grounds:
        if g:
            for q in cut(cr(g),allm): P(q,1.5)
    svg='<svg xmlns="http://www.w3.org/2000/svg" width="376" height="356" viewBox="0 0 376 356"><g fill="none" stroke="#1B1B1B" stroke-linecap="round" stroke-linejoin="round">'+''.join(out)+'</g></svg>'
    open(out_name,'w').write(svg)

if __name__=="__main__":
    for i,c in enumerate([dict(cut=0,round=.7,droop=0),dict(cut=.17,round=.7,droop=0),dict(cut=.3,round=.68,droop=0),dict(cut=.45,round=.66,droop=0),dict(cut=.27,round=.75,droop=.16)]):
        CFG.update(c); run(f'v{i}.svg')
