// Głowa podąża za kursorem: wspólny silnik dla Ewy (About) i Słonecznego Stwora (Work).
// Zasada dla obu postaci: kursor -> cel (yaw w poziomie, pitch w pionie, -1..1) -> sprężyny (opóźnienie)
// -> każdy punkt głowy przesuwa się tym mocniej, im bardziej jest „z przodu” (rysy twarzy bardziej niż obrys),
// cała głowa lekko się przechyla, a połączenie z szyją / tułowiem płynnie przechodzi w nieruchome ciało.
const GK={
  // tempo wspólne dla obu postaci (sprężyny krytycznie tłumione; większe w = szybciej)
  W_HEAD:7, W_LAG:4.5, W_EYES:16,
  // jak daleko trzeba odsunąć kursor (w px strony 1200 px), żeby głowa skręciła w ok. 70 %
  REACH_X:260, REACH_Y:300,
};
// mapowanie wszystkich punktów ścieżki (M/L/C/Z, współrzędne bezwzględne) - krzywe zostają gładkie
function mapPath(d,f){
  const tok=d.match(/[MLCZ]|-?\d*\.?\d+(?:e-?\d+)?/g);let out='',i=0,cmd='';
  while(i<tok.length){
    if(/[MLCZ]/.test(tok[i])){cmd=tok[i++];out+=cmd+' ';if(cmd==='Z')continue;}
    const x=parseFloat(tok[i++]),y=parseFloat(tok[i++]);const p=f(x,y);out+=p[0].toFixed(2)+' '+p[1].toFixed(2)+' ';
  }
  return out.trim();
}
const gkClamp=(x,a,b)=>Math.max(a,Math.min(b,x));
const gkSmooth=x=>{x=gkClamp(x,0,1);return x*x*(3-2*x);};
function gkSpring(w){return {x:0,v:0,w,step(target,dt){const a=this.w*this.w*(target-this.x)-2*this.w*this.v;this.v+=a*dt;this.x+=this.v*dt;}};}
// obrót punktu wokół osi
function gkRot(x,y,px,py,a){const c=Math.cos(a),s=Math.sin(a),dx=x-px,dy=y-py;return [px+dx*c-dy*s,py+dx*s+dy*c];}

// punkt na kuli (środek C, promienie R) obrócony o yaw i pitch; depth = dodatkowe wysunięcie (np. czubek nosa)
function gkSphere(x,y,C,R,s,P,depth){
  const u=(x-C[0])/R[0],v=(y-C[1])/R[1];const z=Math.sqrt(Math.max(0.02,1-u*u-v*v))+depth;
  const a=s.yaw*P.yawDeg*Math.PI/180,b=s.pitch*P.pitchDeg*Math.PI/180;
  const u1=u*Math.cos(a)+z*Math.sin(a),z1=-u*Math.sin(a)+z*Math.cos(a);
  const v1=v*Math.cos(b)+z1*Math.sin(b);
  return [C[0]+R[0]*(u1-P.comp*Math.sin(a)),C[1]+R[1]*(v1-P.comp*Math.sin(b))];
}
// ---------- EWA ----------
// indeksy z BODY (data.js): 0 owal twarzy, 2 obrys czubka głowy, 1 grzywka, 3-6 pasma, 7-8 boki włosów,
// 9-10 kucyk/kok, 11-12 uszy, 13-14 kolczyki, 15-16 brwi, 17-18 oczy (zastąpione mruganiem), 19 nos, 20 usta, 21-22 szyja
const EWA_RIG={
  C:[82.7,28],R:[16,19],pivot:[82.7,46],
  yawPx:2.4,pitchPx:1.3,shift:[0.5,0.35],rollDeg:2.5,
  kinds:{0:'oval',2:'shell',1:'hair',3:'hair',4:'hair',5:'hair',6:'hair',7:'hair',8:'hair',9:'bun',10:'bun',11:'ear',12:'ear',13:'ring',14:'ring',15:'brow',16:'brow',19:'nose',20:'surf',21:'neck',22:'neck'},
  // perspektywa rysów: punkty leżą na kuli i obracają się o kąt (yaw w poziomie, pitch w pionie);
  // dzięki temu oko po dalszej stronie się zwęża, a nos i usta wyginają się. comp zmniejsza samo przesunięcie.
  sphere:{yawDeg:22,pitchDeg:14,comp:0.6,noseDepth:0.25},
  eyeYawPx:0.45,eyePitchPx:0.3, featureSoft:0.55, eyesOnlyYawPx:0.75,eyesOnlyPitchPx:0.45,
};

