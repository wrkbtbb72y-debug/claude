# Faktura pogniecionego papieru (biały PNG z przezroczystością).
# Uruchom: python3 faktura-papieru.py 3 [pierwsza|drobna] [wysokość, domyślnie 1500] (wynik: /tmp/papier/papier-<wersja>-<wysokość>.png; wymaga numpy, scipy, Pillow)
import numpy as np
from scipy.spatial import Delaunay
from scipy.interpolate import LinearNDInterpolator
from scipy.ndimage import gaussian_filter, zoom
from PIL import Image
import sys
WER=sys.argv[2] if len(sys.argv)>2 else "pierwsza"
SKALE={"pierwsza":((360,1,.9),(170,.55,.8),(80,.28,.45)),  # skala z 2.01.2027
 "drobna":((150,1,.8),(78,.55,.8),(40,.28,.45))}           # drobniejsze, gęstsze zagięcia (Piotr 2.01.2027)
WYS=int(sys.argv[3]) if len(sys.argv)>3 else 1500
W,H=2440,WYS+40
r=np.random.default_rng(int(__import__("sys").argv[1]))
Y,X=np.mgrid[0:H,0:W].astype(np.float32)
def smooth(s):
    a=gaussian_filter(r.standard_normal((H//4,W//4)),s/4,mode="wrap");a/=a.std();return zoom(a,4,order=1)[:H,:W]
wx,wy=smooth(70),smooth(70)
light=np.array([-.75,-.66])
shade=np.zeros((H,W));crease=np.zeros((H,W))
for cell,amp,w in SKALE[WER]:
    n=int((W+2*cell)*(H+2*cell)/cell**2)
    p=np.c_[r.uniform(-cell,W+cell,n),r.uniform(-cell,H+cell,n)]
    p=np.r_[p,[[-3*cell,-3*cell],[W+3*cell,-3*cell],[-3*cell,H+3*cell],[W+3*cell,H+3*cell]]]
    h=r.standard_normal(len(p))*cell
    z=LinearNDInterpolator(Delaunay(p),h)(X+wx*cell*.045,Y+wy*cell*.045)
    gy,gx=np.gradient(z)
    s=np.tanh((gx*light[0]+gy*light[1])*.6)
    s=gaussian_filter(s,cell*.009+.9)
    # strength varies over the sheet so some areas stay calm
    m=np.clip(.55+.35*smooth(260),.12,1)
    shade+=w*s*m
    z2=gaussian_filter(z,1.5);lap=-(np.gradient(np.gradient(z2)[0])[0]+np.gradient(np.gradient(z2)[1])[1])
    crease+=w*np.clip(lap/(np.percentile(np.abs(lap),99.5)+1e-6),0,1)*m
shade=(shade-shade.mean())/shade.std()
fib=gaussian_filter(r.standard_normal((H,W)),.7);fib/=fib.std()
a=.030+.017*shade+.035*crease+.0095*fib
a=(4*np.clip(a,0,.13))[20:-20,20:-20];W,H=2400,WYS
A=np.floor(a*255+r.uniform(0,1,(H,W))).astype(np.uint8)
L=np.full_like(A,255)
Image.merge("LA",(Image.fromarray(L),Image.fromarray(A))).save(f"/tmp/papier/papier-{WER}-{WYS}.png",optimize=True)
print(A.mean()/255,A.max()/255)
