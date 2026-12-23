const fs=require('fs');
const INK='#1B1B1B',W='#FFFFFF',GOLD='#E3AC4C',STRAW='#C08A4A';
const r2=n=>Math.round(n*100)/100;
function scallop(cx,cy,r,n,rot=0){let d='';for(let i=0;i<=n;i++){const a=rot+i*2*Math.PI/n,x=r2(cx+r*Math.cos(a)),y=r2(cy+r*Math.sin(a));const br=r2(r*Math.sin(Math.PI/n)*1.04);d+=i?`A${br} ${br} 0 0 1 ${x} ${y}`:`M${x} ${y}`}return d+'Z'}
function rays(cx,cy,a,b,n,wa,wb,rot=0){let d='';for(let i=0;i<n;i++){const t=rot+i*2*Math.PI/n,c=Math.cos(t),s=Math.sin(t),p=(r,w)=>`${r2(cx+r*c-w*s)} ${r2(cy+r*s+w*c)}`;d+=`M${p(a,-wa)}L${p(b,-wb)}L${p(b,wb)}L${p(a,wa)}Z`}return d}
const up=-Math.PI/2;
const tile=c=>`<rect width="64" height="64" rx="14" fill="${c}"/>`;
const clip=`<clipPath id="k"><rect width="64" height="64" rx="14"/></clipPath>`;
const ln=(d,w,c)=>`<path d="${d}" fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round"/>`;

const S=b=>`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">${b}</svg>`;
const T=(c,b)=>S(clip+`<g clip-path="url(#k)">${tile(c)}${b}</g>`);
const C=(x,y,r,c)=>`<circle cx="${x}" cy="${y}" r="${r}" fill="${c}"/>`;
const R=(d,c)=>`<path d="${d}" fill="${c}"/>`;
// wachlarz: promienie pod wybranymi kątami (stopnie, 0 = w górę)
const fan=(cx,cy,a,b,angs,wa,wb)=>angs.map(g=>rays(cx,cy,a,b,1,wa,wb,up+g*Math.PI/180)).join('');
const corner=[-78,-56,-34,-12], rise=[-54,-27,0,27,54];
const eyes5=c=>ln('M14.5 50q6 7 12 0M37.5 50q6 7 12 0',5.4,c);
const sig6=(c,w=5.2)=>ln('M10 27.5Q18 16.5 27 23.5V39.5Q32 44.5 37 39.5V23.5Q46 16.5 54 27.5',w,c)+ln('M24 53q8 2 16 0',5,c);
module.exports=[
 {id:'4a',svg:T(INK,R(fan(60,60,40,58,corner,4.4,8),W)+C(60,60,35,GOLD)+ln('M33 48q7 8.5 15 0',6,INK))},
 {id:'4b',svg:T(GOLD,R(fan(60,60,40,62,corner,4.4,8.4),INK)+ln('M33 48q7 8.5 15 0',6,INK))},
 {id:'4c',svg:T(INK,R(fan(60,60,40,58,corner,4.4,8),GOLD)+C(60,60,35,GOLD)+ln('M33 48q7 8.5 15 0',6,INK))},
 {id:'5a',svg:T(INK,R(fan(32,60,31,52,rise,3.6,7),W)+C(32,60,26,GOLD)+eyes5(INK))},
 {id:'5b',svg:T(GOLD,R(fan(32,60,31,56,rise,3.6,7.6),INK)+eyes5(INK))},
 {id:'5c',svg:T(INK,R(fan(32,62,34,54,rise,3.8,7.6),W)+C(32,62,29,GOLD)+ln('M10.5 53Q19 41.5 27 46H37Q45 41.5 53.5 53',5.4,INK)+R('M28 44H36V66H28Z',INK))},
 {id:'6a',svg:S(C(32,32,32,GOLD)+sig6(INK))},
 {id:'6b',svg:S(R(scallop(32,32,28.2,14,up),GOLD)+sig6(INK,5))},
 {id:'6c',svg:S(R(rays(32,32,24,32,12,4.8,6,up),INK)+C(32,32,25.5,GOLD)+ln('M13.5 29Q21 19.5 28 24H36Q43 19.5 50.5 29',5,INK)+R('M28 22H36V41H28Z',INK)+ln('M26 49h12',4.4,INK)),dark:S(R(rays(32,32,24,32,12,4.8,6,up),W)+C(32,32,25.5,GOLD)+ln('M13.5 29Q21 19.5 28 24H36Q43 19.5 50.5 29',5,INK)+R('M28 22H36V41H28Z',INK)+ln('M26 49h12',4.4,INK))},
];
