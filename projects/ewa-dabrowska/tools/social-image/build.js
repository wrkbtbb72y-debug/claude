// Propozycje obrazka do udostępniania (1200 x 630). Zdjęcia i kroje w /tmp/og (pobrane z Framera i Google Fonts).
const {chromium}=require('playwright');const fs=require('fs');
const A='file:///tmp/og/a/',G=__dirname+'/../../content/';
const svg=(n,h,c='#1B1B1B')=>{let s=fs.readFileSync(G+`grafiki/statement/${n}-desktop.svg`,'utf8').replace(/#1B1B1B/gi,c);
 const [,w,hh]=s.match(/width="([\d.]+)" height="([\d.]+)"/);return s.replace(/width="[\d.]+" height="[\d.]+"/,`width="${w*h/hh}" height="${h}"`)};
const css=fs.readFileSync('/tmp/og/f/g.css','utf8')+`*{margin:0;box-sizing:border-box}body{width:1200px;height:630px;position:relative;overflow:hidden;background:#1B1B1B;color:#fff}
.n{font:400 132px/1 'Instrument Serif';letter-spacing:-.02em;white-space:nowrap}.s{font:400 46px/1.2 'Instrument Serif';margin-top:14px}.a{position:absolute}svg *{vector-effect:non-scaling-stroke;stroke-width:3.2px}`;
const P={
'1-ciemne-tlo':`<img class=a src="${A}hero.png" style="width:470px;left:70px;top:52px"><div class=a style="left:500px;top:206px"><div class=n style="font-size:116px">Ewa Dąbrowska</div><div class=s>Land-Art &amp; Sculpture</div></div>`,
'2-zlota-twarz':`<img class=a src="${A}sun2.jpg" style="width:1720px;left:0;top:-322px"><div class=a style="inset:0;background:linear-gradient(90deg,rgba(15,14,8,.72) 0%,rgba(15,14,8,.5) 42%,rgba(15,14,8,0) 62%)"></div><div class=a style="left:56px;top:168px"><div class=n>Ewa<br>Dąbrowska</div></div>`,
'2-zlota-twarz-v2':`<img class=a src="${A}sun2.jpg" style="width:1720px;left:0;top:-322px"><div class=a style="inset:0;background:linear-gradient(90deg,rgba(15,14,8,.72) 0%,rgba(15,14,8,.5) 42%,rgba(15,14,8,0) 62%)"></div><div class=a style="left:56px;top:138px"><div class=n>Ewa<br>Dąbrowska</div><div class=s style="font-size:62px;line-height:1.2;margin-top:20px">Land-Art &amp; Sculpture</div></div>`,
'3-stado':`<img class=a src="${A}herd.jpg" style="width:1200px;left:0;top:-70px"><div class=a style="inset:0;background:linear-gradient(0deg,rgba(20,12,6,.86) 0%,rgba(20,12,6,.66) 26%,rgba(20,12,6,0) 52%)"></div><div class=a style="left:52px;right:56px;bottom:34px;display:flex;justify-content:space-between;align-items:baseline"><div class=n>Ewa Dąbrowska</div><div class=s style="font-size:42px">Land-Art &amp; Sculpture</div></div>`,
'3-stado-v2':`<img class=a src="${A}herd.jpg" style="width:1200px;left:0;top:-100px"><div class=a style="inset:0;background:linear-gradient(0deg,rgba(20,12,6,.92) 0%,rgba(20,12,6,.78) 30%,rgba(20,12,6,0) 62%)"></div><div class=a style="left:52px;bottom:34px"><div class=n>Ewa Dąbrowska</div><div class=s style="font-size:68px;line-height:1.15;margin-top:8px">Land-Art &amp; Sculpture</div></div>`,
'4-rysunki':`<div class=a style="inset:0;background:#fff;color:#1B1B1B"><div class=a style="left:0;right:0;top:64px;display:flex;justify-content:center;align-items:flex-end;gap:62px">${svg('taniec-deszczu',250)}${svg('stwor',250)}${svg('herd',104)}${svg('planetnik',250)}</div><div class=a style="left:0;right:0;top:374px;text-align:center"><div class=n style="font-size:144px">Ewa Dąbrowska</div><div class=s>Land-Art &amp; Sculpture</div></div></div>`,
};
(async()=>{const O=process.argv[2];fs.mkdirSync(O,{recursive:true});const b=await chromium.launch();const p=await b.newPage({viewport:{width:1200,height:630}});
for(const k in P){fs.writeFileSync('/tmp/og/p.html',`<!doctype html><meta charset=utf8><style>${css}</style>${P[k]}`);await p.goto('file:///tmp/og/p.html');await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:`${O}/${k}.png`})}
await b.close()})();
