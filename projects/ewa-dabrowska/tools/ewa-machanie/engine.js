// Silnik: ręka (3 ramię, 2 przedramię, 1 dłoń) wyginana wzdłuż "kręgosłupa" przez bark, łokieć i nadgarstek.
const DEG=Math.PI/180, DS=0.5;
const dist=(a,b)=>Math.hypot(a[0]-b[0],a[1]-b[1]);
function sample(d,step=1){
  const tok=d.match(/[MLCZ]|-?\d*\.?\d+/g);let i=0,out=[],c=[0,0],s0=null,cmd;const num=()=>parseFloat(tok[i++]);
  const line=(a,b)=>{const n=Math.max(1,Math.ceil(dist(a,b)/step));for(let k=1;k<=n;k++){const t=k/n;out.push([a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t]);}};
  while(i<tok.length){if(/[MLCZ]/.test(tok[i]))cmd=tok[i++];
    if(cmd==='M'){c=[num(),num()];s0=c;out.push(c);cmd='L';}
    else if(cmd==='L'){const p=[num(),num()];line(c,p);c=p;}
    else if(cmd==='C'){const p1=[num(),num()],p2=[num(),num()],p=[num(),num()];const L=dist(c,p1)+dist(p1,p2)+dist(p2,p);const n=Math.max(2,Math.ceil(L/step));
      for(let k=1;k<=n;k++){const t=k/n,u=1-t;out.push([u*u*u*c[0]+3*u*u*t*p1[0]+3*u*t*t*p2[0]+t*t*t*p[0],u*u*u*c[1]+3*u*u*t*p1[1]+3*u*t*t*p2[1]+t*t*t*p[1]]);}c=p;}
    else if(cmd==='Z'){line(c,s0);c=s0;}}
  return out;
}
// Szkielet w spoczynku (współrzędne warstwy Ewy)
const REST={s:-24,e:-59.8,w:-52};
const SP={p0:[92.2,44.7],dir0:155.4,segs:[['l',34.4],['a',24,'s'],['l',22.7],['a',24,'e'],['l',13.2,'fore'],['a',10,'w','dip'],['l',59.8,'dip']]};
function buildSpine(t,foreScale=1,dipScale=1){
  let x=SP.p0[0],y=SP.p0[1],a=SP.dir0*DEG;const X=[x],Y=[y],A=[a],B=[0];
  for(const sg of SP.segs){let len=sg[1];if(sg[2]==='fore')len*=foreScale*dipScale;if(sg[3]==='dip'||sg[2]==='dip')len*=dipScale;let tv=sg[0]==='a'?t[sg[2]]:0;if(sg[2]==='e'){if(tv<-180)tv+=360;if(tv>180)tv-=360;len*=.15+.85*Math.max(0,Math.min(1,(180-Math.abs(tv))/60));}const n=Math.max(1,Math.round(len/DS));const turn=tv*DEG;const da=turn/n;
    for(let k=0;k<n;k++){const am=a+da/2;x+=Math.cos(am)*DS;y+=Math.sin(am)*DS;a+=da;X.push(x);Y.push(y);A.push(a);}B.push(X.length-1);}
  return {X,Y,A,B};
}
const REST_SPINE=buildSpine(REST);
function project(p){const sp=REST_SPINE;let best=1e9,bi=0;for(let i=0;i<sp.X.length;i++){const dx=p[0]-sp.X[i],dy=p[1]-sp.Y[i],d=dx*dx+dy*dy;if(d<best){best=d;bi=i;}}
  const a=sp.A[bi],dx=p[0]-sp.X[bi],dy=p[1]-sp.Y[bi];return [bi+(dx*Math.cos(a)+dy*Math.sin(a))/DS,-dx*Math.sin(a)+dy*Math.cos(a)];}
