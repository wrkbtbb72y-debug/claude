# Tło okładki 14:5: zdjęcie Słonecznego Stwora poszerzone w lewo fragmentem drzew z prawej strony tego samego zdjęcia.
# Użycie: python3 okladka-tlo.py full.jpg wynik.jpg   (full.jpg = 4096x3007 z Framera, 31w7UqUoXKOGNIm9733Q7S2UPqc.jpg)
import sys
from PIL import Image
im=Image.open(sys.argv[1]).convert('RGB');W,H=im.size
X,OV=2800,210
ch=im.crop((X,0,W,H));E=ch.width-OV
o=Image.new('RGB',(W+E,H));o.paste(im,(E,0))
m=Image.new('L',(ch.width,1),255)
for i in range(OV):
    t=i/(OV-1);m.putpixel((E+i,0),round(255*(1-t*t*(3-2*t))))
o.paste(ch,(0,0),m.resize((ch.width,H)))
o=o.resize((4096,round(4096*H/o.width)),Image.LANCZOS);o.save(sys.argv[2],quality=93,subsampling=0)
print(o.size,'poszerzenie',E,'px z',W+E)
