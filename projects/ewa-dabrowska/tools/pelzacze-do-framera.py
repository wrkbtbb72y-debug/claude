# Pełzacze (Figma 1221:2) w formatach miejsc we Framerze. Źródło: content/grafiki/pelzacze-obrys-piotra/d-*.svg
# Uruchom w folderze projektu: python3 tools/pelzacze-do-framera.py
import re
G='content/grafiki/'
s=open(G+'pelzacze-obrys-piotra/d-srodkowy-najwiekszy-z-kreskami.svg').read()
P=[]  # (d, przesunięcie, opacity)
for t in re.findall(r'<path [^>]*>',s):
    g=lambda k,z:(re.search(k,t) or [0,z])[1]
    P.append((g(r' d="([^"]+)"',''),g(r'translate\(([^)]+)\)','0 0'),g(r'opacity="([^"]+)"','')))
assert len(P)==10,len(P)
def paths(w,wi,mask=False):  # grubości: obrys, kreski
    return ''.join(f'<path stroke-width="{wi if o else w}"'+(' vector-effect="non-scaling-stroke"' if mask else '')+(f' opacity="{o}"' if o and not mask else '')+(f' transform="translate({m})"' if m!='0 0' else '')+f' d="{d}"/>' for d,m,o in P)
def grp(k,x,y,w,wi,mask=False):
    c='#000' if mask else '#1B1B1B'
    if not mask: w,wi=round(w/k,4),round(wi/k,4)
    return f'<g fill="none" stroke="{c}" stroke-linecap="round" stroke-linejoin="round" transform="translate({x:.3f} {y:.3f}) scale({k:.5f})">{paths(w,wi,mask)}</g>'
def svg(f,w,h,body,vb=None): open(G+f,'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="{vb or f"0 0 {w} {h}"}" fill="none">{body}</svg>')
k=261/317.23; svg('hover-lista/pelzacze.svg',376,356,grp(k,188-160*k,178-97.4*k,1.55,1.35))
for n,w,h,g in (('desktop',300,183,1.4),('tablet',260,159,1.4),('phone',220,134,1.3)): svg(f'statement/pelzacze-{n}.svg',w,h,grp(w/320,0,0,g,g))
k=250.713/317.2275; svg('pelzacze-graphic-270x356.svg',270,356,grp(k,9.643-1.386*k,278.857-108.05*k,1.5,1.35))
k=262.84/317.2275
for n,w,wi in (('',1.53,1.41),('-phone',1.26,1.15)):
    svg(f'kafelki-locations/ramka/kafelek-pelzacze{n}-ramka.svg',215,132,'<svg width="222" height="146" x="234.66" y="153" overflow="visible" preserveAspectRatio="none" viewBox="0 0 278 182">'+grp(k,7.582-1.386*k,101.111-108.05*k,w,wi,True)+'</svg>','238 161 215 132')
