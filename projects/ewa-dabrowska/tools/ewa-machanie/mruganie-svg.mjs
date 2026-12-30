// Oczy Ewy (About) z mruganiem zapisanym w SVG. Wynik wkleić w pole SVG warstwy „Oczy (mruganie)” w komponencie s6HLGVkdg.
// node mruganie-svg.mjs > oczy.svg
const LOOP = 22;                              // s, cała pętla
const BLINKS = [3, 5.9, 11.2, 14, 14.38, 18.9]; // s, początki mrugnięć (14 i 14,38 = podwójne)
const CLOSE = .07, HOLD = .04, OPEN = .15;    // s
const K = '#1B1B1B';
const lerp = (a, b, c) => a + (b - a) * c, f = v => +v.toFixed(3);
const lid = (x, cx, c) => { const e = 26.6 + .3 * c, k = lerp(26.4, 27.2, c), m = lerp(25.2, 28, c);
  return `M ${x} ${f(e)} C ${f(x + .4)} ${f(k)} ${f(cx - .8)} ${f(m)} ${cx} ${f(m)} C ${f(cx + .8)} ${f(m)} ${f(x + 4.6)} ${f(k)} ${x + 5} ${f(e)}`; };
const T = [0], C = [0];
for (const b of BLINKS) { T.push(b, b + CLOSE, b + CLOSE + HOLD, b + CLOSE + HOLD + OPEN); C.push(0, 1, 1, 0); }
T.push(LOOP); C.push(0);
const time = `dur="${LOOP}s" repeatCount="indefinite" calcMode="spline" keyTimes="${T.map(t => +(t / LOOP).toFixed(5)).join(';')}" keySplines="${T.slice(1).map(() => '.4 0 .6 1').join(';')}"`;
const anim = (attr, fn) => `<animate attributeName="${attr}" ${time} values="${C.map(fn).join(';')}"/>`;
const eye = (x, cx, on) =>
  `<ellipse cx="${cx}" cy="27.2" rx="1" ry="1" fill="${K}" stroke="none">${on ? anim('ry', c => 1 - c) + anim('cy', c => f(27.2 + .5 * c)) : ''}</ellipse>` +
  `<path d="${lid(x, cx, 0)}">${on ? anim('d', c => lid(x, cx, c)) : ''}</path>`;
const eyes = on => eye(74.4, 76.9, on) + eye(86, 88.5, on);
// „ogranicz ruch”: zamiast mrugających pokazują się nieruchome, otwarte oczy
const css = '.ewa-oczy-stoi{display:none}@media (prefers-reduced-motion:reduce){.ewa-oczy-mruga{display:none}.ewa-oczy-stoi{display:inline}}';
console.log(`<svg xmlns="http://www.w3.org/2000/svg" width="22" height="10" viewBox="72 22 22 10" fill="none" stroke="${K}" stroke-width="1.41" stroke-linecap="round" stroke-linejoin="round"><style>${css}</style><g class="ewa-oczy-mruga">${eyes(true)}</g><g class="ewa-oczy-stoi">${eyes(false)}</g></svg>`);
