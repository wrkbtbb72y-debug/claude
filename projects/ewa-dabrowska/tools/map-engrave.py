"""Zamienia zrzut widoku 3D z Google Maps w grafikę w stylu ryciny (papier, kreskowanie, okrągłe korony drzew,
tarcza-znacznik). Użyte 2026-12-01 do kafelka lokalizacji pracy „Herd” na /prace (sekcja Locations).

Użycie: python3 -I map-engrave.py <zrzut.webp|png> <wynik.jpg> [x0,y0,x1,y1 kadru] [x,y znacznika] [prostokąty do wymazania "x0,y0,x1,y1;..."]
Bez opcji = wartości dla Herd. Słoneczny Stwór (2026-12-05):
  python3 -I map-engrave.py laki.webp out.jpg 491,150,2000,1093 1250,705 "1060,655,1240,720;1225,650,1275,715;1265,660,1450,708"
Do dostosowania przy nowym miejscu (wartości w pikselach zrzutu):
  - lista prostokątów do wymazania (napisy i ikony Google) w pętli `for x0,y0,x1,y1 in [...]`,
  - `y0=330` - górna krawędź kadru (kadr ma proporcje 1,6 : 1),
  - położenie znacznika (x, y w zrzucie) - 4. argument.
Kłos (2026-12-05) - z maską Bugu (6. argument; maska z floodFill po pyrMeanShift od punktów na rzece, przycięta korytarzem):
  python3 -I map-engrave.py klos.webp out.jpg 0,250,1792,1370 603,822 "<prostokąty z napisami>" ../content/mapy/masks/klos-water.png
Herd - drugie ujęcie (2026-12-08, warstwa Pełzaczy jako placeholder). "-" w miejscu znacznika = bez znacznika; 6. argument "-" = bez
maski wody; 7. = maska zabudowy. Zrzut miał niebieski odcień - przed skryptem balans bieli R x1,08, B x0,86:
  python3 -I map-engrave.py herd2-wb.png out.jpg 240,170,1320,845 - "752,448,812,490;522,628,550,655;650,643,676,670;1008,650,1130,680" - ../content/mapy/masks/herd2-village.png
Od 2026-12-05 rozpoznaje też wodę (poziome kreski, gęstsze ku horyzontowi) i suchą łąkę (pasy jak trawa).
Wynik ma 2x rozdzielczość zrzutu (3000 px dla zrzutu 1500 px). Wymaga: numpy, scipy, scikit-image, opencv-python-headless, pillow.
"""
import numpy as np, sys, cv2
from scipy import ndimage as ndi
from skimage import segmentation, color, filters, exposure
src=cv2.cvtColor(cv2.imread(sys.argv[1]),cv2.COLOR_BGR2RGB) if not sys.argv[1].endswith('webp') else None
from PIL import Image
src=np.asarray(Image.open(sys.argv[1]).convert('RGB')).copy()
H,W,_=src.shape
# 1) remove Google labels/icons by inpainting
mask=np.zeros((H,W),np.uint8)
ERASE=[(525,722,780,778),(770,700,830,780),(328,1018,362,1052),(500,1064,535,1098),(1040,1135,1255,1188)]
if len(sys.argv)>5: ERASE=[tuple(int(v) for v in r.split(',')) for r in sys.argv[5].split(';')]
for x0,y0,x1,y1 in ERASE:
    mask[y0:y1,x0:x1]=255
src=cv2.inpaint(src,mask,9,cv2.INPAINT_TELEA)
CX0,CY0,CX1,CY1=0,330,W,330+int(W/1.6)
if len(sys.argv)>3: CX0,CY0,CX1,CY1=(int(v) for v in sys.argv[3].split(','))
MX,MY=800,752
NOMARK=len(sys.argv)>4 and sys.argv[4]=='-'  # "-" = bez znacznika
if len(sys.argv)>4 and not NOMARK: MX,MY=(int(v) for v in sys.argv[4].split(','))
img=src[CY0:CY1,CX0:CX1].astype(float)/255
S=2
img=cv2.resize(img,((CX1-CX0)*S,(CY1-CY0)*S),interpolation=cv2.INTER_CUBIC)
h,w,_=img.shape
hsv=color.rgb2hsv(np.clip(img,0,1)); lab=color.rgb2lab(np.clip(img,0,1))
L=lab[...,0]/100
sm=cv2.bilateralFilter((img*255).astype(np.uint8),15,40,9).astype(float)/255
Ls=color.rgb2lab(sm)[...,0]/100
r,g,b=sm[...,0],sm[...,1],sm[...,2]
sat=hsv[...,1]
green=(g>r*1.04)&(g>b*1.08)
texture=ndi.gaussian_filter(np.abs(L-ndi.gaussian_filter(L,3)),4)
grass=green&(Ls>0.50)&(texture<0.05)
grass=ndi.binary_opening(grass,iterations=4); grass=ndi.binary_closing(grass,iterations=4)
roof=(r>g*1.1)&(r>b*1.1)&(sat>0.18)
roof=ndi.binary_opening(roof,iterations=1)
veg=(green|((Ls<0.45)&(sat>0.15)))&~ndi.binary_dilation(roof,iterations=2)
H_=hsv[...,0]; V_=hsv[...,2]
smh=color.rgb2hsv(np.clip(sm,0,1))
water=(texture<0.035)&((smh[...,0]>0.8)|(smh[...,0]<0.07))&(smh[...,1]<0.2)&(smh[...,2]>0.3)&(smh[...,2]<0.62)
water=ndi.binary_opening(water,iterations=3); water=ndi.binary_closing(water,iterations=6)
lab_,n_=ndi.label(water); sz=ndi.sum(water,lab_,range(1,n_+1)); water=np.isin(lab_,1+np.where(sz>0.01*water.size)[0])
water=ndi.binary_fill_holes(water)
if len(sys.argv)>6 and sys.argv[6]!='-':  # gotowa maska wody (PNG w rozmiarze zrzutu, biały = woda) - gdy kolor rzeki nie odróżnia się od łąk
    wm=np.asarray(Image.open(sys.argv[6]).convert('L'))[CY0:CY1,CX0:CX1]>127
    water=cv2.resize(wm.astype(np.uint8),(w,h),interpolation=cv2.INTER_NEAREST)>0