// Rysy Ewy jako sztywne elementy na obracającej się głowie (poprawka 30.12): każde oko, brew i nos ma swój punkt
// zaczepienia na kuli, a sam kształt zmienia się tylko o lokalne skrócenie perspektywiczne (afinicznie), więc oko
// nie wykrzywia się w środku. Nos: grzbiet leży na twarzy, czubek jest wysunięty do przodu, więc przy obrocie
// linia nosa się wygina i obraca (czubek idzie w stronę obrotu), a nie tylko przesuwa.
function ewaSurf(x,y,st,depth){const R=EWA_RIG;const q=gkSphere(x,y,R.C,R.R,st,R.sphere,depth||0);
  return gkRot(q[0]+st.yaw*R.shift[0],q[1]+st.pitch*R.shift[1],R.pivot[0],R.pivot[1],st.yaw*R.rollDeg*Math.PI/180);}
// soft (0..1): jak mocno kształt skraca się i pochyla (1 = pełna perspektywa kuli; rysunek wygląda lepiej przy mniejszej)
function ewaAffine(A,st,soft){const sf=soft??EWA_RIG.featureSoft,e=0.4,a=ewaSurf(A[0],A[1],st),px=ewaSurf(A[0]+e,A[1],st),py=ewaSurf(A[0],A[1]+e,st);
  const J0=[(px[0]-a[0])/e,(py[0]-a[0])/e,(px[1]-a[1])/e,(py[1]-a[1])/e];const J=[1-(1-J0[0])*sf,J0[1]*sf,J0[2]*sf,1-(1-J0[3])*sf];
  return {a,J,map:(x,y)=>{const dx=x-A[0],dy=y-A[1];return [a[0]+J[0]*dx+J[1]*dy,a[1]+J[2]*dx+J[3]*dy];}};}
function gkBBoxC(d){const n=d.match(/-?\d*\.?\d+/g).map(Number);let x0=1e9,x1=-1e9,y0=1e9,y1=-1e9;for(let i=0;i<n.length;i+=2){x0=Math.min(x0,n[i]);x1=Math.max(x1,n[i]);y0=Math.min(y0,n[i+1]);y1=Math.max(y1,n[i+1]);}return [(x0+x1)/2,(y0+y1)/2];}
const EWA_NOSE={top:[82.7,27.5],tipY:34,d0:0.05,d1:0.26};
function ewaNose(d,st){const N=EWA_NOSE,F=ewaAffine(N.top,st);
  return mapPath(d,(x,y)=>{const dep=N.d0+(N.d1-N.d0)*gkSmooth((y-N.top[1])/(N.tipY-N.top[1]));
    const p=F.map(x,y),q1=ewaSurf(x,y,st,dep),q0=ewaSurf(x,y,st,0);return [p[0]+q1[0]-q0[0],p[1]+q1[1]-q0[1]];});}

// ---- Ewa wg rysunków Piotra (30.12, 9 pozycji): mocny obrót, rysy wyraźnie przesunięte w stronę obrotu,
// owal twarzy przesuwa się mniej niż rysy, a obrys włosów najmniej. Nos: przy obrocie w prawo czubek ucieka w prawo
// i haczyk odwraca się w lewo (">"), w lewo - mocno skośny z haczykiem w prawo; w górę krótki (widać spód nosa)
// i pojawia się linia pod brodą; w dół nos dłuższy, a powieki opadają (oczy patrzą w dół).
const EWA_POSE={F:[5.2,3.4],oval:[1.8,1.2],noseSlant:[2.6,4.0],noseT:1.1,mouthT:0.95,
  gaze:[0.9,0.7],downLids:0.8,chin:'M 80.2 43.2 C 81 42.4 84.4 42.4 85.2 43.2'};
function ewaT(st){return [st.yaw*EWA_POSE.F[0],st.pitch*EWA_POSE.F[1]];}
function ewaRoll(p,st){const R=EWA_RIG;return gkRot(p[0],p[1],R.pivot[0],R.pivot[1],st.yaw*R.rollDeg*Math.PI/180);}
// przesunięcie całego elementu (brew, oko, usta) o T * k
function ewaFeat(st,k){const T=ewaT(st);return (x,y)=>ewaRoll([x+T[0]*k,y+T[1]*k],st);}
// nos w górę: krótki łuk (spód nosa), te same 13 punktów co oryginał, żeby kształty płynnie się przenikały
const EWA_NOSE_UP=(()=>{const K=[[80.9,34.5],[81.5,33.3],[82.7,32.8],[83.9,33.3],[84.5,34.5]];const pts=[K[0]];
  for(let i=0;i<4;i++){const p0=K[Math.max(0,i-1)],p1=K[i],p2=K[i+1],p3=K[Math.min(4,i+2)];
    pts.push([p1[0]+(p2[0]-p0[0])/6,p1[1]+(p2[1]-p0[1])/6],[p2[0]-(p3[0]-p1[0])/6,p2[1]-(p3[1]-p1[1])/6],p2);}return pts;})();
