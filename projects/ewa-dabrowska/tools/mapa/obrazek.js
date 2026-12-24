// Obraz mapy na telefon: node obrazek.js mapa.html obraz.png (bez list szczegółowych)
const { chromium } = require('playwright'), path = require('path');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 480, height: 900 }, deviceScaleFactor: 3, colorScheme: 'light', reducedMotion: 'reduce' });
  await p.goto('file://' + path.resolve(process.argv[2]));
  await p.addStyleTag({ content: `
    header{padding-block:28px 20px}h1{font-size:38px}header p{margin-top:8px}
    .scene{padding-block:22px 26px}.scene .top p,.pan,details,.l,.kl,.kurs p,footer{display:none}
    .scene h2,.block h2,.kurs h2{font-size:28px}
    .vs{margin-top:38px;gap:8px}.t{height:62px}.v .t::before,.v:first-child .t::before,.v:not(:first-child) .t::before{bottom:24px}
    .t .ik{height:min(48px,calc(64px/var(--r)))}.vs::before{top:30px;bottom:30px}
    .v[aria-expanded=true] .t{box-shadow:none}.v[aria-expanded=true] .n{text-decoration:none}
    .block{padding-top:28px}.st{margin-top:16px}.st li,.st .here{padding-bottom:12px}.st li:last-child{padding-bottom:0}
    .now{gap:12px;margin-top:14px}.now>li{padding-top:8px;border-top-width:1px}.now p{margin-top:2px;line-height:1.4}
    .kurs{margin-top:28px;padding-block:22px 28px}.lv{grid-template-columns:repeat(21,1fr);margin-top:14px}` });
  await p.evaluate(() => document.fonts.ready);
  await p.waitForTimeout(400);
  await p.screenshot({ path: process.argv[3], fullPage: true });
  await b.close();
})();