// indeks w spoczynku -> indeks w nowym szkielecie (odcinki mogą mieć inną długość)
function remap(i,sp){const R=REST_SPINE.B,Nb=sp.B;for(let k=1;k<R.length;k++){if(i<=R[k]||k===R.length-1){const f=(i-R[k-1])/(R[k]-R[k-1]);return Nb[k-1]+f*(Nb[k]-Nb[k-1]);}}return i;}
let TWIST=null;// skręt przedramienia (2) wokół własnej osi: zwężenie i przesunięcie kresek w poprzek
function mapPt(sn,sp){if(TWIST&&sn[0]>TWIST.from){const w=Math.min(1,(sn[0]-TWIST.from)/20);sn=[sn[0],sn[1]*(1-TWIST.narrow*w)+TWIST.shift*w];}let s=remap(sn[0],sp);const N=sp.X.length-1;let i=Math.floor(s);if(i<0)i=0;if(i>N-1)i=N-1;const f=s-i;
  const x=sp.X[i]+(sp.X[i+1]-sp.X[i])*f,y=sp.Y[i]+(sp.Y[i+1]-sp.Y[i])*f,a=sp.A[i]+(sp.A[i+1]-sp.A[i])*f;return [x-sn[1]*Math.sin(a),y+sn[1]*Math.cos(a)];}
const prep=d=>sample(d).map(p=>({p,sn:project(p)}));
const ARMP={outer:prep(ARM.outer),cuff:prep(ARM.cuff),inner:prep(ARM.inner),stripes:ARM.stripes.map(prep),handU:prep(ARM.handU),handL:prep(ARM.handL),fingers:ARM.fingers.map(prep),under:prep(ARM.under)};
const FOLD_REST=sample(ARM.fold,1);const FOLD_A=FOLD_REST[0],FOLD_B=FOLD_REST[FOLD_REST.length-1];const FOLD_ASN=project(FOLD_A);
const FOLD_T=(()=>{let L=[0];for(let i=1;i<FOLD_REST.length;i++)L.push(L[i-1]+dist(FOLD_REST[i],FOLD_REST[i-1]));return L.map(v=>v/L[L.length-1]);})();
const S_MID=(REST_SPINE.B[3]+REST_SPINE.B[4])/2;
const OUTER_SPLIT=ARMP.outer.findIndex(o=>o.sn[0]>=S_MID);
const STRIPE_UP=ARMP.stripes.map(st=>st.reduce((a,o)=>a+o.sn[0],0)/st.length<S_MID);
const pts=(arr,sp)=>arr.map(o=>mapPt(o.sn,sp));
const toD=(P,close)=>'M'+P.map(p=>p[0].toFixed(2)+' '+p[1].toFixed(2)).join('L')+(close?'Z':'');
// kreska pachy: kształt z spoczynku dopasowany do nowego punktu przy łokciu, im bardziej napięta tym płaska, plus zwis i opóźnienie
function foldPts(A1,Alag,P){
  const c0=[FOLD_B[0]-FOLD_A[0],FOLD_B[1]-FOLD_A[1]],L0=Math.hypot(...c0),u0=[c0[0]/L0,c0[1]/L0],v0=[-u0[1],u0[0]];
  const make=(A)=>{const c1=[FOLD_B[0]-A[0],FOLD_B[1]-A[1]],L1=Math.hypot(...c1),u1=[c1[0]/L1,c1[1]/L1],v1=[-u1[1],u1[0]];
    const stretch=L1/L0,k=Math.pow(Math.min(1,1/stretch),P.taut);
    const g=Math.max(0,Math.min(P.sagMax,(stretch-1)*P.sag));const gp=[-(0*u1[0]+1*u1[1])*u1[0]+0, 1-(u1[1])*u1[1]];// składowa grawitacji prostopadła do cięciwy
    const gl=Math.hypot(gp[0],gp[1])||1;
    return FOLD_REST.map((p,i)=>{const d=[p[0]-FOLD_A[0],p[1]-FOLD_A[1]];const u=(d[0]*u0[0]+d[1]*u0[1])/L0,v=d[0]*v0[0]+d[1]*v0[1];const s=Math.sin(Math.PI*FOLD_T[i]);
      return [A[0]+u*c1[0]+v*k*v1[0]+g*s*gp[0]/gl, A[1]+u*c1[1]+v*k*v1[1]+g*s*gp[1]/gl];});};
  const a=make(A1),b=make(Alag);return a.map((p,i)=>{const w=P.lag*Math.sin(Math.PI*FOLD_T[i]);return [p[0]+(b[i][0]-p[0])*w,p[1]+(b[i][1]-p[1])*w];});
}

