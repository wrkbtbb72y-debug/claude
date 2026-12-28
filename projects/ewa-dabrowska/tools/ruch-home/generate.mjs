// Ruch grafik w Practice na Home: SVG z wbudowana animacja (SMIL), bez komponentu kodowego.
// Wzory ruchu przepisane z ArtworkMorph404.tsx (ED robocze): Singers = BREATHE, dzik = Herd `hr`.
// Uzycie: node generate.mjs <folder wyjsciowy>
import fs from "node:fs"
const out = process.argv[2]
const FPS = 10
// Spiewaczki: na 404 ROT = 0.36, drzenie 0.6 * 0.18, luk 2.2, cykl 4 s. Na Home odrobine mniej.
const ROT = 0.24, TREMBLE = 0.6 * 0.18 * 0.75, BEND = 2.2 * (ROT / 0.36), PHI = 0.36, PERIOD = 4
// Dzik: jak na 404 (5 j. w gore, cykl 6 s: 0,5-1,1 s w gore, 3,0-3,6 s w dol)
const LIFT = 5, LEG_TOP = 60.5, FEET = 69
const ease = (t) => (t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2)
const rnd = (a, b) => { const s = Math.sin(a * 127.1 + b * 311.7) * 43758.5453; return s - Math.floor(s) }
const f = (n) => String(+n.toFixed(2))

