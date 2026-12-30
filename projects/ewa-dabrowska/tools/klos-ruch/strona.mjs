// Buduje stronę podglądu: node strona.mjs > index.html
import fs from 'node:fs';import {V} from './klos.mjs';
const dir=new URL('../ewa-machanie/',import.meta.url);
const src=(fs.readFileSync(new URL('data.js',dir),'utf8')+'\n'+fs.readFileSync(new URL('engine.js',dir),'utf8')).replace(/^const /gm,'var ');
const E=new Function(src+';return {TREE_LINES,BODY,FILL2,K,F:frame({d:{s:0,e:0,w:0},wave:{e:0,w:0,n:1,T:1},raise:1,pause:1},0)}')();
const st=([d,w])=>`<path d="${d}" stroke-width="${w}"/>`, fi=d=>`<path d="${d}" fill="#1B1B1B" stroke="none"/>`, wh=d=>`<path d="${d}" fill="#fff" stroke="none"/>`;
const T=E.TREE_LINES, g=(x,y,s,o=.55)=>`<g transform="translate(${x} ${y})" opacity="${o}">${s}</g>`;
const yOf=d=>+d.split(' ')[2];
const tree=(t,skip=0)=>t.f.filter(d=>yOf(d)>skip).map(fi).join('');
// średnia brzoza skrócona od góry (stan z Framera 30.12)
const cut={
 b3:['M 17.95 50.5 C 17.95 51.01 17.94 51.52 17.94 52.02 C 17.77 68.09 17 75.57 17 99.11 C 17 122.66 17.94 158.53 17.94 193.29 C 17.94 228.06 17.26 276.25 17.17 297.5 C 17.09 303.03 15.98 306.51 12.33 308.13','M 26.87 50.5 C 26.87 51.01 26.86 51.52 26.86 52.02 C 26.78 68.09 26.1 75.57 26.18 99.11 C 26.27 122.66 27.12 158.44 27.12 193.29 C 27.2 228.14 26.61 276.25 26.52 296.65 C 26.52 302.6 27.71 306.51 31.03 308.21'],
 k1:['M 17.06 110.5 C 17.26 133.4 17.94 163.75 17.94 193.29 C 17.94 228.06 17.26 276.25 17.17 297.5 C 17.09 303.03 15.98 306.51 12.33 308.13','M 26.27 110.5 C 26.51 133.38 27.12 163.67 27.12 193.29 C 27.2 228.14 26.61 276.25 26.52 296.65 C 26.52 302.6 27.71 306.51 31.03 308.21'],
 k4:['M 18.05 28.5 C 18.02 36.83 17.98 45.31 17.94 52.02 C 17.77 68.09 17 75.57 17 99.11 C 17 122.66 17.94 158.53 17.94 193.29 C 17.94 228.06 17.26 276.25 17.17 297.5 C 17.09 303.03 15.98 306.51 12.33 308.13','M 26.91 28.5 C 26.9 36.83 26.89 45.31 26.86 52.02 C 26.78 68.09 26.1 75.57 26.18 99.11 C 26.27 122.66 27.12 158.44 27.12 193.29 C 27.2 228.14 26.61 276.25 26.52 296.65 C 26.52 302.6 27.71 306.51 31.03 308.21'],
 k2:['M 13.8 45.5 C 13.88 49 13.92 52 13.92 55.97 C 13.92 69.26 13.39 89.52 13.39 109.15 C 13.39 128.78 13.78 156 13.82 168 C 13.87 171.12 14.5 173.09 16.56 174','M 8.7 45.5 C 8.73 49 8.75 52 8.74 55.97 C 8.69 69.26 8.21 89.47 8.21 109.15 C 8.16 128.83 8.5 156 8.54 167.52 C 8.54 170.88 7.87 173.09 6 174.05']};
