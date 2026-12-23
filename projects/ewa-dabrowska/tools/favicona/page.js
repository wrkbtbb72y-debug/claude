const fs=require('fs'),ic=require('./icons.js');
const T=[
['Cała głowa, kreska','Najbliżej rysunku ze strony: falbanka grzywy, zamknięte oczy, uśmiech. W 16 px robi się delikatna i blada.','słabiej'],
['Cała głowa, sylwetka','Pełna, czarna grzywa i jasna twarz. Wyraźniejsza od kreski, ale oczy w 16 px prawie znikają.','średnio'],
['Słońce bez twarzy','Same wiązki trzciny i złoty krążek. Bardzo czytelne, ale to już słońce, a nie stwór.','dobrze'],
['Zza rogu','Stwór zagląda z dolnego rogu. Widać jedno oko i kawałek grzywy.','średnio'],
['Wschód','Głowa wschodzi zza dolnej krawędzi jak słońce. Jest i grzywa, i zamknięte oczy.','dobrze'],
['Sama twarz','Brwi przechodzące w nos jedną linią, jak w rzeźbie. Bez grzywy, za to twarz zostaje czytelna.','najlepiej'],
['Pół głowy','Twarz ucięta lewą krawędzią, grzywa rozchodzi się w prawo.','średnio'],
['Jedno oko','Największe zbliżenie: zamknięta powieka, a rzęsy są wiązkami trzciny.','dobrze'],
['Litera E w grzywie','Kształt grzywy z inicjałem Ewy zamiast twarzy. Czytelna, ale mniej osobista.','dobrze'],
['Zdjęcie rzeźby','Prawdziwa złota twarz. Piękna w dużym rozmiarze, w 16 px zostaje brązowa kulka.','słabo'],
];
const u=(i,k,z)=>'data:image/png;base64,'+fs.readFileSync(`out/${ic[i].id}${k}-${z}.png`).toString('base64');
const tab=(i,d)=>{const k=d&&ic[i].dark?'-ciemny':'';return `<div class="tab ${d?'d':'l'}"><span><img width="16" height="16" alt="" src="${u(i,k,64)}">Ewa Dąbrowska</span></div>`};
const li=T.map(([n,o,w],i)=>`<li${i==5?' class="top"':''}><div class="big"><img width="132" height="132" alt="Propozycja ${i+1}: ${n}" src="data:image/svg+xml;base64,${Buffer.from(ic[i].svg).toString('base64')}"></div><h2>${i+1}. ${n}</h2><p>${o}</p>${tab(i,0)}${tab(i,1)}<p class="px"><img width="64" height="64" alt="Powiększone piksele wersji 16 px" src="${u(i,'',16)}"><span>Po lewej 16 px w powiększeniu.<br>Czytelność: <b>${w}</b></span></p></li>`).join('');
fs.writeFileSync('index.html',`<!DOCTYPE html><html lang="pl"><head><meta charset="utf-8"><title>Favicona ze słonecznym stworem</title><meta name="claude:search" content="Plansza z dziesięcioma propozycjami favicony opartej na głowie rzeźby Słoneczny Stwór. Każda jest pokazana duża, na jasnej i ciemnej karcie przeglądarki w 16 px oraz jako powiększone piksele."><meta name="viewport" content="width=device-width,initial-scale=1"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400;600&family=Instrument+Serif&display=swap"><style>
:root{color-scheme:light}*{box-sizing:border-box;min-width:0}
body{margin:0;background:#fff;color:#1b1b1b;font:16px/1.5 "Instrument Sans",Arial,sans-serif}
main{max-width:1320px;margin:auto;padding:40px clamp(16px,3vw,40px)}
h1{font:400 clamp(34px,5vw,52px)/1.08 "Instrument Serif",Georgia,serif;margin:0 0 12px}
header p{max-width:66ch;margin:0 0 8px}
ul{list-style:none;margin:36px 0 0;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,225px),1fr));gap:44px 24px}
li{display:grid;grid-template-rows:subgrid;grid-row:span 6;gap:0}
.big{background:#f0efeb;display:grid;place-items:center;padding:30px}.top .big{background:#1b1b1b}
h2{font:400 26px/1.2 "Instrument Serif",Georgia,serif;margin:14px 0 4px}li>p{margin:0 0 14px;font-size:15px}
.tab{padding:7px 8px 0}.l{background:#dee1e6}.d{background:#1f2023;color:#e8eaed}
.tab span{display:flex;align-items:center;gap:8px;font:13px/1.4 Arial,sans-serif;padding:8px 10px;border-radius:8px 8px 0 0;background:#fff}.d span{background:#3c3d41}
li .px{display:flex;gap:12px;align-items:center;margin:14px 0 0;font-size:14px}.px img{image-rendering:pixelated;flex:none}
</style></head><body><main><header><h1>Favicona ze słonecznym stworem</h1><p>Na karcie przeglądarki ikona ma tylko 16 × 16 px (na ostrych ekranach 32 × 32). Do Framera wgrywa się plik 64 × 64 px, w razie potrzeby osobno na jasny i ciemny motyw.</p><p>Polecam nr 6. Na drugim miejscu nr 5, jeśli grzywa ma zostać.</p></header><ul>${li}</ul></main></body></html>`);
