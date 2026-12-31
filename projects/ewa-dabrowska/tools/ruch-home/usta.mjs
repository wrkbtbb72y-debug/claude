// Na About (od 30.12) postacie i usta sa w jednym SVG (JcLc4l0oa).
// Usta spiewakow (Home i About): elipsa, ktorej wysokosc zmienia sie w SVG, wiec linia ma stala grubosc.
// Uzycie: node usta.mjs <kolor> <grubosc>   np. node usta.mjs "#fff" 0.704  (telefon 0.897); About "#1B1B1B" 0.356 / 0.492 / 0.555
// Poprzednia wersja (do 30.12): sciezka M0 -2.3C0.94 -2.3 1.7 -1.27 1.7 0C1.7 1.27 0.94 2.3 0 2.3C-0.94 2.3 -1.7 1.27 -1.7 0C-1.7 -1.27 -0.94 -2.3 0 -2.3Z
// i na ramce ust Loop, Mirror, Rotate X 70, ease .44,0,.56,1, czasy 0.92 / 1.17 / 1.03 s, opoznienia 0 / 0.25 / 0.1 s.
const [color = "#fff", sw = "0.704"] = process.argv.slice(2)
const SCALE = 0.85, RX = 1.7 * SCALE, RY = 2.3 * SCALE, N = 12
const ease = (x) => { let a = 0, b = 1; for (let i = 0; i < 40; i++) { const m = (a + b) / 2; if (3 * (1 - m) ** 2 * m * 0.44 + 3 * (1 - m) * m * m * 0.56 + m ** 3 < x) a = m; else b = m } return 3 * (1 - a) * a * a + a ** 3 }
const ry = Array.from({ length: N + 1 }, (_, i) => +(RY * Math.cos((70 * Math.PI) / 180 * ease(i / N))).toFixed(3))
const vals = [...ry, ...ry.slice(0, -1).reverse()].join(";")
for (const [name, dur, delay] of [["lewa", 0.92, 0], ["srodkowa", 1.17, 0.25], ["prawa", 1.03, 0.1]])
  console.log(name, `<svg xmlns="http://www.w3.org/2000/svg" width="6" height="8" viewBox="-2.85 -3.603 5.7 7.205" fill="none" stroke="${color}" stroke-linecap="round" stroke-linejoin="round"><ellipse cx="0" cy="0" rx="${+RX.toFixed(3)}" ry="${+RY.toFixed(3)}" stroke-width="${sw}"><animate attributeName="ry" begin="${delay}s" dur="${(2 * dur).toFixed(2)}s" repeatCount="indefinite" values="${vals}"/></ellipse></svg>`)
