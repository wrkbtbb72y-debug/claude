// Ruch Kłosa (intro About). Rysunek = maska klos-about-na-kresce-v2.svg z ED Official (30.12.2026).
// Każdy wariant to gotowy plik SVG z animacją w środku (SMIL), taki jak Taniec deszczu: bez komponentu kodowego.
// Użycie: node klos.mjs <wariant> > klos-<wariant>.svg   (stoi, razem, lekki, lekkiwiatr, oddech, fala, wiatr, swiatlo, obrot)
import {pathToFileURL} from 'node:url';
const AX=55, n=v=>+v.toFixed(3);
const RIBS=[[53.4,18.6,56.7,18.5],[52.4,24,57.6,23.9],[51.6,28.9,58.7,28.7],[50.6,34,59.5,33.7],[50.3,39.2,59.9,39.3],[49.7,44.3,60.5,44],[49.5,49.4,60.8,49.7],[49.4,54.6,60.3,54.5],[50,60,60.2,59.6],[50.1,64.9,60,64.6],[51,69.7,58.9,69.8],[51.8,75,58.2,75.2],[52.4,80.4,57.2,80.3],[53.5,85.3,56.4,85.4]];
const GUYS=[[41,96.86,52.63,82.86],[69,97.14,57.36,82.89]];
const GRASS='m39 96.86-1.4-4.6m3 4.6.8-5.4m1 5.4 1.8-3.6m.8 3.64-.6-3.24M66 97.14l-.8-3.6m2.4 3.6 1-5.2m.8 5.2 1.8-3.8m.2 3.8-.4-3';
// obrys: dwie krzywe z oryginału, pocięte na N odcinków
const N=14, bez=(a,b,c,d,t)=>{const u=1-t;return u*u*u*a+3*u*u*t*b+3*u*t*t*c+t*t*t*d};
const side=s=>Array.from({length:N+1},(_,i)=>{const t=i/N;return [AX+s*(s>0?bez(0,6.5,6.8,0,t):bez(0,6.5,6.8,0,t)),bez(10,34.6,71.5,92,t)]});
const curve=P=>{let d=`M${n(P[0][0])} ${n(P[0][1])}`;for(let i=0;i<P.length-1;i++){const a=P[i-1]||P[i],b=P[i],c=P[i+1],e=P[i+2]||c;d+=`C${n(b[0]+(c[0]-a[0])/6)} ${n(b[1]+(c[1]-a[1])/6)} ${n(c[0]-(e[0]-b[0])/6)} ${n(c[1]-(e[1]-b[1])/6)} ${n(c[0])} ${n(c[1])}`}return d};
const line=(m,s)=>{const a=m(s[0],s[1]),b=m(s[2],s[3]);return `M${n(a[0])} ${n(a[1])}L${n(b[0])} ${n(b[1])}`};
const AXIS=Array.from({length:9},(_,i)=>[AX,2+95*i/8]);
const shape=(m,mr=m)=>({main:curve(AXIS.map(p=>m(...p)))+curve(side(1).map(p=>m(...p)))+curve(side(-1).map(p=>m(...p))),ribs:RIBS.map((r,i)=>line((x,y)=>mr(x,y,i),r)).join(''),guys:`M${GUYS[0][0]} ${GUYS[0][1]}L${m(GUYS[0][2],GUYS[0][3]).map(n).join(' ')}M${GUYS[1][0]} ${GUYS[1][1]}L${m(GUYS[1][2],GUYS[1][3]).map(n).join(' ')}`});
const EASE='.42 0 .58 1';
const anim=(attr,vals,dur,times,ease)=>new Set(vals).size<2?'':`<animate attributeName="${attr}" dur="${dur}s" repeatCount="indefinite" ${times?`keyTimes="${times.join(';')}" `:''}${ease?`calcMode="spline" keySplines="${vals.slice(1).map(()=>EASE).join(';')}" `:''}values="${vals.join(';')}"/>`;
const draw=(frames,dur,times,ease,ribsHtml)=>{const a=k=>frames.length>1?anim('d',frames.map(f=>f[k]),dur,times,ease):'';const f=frames[0];
 return `<path stroke-width=".427" d="${f.main}">${a('main')}</path>`+(ribsHtml||`<path stroke-width=".204" opacity=".7" d="${f.ribs}">${a('ribs')}</path>`)+`<path stroke-linecap="butt" stroke-width=".204" opacity=".55" d="${f.guys}">${a('guys')}</path><path stroke-linecap="butt" stroke-width=".26" opacity=".5" d="${GRASS}"/>`};