// NOS wg 9 rysunków Piotra (30.12, druga prośba: „odwzoruj dokładnie wygląd nosa we wszystkich pozycjach,
// bez dziwnych obrotów, naturalna zmiana kształtu”). Kształty zmierzone z jego rysunków (szkielet kreski,
// względem środka brwi). Kolejność: góra-lewo, góra, góra-prawo, lewo, środek, prawo, dół-lewo, dół, dół-prawo.
// Każdy klucz: [główna kreska: 9 pkt grzbietu + 5 pkt stopki, ramię „^” (tylko patrząc w górę, gdzie indziej zwinięte)].
// Środek = oryginalny nos z rysunku. Między kluczami punkty mieszają się liniowo (morfing, bez obracania).
const EWA_NOSE_KEYS=[[[[81.58,26.46],[81.04,27.05],[80.59,27.72],[80.09,28.35],[79.57,28.98],[79.03,29.58],[78.45,30.13],[77.84,30.67],[77.43,31.35],[77.68,32.02],[78.31,32.39],[79.02,32.55],[79.74,32.46],[80.47,32.47]],[[77.43,31.35],[77.43,31.35],[77.43,31.35],[77.43,31.35],[77.43,31.35],[77.43,31.35]]],[[[82.7,25.41],[82.68,26.02],[82.66,26.64],[82.65,27.25],[82.63,27.86],[82.61,28.47],[82.6,29.08],[82.58,29.7],[82.56,30.31],[83.02,30.41],[83.44,30.65],[83.78,30.97],[84.12,31.31],[84.38,31.7]],[[82.56,30.31],[82.2,30.53],[81.85,30.76],[81.54,31.05],[81.25,31.35],[81.02,31.7]]],[[[83.72,26.39],[84.17,27.07],[84.62,27.75],[85.11,28.4],[85.64,29.02],[86.22,29.6],[86.79,30.17],[87.37,30.75],[87.81,31.42],[87.62,32.07],[87.04,32.45],[86.35,32.6],[85.66,32.54],[84.97,32.4]],[[87.81,31.42],[87.81,31.42],[87.81,31.42],[87.81,31.42],[87.81,31.42],[87.81,31.42]]],[[[81.58,27.37],[81.27,28.19],[80.97,29.02],[80.63,29.83],[80.28,30.64],[79.9,31.43],[79.4,32.16],[78.88,32.86],[78.53,33.66],[78.8,34.31],[79.45,34.63],[80.17,34.68],[80.88,34.56],[81.58,34.36]],[[78.53,33.66],[78.53,33.66],[78.53,33.66],[78.53,33.66],[78.53,33.66],[78.53,33.66]]],[[[82.7,27.5],[82.6,28.36],[82.51,29.23],[82.41,30.09],[82.29,30.95],[82.12,31.81],[81.85,32.63],[81.38,33.36],[81.01,34.13],[81.53,34.63],[82.25,34.86],[82.99,34.91],[83.71,34.7],[84.4,34.4]],[[81.01,34.13],[81.01,34.13],[81.01,34.13],[81.01,34.13],[81.01,34.13],[81.01,34.13]]],[[[83.68,27.37],[83.92,28.21],[84.23,29.03],[84.56,29.84],[84.93,30.64],[85.33,31.42],[85.78,32.17],[86.31,32.87],[86.67,33.66],[86.43,34.3],[85.78,34.58],[85.07,34.64],[84.37,34.54],[83.68,34.36]],[[86.67,33.66],[86.67,33.66],[86.67,33.66],[86.67,33.66],[86.67,33.66],[86.67,33.66]]],[[[81.86,27.44],[81.52,28.28],[81.31,29.16],[81.08,30.04],[80.81,30.91],[80.55,31.78],[80.21,32.63],[79.77,33.43],[79.53,34.29],[79.94,34.87],[80.65,35.1],[81.38,35.06],[82.1,34.87],[82.7,34.43]],[[79.53,34.29],[79.53,34.29],[79.53,34.29],[79.53,34.29],[79.53,34.29],[79.53,34.29]]],[[[82.77,27.09],[82.63,27.94],[82.51,28.8],[82.42,29.66],[82.3,30.52],[82.13,31.37],[81.88,32.2],[81.48,32.97],[81.25,33.8],[81.66,34.4],[82.36,34.64],[83.1,34.65],[83.82,34.47],[84.45,34.08]],[[81.25,33.8],[81.25,33.8],[81.25,33.8],[81.25,33.8],[81.25,33.8],[81.25,33.8]]],[[[83.54,27.44],[83.77,28.31],[84.0,29.19],[84.21,30.07],[84.44,30.95],[84.77,31.79],[85.13,32.63],[85.55,33.43],[85.81,34.29],[85.49,34.86],[84.85,35.08],[84.16,35.08],[83.49,34.94],[82.84,34.71]],[[85.81,34.29],[85.81,34.29],[85.81,34.29],[85.81,34.29],[85.81,34.29],[85.81,34.29]]]];
function ewaNoseShape(st){const u=gkClamp(st.yaw/0.9,-1,1),v=gkClamp(st.pitch/0.9,-1,1);
  const wx=[Math.max(0,-u),1-Math.abs(u),Math.max(0,u)],wy=[Math.max(0,-v),1-Math.abs(v),Math.max(0,v)];
  const blend=j=>EWA_NOSE_KEYS[4][j].map((_,i)=>{let x=0,y=0;for(let r=0;r<3;r++)for(let c=0;c<3;c++){const w=wy[r]*wx[c];if(!w)continue;const q=EWA_NOSE_KEYS[r*3+c][j][i];x+=w*q[0];y+=w*q[1];}return [x,y];});
  return [blend(0),blend(1)];}
