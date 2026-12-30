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

// ---------- EWA ----------
// indeksy z BODY (data.js): 0 owal twarzy, 2 obrys czubka głowy, 1 grzywka, 3-6 pasma, 7-8 boki włosów,
// 9-10 kucyk/kok, 11-12 uszy, 13-14 kolczyki, 15-16 brwi, 17-18 oczy (zastąpione mruganiem), 19 nos, 20 usta, 21-22 szyja
const EWA_RIG={
  C:[82.7,28],R:[16,19],pivot:[82.7,46],
  yawPx:2.4,pitchPx:1.3,shift:[0.5,0.35],rollDeg:2.5,
  kinds:{0:'shell',2:'shell',1:'surf',3:'surf',4:'surf',5:'surf',6:'surf',7:'surf',8:'surf',9:'bun',10:'bun',11:'ear',12:'ear',13:'ring',14:'ring',15:'surf',16:'surf',19:'surf',20:'surf',21:'neck',22:'neck'},
  eyeYawPx:0.45,eyePitchPx:0.3, eyesOnlyYawPx:0.75,eyesOnlyPitchPx:0.45,
};
// st = {yaw,pitch} głowy, lag = {yaw,pitch} spóźnionych części (kok, kolczyki)
function ewaPoint(x,y,kind,st,lag){
  const R=EWA_RIG;
  const base=(x,y,s,k)=>{ // k(x,y) = jak mocno punkt jedzie za rysami
    const kk=k(x,y);let X=x+s.yaw*(R.yawPx*kk+R.shift[0]),Y=y+s.pitch*(R.pitchPx*kk+R.shift[1]);
    return gkRot(X,Y,R.pivot[0],R.pivot[1],s.yaw*R.rollDeg*Math.PI/180);};
  const front=(x,y)=>{const u=(x-R.C[0])/R.R[0],v=(y-R.C[1])/R.R[1];return 0.12+0.88*Math.sqrt(Math.max(0,1-u*u-v*v));};
  if(kind==='surf'||kind==='shell')return base(x,y,st,front);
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
  neckFrom:147,neckTo:195,
};
function stworPoint(x,y,k,s){
  const R=STWOR_RIG;let X=x+s.yaw*(R.yawPx*k+R.shift[0]),Y=y+s.pitch*(R.pitchPx*k+R.shift[1]);
  return gkRot(X,Y,R.pivot[0],R.pivot[1],s.yaw*R.rollDeg*Math.PI/180);
}
// tułów i fale: górny fragment (przy grzywie) idzie za grzywą, niżej stoi
function stworBody(x,y,mane){const R=STWOR_RIG;const w=1-gkSmooth((y-R.neckFrom)/(R.neckTo-R.neckFrom));if(w<=0)return [x,y];const p=stworPoint(x,y,R.k.mane,mane);return [x+(p[0]-x)*w,y+(p[1]-y)*w];}

// ---------- śledzenie kursora ----------
// Zwraca cel {yaw,pitch} dla głowy w punkcie (hx,hy) ekranu; scale = px ekranu na 1 px strony 1200.
function gkTarget(pointer,hx,hy,scale){
  if(!pointer.active)return {yaw:0,pitch:0};
  const dx=(pointer.x-hx)/scale,dy=(pointer.y-hy)/scale;
  return {yaw:dx/Math.sqrt(dx*dx+GK.REACH_X*GK.REACH_X),pitch:dy/Math.sqrt(dy*dy+GK.REACH_Y*GK.REACH_Y)};
}
