# Obrysy Pełzaczy narysowane przez Piotra na zdjęciu (Figma 1211:439-441) przeniesione na zbocze z grafiki 1211:443.
# Kształt: przesunięcie, skala i obrót; stopa i koniec ogona trafiają na linię zbocza. Układ 320 x 195.2.
import json,re,sys,numpy as np
P={ # punkty z Figmy: stopa, 2 uchwyty, czubek, ... , koniec ogona (współrzędne ramki ze zdjęciem)
'lewy':((57.5,244.345),"88 134.151 138 -3.348 0 17.152 0 17.152 0 17.152 38.167 -19.356 103 14.155 120.845 23.378 169.553 71.965 198.5 81.155 230 91.155 267 102.154 337.5 98.152"),
'środkowy':((398.5,216.827),"64.5 92.673 64.5 -5.327 0 6.173 0 6.173 0 6.173 19.797 -11.808 64.5 13.607 78.381 21.499 92.654 35.931 113.5 51.672 138 70.173 185 71.673 222.5 65.673"),
'prawy':((654.5,169.982),"96.5 124.017 157.5 3.017 0 9.017 0 9.017 0 9.017 49.931 -6.856 93.5 3.518 146 16.018 171.482 57.606 223.5 73.018 285.656 91.433 387.5 73.017 387.5 73.017")}
RIBS=[[(58,26),(70,40),(80,64),(84,89.3)],[(75,32),(88,50),(104,70),(134,79)]]  # w układzie środkowego
RIB1={'lewy':[[(104,42),(126,66),(134,98),(131,128)]],'prawy':[[(114,38),(142,62),(151,92),(143,116)]],'środkowy':RIBS}  # po jednej kresce w bocznych
G=np.array([(0,67.1065),(82.3572,42.7039),(186.0651,18.3026),(317.2275,0)])+[1.3864,126.3512]
t=np.linspace(0,1,4000)[:,None];S=(1-t)**3*G[0]+3*(1-t)**2*t*G[1]+3*(1-t)*t*t*G[2]+t**3*G[3]
sl=lambda x:np.interp(x,S[:,0],S[:,1])
def fit(pts,fx,s,extra=[]):
    f,e=pts[0],pts[-1]; L=np.hypot(*(e-f))*s; F=np.array([fx,sl(fx)])
    i=np.argmin(abs(np.hypot(*(S-F).T)-L)+(S[:,0]<fx)*1e6); E_=S[i]
    a=np.arctan2(*(E_-F)[::-1])-np.arctan2(*(e-f)[::-1]); R=np.array([[np.cos(a),-np.sin(a)],[np.sin(a),np.cos(a)]])*s
    def T(q):
        q=F+(np.asarray(q,float)-f)@R.T
        if fx<q[0]<E_[0]: q[1]+=sl(q[0])-np.interp(q[0],[F[0],E_[0]],[F[1],E_[1]])  # wypukłość zbocza
        return q
    return [T(p) for p in pts],[[T(p) for p in r] for r in extra],np.degrees(a)
d=lambda p:f'M{p[0][0]:.2f} {p[0][1]:.2f}'+''.join('C'+' '.join(f'{x:.2f} {y:.2f}' for x,y in p[i:i+3]) for i in range(1,len(p),3))
def make(cfg):
    o=''
    for n,(fx,s,ribs) in cfg.items():
        v=np.array(P[n][1].split(),float).reshape(-1,2); p,r,a=fit(v,fx,s,RIB1[n] if ribs else [])
        low=max(q[1]-sl(q[0]) for i in range(1,len(p),3) for u in np.linspace(0,1,40) for q in [(1-u)**3*p[i-1]+3*(1-u)**2*u*p[i]+3*(1-u)*u*u*p[i+1]+u**3*p[i+2]] if q[0]>=fx)
        print(n,'obrót %.1f'%a,'pod zboczem %.2f px'%low,'x %.0f-%.0f'%(p[3][0],p[-1][0]))
        o+=f'<g id="Pełzacz {n}">'+''.join(f'<path id="kreska" opacity=".7" d="{d(q)}"/>' for q in r)+f'<path id="obrys" d="{d(p)}"/></g>'
    return '<svg xmlns="http://www.w3.org/2000/svg" width="320" height="195.2" viewBox="0 0 320 195.2" fill="none"><g stroke="#1B1B1B" stroke-width="1.4933" stroke-linecap="round" stroke-linejoin="round">'+o+'</g></svg>'
k=.3
V={'a':make({'lewy':(46.9,102.08/337.5,0),'środkowy':(128,160.85/222.5,1),'prawy':(245.5,.25,0)}),
   'b':make({n:(13+(P[n][0][0]+float(P[n][1].split()[0])-57.5)*k,k,0) for n in P}),
   'c':make({'lewy':(32,.26,0),'środkowy':(127,.68,0),'prawy':(244,.25,0)}),
   'd':make({'lewy':(32,.26,1),'środkowy':(127,.68,1),'prawy':(244,.25,1)})}  # środkowy największy
M='<g fill="none" stroke="#1B1B1B" stroke-width="1.4933" stroke-linecap="round" stroke-linejoin="round"><path id="góra" transform="translate(1.386 1.291)" d="M0 106.7585C18.3013 91.5079 39.6533 67.1053 61.0052 45.7533C68.6312 50.9385 74.4263 56.125 80.8325 61.6151C97.6079 39.6533 118.9598 12.2013 143.3624 0C153.4279 8.5408 161.6638 21.352 170.8144 31.7224C178.1354 27.452 183.0157 23.7915 188.5058 20.7421C216.5677 45.7533 253.1716 76.2559 317.2275 100.6585"/><path id="kreski na górze" opacity=".55" transform="translate(58.426 15.017)" d="M71.0707 7.626L80.2214 11.2865M95.4733 0L87.8473 6.7099M107.6746 16.7766L96.998 19.826M8.5408 45.7533L0 50.6348M135.1266 19.826L143.6674 27.1458"/><path id="zbocze" transform="translate(1.386 126.351)" d="M0 67.1065C82.3572 42.7039 186.0651 18.3026 317.2275 0"/></g>'
import os; out=sys.argv[1]; os.makedirs(out,exist_ok=True)
for q,s in V.items():
    open(f'{out}/{q}-nakladka.svg','w').write(s); open(f'{out}/{q}.svg','w').write(s.replace('fill="none">','fill="none">'+M,1))
