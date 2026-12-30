import re,json,numpy as np
s=open('/home/user/claude/projects/ewa-dabrowska/content/grafiki/statement/pelzacze-desktop.svg').read()
body=re.search(r'<svg[^>]*>(.*)</svg>',s,re.S).group(1)
paths=re.findall(r'<path[^>]*></path>',body); base=''.join(paths[:3])  # gora, kreski na gorze, zbocze
head=body.split('<path')[0]
K=1.18622
B=np.array([(9.643,346.357),(74.732,327.071),(156.695,307.786),(260.356,293.321)])*K+[-10.139,-229.489]
t=np.linspace(0,1,600)[:,None]; S=(1-t)**3*B[0]+3*(1-t)**2*t*B[1]+3*(1-t)*t*t*B[2]+t**3*B[3]
sy=lambda x:np.interp(x,S[:,0],S[:,1])
SH={'std':dict(back=[(-.45,.40),(-.29,.50),(-.09,.55),(.05,.41),(.20,.26),(.36,.035),(1,0)],front=[(-.45,.40),(-.25,.465),(-.06,.44),(0,.27),(.035,.17),(.02,.08),(0,0)]),
 'sierp':dict(back=[(-.48,.47),(-.24,.62),(.02,.52),(.12,.34),(.20,.20),(.34,.03),(.72,0)],front=[(-.48,.47),(-.18,.56),(.0,.38),(0,0)])}
RIB=[[(-.02,.40),(.09,.29),(.13,.14),(.17,.012)],[(.07,.32),(.17,.20),(.26,.07),(.46,.012)]]
def pt(L,x0,h,p): x=x0+p[0]*L; return f'{x:.2f} {sy(x0+max(0,p[0])*L)-(0 if p[0]>0 else -(sy(x0+p[0]*L)-sy(x0))*.6)-p[1]*L*h:.2f}'
def curve(P,*a): return 'M'+pt(*a,P[0])+''.join('C'+' '.join(pt(*a,q) for q in P[i:i+3]) for i in range(1,len(P),3))
def crawl(name,x0,L,h,ribs,sh='std'):
    a=(L,x0,h); o=f'<g id="{name}">'
    for r in RIB[:ribs]: o+=f'<path id="kreska" stroke-width="1.4" opacity=".7" d="{curve(r,*a)}"/>'
    o+=f'<path id="brzuch" stroke-width="1.4" d="{curve(SH[sh]["front"],*a)}"/><path id="grzbiet" stroke-width="1.4" d="{curve(SH[sh]["back"],*a)}"/>'
    return o+'</g>'
Nm=['Pełzacz lewy','Pełzacz środkowy','Pełzacz prawy']
same=[(38,46),(134,46),(222,38)]; big=[(44,66),(139,66),(229,54)]; one=[(24,34),(122,104),(256,34)]
V=[('1. Sam kontur','bez kresek w środku',same,1.2,0,'std'),('2. Jedna kreska','kontur i jedna kreska w środku',same,1.2,1,'std'),('3. Dwie kreski','kontur i dwie kreski w środku',same,1.2,2,'std'),
('4. Większe','sam kontur, większe postacie',big,1.2,0,'std'),('5. Jeden duży','duży z dwiema kreskami, dwa małe',one,1.05,None,'std'),('6. Ostre łuki','najprostszy kształt, krótki ogon',big,1.05,0,'sierp')]
out=[]
for n,d,pos,h,r,sh in V:
    g=''.join(crawl(Nm[i],x,L,h,(2 if i==1 else 0) if r is None else r,sh) for i,(x,L) in enumerate(pos))
    w='<svg xmlns="http://www.w3.org/2000/svg" width="320" height="195.2" viewBox="0 0 300 183" fill="none">'
    G='<g fill="none" stroke="#1B1B1B" stroke-linecap="round" stroke-linejoin="round">'
    ov=w+G+g+'</g></svg>'
    full=w+head+base+'</g></g>'+G+g+'</g></svg>'
    out.append([n,d,full,ov])
json.dump(out,open('/tmp/w/simp.json','w'),ensure_ascii=False); print([len(x[3]) for x in out])
