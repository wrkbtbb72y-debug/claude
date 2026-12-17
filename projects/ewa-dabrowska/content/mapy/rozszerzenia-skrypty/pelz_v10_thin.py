import sys, numpy as np
from PIL import Image
from scipy import ndimage as ndi
def load(f):
    a=np.array(Image.open(f).convert('RGBA')).astype(float)
    al=a[...,3]/255; return a[...,:3].mean(2)*al+255*(1-al)
def thin(v, up=2, size=3):
    im=Image.fromarray(np.clip(v,0,255).astype(np.uint8))
    big=np.array(im.resize((im.width*up,im.height*up),Image.LANCZOS)).astype(float)
    fp=np.ones((size,size),bool)
    if size>=5: 
        y,x=np.ogrid[-(size//2):size//2+1,-(size//2):size//2+1]; fp=(x*x+y*y)<=(size//2)**2+0.5
    big=ndi.grey_dilation(big,footprint=fp)
    return np.array(Image.fromarray(np.clip(big,0,255).astype(np.uint8)).resize(im.size,Image.LANCZOS)).astype(float)
if __name__=='__main__':
    v=load(sys.argv[1]); up=int(sys.argv[3]); size=int(sys.argv[4])
    t=thin(v,up,size)
    Image.fromarray(np.clip(t,0,255).astype(np.uint8)).save(sys.argv[2])