const OUTER = "M24 39L11 74M24 39L33 74M56 43L44 74M56 43L66 74M86.5 33L77 74M86.5 33L99 74"
const INNER = "M24 41L15 73.44M24 41L18.5 72.43M24 41L22 73.8M24 41L25.5 73.96M24 41L29 73.95M56 45L48 73.07M56 45L51.5 73.58M56 45L55 72.64M56 45L58.5 73.82M56 45L62 73.71M86.5 35L81 72.7M86.5 35L84.5 72.17M86.5 35L88 72.88M86.5 35L91.5 73.1M86.5 35L95 73.54"
const HEADS = "M24 23.6C27.09 23.6 29.6 27 29.6 31.2C29.6 35.4 27.09 38.8 24 38.8C20.91 38.8 18.4 35.4 18.4 31.2C18.4 27 20.91 23.6 24 23.6ZM56 27.6C59.09 27.6 61.6 31 61.6 35.2C61.6 39.4 59.09 42.8 56 42.8C52.91 42.8 50.4 39.4 50.4 35.2C50.4 31 52.91 27.6 56 27.6ZM86.5 17.6C89.59 17.6 92.1 21 92.1 25.2C92.1 29.4 89.59 32.8 86.5 32.8C83.41 32.8 80.9 29.4 80.9 25.2C80.9 21 83.41 17.6 86.5 17.6Z"
const EYES = "M21.8 28.2H23M25 28.2H26.2M53.8 32.2H55M57 32.2H58.2M84.3 22.2H85.5M87.5 22.2H88.7"
const parse = (d, kind) => d.split("M").filter(Boolean).map((s) => [...s.split("L").map((p) => p.split(" ").map(Number)), kind])
// kind: 1 = bok, 0 = linia wewnetrzna, 2 = cienka kopia boku wypelniajaca luke
// Linie wewnetrzne: przy pelnym rozchyleniu konce rowno rozstawione miedzy zewnetrznymi bokami (Piotr 28.12), nie jak na 404.
const TURN = (() => {
  const o = parse(OUTER, 1), n = parse(INNER, 0)
  const end = ([a, b], s) => { const dx = b[0] - a[0], dy = b[1] - a[1], an = -ROT * s; return [a[0] + dx * Math.cos(an) - dy * Math.sin(an), a[1] + dx * Math.sin(an) + dy * Math.cos(an)] }
  return n.map(([a, b], i) => {
    const g = Math.floor(i / 5), L = end(o[2 * g], -1), R = end(o[2 * g + 1], 1), t = ((i % 5) + 1) / 6
    const x = L[0] + t * (R[0] - L[0]), y = L[1] + t * (R[1] - L[1])
    return Math.atan2(x - a[0], y - a[1]) - Math.atan2(b[0] - a[0], b[1] - a[1])
  })
})()
const point = ([a, b, kind], u, br, frame, idx) => {
  const dx = (b[0] - a[0]) * u, dy = (b[1] - a[1]) * u
  const k = kind === 1 ? Math.sign(b[0] - a[0]) : kind === 2 ? 0.75 * Math.sign(b[0] - a[0]) : Math.max(-0.9, Math.min(0.9, Math.atan2(b[0] - a[0], b[1] - a[1]) / PHI))
  const an = kind === 0 ? -TURN[idx] * br : -ROT * br * k
  const e = kind === 1 ? 1 : kind === 2 ? 0.98 + 0.06 * br : 1 + 0.1 * br * (1 - 0.6 * Math.min(1, Math.abs(k) / 0.9))
  let x = a[0] + e * (dx * Math.cos(an) - dy * Math.sin(an))
  let y = a[1] + e * (dx * Math.sin(an) + dy * Math.cos(an))
  if (!kind) x -= BEND * br * k * Math.sin(Math.PI * Math.min(1, Math.hypot(dx, dy) / 36))
  if (kind !== 1) {
    const am = TREMBLE * Math.min(1, Math.hypot(x - a[0], y - a[1]) / 12), j = u * 55
    x += am * Math.sin(j * 0.33 + rnd(idx + 1, frame) * 6.283)
    y += am * Math.cos(j * 0.29 + rnd(idx + 7, frame + 3) * 6.283)
  }
  return [x, y]
}
const curve = (l, br, fr, i) => {
  const [p0, p1, p2, p3] = [0, 1 / 3, 2 / 3, 1].map((u) => point(l, u, br, fr, i))
  if (l[2] === 1) return `M${f(p0[0])} ${f(p0[1])}L${f(p3[0])} ${f(p3[1])}`
  const c1 = [0, 1].map((n) => (-5 * p0[n] + 18 * p1[n] - 9 * p2[n] + 2 * p3[n]) / 6)
  const c2 = [0, 1].map((n) => (2 * p0[n] - 9 * p1[n] + 18 * p2[n] - 5 * p3[n]) / 6)
  return `M${f(p0[0])} ${f(p0[1])}C${f(c1[0])} ${f(c1[1])} ${f(c2[0])} ${f(c2[1])} ${f(p3[0])} ${f(p3[1])}`
}
const breath = (t) => (1 - Math.cos((2 * Math.PI * t) / PERIOD)) / 2
// cienkie kopie bokow (kind 2, na 404 wypelniaja luke) wylaczone na prosbe Piotra 28.12
const inner = parse(INNER, 0), outer = parse(OUTER, 1)
const frames = (ls) => Array.from({ length: PERIOD * FPS }, (_, n) => ls.map((l, i) => curve(l, breath(n / FPS), n, i)).join(""))
const anim = (vals, dur, extra = "") => `<animate attributeName="d" dur="${dur}s" repeatCount="indefinite" calcMode="discrete"${extra} values="${vals.join(";")}"/>`
const svg = (vb, w, h, body) => `<svg xmlns="http://www.w3.org/2000/svg" width="${w}" height="${h}" viewBox="${vb}" fill="none" stroke="#fff" stroke-linecap="round" stroke-linejoin="round">${body}</svg>`
// ramka 95 x 65.5 powiekszona symetrycznie o 24/95, zeby rozchylone boki sie miescily; skala bez zmian
const singers = (a, b) => {
  const o = frames(outer), n = frames(inner)
  return svg("-4.5 2.227 119 82.047", 119, 82.047, `<path stroke-width="${a}" d="${HEADS}"/><path stroke-width="${b}" d="${EYES}"/><path stroke-width="${a}" d="${o[0]}">${anim(o, PERIOD)}</path><path stroke-width="${b}" d="${n[0]}">${anim(n, PERIOD)}</path>`)
}
// ---- dzik ----
const BODY = "M9 37C12 29 19 25 29 21C41 15 61 13 77 17C91 20 101 29 101 41C101 49 97 54 93 57L93 70C93 73.5 87 73.5 87 70L86 60L79 60L78 70C78 73.5 72 73.5 72 70L71 59C61 60 53 60 47 59L46 70C46 73.5 40 73.5 40 70L39 58L34 57L33 69C33 72.5 27 72.5 27 69L27 54C21 50 15 48 11 46C6.5 44 6.5 40 9 37"
const wave = (x, y, q, s, n) => `M${x} ${y}` + ` q${q} 2.8 ${s} 0`.repeat(n)
const UPPER_THIN = ["M8.6 38.2c-1.5.9-1.9 3.6-.9 5.6 1 1.9 2.6 1.7 3.1-.1.5-1.9-.3-5.3-2.2-5.5M30 22.5 32.6 11.8c.4-1.5 1.6-1.6 2.5-.5L40.5 19", "M101 39.5c3.3-.6 5.2-3.4 4-5.8-.9-1.7-3-1.4-3.1.3", "M38 16.8l-0.17 -4.47M43 15.1l-0.38 -5.24M48 14l-0.43 -5.21M53 13.4l-0.05 -4.31M58 13.2l0.25 -5.76M63 13.4l0.87 -5.34M68 14.1l1.18 -4.69M73 15.2l0.75 -5.64M78 16.7l0.72 -4.09M83 18.6l1.36 -3.75", wave(40, 26.5, 2.5, 5, 9) + wave(33, 35, 2.6, 5.2, 11) + wave(46, 44, 2.5, 5, 10) + wave(30, 51, 2.5, 5, 10)].join("")
const UPPER = "M19.5 31.2c.4.5 1.4 1.5 2.2 1.5.8 0 1.8-.9 2.2-1.4M14.6 46.3c1.8-.6 3.6-2.6 3.4-6"
const wt = (y) => (y <= LEG_TOP ? 1 : y >= FEET ? 0 : (FEET - y) / (FEET - LEG_TOP))
const body = (h) => BODY.replace(/([\d.]+) ([\d.]+)/g, (_, x, y) => `${x} ${f(+y - LIFT * h * wt(+y))}`)
const legs = (h) => [[28, 64, 5], [40, 65.5, 6], [72, 65.5, 6], [87, 65, 6]].map(([x, y, w]) => `M${x} ${f(y - LIFT * h * wt(y))}h${w}`).join("")
const CYC = 6, times = [0], hs = [0]
for (let n = 1; n <= 6; n++) { times.push(0.5 + n / 10); hs.push(ease(n / 6)) }
for (let n = 1; n <= 6; n++) { times.push(3 + n / 10); hs.push(1 - ease(n / 6)) }
const kt = ` keyTimes="${times.map((t) => +(t / CYC).toFixed(4)).join(";")}"`
const move = `<animateTransform attributeName="transform" type="translate" dur="${CYC}s" repeatCount="indefinite" calcMode="discrete"${kt} values="${hs.map((h) => "0 " + f(-LIFT * h)).join(";")}"/>`
// ramka wyzsza o 6 px u gory (przy 106 x 68), dol bez zmian; skala bez zmian (0.9907)
const EXTRA = 6 * (107 / 106)
const boar = (a, b) => svg(`2.5 ${f(6.5 - EXTRA)} 107 ${f(68.5 + EXTRA)}`, 106, 74, `<path stroke-width="${a}" d="${BODY}">${anim(hs.map(body), CYC, kt)}</path><path stroke-width="${b}" d="${legs(0)}">${anim(hs.map(legs), CYC, kt)}</path><g>${move}<path stroke-width="${b}" d="${UPPER_THIN}"/><path stroke-width="${a}" d="${UPPER}"/></g>`)
const files = { "singers-desktop": singers(1.051, 0.968), "singers-phone": singers(1.274, 1.174), "boar-desktop": boar(1.262, 1.163), "boar-phone": boar(1.383, 1.275) }
for (const [n, s] of Object.entries(files)) { fs.writeFileSync(`${out}/${n}.svg`, s); console.log(n, s.length) }
