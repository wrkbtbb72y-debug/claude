const fs=require('fs');
const INK='#000000',W='#FFFFFF';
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

// runda 4: warianty 6b, tylko czerń i biel
const G=(x,y,k,b)=>`<g transform="translate(${x} ${y}) scale(${k})">${b}</g>`; // x,y = środek głowy
const head=(a,b,w=5,n=14,r=28.2)=>`<g transform="translate(-32 -32)">${R(scallop(32,32,r,n,up),a)}${sig6(b,w)}</g>`;
const sc=(r,n)=>scallop(0,0,r,n,up);
const face=(c,w)=>`<g transform="translate(-32 -32)">${sig6(c,w)}</g>`;
// głowa przycięta czarną obwódką, żeby nie zlewała się z jasną kartą
const inset=b=>`<clipPath id="q"><rect x="4" y="4" width="56" height="56" rx="10.5"/></clipPath><g clip-path="url(#q)">${b}</g>`;
// runda 5: sam kontur, wszystkie linie tej samej grubości (5); out = obrys na zewnątrz, mid = na środku krawędzi
const st=(n,w,c)=>`<path d="${sc(28.2,n)}" fill="none" stroke="${c}" stroke-width="${w}" stroke-linejoin="round"/>`;
const out=(l,b,n=14)=>st(n,10,l)+R(sc(28.2,n),b)+face(l,5);
const mid=(l,b,n=14)=>R(sc(28.2,n),b)+st(n,5,l)+face(l,5);
module.exports=[
 {id:'6b-10',svg:T(W,G(32,32,.79,out(INK,W)))},
 {id:'6b-11',svg:T(W,G(32,32,.84,mid(INK,W)))},
 {id:'6b-12',svg:T(W,G(32,32,.77,out(INK,W,10)))},
 {id:'6b-13',svg:S(G(32,32,.855,out(INK,W)))},
 {id:'6b-14',svg:S(G(32,32,.83,out(INK,W,10)))},
 {id:'6b-15',svg:T(INK,G(32,32,.79,out(W,INK)))},
];