const trunk=a=>a.map(d=>st([d,1.53])).join(''), tw=a=>a.map(d=>st([d,1.41])).join('');
const C=710.5, R=1160;
const birch=[
 g(R-330-42,C-312,trunk(cut.k1)+tree(T.brzoza3,115)+tw(['M 17.3 137.75 C 16.28 136.82 13.05 133.5 11.01 132.14 C 8.88 130.7 5.91 129.76 4.89 129.34','M 17.65 159 C 16.88 158.41 13.57 156.2 12.72 155.69'])),
 g(R-17-42,C-312,trunk(cut.k4)+tree(T.brzoza3,30)+tw(['M 26.69 75.75 C 27.71 74.82 30.94 71.5 32.98 70.14 C 35.11 68.7 38.08 67.76 39.1 67.34'])),
 g(R-283-23,C-177,trunk(cut.k2)+tree(T.brzoza2,55)+tw(['M 8.7 56 C 8.12 55.47 6.3 53.6 5.15 52.83 C 3.95 52.02 2.27 51.49 1.69 51.25','M 8.65 68 C 8.22 67.66 6.34 66.42 5.86 66.13'])),
 g(R-99-23,C-177,T.brzoza2.p.slice(0,2).map(st).join('')+tree(T.brzoza2)+tw(['M 8.45 48 C 8.02 47.66 6.14 46.42 5.66 46.13']))].join('');
const s=376/105, klos=k=>`<g class="klos" data-k="${k}" transform="translate(882.72 ${C+19-376}) scale(${s}) translate(-33 2)">${V[k](1.5)}</g>`;
const ground=`<path stroke-width="1" d="M 3 11.3 C 30.7 11.48 118.4 12.2 169.2 12.13 C 220 12.09 269.9 10.67 307.7 10.58 C 345.6 10.54 364 11.84 396.4 11.84 C 428.7 11.75 466.5 10.44 501.6 10.47 C 536.7 10.51 571.8 12.16 606.9 12.13 C 642 12.09 684.5 10.67 712.2 10.67 C 739.9 10.67 752 11.75 783 11.84 C 806 11.93 833 10.67 861.8 10.58 C 895 10.58 934.7 12.13 972.6 12.13 C 1010.4 12.16 1069.5 11.03 1088.9 10.85 L 1120 11.3" transform="translate(40 ${C-15.3})"/>`;
// Ewa: kreski głowy zmienione we Framerze po 19.12
const old=['M 68.8 27.5','M 69.4 21.4','M 96.8 21.9','M 67.7 30.8','M 66.4 50.2','M 74.4 26.6','M 86 26.6'];
const neu=[['M 68.22 26 C 67.8 24.4 67.1 21.2 67.2 18.6 C 67.3 15.8 68 13.1 69.4 10.8 C 70.8 8.6 73.3 6.6 75.5 5.3 C 77.7 4 80.2 3.2 82.7 3.1 C 85.2 3 88.2 3.6 90.5 4.7 C 92.7 5.9 94.7 7.6 96 9.7 C 97.3 11.9 98 14.5 98.2 17.5 C 98.4 20.3 97.6 24.4 97.18 26',1.53],['M 66.9 33.6 C 65.4 35.4 62 36.8 61.2 39 C 60.6 41.4 60.6 43.8 61.2 45.6 C 61.9 47.2 64.4 48.45 66 48.75',1.41],['M 66.2 48.2 C 66.8 47 67.3 45.2 67.4 43.4 C 67.5 41.4 67.8 39 68.4 37.2 C 68.7 36.3 69.1 35.9 69.4 35.8',1.41]];
const {F}=E, body=E.BODY.filter(([d])=>!old.some(o=>d.startsWith(o))).concat(neu);
const ewa=`<g transform="translate(77 ${C-3-365.5})">`+
 g(15,.5,T.brzoza.p.map(st).join('')+tree(T.brzoza))+g(142,190,T.brzoza2.p.map(st).join('')+tree(T.brzoza2))+
 g(221,54.5,trunk(cut.b3)+tree(T.brzoza3,60)+tw(['M 26.34 83.75 C 27.36 82.82 30.59 79.5 32.63 78.14 C 34.76 76.7 37.73 75.76 38.75 75.34','M 26.24 105 C 27.01 104.41 30.32 102.2 31.17 101.69']))+
 g(168,292.5,T.krzew.p.map(st).join(''))+g(-70,352,T.trawa.p.map(st).join(''))+
 `<g transform="translate(7 50.5)">`+wh(F.body)+wh('M 66.9 33.6 C 65.4 35.4 62 36.8 61.2 39 C 60.6 41.4 60.6 43.8 61.2 45.6 C 61.9 47.2 64.6 47.9 66.2 48.2 C 66.8 47 67.3 45.2 67.4 43.4 C 67.5 41.4 67.8 39 68.4 37.2 C 68.7 36.3 69.1 35.9 69.4 35.8 C 69 35.4 67.4 34.7 66.9 33.6 Z')+body.map(st).join('')+st([F.fold,1.41])+wh(F.upperFill)+F.upper.map(st).join('')+wh(F.foreFill)+F.fore.map(st).join('')+wh(F.handFill)+F.hand.map(st).join('')+st([F.cuff,1.53])+
 `<ellipse class="p" cx="76.9" cy="27.2" rx="1" ry="1" fill="#1B1B1B" stroke="none"/><ellipse class="p" cx="88.5" cy="27.2" rx="1" ry="1" fill="#1B1B1B" stroke="none"/><path class="lid" data-x="74.4" data-c="76.9" stroke-width="1.41"/><path class="lid" data-x="86" data-c="88.5" stroke-width="1.41"/></g></g>`;