function gkCR(P){let d=`M ${P[0][0].toFixed(3)} ${P[0][1].toFixed(3)}`;for(let i=0;i<P.length-1;i++){const p0=P[Math.max(0,i-1)],p1=P[i],p2=P[i+1],p3=P[Math.min(P.length-1,i+2)];
  d+=` C ${(p1[0]+(p2[0]-p0[0])/6).toFixed(3)} ${(p1[1]+(p2[1]-p0[1])/6).toFixed(3)} ${(p2[0]-(p3[0]-p1[0])/6).toFixed(3)} ${(p2[1]-(p3[1]-p1[1])/6).toFixed(3)} ${p2[0].toFixed(3)} ${p2[1].toFixed(3)}`;}return d;}
// zwraca [kreska nosa, ramię „^”]; nos jedzie razem z brwiami (ewaFeat k=1)
function ewaNoseK(st){const [m,a]=ewaNoseShape(st),F=ewaFeat(st,1);return [mapPath(gkCR(m),F),mapPath(gkCR(a),F)];}
function ewaNoseP(d,st){return ewaNoseK(st)[0];}
function ewaPoint(x,y,kind,st,lag){
  const R=EWA_RIG;
  const base=(x,y,s,k)=>{ // k(x,y) = jak mocno punkt jedzie za rysami
    const kk=k(x,y);let X=x+s.yaw*(R.yawPx*kk+R.shift[0]),Y=y+s.pitch*(R.pitchPx*kk+R.shift[1]);
    return gkRot(X,Y,R.pivot[0],R.pivot[1],s.yaw*R.rollDeg*Math.PI/180);};
  const front=(x,y)=>{const u=(x-R.C[0])/R.R[0],v=(y-R.C[1])/R.R[1];return 0.12+0.88*Math.sqrt(Math.max(0,1-u*u-v*v));};
  if(kind==='shell')return base(x,y,st,front);
  if(kind==='hair'){ // włosy: przy obrysie trzymają się obrysu, bliżej środka idą za perspektywą
    const u=(x-R.C[0])/R.R[0],v=(y-R.C[1])/R.R[1],z=Math.sqrt(Math.max(0,1-u*u-v*v)),w=Math.pow(z,1.6);
    const a=base(x,y,st,front),b=ewaPoint(x,y,'surf',st,lag);return [a[0]+(b[0]-a[0])*w,a[1]+(b[1]-a[1])*w];}
  if(kind==='oval'){const P=EWA_POSE;return gkRot(x+st.yaw*P.oval[0],y+st.pitch*P.oval[1],R.pivot[0],R.pivot[1],st.yaw*R.rollDeg*Math.PI/180);}
  if(kind==='surf'||kind==='nose'){const T=ewaT(st);const q=[x+T[0]-st.yaw*R.shift[0],y+T[1]-st.pitch*R.shift[1]];
    return gkRot(q[0]+st.yaw*R.shift[0],q[1]+st.pitch*R.shift[1],R.pivot[0],R.pivot[1],st.yaw*R.rollDeg*Math.PI/180);}
  if(kind==='ear')return base(x,y,st,()=>-0.15);
  if(kind==='ring'){const p=base(x,y,st,()=>-0.15);return [p[0]+(lag.yaw-st.yaw)*1.6,p[1]+Math.abs(lag.yaw-st.yaw)*0.3];}
  if(kind==='bun'){const w=gkSmooth((50.2-y)/(50.2-30));const p=base(x,y,lag,()=>-0.4);return [x+(p[0]-x)*w,y+(p[1]-y)*w];}
  if(kind==='neck'){const w=gkSmooth((50.2-y)/(50.2-44.5));const p=base(x,y,st,front);return [x+(p[0]-x)*w,y+(p[1]-y)*w];}
  return [x,y];
}