// Otwarta dłoń (1) widziana od wewnątrz, jak na szkicu Piotra z 21.12. Układ: v w prawo, u w górę od nadgarstka.
const PALM_FINGERS=[[-7.2,12.5,-11.5,22,3.6],[-3.6,14.5,-5.6,28,3.8],[0.2,15,0.4,30,3.9],[4,14,6.3,27.5,3.8]];
const PALM_THUMB=[7.6,5.5,13.6,13.4,4.2];
function fingerPts(f){const [bv,bu,tv,tu,w]=f;let dv=tv-bv,du=tu-bu;const L=Math.hypot(dv,du);dv/=L;du/=L;const nl=[-du,dv],h=w/2;const c=[tv-dv*h,tu-du*h];const out=[[bv+nl[0]*h,bu+nl[1]*h]];
  for(let k=0;k<=10;k++){const th=Math.PI*k/10;out.push([c[0]+h*(Math.cos(th)*nl[0]+Math.sin(th)*dv),c[1]+h*(Math.cos(th)*nl[1]+Math.sin(th)*du)]);}out.push([bv-nl[0]*h,bu-nl[1]*h]);return out;}
const PALM_LOCAL=(()=>{const P=[[-5.8,0.5],[-6.6,4],[-7.6,8],[-8.6,11.2]];PALM_FINGERS.forEach(f=>P.push(...fingerPts(f)));P.push([7.2,12.6],[8.2,10.4]);
  const t=fingerPts(PALM_THUMB);P.push(...t.slice(0,-1));P.push([7.2,4.2],[6.6,2.2],[6.2,0.5]);return P;})();
const PALM_MARKS=[[[-15,26],[-17.6,22],[-17,18]],[[-19.2,24.5],[-20.8,21.8],[-20.2,19]],[[16,27],[18.4,23.5],[17.6,20]],[[19.6,25.5],[21.2,23],[20.6,20.4]]];
const PALM_CUFF_SN=project([28.5,127.7]);
function palmFrame(sp,scale){const O=mapPt(PALM_CUFF_SN,sp),a=mapPt([REST_SPINE.B[6],0],sp),b=mapPt([REST_SPINE.B[6]+20,0],sp);let d=[b[0]-a[0],b[1]-a[1]];const L=Math.hypot(...d);d=[d[0]/L,d[1]/L];const pr=[-d[1],d[0]];
  return ([v,u])=>[O[0]+(u*d[0]+v*pr[0])*scale,O[1]+(u*d[1]+v*pr[1])*scale];}
