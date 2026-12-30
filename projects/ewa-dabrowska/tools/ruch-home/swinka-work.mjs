// Wieksza swinka w intro na Work ("Dzik duży" I3BnvmrSE): ruch jak swinka na Home (Practice), bez unoszenia tulowia na nogach (Piotr 30.12).
// Rysunek w spoczynku = dokladnie sciezki wektora z Framera. Zwrot glowy przeniesiony z generate.mjs (skala ok. 1,5), ogonek ten sam.
// Jeden SVG z wbudowana animacja (SMIL), bez kodu. Uzycie: node swinka-work.mjs <plik.svg>
import fs from "node:fs"
const THICK = 1.53, THIN = 1.41, CYC = 6, COLOR = "#1B1B1B" // token "Grafiki liniowe" nsNStuS4a
const START = 1.5 // rysunek pojawia sie na stronie w 1,1-1,7 s, wiec petla rusza chwile pozniej (pierwszy zwrot glowy 2,9 s)
const f = (n) => String(+n.toFixed(2))
const ease = (t) => (t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2)
const nums = (d) => d.match(/-?[\d.]+/g).map(Number)
const put = (d, v) => { let i = 0; return d.replace(/-?[\d.]+/g, () => f(v[i++])) }
const mix = (a, b, h) => { const n = nums(b); return put(a, nums(a).map((v, i) => v + (n[i] - v) * h)) }

// ---- Work (wektor z Framera, 148 x 97) ----
const BODY = "M2.882 43.46C7.278 31.581 17.947 25.533 33 19.485C50.995 10.516 81.113 7.595 105.175 13.437C126.295 18.025 141.36 31.581 141.36 49.508C141.36 61.603 135.293 69.112 129.432 73.493L129.432 93.097C129.432 98.301 120.228 98.301 120.228 93.097L118.763 78.08L108.311 78.08L106.846 93.097C106.846 98.301 97.643 98.301 97.643 93.097L96.177 76.62C81.113 78.08 69.196 78.08 59.993 76.62L58.527 93.097C58.527 98.301 49.53 98.301 49.53 93.097L48.065 75.159L40.533 73.493L39.067 91.637C39.067 96.851 29.864 96.851 29.864 91.637L29.864 69.112C20.866 63.064 11.88 60.143 5.813 57.016C-0.884 54.095 -0.884 48.047 2.882 43.46"
const SNOUT = "M2.253 45.342C-0.048 46.803 -0.677 50.763 0.788 53.684C2.459 56.605 4.76 56.389 5.596 53.684C6.225 50.763 5.183 45.548 2.253 45.342"
const EAR = "M34.466 18.717L38.438 5.724C39.067 3.43 40.739 3.224 42.204 4.89L48.065 13.437"
const EYE = "M18.566 34.913C19.195 35.54 20.66 37.001 21.919 37.001C23.167 37.001 24.633 35.746 25.262 34.913"
const MOUTH = "M11.25 57.438C13.964 56.605 16.688 53.684 16.482 48.469"
const TAIL = "M141.36 47.214C146.385 46.381 149.304 42.216 147.427 38.667C146.168 35.962 142.825 36.579 142.825 39.089"
const HOOVES = "M31.535 84.128L39.067 84.128M49.53 86.422L58.527 86.422M97.643 86.422L106.846 86.422M120.228 85.589L129.432 85.589"
const BRISTLES = [[0.629, 11.674, 0, 3.754], [8.162, 10.007, 7.532, 2.088], [15.694, 8.969, 15.694, 2.716], [23.215, 8.763, 23.638, 0], [30.747, 8.969, 32.006, 1.039], [38.28, 10.224, 39.951, 3.127], [45.812, 11.674, 46.854, 3.343], [53.344, 13.967, 54.386, 7.93], [61.32, 15.959, 62.96, 11.262]]
  .map(([a, b, c, d]) => `M${f(a + 53.502)} ${b}L${f(c + 53.502)} ${d}`).join("")