// ---------- SŁONECZNY STWÓR ----------
const STWOR_RIG={
  C:[93,87],pivot:[100,150],
  yawPx:9,pitchPx:5,shift:[2,1.2],rollDeg:4,
  k:{face:1,feat:1.12,ring:0.55,rayIn:0.5,rayOut:0.22,mane:0.2},
  sphereR:[40,40],sphere:{yawDeg:22,pitchDeg:14,comp:0.35,noseDepth:0.3},
  neckFrom:147,neckTo:195,
};
function stworPoint(x,y,k,s){
  const R=STWOR_RIG;let X=x+s.yaw*(R.yawPx*k+R.shift[0]),Y=y+s.pitch*(R.pitchPx*k+R.shift[1]);
  return gkRot(X,Y,R.pivot[0],R.pivot[1],s.yaw*R.rollDeg*Math.PI/180);
}
// Cała głowa Stwora (twarz, okrąg, promienie, falowany obrys) to jedno pole przesunięć: im bliżej środka,
// tym mocniej punkt jedzie za kursorem, więc okręgi po stronie obrotu się ściskają, a po drugiej rozciągają.
// Do tego mała „kula twarzy” dodaje perspektywę rysom (oczy, nos, usta), a czubek nosa jest wysunięty.
const STWOR_FIELD={R:75,S:[11,6.5],faceR:34,S2:[4,2.6],lagFrom:50,lagTo:75,lagMix:0.6};
function stworHead(x,y,st,lag,depth){
  const R=STWOR_RIG,F=STWOR_FIELD;const dx=x-R.C[0],dy=y-R.C[1],r=Math.hypot(dx,dy);
  const w=gkSmooth((r-F.lagFrom)/(F.lagTo-F.lagFrom))*F.lagMix;const s={yaw:st.yaw+(lag.yaw-st.yaw)*w,pitch:st.pitch+(lag.pitch-st.pitch)*w};
  const zb=Math.max(0,1-(r/F.R)**2);                      // z^2 dużej kuli
  const zl=r<F.faceR?Math.sqrt(1-(r/F.faceR)**2):0;      // kula twarzy
  const k=zb,k2=zl+(depth||0);
  let X=x+s.yaw*(F.S[0]*k+F.S2[0]*k2+R.shift[0]),Y=y+s.pitch*(F.S[1]*k+F.S2[1]*k2+R.shift[1]);
  return gkRot(X,Y,R.pivot[0],R.pivot[1],s.yaw*R.rollDeg*Math.PI/180);
}
// oko Stwora: dolna powieka = oryginalna kreska; górna odbija się nad linią kącików, gdy oko się otwiera (o = 0..1)
function stworEyeUpper(d,o){const n=d.match(/-?\d*\.?\d+/g).map(Number);const x0=n[0],y0=n[1],x1=n[n.length-2],y1=n[n.length-1];
  return mapPath(d,(x,y)=>{const yl=y0+(y1-y0)*(x-x0)/(x1-x0);return [x,y-(y-yl)*(1+o*1.1)];});}
// tułów i fale: górny fragment (przy grzywie) idzie za grzywą, niżej stoi
function stworBody(x,y,st,lag){const R=STWOR_RIG;const w=1-gkSmooth((y-R.neckFrom)/(R.neckTo-R.neckFrom));if(w<=0)return [x,y];const p=stworHead(x,y,st,lag,0);return [x+(p[0]-x)*w,y+(p[1]-y)*w];}

// ---------- śledzenie kursora ----------
// Zwraca cel {yaw,pitch} dla głowy w punkcie (hx,hy) ekranu; scale = px ekranu na 1 px strony 1200.
function gkTarget(pointer,hx,hy,scale){
  if(!pointer.active)return {yaw:0,pitch:0};
  const dx=(pointer.x-hx)/scale,dy=(pointer.y-hy)/scale;
  return {yaw:dx/Math.sqrt(dx*dx+GK.REACH_X*GK.REACH_X),pitch:dy/Math.sqrt(dy*dy+GK.REACH_Y*GK.REACH_Y)};
}