meadow=(smh[...,0]>0.07)&(smh[...,0]<0.2)&(smh[...,1]>0.1)&(smh[...,1]<0.4)&(smh[...,2]>0.5)&(texture<0.06)&~water
meadow=ndi.binary_opening(meadow,iterations=3); meadow=ndi.binary_closing(meadow,iterations=6)
veg=(veg|((texture>0.045)&(smh[...,1]<0.25)&(smh[...,2]<0.75)))&~water&~meadow
grass=(grass|meadow)&~water
# gładkie (bez faktury) = pole / łąka, nie las - korony drzew zawsze mają fakturę
smooth=ndi.binary_opening(texture<0.03,iterations=3)
grass=(grass|(smooth&~water&~((sat<0.12)&(Ls>0.55)&~green)))
trees=veg&~grass&(texture>0.03)
trees=ndi.binary_opening(trees,iterations=2); trees=ndi.binary_closing(trees,iterations=4)
road=(sat<0.12)&(Ls>0.55)&~green
if len(sys.argv)>7:  # maska zabudowy (PNG w rozmiarze zrzutu, biały = wieś): tylko ciemne drzewa, ogródki jako trawa, domy z konturem
    vm=np.asarray(Image.open(sys.argv[7]).convert('L'))[CY0:CY1,CX0:CX1]>127
    vm=cv2.resize(vm.astype(np.uint8),(w,h),interpolation=cv2.INTER_NEAREST)>0
    trees=trees&~(vm&~ndi.binary_opening(Ls<0.40,iterations=3))
    grass=grass|(vm&green&~trees&~roof)
    slate=vm&~green&(sat<0.18)&(Ls>0.36)&(Ls<0.62)  # szare dachy (łupek)
    house=vm&~trees&~green&(((Ls>0.70)&(sat<0.22))|roof|slate)
    house=ndi.binary_opening(house,iterations=1)
    lab_,n_=ndi.label(house); sz=ndi.sum(house,lab_,range(1,n_+1)); house=np.isin(lab_,1+np.where((sz>40)&(sz<6000))[0])  # bez długich pasów drogi
    grass=grass&~house
else: house=slate=np.zeros((h,w),bool)
yy,xx=np.mgrid[0:h,0:w]
def hatch(angle,period,width,jit=0,seed=1):
    t=np.deg2rad(angle); d=xx*np.cos(t)+yy*np.sin(t)
    if jit: d=d+ndi.gaussian_filter(np.random.RandomState(seed).randn(h,w),10)*jit
    m=np.abs(((d/period)%1)-0.5)*period
    return np.clip(1-(m-width/2),0,1)