function quad(p0,p1,p2,n=8){const o=[];for(let k=0;k<=n;k++){const t=k/n,u=1-t;o.push([u*u*p0[0]+2*u*t*p1[0]+t*t*p2[0],u*u*p0[1]+2*u*t*p1[1]+t*t*p2[1]]);}return o;}
const ease=x=>x<=0?0:x>=1?1:(x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2);
const clamp01=x=>Math.max(0,Math.min(1,x));
// Poza w chwili t (sekundy od początku cyklu)
function pose(v,t){
  const R=v.raise,W=v.wave.n*v.wave.T,P=v.pause,L=v.lower||R,total=P+R+W+L;t=((t%total)+total)%total;
  let kS=0,kE=0,kW=0,o=0,ow=0,os=0,env=0,lowering=false;
  if(t<P){}else if(t<P+R){const u=(t-P)/R;kS=ease(u*1.25);kE=ease((u-.1)*1.25);kW=ease((u-.2)*1.25);}
  else if(t<P+R+W){kS=kE=kW=1;const u=t-P-R,T=v.wave.T,ph=u/T*2*Math.PI;env=clamp01(Math.min(u/(T*.5),(W-u)/(T*.5)));o=Math.sin(ph)*env;ow=Math.sin(ph-.9)*env;os=Math.sin(ph+.6)*env;}
  else{lowering=true;const u=(t-P-R-W)/L;if(v.arc3d){const r=1-u;kS=ease(r*1.25);kE=ease((r-.1)*1.25);kW=ease((r-.2)*1.25);}else{kS=1-ease(u*1.25);kE=1-ease((u-.05)*1.25);kW=1-ease((u-.2)*1.25);}}
  // arc3d: opuszczanie to lustrzane odbicie podnoszenia, więc dłoń wraca na biodro bez obrotu na końcu
  // przedramię najpierw idzie do przodu (skrót), dopiero potem obraca się w górę; ramię lekko się odchyla i wraca (skręt)
  const kA=v.arc3d?Math.pow(kE,1.6):kE, dipK=v.arc3d?Math.sin(Math.PI*Math.pow(kE,.6)):Math.sin(Math.PI*kE);
  const tS=REST.s+kS*v.d.s+(v.bump||0)*Math.sin(Math.PI*kS)+os*(v.wave.s||0),tE=REST.e+kA*v.d.e+o*v.wave.e;let tW=REST.w+(v.arc3d?kA:kW)*v.d.w+ow*v.wave.w;
  // opuszczanie (arc3d): przy pasie dłoń zachowuje kierunek z biodra i tylko dojeżdża, bez obrotu na końcu
  if(v.arc3d&&lowering){const fix=1-ease(clamp01(kA/.7)),keep=REST.s+REST.e+REST.w-tS-tE;tW=tW+(keep-tW)*fix;}
  return {t:{s:tS,e:tE,w:tW},fore:1+(Math.min(kE,kS)*((v.fore||1)-1)),dip:1-(v.dip||0)*dipK,twist:(v.twist||0)*Math.sin(Math.PI*kE),kW:v.arc3d?kA:kW,env,total};
}
function frame(v,t){
  const ps=pose(v,t),sp=buildSpine(ps.t,ps.fore,ps.dip);TWIST=ps.twist?{from:S_MID-10,narrow:.4*ps.twist,shift:-4*ps.twist}:null;const pl=pose(v,t-.12),spl=buildSpine(pl.t,pl.fore,pl.dip);
  const A1=mapPt(FOLD_ASN,sp),Al=mapPt(FOLD_ASN,spl);
  const fold=foldPts(A1,Al,v.fold||{taut:1.2,sag:9,sagMax:6,lag:.55});
  const outer=pts(ARMP.outer,sp),under=pts(ARMP.under,sp),inner=pts(ARMP.inner,sp),handU=pts(ARMP.handU,sp),handL=pts(ARMP.handL,sp),cuff=pts(ARMP.cuff,sp);
  const oU=outer.slice(0,OUTER_SPLIT+1),oF=outer.slice(OUTER_SPLIT);const stripes=ARMP.stripes.map(st=>toD(pts(st,sp)));
  const upperFill=[...oU,...under];
  const foreFill=[...oF,...cuff,[...inner].pop(),...[...inner].reverse(),under[0]];
  const handFill=[...handL,...[...handU].reverse(),...[...cuff].reverse()];
  const palmOn=!!v.palm&&ps.kW>=(v.palmAt||.55),PF=palmOn?palmFrame(sp,v.palmScale||1):null;
  const bodyMid=[...[...under].reverse(),...fold];
  TWIST=null;
  return {
    body:FILL1_A+toD(bodyMid).replace('M','L')+FILL1_B,
    upperFill:toD(upperFill,true),foreFill:toD(foreFill,true),handFill:toD(handFill,true),
    upper:[[toD(oU),1.53],...stripes.filter((d,i)=>STRIPE_UP[i]).map(d=>[d,1.41])],
    fore:[[toD(oF),1.53],[toD(inner),1.41],...stripes.filter((d,i)=>!STRIPE_UP[i]).map(d=>[d,1.41])],
    hand:[[toD(handU),1.53],[toD(handL),1.53],...ARMP.fingers.map(s=>[toD(pts(s,sp)),1.41])],cuff:toD(cuff),
    palm:palmOn?toD(PALM_LOCAL.map(PF),true):'',marks:palmOn?PALM_MARKS.map(m=>toD(quad(...m.map(PF)))):[],marksOpacity:ps.env,palmOn,
    fold:toD(fold),total:ps.total};
}
