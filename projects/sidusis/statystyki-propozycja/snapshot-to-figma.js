const { chromium } = require('playwright');
const fs=require('fs');
const CSS = `
main.flex-grow-1{background:#E7EEF9}
@media(min-width:1200px){main .container.mt-5{max-width:1272px!important;padding-left:0!important;padding-right:0!important}}
@media(min-width:768px) and (max-width:1199.98px){main .container.mt-5{max-width:698px!important;padding-left:0!important;padding-right:0!important}}
@media(max-width:767.98px){main .container.mt-5{padding-left:16px!important;padding-right:16px!important}}
main .container.mt-5 h1{text-align:left!important;font-weight:700!important;font-size:32px!important;line-height:40px!important;margin:40px 0 32px!important;color:#052C65!important}
@media(max-width:767.98px){main .container.mt-5 h1{font-size:28px!important;line-height:36px!important}}
ul.list{gap:24px!important}
@media(max-width:767.98px){ul.list>li.list-field{margin:0 0 16px!important}}
ul.list{grid-auto-rows:auto!important;grid-template-rows:none!important}
li.list-field{height:auto!important;min-height:0!important;border:0!important;border-radius:20px!important;background:#fff!important;box-shadow:none!important}
li.list-field>article.stats>.react-datepicker-wrapper{position:absolute!important;top:20px!important;right:24px!important;width:auto!important;margin:0!important}
li.list-field>article.stats{position:relative!important;height:100%!important;padding:24px!important;border-radius:20px!important}
h2.stats-header{font-weight:700!important;font-size:20px!important;line-height:28px!important;color:#052C65!important;margin-bottom:16px!important}
h2.stats-header{justify-content:flex-start!important;text-align:left!important;align-items:flex-start!important}
h2.stats-header svg{margin-top:2px!important;flex-shrink:0!important;margin-right:8px!important}
@media(max-width:767.98px){h2.stats-header{font-size:18px!important;line-height:26px!important}}
li.list-field dt{font-weight:700!important;font-size:32px!important;line-height:40px!important;color:#052C65!important}
li.list-field dd{font-size:16px!important;line-height:24px!important;color:#212529!important;margin:4px 0 24px!important}
li.list-field dd:last-of-type{margin-bottom:0!important}
.stats-withTopBorder{border-top:1px solid rgba(5,44,101,.1)!important;padding-top:12px!important}
.stats-button{font-size:14px!important;line-height:20px!important;border:1px solid rgba(5,44,101,.2)!important;border-radius:8px!important;background:#fff!important;color:#052C65!important;padding:7px 12px!important}
.highcharts-container text,.highcharts-container tspan{font-family:Lato,sans-serif!important}
.highcharts-axis-labels text,.highcharts-axis-title,.highcharts-axis-title tspan{fill:#595959!important}
.highcharts-legend-item text{fill:#212529!important}
.highcharts-data-label text{fill:#052C65!important}
`;
const MAP={'5d69b6':'#386DB2','9da9de':'#7EA2D6','ebd0dd':'#D3A6BE','dc97da':'#B884C0','93,105,182':'#386DB2','157,169,222':'#7EA2D6','235,208,221':'#D3A6BE'};
async function snap(pg,w){
  return pg.evaluate(async (w)=>{
    let css='';
    const walk=(rules)=>{for(const r of rules){ if(r instanceof CSSMediaRule){ if(matchMedia(r.conditionText).matches) walk(r.cssRules);} else if(r instanceof CSSSupportsRule){walk(r.cssRules)} else if(r instanceof CSSFontFaceRule||r instanceof CSSImportRule){} else css+=r.cssText+'\n';}};
    for(const ss of document.styleSheets){try{walk(ss.cssRules)}catch(e){}}
    const imgs=[...document.images];
    const clone=document.documentElement.cloneNode(true);
    const cimgs=[...clone.querySelectorAll('img')];
    for(let i=0;i<imgs.length&&i<cimgs.length;i++){try{const r=await fetch(imgs[i].currentSrc||imgs[i].src);const b=await r.blob();const d=await new Promise(res=>{const fr=new FileReader();fr.onload=()=>res(fr.result);fr.readAsDataURL(b)});cimgs[i].src=d;cimgs[i].removeAttribute('srcset');cimgs[i].removeAttribute('loading');}catch(e){}}
    clone.querySelectorAll('script,noscript,link,style,iframe,.highcharts-a11y-proxy-container,.highcharts-a11y-proxy-element,.highcharts-screen-reader-region-before-0,.highcharts-screen-reader-region-after-0,[class*="screen-reader"],.visually-hidden,.highcharts-exit-anchor,.CookieConsent,[class*="cookie"]').forEach(e=>e.remove());
    const st=document.createElement('style');st.textContent=css+`\nhtml,body{width:${w}px!important;min-width:${w}px!important;margin:0!important;overflow:visible!important}`;
    clone.querySelector('head').appendChild(st);
    return '<!DOCTYPE html>'+clone.outerHTML;
  },w);
}
(async () => {
  const b = await chromium.launch();
  for (const w of [1440,810,390]) for (const mode of ['prod','prop']) {
    const pg = await b.newPage({ viewport: { width: w, height: 900 }, deviceScaleFactor: 1 });
    await pg.goto('https://internet.gov.pl/stats/', { waitUntil: 'networkidle', timeout: 60000 }); await pg.waitForTimeout(2500);
    const rb=await pg.$('button:has-text("Rozumiem")'); if(rb){await rb.click().catch(()=>{}); await pg.waitForTimeout(400);}
    if(mode==='prop'){
      await pg.addStyleTag({content:CSS}); await pg.waitForTimeout(300);
      await pg.setViewportSize({width:w+40,height:900}); await pg.waitForTimeout(1200);
      await pg.setViewportSize({width:w,height:900}); await pg.waitForTimeout(2000);
      const n = await pg.evaluate((MAP)=>{
      let c=0; const conv=v=>{if(!v)return null;const s=v.toLowerCase().replace(/\s/g,'');for(const k in MAP){if(s==='#'+k||s.includes('rgb('+k+')')||s.includes('rgba('+k+',')){return MAP[k];}}return null;};
      for(const e of document.querySelectorAll('.highcharts-container svg *')){
        for(const a of ['fill','stroke','stop-color']){const v=e.getAttribute(a);const m=conv(v);if(m){e.setAttribute(a,m);c++;}}
        if(e.style){for(const p of ['fill','stroke','stopColor']){const m=conv(e.style[p]);if(m){e.style[p]=m;c++;}}}
        if(e.tagName==='text'){const tw=document.createTreeWalker(e,NodeFilter.SHOW_TEXT);let nd;while(nd=tw.nextNode()){const r=nd.nodeValue.replace(/(\d)\.(\d)/g,'$1,$2');if(r!==nd.nodeValue){nd.nodeValue=r;c++;}}}
      }
      for(const e of document.querySelectorAll('.highcharts-container .highcharts-data-label span, .highcharts-legend span')){const t=e.textContent;const r=t.replace(/(\d)\.(\d)/g,'$1,$2');if(r!==t)e.textContent=r;}
      return c;},MAP);
      await pg.waitForTimeout(500);
    }
    const html=await snap(pg,w);
    fs.writeFileSync(`snap-${mode}-${w}.html`,html);
    console.log(mode,w,(html.length/1024|0)+'KB');
    await pg.close();
  }
  await b.close();
})();