ink=np.zeros((h,w))
dark=1-exposure.rescale_intensity(Ls,in_range=(np.percentile(Ls,3),np.percentile(Ls,97)),out_range=(0,1))
# water: horizontal engraved lines, denser toward the horizon + crisp bank line
per=np.clip(4+9*(yy/h),4,13)
wl=np.clip(1-(np.abs(((yy/per)%1)-0.5)*per-0.7),0,1)
ink=np.maximum(ink,wl*water*0.55)
wb=segmentation.find_boundaries(water,mode='inner'); ink=np.maximum(ink,ndi.binary_dilation(wb,iterations=1)*0.95)
# grass: soft parallel stripes like ploughed fields
gr=hatch(25,11,1.4,30,3)*grass*0.38
ink=np.maximum(ink,gr)
# houses/others (not tree, not grass, not road): outlines + light hatch
other=~trees&~grass&~road&~water
e=filters.sobel(ndi.gaussian_filter(Ls,1.2)); e=np.clip((e/np.percentile(e,99.4)-0.4)*2.5,0,1)
ink=np.maximum(ink,e*(~trees)*(~grass)*(~water)*0.9)
ink=np.maximum(ink,hatch(-60,7,1.2)*(other&(dark>0.5))*0.55)
rb2=segmentation.find_boundaries(ndi.binary_closing(roof,iterations=1),mode='inner')
ink=np.maximum(ink,hatch(60,4,1.3)*roof*0.6)
ink=np.maximum(ink,rb2*0.9)
# road edges crisp
rb=segmentation.find_boundaries(ndi.binary_opening(road,iterations=3),mode='inner')
ink=np.maximum(ink,ndi.binary_dilation(rb)*0.7)
# domy z maski zabudowy: papier, dach kreskowany, wyraźny kontur
if house.any():
    ink[house]=0
    ink=np.maximum(ink,hatch(60,4,1.3)*(house&roof)*0.7)
    ink=np.maximum(ink,hatch(-60,5,1.3)*(house&slate)*0.6)
    hb=segmentation.find_boundaries(house,mode='inner'); ink=np.maximum(ink,ndi.binary_dilation(hb)*1.0)

# --- crowns stamped on top (painter's order, top to bottom) ---
rs=np.random.RandomState(7)
tmask=ndi.binary_erosion(trees,iterations=3)
ink[trees]=ink[trees]*0.0
pts=[]
y=0.0
while y<h:
    r=6+20*(y/h)
    step=r*1.25
    x=rs.uniform(0,step)
    while x<w:
        px=int(x+rs.uniform(-0.35,0.35)*step); py=int(y+rs.uniform(-0.35,0.35)*step)
        if 0<=px<w and 0<=py<h and tmask[py,px]: pts.append((py,px,r*rs.uniform(0.8,1.2)))
        x+=step
    y+=step*0.8
pts.sort()
for py,px,r in pts:
    R=int(r*1.6)+3
    y0,y1=max(0,py-R),min(h,py+R); x0,x1=max(0,px-R),min(w,px+R)
    ly,lx=np.mgrid[y0:y1,x0:x1]
    m=np.zeros(ly.shape,bool)
    for k in range(5):
        a=rs.uniform(0,2*np.pi); d=r*0.45 if k else 0
        cx=px+np.cos(a)*d; cy=py+np.sin(a)*d*0.8; rr=r*(0.75 if k else 0.85)
        m|=((lx-cx)**2+((ly-cy)/0.9)**2)<rr**2
    if not m.any(): continue
    edge=m&~ndi.binary_erosion(m,iterations=2 if r>12 else 1)
    ux=(lx-px)/r; uy=(ly-py)/r
    shade=m&((ux*0.45+uy*0.9)>0.15)
    t=np.deg2rad(-45); dd=lx*np.cos(t)+ly*np.sin(t); hl=(np.abs(((dd/4.2)%1)-0.5)*4.2)<0.75
    local=np.zeros(ly.shape)
    local[shade&hl]=0.75
    local[m&((ux*0.45+uy*0.9)>0.6)]=0.35
    local[(ux*0.45+uy*0.9)>0.55]=np.maximum(local[(ux*0.45+uy*0.9)>0.55],0)  
    local[edge]=1.0
    sub=ink[y0:y1,x0:x1]
    sub[m]=local[m]
# atmospheric fade top
fade=np.clip(yy/h*1.3+0.2,0,1)**0.8; ink*=fade
paper=np.array([244,244,243])/255; inkc=np.array([27,27,27])/255; ink=ink*0.62  # paleta strony: prawie biały papier, tusz Night
noise=ndi.gaussian_filter(np.random.RandomState(2).randn(h,w),1.0)*0.008
base=paper+noise[...,None]
out=base*(1-ink[...,None])+inkc*ink[...,None]

out_nomark=out.copy()
# shield marker at the work location
mx,my=(MX-CX0)*S,(MY-CY0)*S
sw,sh_=72,86
ly,lx=np.mgrid[0:h,0:w]
inbox=(np.abs(lx-mx)<=sw/2)&(ly>=my-sh_)&(ly<=my)
tip=(ly>my-sh_*0.35)&(np.abs(lx-mx)>(sw/2)*((my-ly)/(sh_*0.35)))
shield=inbox&~tip
sedge=shield&~ndi.binary_erosion(shield,iterations=3)
shcol=np.array([27,27,27])/255
out[shield]=shcol*0.9+out[shield]*0.1
sh2=shield&(hatch(70,5,1.5)>0.5)&(lx>mx)
out[sh2]=out[sh2]*0.75
out[sedge]=np.array([27,27,27])/255
if NOMARK: out=out_nomark
o=np.clip(out,0,1)
Image.fromarray((o*255).astype(np.uint8)).save(sys.argv[2],quality=92)