const WAVES = [
  "M49.53 27.827C52.037 30.531 54.544 30.531 57.062 27.827C59.569 30.531 62.076 30.531 64.594 27.827C67.101 30.531 69.609 30.531 72.116 27.827C74.634 30.531 77.141 30.531 79.648 27.827C82.166 30.531 84.673 30.531 87.18 27.827C89.687 30.531 92.205 30.531 94.712 27.827C97.219 30.531 99.737 30.531 102.244 27.827C104.752 30.531 107.259 30.531 109.777 27.827C112.284 30.531 114.791 30.531 117.309 27.827",
  "M39.067 40.55C41.575 43.46 44.299 43.46 46.806 40.55C49.324 43.46 52.037 43.46 54.544 40.55C57.268 43.46 59.993 43.46 62.5 40.55C65.007 43.46 67.731 43.46 70.238 40.55C72.962 43.46 75.676 43.46 78.183 40.55C80.701 43.46 83.414 43.46 85.932 40.55C88.439 43.46 91.152 43.46 93.877 40.55C96.384 43.46 99.108 43.46 101.615 40.55C104.122 43.46 106.846 43.46 109.56 40.55C112.078 43.46 114.791 43.46 117.309 40.55C119.816 43.46 122.529 43.46 125.047 40.55",
  "M58.527 54.095C61.034 56.81 63.542 56.81 66.049 54.095C68.567 56.81 71.074 56.81 73.581 54.095C76.099 56.81 78.606 56.81 81.113 54.095C83.62 56.81 86.138 56.81 88.645 54.095C91.152 56.81 93.67 56.81 96.177 54.095C98.685 56.81 101.192 56.81 103.71 54.095C106.217 56.81 108.724 56.81 111.242 54.095C113.749 56.81 116.256 56.81 118.763 54.095C121.281 56.81 123.788 56.81 126.295 54.095C128.813 56.81 131.32 56.81 133.828 54.095",
  "M34.466 64.524C36.973 67.445 39.491 67.445 41.998 64.524C44.505 67.445 47.023 67.445 49.53 64.524C52.037 67.445 54.544 67.445 57.062 64.524C59.569 67.445 62.076 67.445 64.594 64.524C67.101 67.445 69.609 67.445 72.116 64.524C74.634 67.445 77.141 67.445 79.648 64.524C82.166 67.445 84.673 67.445 87.18 64.524C89.687 67.445 92.205 67.445 94.712 64.524C97.219 67.445 99.737 67.445 102.244 64.524C104.752 67.445 107.259 67.445 109.777 64.524",
].join("")

// ---- Home (generate.mjs): profil i zwrot ----
const H_BODY = "M9 37C12 29 19 25 29 21C41 15 61 13 77 17C91 20 101 29 101 41C101 49 97 54 93 57L93 70C93 73.5 87 73.5 87 70L86 60L79 60L78 70C78 73.5 72 73.5 72 70L71 59C61 60 53 60 47 59L46 70C46 73.5 40 73.5 40 70L39 58L34 57L33 69C33 72.5 27 72.5 27 69L27 54C21 50 15 48 11 46C6.5 44 6.5 40 9 37"
const H_BODY_TURN = H_BODY.replace("M9 37C12 29 19 25 29 21", "M11.5 35.5C13 28.5 20 24.5 29 21").replace("C21 50 15 48 11 46C6.5 44 6.5 40 9 37", "C22 52 16.5 51 13 47.5C9.5 44 9.8 39.5 11.5 35.5")
// przeksztalcenie Home -> Work dopasowane do konturu metoda najmniejszych kwadratow
const fit = (k) => { const a = nums(H_BODY).filter((_, i) => i % 2 === k), b = nums(BODY).filter((_, i) => i % 2 === k), n = a.length, ma = a.reduce((s, v) => s + v) / n, mb = b.reduce((s, v) => s + v) / n; const s = a.reduce((t, v, i) => t + (v - ma) * (b[i] - mb), 0) / a.reduce((t, v) => t + (v - ma) ** 2, 0); return [s, mb - s * ma] }
const [SX, SY] = [fit(0), fit(1)]
const map = (d) => put(d, nums(d).map((v, i) => { const [s, t] = i % 2 ? SY : SX; return s * v + t }))
const BODY_TURN = (() => { const p = nums(H_BODY), q = nums(H_BODY_TURN); return put(BODY, nums(BODY).map((v, i) => v + (q[i] - p[i]) * (i % 2 ? SY : SX)[0])) })()