const id=(x,y)=>[x,y];
const bulge=(a,c,w)=>(x,y)=>[AX+(x-AX)*(1+a*Math.exp(-(((y-c)/w)**2))),y];
const bend=A=>(x,y)=>[x+A*Math.pow(Math.max(0,(96-y)/94),1.8),y];
export const V={
 stoi:()=>draw([shape(id)]),
 // wdech 2 s, chwila przerwy, wydech 2,6 s, przerwa
 oddech:()=>{const r=shape(id),w=shape(bulge(.42,51,26));return draw([r,w,w,r,r],5.6,[0,.36,.4,.87,1],true)},
 // 30.12, prośba Piotra: mniejsze rozszerzenie (27 % zamiast 42 %)
 lekki:()=>{const r=shape(id),w=shape(bulge(.27,51,26));return draw([r,w,w,r,r],5.6,[0,.36,.4,.87,1],true)},
 // lekki oddech + wiatr: dwa oddechy na jeden cykl wiatru (11,2 s), wspólna pętla próbkowana co 0,25 s
 lekkiwiatr:()=>{const ez=x=>{let a=0,b=1;const X=t=>3*.42*t*(1-t)**2+3*.58*t*t*(1-t)+t**3;for(let i=0;i<30;i++){const m=(a+b)/2;X(m)<x?a=m:b=m}return 3*a*a-2*a**3};
  const key=(T,W,t)=>{let i=0;while(i<T.length-2&&t>T[i+1])i++;return W[i]+(W[i+1]-W[i])*ez((t-T[i])/(T[i+1]-T[i]))};
  const F=45,fr=[];for(let k=0;k<=F;k++){const u=k/F,b=bulge(.27*key([0,.36,.4,.87,1],[0,1,1,0,0],k===F?0:(u*2)%1),51,26),w=bend(key([0,.2,.36,.52,.74,.89,1],[0,2.1,.8,1.7,-.5,.3,0],u));fr.push(shape((x,y)=>w(...b(x,y))))}return draw(fr,11.2)},
 // 30.12, prośba Piotra: wdech, gdy Kłos się pochyla, wydech, gdy się prostuje; wychylenie czubka 2,9 (było 2,1)
 // dwa oddechy w pętli 12,8 s, drugie pochylenie trochę słabsze, żeby ruch nie był mechaniczny
 // 30.12, 02:34, prośba Piotra: rozszerzenie 19 % (było 27 %), start 1,5 s po wejściu grafik.
 // 30.12, 21:54, prośba Piotra: każdy ruch o 15 % mocniejszy: rozszerzenie 19 -> 21,85 %, czubek 2,9 / 2,4 -> 3,335 / 2,76; tempo bez zmian
 // 1.01.2027, prośba Piotra: wiatr i oddech o kolejne 10 %: rozszerzenie -> 24 %, czubek -> 3,67 / 3,04; tempo bez zmian
 // We Framerze start odlicza komponent „Kłos (wdech z wiatrem)” (wariant Start -> Ruch po 2,4 s, od 2.01.2027), więc plik do Framera nie ma begin.
 // Na stronie podglądu nie ma komponentu, dlatego strona.mjs podaje start 1,5.
 razem:(start=0)=>{const b=bulge(.2404,51,26),r=shape(id),w=A=>shape((x,y)=>bend(A)(...b(x,y))),a=w(3.67),c=w(3.04);return draw([r,a,a,r,r,c,c,r,r],12.8,[0,.2,.22,.45,.5,.7,.72,.95,1],true).replaceAll('<animate ',start?`<animate begin="${start}s" `:'<animate ')},
 // to samo rozszerzenie, ale wędruje od podstawy do czubka
 fala:()=>{const F=28,fr=[],t=[];for(let i=0;i<=F;i++){const u=i/F,c=94-u*86,e=Math.sin(Math.PI*u)**.8;fr.push(shape(bulge(.5*e,c,13)));t.push(n(u*.8))}fr.push(fr[0]);t.push(1);return draw(fr,6,t)},
 wiatr:()=>draw([0,2.1,.8,1.7,-.5,.3,0].map(a=>shape(bend(a))),10,[0,.2,.36,.52,.74,.89,1],true),
 // kreski po kolei bledną i wracają, od dołu do góry
 swiatlo:()=>{const f=shape(id),L=RIBS.length;return draw([f],0,null,false,RIBS.map((r,i)=>{const s=.04+(L-1-i)/(L-1)*.56;return `<path stroke-width=".204" opacity=".7" d="${line(id,r)}">${anim('opacity',[.7,.7,.06,.7,.7],5.6,[0,n(s),n(s+.1),n(s+.3),1],true)}</path>`}).join(''))},
 // poprzeczki krążą wokół osi, każda trochę później niż ta pod nią
 obrot:()=>{const F=48,fr=[];for(let k=0;k<=F;k++){const th=2*Math.PI*k/F;fr.push(shape(id,(x,y,i)=>[AX+(x-AX)*Math.cos(th+(13-i)*.2),y]))}return draw(fr,16)}
};
export const svg=(k,extra='')=>`<svg xmlns="http://www.w3.org/2000/svg" width="158" height="376" viewBox="33 -2 44 105" fill="none" stroke="#1B1B1B" stroke-linecap="round" stroke-linejoin="round"${extra}>${V[k]()}</svg>`;
if(process.argv[1]&&import.meta.url===pathToFileURL(process.argv[1]).href)console.log(svg(process.argv[2]||'oddech'));