const A='fill="none" stroke="#1B1B1B" stroke-linecap="round" stroke-linejoin="round"';
const L=[
 ['razem','Wdech z wiatrem','Kłos pochyla się i bierze wdech, prostuje się i robi wydech. Oddech jest delikatniejszy niż w pozostałych wariantach.','Na stronie About. Start po 1,5 s, jeden oddech: 6,4 s'],
 ['lekki','Lżejsze oddychanie','Jak oddychanie, ale Kłos rozszerza się o około jedną trzecią mniej.','Jeden oddech: 5,6 s'],
 ['lekkiwiatr','Lżejsze oddychanie i wiatr','Kłos oddycha i lekko się wychyla, każde we własnym rytmie. Podstawa stoi.','Dwa oddechy na jeden ruch wiatru: 11,2 s'],
 ['oddech','Oddychanie, pierwsza wersja','Kłos powoli rozszerza się w najszerszym miejscu i zwęża, jakby coś w nim oddychało. Czubek, podstawa i oś stoją.','Jeden oddech: 5,6 s'],
 ['fala','Fala oddechu','To samo rozszerzenie, ale wędruje od podstawy do czubka, a potem jest chwila przerwy.','Jedna fala: 6 s'],
 ['wiatr','Wiatr','Cały Kłos lekko się wychyla, najmocniej przy czubku. Podstawa stoi w miejscu.','Cały ruch: 10 s'],
 ['swiatlo','Światło','Obrys stoi. Poprzeczne kreski po kolei bledną i wracają, od dołu do góry.','Jedno przejście: 5,6 s'],
 ['obrot','Obrót','Obrys stoi. Poprzeczne kreski krążą wokół osi, jakby Kłos powoli się obracał.','Pełny obrót: 16 s']];