// ucho przy szczecinie: podstawa jedzie po grzbiecie, ktory sie nie rusza; drugie ucho: podstawa na tym samym punkcie krzywej czola w kazdej klatce
const bez = (p, t) => [0, 1].map((k) => (1 - t) ** 3 * p[0][k] + 3 * (1 - t) ** 2 * t * p[1][k] + 3 * (1 - t) * t * t * p[2][k] + t ** 3 * p[3][k])
const onX = (p, x) => { let a = 0, b = 1; for (let n = 0; n < 40; n++) { const m = (a + b) / 2; if (bez(p, m)[0] < x) a = m; else b = m } return a }
const pairs = (d) => { const n = nums(d); return n.reduce((r, v, i) => (i % 2 ? r[r.length - 1].push(v) : r.push([v]), r), []) }
const BROW = pairs(BODY).slice(0, 4), BROW_TURN = pairs(BODY_TURN).slice(0, 4), BACK = pairs(BODY).slice(3, 7)
const pt = (q) => `${f(q[0])} ${f(q[1])}`
const X = (x) => SX[0] * x + SX[1]
const ex0 = nums(EAR)[0]
const back = (x) => bez(BACK, onX(BACK, x))
const EAR_TURN = `M${pt(back(ex0 + 1.5 * SX[0]))}${map("M34.6 11.3C35.1 9.9 36.2 9.8 37.1 11").replace("M", "L")}L${pt(back(nums(EAR).at(-2) + 1.5 * SX[0]))}`
const eT = [20.8, 27.8].map((x) => onX(BROW_TURN, X(x))), [e0, e1] = eT.map((t) => bez(BROW, t)), [g0, g1] = eT.map((t) => bez(BROW_TURN, t))
const mid = (k) => [e0[0] + (e1[0] - e0[0]) * k, e0[1] + (e1[1] - e0[1]) * k]
const HEAD = [ // [sciezka w profilu, po zwrocie, czy pojawia sie dopiero przy zwrocie]
  [SNOUT, map("M15 38.4C11.2 38.4 9.9 42.8 12.2 45.5C14.2 47.7 17.8 46.8 18.8 43.8C19.8 41 18 38.4 15 38.4"), 0],
  [EAR, EAR_TURN, 0],
  [`M${pt(e0)}L${pt(mid(0.2))}C${pt(mid(0.35))} ${pt(mid(0.5))} ${pt(mid(0.65))}L${pt(e1)}`, `M${pt(g0)}${map("M21.3 15.6C21.5 14.2 22.6 13.9 23.5 14.9").replace("M", "L")}L${pt(g1)}`, 1],
  [EYE, map("M22.6 32.2C23.1 32.8 24.2 33.9 25.1 33.9C26 33.9 27.1 32.9 27.6 32.3"), 0],
  [map("M12.6 31.8C12.7 31.9 12.8 32 12.9 32C13 32 13.1 31.9 13.2 31.8"), map("M14.9 32C15.2 32.6 15.9 33.5 16.6 33.5C17.3 33.5 18 32.7 18.4 32.1"), 1],
  [MOUTH, map("M19.6 48.9C21.6 48.4 23.9 46.4 24 43.2"), 0],
  [map("M8.4 41L8.4 42M9.6 41L9.6 42"), map("M13.7 42L13.7 43.5M16.2 41.8L16.2 43.3"), 1],
]
// ---- czas: jak na Home (zwrot 1,4-2,0 s, powrot 3,9-4,5 s, trzy machniecia ogonkiem 2,1-3,7 s, cykl 6 s) ----
const ts = [0], us = [0]
for (let n = 1; n <= 6; n++) { ts.push(1.4 + n / 10); us.push(ease(n / 6)) }
for (let n = 1; n <= 6; n++) { ts.push(3.9 + n / 10); us.push(1 - ease(n / 6)) }
const time = ` begin="${START}s" dur="${CYC}s" repeatCount="indefinite"`
const frames = (name, vals) => `<animate attributeName="${name}"${time} calcMode="discrete" keyTimes="${ts.map((t) => +(t / CYC).toFixed(5)).join(";")}" values="${vals.join(";")}"/>`
const turn = (w, p, q, late) => `<path stroke-width="${w}" d="${p}"${late ? ' opacity="0"' : ""}>${frames("d", us.map((u) => mix(p, q, u)))}${late ? frames("opacity", us.map((u) => (u < 0.1 ? 0 : 1))) : ""}</path>`
const WAG = [[0, 0], [2.1, 0], [2.35, 38], [2.65, -8], [2.95, 36], [3.25, -6], [3.5, 18], [3.7, 0], [CYC, 0]]
const tail = `<path stroke-width="${THICK}" d="${TAIL}"><animateTransform attributeName="transform" type="rotate"${time} calcMode="spline" keyTimes="${WAG.map(([t]) => +(t / CYC).toFixed(5)).join(";")}" keySplines="${WAG.slice(1).map(() => ".4 0 .6 1").join(";")}" values="${WAG.map(([, d]) => `${d} 141.36 47.214`).join(";")}"/></path>`
// warstwa we Framerze: 165 x 114, left 1, top 12 w ramce "Stado"; wektor mial poczatek w 9.826, 20.731, wiec skala 1:1 i to samo miejsce
const svg = `<svg xmlns="http://www.w3.org/2000/svg" width="165" height="114" viewBox="-8.826 -8.731 165 114" fill="none" stroke="${COLOR}" stroke-linecap="round" stroke-linejoin="round">${turn(THICK, BODY, BODY_TURN)}<path stroke-width="${THICK}" d="${HOOVES}"/><path stroke-width="${THIN}" d="${BRISTLES}${WAVES}"/>${tail}${HEAD.map(([p, q, late]) => turn(THICK, p, q, late)).join("")}</svg>`
fs.writeFileSync(process.argv[2], svg)
console.log(svg.length, "skala", SX[0].toFixed(3), SY[0].toFixed(3))
