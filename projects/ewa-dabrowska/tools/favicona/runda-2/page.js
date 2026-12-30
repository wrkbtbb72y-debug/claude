const fs=require('fs'),ic=require('./icons.js');
const T=[
['4a','Biała grzywa','Cztery grube promienie zamiast wielu cienkich. Najmocniejszy kontrast, trzy kolory.','dobrze'],
['4b','Złote tło','Dwa kolory. Promienie mniej kojarzą się tu z grzywą, bardziej ze wzorem.','średnio'],
['4c','Złota grzywa','Dwa kolory na czarnym tle. Grzywa i twarz są jednym złotym kształtem.','dobrze'],
['5a','Biała grzywa','Pięć grubych promieni i wyraźniejsze oczy. Najbliżej wersji z pierwszej planszy.','dobrze'],
['5b','Złote tło','Prostsza i jaśniejsza, ale znika okrągły kształt głowy.','średnio'],
['5c','Brwi i nos','Zamiast oczu linia brwi i nosa z numeru 6. Poważniejsza, bardziej jak maska.','średnio'],
['6a','Gładki krążek','Czystszy rysunek brwi, nosa i ust. Najprostsza ze wszystkich.','najlepiej'],
['6b','Falbanka grzywy','Ta sama twarz, a brzeg jest pofalowany jak na rysunku stwora. W 16 px fala jest ledwo widoczna, w większych rozmiarach wyraźna.','najlepiej'],
['6c','Krótkie promienie','Cała głowa z grzywą. Twarz musi być przez to mniejsza i w 16 px robi się ciasno.','słabiej'],
];
const G={0:'Numer 4: zza rogu',3:'Numer 5: wschód',6:'Numer 6: sama twarz'};
const u=(i,k,z)=>'data:image/png;base64,'+fs.readFileSync(`out/${ic[i].id}${k}-${z}.png`).toString('base64');
const tab=(i,d)=>{const k=d&&ic[i].dark?'-ciemny':'';return `<div class="tab ${d?'d':'l'}"><span><img width="16" height="16" alt="" src="${u(i,k,64)}">Ewa Dąbrowska</span></div>`};
const li=T.map(([q,n,o,w],i)=>`${G[i]?`${i?'</ul>':''}<h2 class="g">${G[i]}</h2><ul>`:''}<li${i==7?' class="top"':''}><div class="big"><img width="132" height="132" alt="Wersja ${q}: ${n}" src="data:image/svg+xml;base64,${Buffer.from(ic[i].svg).toString('base64')}"></div><h3>${q}. ${n}</h3><p>${o}</p>${tab(i,0)}${tab(i,1)}<p class="px"><img width="64" height="64" alt="Powiększone piksele wersji 16 px" src="${u(i,'',16)}"><span>Po lewej 16 px w powiększeniu.<br>Czytelność: <b>${w}</b></span></p></li>`).join('');
fs.writeFileSync('index.html',`<!DOCTYPE html><html lang="pl"><head><meta charset="utf-8"><title>Favicona numery 4 5 6</title><meta name="claude:search" content="Plansza z dziewięcioma dopracowanymi wersjami favicony, w trzech grupach, opartej na głowie rzeźby Słoneczny Stwór. Każda jest pokazana duża, na jasnej i ciemnej karcie przeglądarki w 16 px oraz jako powiększone piksele."><meta name="viewport" content="width=device-width,initial-scale=1"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400;600&family=Instrument+Serif&display=swap"><style>
:root{color-scheme:light}*{box-sizing:border-box;min-width:0}
body{margin:0;background:#fff;color:#1b1b1b;font:16px/1.5 "Instrument Sans",Arial,sans-serif}
main{max-width:1320px;margin:auto;padding:40px clamp(16px,3vw,40px)}
h1{font:400 clamp(34px,5vw,52px)/1.08 "Instrument Serif",Georgia,serif;margin:0 0 12px}
header p{max-width:66ch;margin:0 0 8px}
ul{list-style:none;margin:18px 0 0;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,260px),1fr));gap:44px 24px}
li{display:grid;grid-template-rows:subgrid;grid-row:span 6;gap:0}
.big{background:#f0efeb;display:grid;place-items:center;padding:30px}.top .big{background:#1b1b1b}
h2.g{font:400 34px/1.15 "Instrument Serif",Georgia,serif;margin:52px 0 0}h3{font:400 26px/1.2 "Instrument Serif",Georgia,serif;margin:14px 0 4px}li>p{margin:0 0 14px;font-size:15px}
.tab{padding:7px 8px 0}.l{background:#dee1e6}.d{background:#1f2023;color:#e8eaed}
.tab span{display:flex;align-items:center;gap:8px;font:13px/1.4 Arial,sans-serif;padding:8px 10px;border-radius:8px 8px 0 0;background:#fff}.d span{background:#3c3d41}
li .px{display:flex;gap:12px;align-items:center;margin:14px 0 0;font-size:14px}.px img{image-rendering:pixelated;flex:none}
</style></head><body><main><header><h1>Favicona: numery 4, 5 i 6</h1><p>Każdy numer w trzech wersjach. Promieni jest mniej i są grubsze, a linie twarzy mocniejsze, żeby nie zlewały się w 16 px.</p><p>Polecam 6b. Jeśli wolisz wyraźne promienie grzywy, to 5a.</p></header>${li}</ul></main></body></html>`);
