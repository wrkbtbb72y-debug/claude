const fs=require('fs');
const INK='#1B1B1B',W='#FFFFFF',GOLD='#E3AC4C',STRAW='#C08A4A';
const r2=n=>Math.round(n*100)/100;
function scallop(cx,cy,r,n,rot=0){let d='';for(let i=0;i<=n;i++){const a=rot+i*2*Math.PI/n,x=r2(cx+r*Math.cos(a)),y=r2(cy+r*Math.sin(a));const br=r2(r*Math.sin(Math.PI/n)*1.04);d+=i?`A${br} ${br} 0 0 1 ${x} ${y}`:`M${x} ${y}`}return d+'Z'}
function rays(cx,cy,a,b,n,wa,wb,rot=0){let d='';for(let i=0;i<n;i++){const t=rot+i*2*Math.PI/n,c=Math.cos(t),s=Math.sin(t),p=(r,w)=>`${r2(cx+r*c-w*s)} ${r2(cy+r*s+w*c)}`;d+=`M${p(a,-wa)}L${p(b,-wb)}L${p(b,wb)}L${p(a,wa)}Z`}return d}
const up=-Math.PI/2;
const tile=c=>`<rect width="64" height="64" rx="14" fill="${c}"/>`;
const clip=`<clipPath id="k"><rect width="64" height="64" rx="14"/></clipPath>`;
const ln=(d,w,c)=>`<path d="${d}" fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round"/>`;
const photo=fs.existsSync('photo.jpg')?fs.readFileSync('photo.jpg').toString('base64'):'';
// [nazwa, opis, jasny, ciemny?]
const mk=(I,P)=>({
 1:`<path d="${scallop(32,32,24.6,12,up)}" fill="none" stroke="${I}" stroke-width="5" stroke-linejoin="round"/>`+ln('M17.5 29q4.5 5.5 9.5 0M37 29q5 5.5 9.5 0',4.6,I)+ln('M26 42.5q6 5 12 0',4.6,I),
 2:`<path d="${scallop(32,32,27,12,up)}" fill="${I}"/><circle cx="32" cy="32" r="18.5" fill="${P}"/>`+ln('M20 29.5q4 5 8.5 0M35.5 29.5q4.5 5 8.5 0',4.4,I)+ln('M27 41q5 4 10 0',4.4,I),
 3:`<path d="${rays(32,32,19,32,12,3.2,5.6,up)}" fill="${I}"/><circle cx="32" cy="32" r="14.5" fill="${GOLD}"/>`,
});
const S=(b)=>`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">${b}</svg>`;
const L=mk(INK,W),D=mk(W,INK);
const litE=(a,b)=>`<path d="${scallop(32,32,27.5,12,up)}" fill="${a}"/><path d="M20.5 17H45L46 25H29V28.5H40V35.5H29V39H46L45 47H20.5Z" fill="${b}"/>`;
const icons=[
 {id:'01-cala-glowa-kreska',svg:S(L[1]),dark:S(D[1])},
 {id:'02-cala-glowa-sylwetka',svg:S(L[2]),dark:S(D[2])},
 {id:'03-slonce-bez-twarzy',svg:S(L[3]),dark:S(D[3])},
 {id:'04-zza-rogu',svg:S(clip+`<g clip-path="url(#k)">${tile(INK)}<path d="${rays(56,58,37,56,20,3,5.8,up+Math.PI/20)}" fill="${W}"/><circle cx="56" cy="58" r="33" fill="${GOLD}"/>${ln('M31.5 47q6.5 7.5 14 0',5.4,INK)}</g>`)},
 {id:'05-wschod',svg:S(clip+`<g clip-path="url(#k)">${tile(INK)}<path d="${rays(32,58,28,50,18,2.6,5.6,up)}" fill="${W}"/><circle cx="32" cy="58" r="24.5" fill="${GOLD}"/>${ln('M15.5 51q5.5 6.5 11.5 0M37 51q6 6.5 11.5 0',5,INK)}</g>`)},
 {id:'06-sama-twarz',svg:S(`<circle cx="32" cy="32" r="32" fill="${GOLD}"/>`+ln('M9.5 27Q19 15.5 26.5 23.5V40.5Q32 46 37.5 40.5V23.5Q45 15.5 54.5 27',4.8,INK)+ln('M24 53q8 4 16 0',4.8,INK))},
 {id:'07-pol-glowy',svg:S(clip+`<g clip-path="url(#k)">${tile(GOLD)}<path d="${rays(0,32,40,66,20,3.4,7.4,Math.PI/20)}" fill="${INK}"/>${ln('M11 26q7.5 8 16 0',5.4,INK)}${ln('M-3 46.5q9 1.5 14.5-4',5.4,INK)}</g>`)},
 {id:'08-jedno-oko',svg:S(clip+`<g clip-path="url(#k)">${tile(GOLD)}<path d="M7 17Q32 47 57 17" fill="none" stroke="${INK}" stroke-width="8" stroke-linecap="round"/><path d="M29 40L27.5 58H36.5L35 40ZM17.5 35.5L7.5 48L15 53L22.5 38.5ZM46.5 35.5L56.5 48L49 53L41.5 38.5Z" fill="${INK}"/></g>`)},
 {id:'09-litera-e',svg:S(litE(INK,GOLD)),dark:S(litE(GOLD,INK))},
 {id:'10-zdjecie',svg:S(`<clipPath id="k"><circle cx="32" cy="32" r="32"/></clipPath><image href="data:image/jpeg;base64,${photo}" width="64" height="64" clip-path="url(#k)"/>`)},
];
module.exports=icons;