process.stdout.write(`<!DOCTYPE html>
<html lang="pl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Kłos w ruchu: osiem wariantów</title>
<meta name="claude:search" content="Podgląd ośmiu animacji rysunku Kłosa z intro strony About: wdech z wiatrem, lżejsze oddychanie, lżejsze oddychanie z wiatrem, oddychanie, fala oddechu, wiatr, światło i obrót. U góry całe intro z przełącznikiem wariantów, niżej wszystkie warianty obok siebie. Czarne cienkie linie na białym tle.">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400;500;600&family=Instrument+Serif&display=swap">
<style>
:root{color-scheme:light}*{box-sizing:border-box;min-width:0}
body{margin:0;background:#fff;color:#1b1b1b;font:16px/1.5 "Instrument Sans",system-ui,sans-serif;overflow-x:clip}
main{max-width:1240px;margin:auto;padding:28px 20px 64px}
h1,h2{font-family:"Instrument Serif",Georgia,serif;font-weight:400;line-height:1.2;margin:0}
h1{font-size:36px}h2{font-size:28px}p{margin:0}
.bar{display:flex;flex-wrap:wrap;gap:8px;margin:18px 0 0}
button{font:inherit;min-height:44px;padding:8px 18px;border:1px solid #1b1b1b;border-radius:99px;background:#fff;color:#1b1b1b;cursor:pointer}
button[aria-pressed=true]{background:#1b1b1b;color:#fff}button:focus-visible{outline:2px solid #1b1b1b;outline-offset:3px}
svg{display:block;width:100%;height:auto}
.stage{border-bottom:1px solid #ddd;padding-bottom:24px}
.stage text{fill:#1b1b1b;stroke:none;text-anchor:middle}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,340px),1fr));gap:48px 30px;margin-top:40px}
.grid svg{max-width:380px;margin:0 auto 14px}
.card p{margin-top:6px;max-width:44ch}.t{color:#666;font-size:14px}
.how{margin-top:48px;padding-top:20px;border-top:1px solid #ddd;max-width:72ch}
</style></head><body><main>
<h1>Kłos w ruchu: osiem wariantów</h1>
<div class="stage"><div class="bar" role="group" aria-label="Wariant w całym intro">${L.map(([k,t],i)=>`<button id="b-${k}" data-k="${k}" aria-pressed="${!i}">${t}</button>`).join('')}<button id="b-stoi" data-k="stoi" aria-pressed="false">Bez ruchu</button></div>
<svg viewBox="0 250 1200 480" ${A} role="img" aria-label="Intro strony About z Ewą po lewej i Kłosem po prawej"><text x="600" y="294" font-size="14" font-family="Instrument Sans,sans-serif">About</text><g font-family="Instrument Serif,serif" font-size="52"><text x="600" y="357">A Sculptor Working</text><text x="600" y="414">with the Forest Floor</text></g>${ewa}${birch}${ground}<g id="slot">${klos('razem')}</g></svg></div>
<div class="grid">${L.map(([k,t,d,c],i)=>`<section class="card"><svg viewBox="780 350 380 372" ${A} role="img" aria-label="${t}">${birch}${ground}${klos(k)}</svg><h2>${t}</h2><p>${d}</p><p class="t">${c}</p></section>`).join('')}
<section class="card"><svg viewBox="780 350 380 372" ${A} role="img" aria-label="Bez ruchu">${birch}${ground}${klos('stoi')}</svg><h2>Bez ruchu</h2><p>Nieruchomy rysunek, do porównania.</p></section></div>
<div class="how"><h2>We Framerze</h2><p style="margin-top:8px">Wszystkie osiem da się zrobić bez komponentu kodowego: ruch jest zapisany w samym rysunku SVG, tak jak w Tańcu deszczu na About. Grubość linii się nie zmienia. Na telefonie Kłos jest w intro ukryty, więc ruch będzie tylko na komputerze i tablecie.</p></div>
</main><script>{
const all=[...document.querySelectorAll('svg')],still=matchMedia('(prefers-reduced-motion: reduce)').matches;
if(still)all.forEach(s=>s.pauseAnimations());
const slot=document.getElementById('slot'),src={};document.querySelectorAll('.grid .klos').forEach(g=>src[g.dataset.k]=g);
const btns=[...document.querySelectorAll('button')];
btns.forEach(b=>b.addEventListener('click',()=>{btns.forEach(x=>x.setAttribute('aria-pressed',x===b));slot.replaceChildren(src[b.dataset.k].cloneNode(true));slot.ownerSVGElement.setCurrentTime(0)}));
const lids=[...document.querySelectorAll('.lid')],pup=[...document.querySelectorAll('.p')],mix=(a,b,c)=>a+(b-a)*c;
const eyes=c=>{lids.forEach(l=>{const x=+l.dataset.x,m=+l.dataset.c,e=26.6+.3*c,k=mix(26.4,27.2,c),y=mix(25.2,28,c);l.setAttribute('d','M '+x+' '+e+' C '+(x+.4)+' '+k+' '+(m-.8)+' '+y+' '+m+' '+y+' C '+(m+.8)+' '+y+' '+(x+4.6)+' '+k+' '+(x+5)+' '+e)});pup.forEach(p=>{p.setAttribute('ry',Math.max(0,1-c*1.15));p.setAttribute('cy',27.2+.5*c)})};
eyes(0);
const ez=x=>x<=0?0:x>=1?1:x*x*(3-2*x);
const blink=(twice)=>{const t0=performance.now();const f=now=>{const d=(now-t0)/1000;eyes(d<.11?ez(d/.07):1-ez((d-.11)/.15));if(d<.27)requestAnimationFrame(f);else{eyes(0);if(twice)setTimeout(blink,120)}};requestAnimationFrame(f)};
const next=()=>setTimeout(()=>{blink(Math.random()<.2);next()},2500+Math.random()*3500);
if(!still)next();
}</script></body></html>`);
