// Ruch grafik w Practice na Home: SVG z wbudowana animacja (SMIL), bez komponentu kodowego.
// Wzory ruchu przepisane z ArtworkMorph404.tsx (ED robocze): Singers = BREATHE, dzik = Herd `hr`.
// Uzycie: node generate.mjs <folder wyjsciowy>
import fs from "node:fs"
const out = process.argv[2]
const FPS = 10
// Spiewaczki: na 404 ROT = 0.36, drzenie 0.6 * 0.18, luk 2.2, cykl 4 s. Na Home odrobine mniej.
// Kreski ciala o 3,5 j. (ok. 10%) dluzsze w dol (Piotr 28.12); ROT 0,24 -> 0,217, zeby konce rozchylaly sie tak samo szeroko jak przedtem
const DOWN = 3.5, ROT = 0.217, TREMBLE = 0.6 * 0.18 * 0.75, BEND = 2.2 * (0.24 / 0.36), PHI = 0.36, PERIOD = 4
// Dzik: rytm jak na 404, ale 3 j. w gore zamiast 5, cykl 6 s: 0,5-1,1 s w gore, 3,0-3,6 s w dol)
const LIFT = 3, FEET = 69
const ease = (t) => (t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2)
const rnd = (a, b) => { const s = Math.sin(a * 127.1 + b * 311.7) * 43758.5453; return s - Math.floor(s) }
const f = (n) => String(+n.toFixed(2))

const OUTER = "M24 39L11 74M24 39L33 74M56 43L44 74M56 43L66 74M86.5 33L77 74M86.5 33L99 74"
const INNER = "M24 41L15 73.44M24 41L18.5 72.43M24 41L22 73.8M24 41L25.5 73.96M24 41L29 73.95M56 45L48 73.07M56 45L51.5 73.58M56 45L55 72.64M56 45L58.5 73.82M56 45L62 73.71M86.5 35L81 72.7M86.5 35L84.5 72.17M86.5 35L88 72.88M86.5 35L91.5 73.1M86.5 35L95 73.54"
const HEADS0 = "M24 23.6C27.09 23.6 29.6 27 29.6 31.2C29.6 35.4 27.09 38.8 24 38.8C20.91 38.8 18.4 35.4 18.4 31.2C18.4 27 20.91 23.6 24 23.6ZM56 27.6C59.09 27.6 61.6 31 61.6 35.2C61.6 39.4 59.09 42.8 56 42.8C52.91 42.8 50.4 39.4 50.4 35.2C50.4 31 52.91 27.6 56 27.6ZM86.5 17.6C89.59 17.6 92.1 21 92.1 25.2C92.1 29.4 89.59 32.8 86.5 32.8C83.41 32.8 80.9 29.4 80.9 25.2C80.9 21 83.41 17.6 86.5 17.6Z"
const EYES0 = "M21.8 28.2H23M25 28.2H26.2M53.8 32.2H55M57 32.2H58.2M84.3 22.2H85.5M87.5 22.2H88.7"
// Glowy, oczy i usta 10% wieksze (Piotr 28.12); skalowane od dolu glowy, zeby zostaly polaczone z cialem.
// Usta sa osobnymi warstwami we Framerze (ramka 6,6% x 12,1%), nie w tym SVG.
const HEAD_SCALE = 1.1, HEAD_AT = [[24, 38.8], [56, 42.8], [86.5, 32.8]]
const grow = (d) => d.split("M").filter(Boolean).map((part) => {
  const [cx, cy] = HEAD_AT.reduce((a, b) => (Math.abs(parseFloat(part) - b[0]) < Math.abs(parseFloat(part) - a[0]) ? b : a))
  const x = (v) => f(cx + (v - cx) * HEAD_SCALE), y = (v) => f(cy + (v - cy) * HEAD_SCALE)
  return "M" + part.replace(/H([\d.]+)|([\d.]+) ([\d.]+)/g, (_, h, a, b) => (h ? `H${x(+h)}` : `${x(+a)} ${y(+b)}`))
}).join("")
const parse = (d, kind) => d.split("M").filter(Boolean).map((s) => { const [a, b] = s.split("L").map((p) => p.split(" ").map(Number)); return [a, [b[0], b[1] + DOWN], kind] })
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
// c = kreski wewnatrz cial, 15% ciensze od b (Piotr 28.12)
const singers = (a, b, c) => {
  const o = frames(outer), n = frames(inner)
  return svg("-4.5 2.227 119 82.047", 119, 82.047, `<path stroke-width="${a}" d="${grow(HEADS0)}"/><path stroke-width="${b}" d="${grow(EYES0)}"/><path stroke-width="${a}" d="${o[0]}">${anim(o, PERIOD)}</path><path stroke-width="${c}" d="${n[0]}">${anim(n, PERIOD)}</path>`)
}
// ---- dzik ----
const BODY = "M9 37C12 29 19 25 29 21C41 15 61 13 77 17C91 20 101 29 101 41C101 49 97 54 93 57L93 70C93 73.5 87 73.5 87 70L86 60L79 60L78 70C78 73.5 72 73.5 72 70L71 59C61 60 53 60 47 59L46 70C46 73.5 40 73.5 40 70L39 58L34 57L33 69C33 72.5 27 72.5 27 69L27 54C21 50 15 48 11 46C6.5 44 6.5 40 9 37"
const wave = (x, y, q, s, n) => `M${x} ${y}` + ` q${q} 2.8 ${s} 0`.repeat(n)
const UPPER_THIN = ["M101 39.5c3.3-.6 5.2-3.4 4-5.8-.9-1.7-3-1.4-3.1.3", "M38 16.8l-0.17 -4.47M43 15.1l-0.38 -5.24M48 14l-0.43 -5.21M53 13.4l-0.05 -4.31M58 13.2l0.25 -5.76M63 13.4l0.87 -5.34M68 14.1l1.18 -4.69M73 15.2l0.75 -5.64M78 16.7l0.72 -4.09M83 18.6l1.36 -3.75", wave(40, 26.5, 2.5, 5, 9) + wave(33, 35, 2.6, 5.2, 11) + wave(46, 44, 2.5, 5, 10) + wave(30, 51, 2.5, 5, 10)].join("")
// Zwrot glowy ku widzowi (Piotr 28.12): [profil, zwrot]; te same punkty, wiec ksztalty przechodza plynnie.
const BODY_TURN = BODY.replace("M9 37C12 29 19 25 29 21", "M11.5 35.5C13 28.5 20 24.5 29 21").replace("C21 50 15 48 11 46C6.5 44 6.5 40 9 37", "C22 52 16.5 51 13 47.5C9.5 44 9.8 39.5 11.5 35.5")
const HEAD = [
  // [grubosc: 0 = gruba, 1 = cienka, profil, zwrot, czy pojawia sie dopiero przy zwrocie]
  [1, "M8.6 38.2C7.1 39.1 6.7 41.8 7.7 43.8C8.7 45.7 10.3 45.5 10.8 43.7C11.3 41.8 10.5 38.4 8.6 38.2", "M15 38.4C11.2 38.4 9.9 42.8 12.2 45.5C14.2 47.7 17.8 46.8 18.8 43.8C19.8 41 18 38.4 15 38.4", 0],
  [1, "M30 22.5L32.6 11.8C33 10.3 34.2 10.2 35.1 11.3L40.5 19", "M31.5 21.8L34.6 11.2C35.1 9.8 36.3 9.8 37.1 11L41.5 18.6", 0],
  [1, "M22.5 23.8L24 23.2C24.4 23 24.8 22.8 25.2 22.6L27 21.9", "M20.8 24.7L21.3 15.6C21.5 14.2 22.6 13.9 23.5 14.9L27.8 21.4", 1],
  [0, "M19.5 31.2C19.9 31.7 20.9 32.7 21.7 32.7C22.5 32.7 23.5 31.8 23.9 31.3", "M22.6 32.2C23.1 32.8 24.2 33.9 25.1 33.9C26 33.9 27.1 32.9 27.6 32.3", 0],
  [0, "M12.6 31.8C12.7 31.9 12.8 32 12.9 32C13 32 13.1 31.9 13.2 31.8", "M14.9 32C15.2 32.6 15.9 33.5 16.6 33.5C17.3 33.5 18 32.7 18.4 32.1", 1],
  [0, "M14.6 46.3C16.4 45.7 18.2 43.7 18 40.3", "M19.6 48.9C21.6 48.4 23.9 46.4 24 43.2", 0],
  [1, "M8.4 41V42M9.6 41V42", "M13.7 42V43.5M16.2 41.8V43.3", 1],
]
const mix = (a, b, h) => { const n = b.match(/-?[\d.]+/g); let i = 0; return a.replace(/-?[\d.]+/g, (v) => f(+v + (+n[i++] - +v) * h)) }
// Nogi stoja nieruchomo (Piotr 28.12): kopytka, boki i kreski na nogach sie nie ruszaja. Unosi sie tylko tulow,
// a gorny koniec kazdego boku nogi przesuwa sie wzdluz tej samej linii (SLIDE = zmiana x na 1 j. w gore), wiec noga nie ma przerwy ani przechylu.
const SLIDE = { "86 60": -1 / 10, "79 60": 1 / 10, "71 59": -1 / 11, "47 59": 1 / 11, "39 58": -1 / 12, "34 57": 1 / 12 }
const body = (h, turn = 0) => mix(BODY, BODY_TURN, turn).replace(/([\d.]+) ([\d.]+)/g, (m, x, y) => (+y >= FEET ? m : `${f(+x + (SLIDE[m] || 0) * LIFT * h)} ${f(+y - LIFT * h)}`))
const LEGS = "M28 64h5M40 65.5h6M72 65.5h6M87 65h6"
const CYC = 6, times = [0], hs = [0]
for (let n = 1; n <= 6; n++) { times.push(0.5 + n / 10); hs.push(ease(n / 6)) }
for (let n = 1; n <= 6; n++) { times.push(3 + n / 10); hs.push(1 - ease(n / 6)) }
const kt = ` keyTimes="${times.map((t) => +(t / CYC).toFixed(4)).join(";")}"`
const move = `<animateTransform attributeName="transform" type="translate" dur="${CYC}s" repeatCount="indefinite" calcMode="discrete"${kt} values="${hs.map((h) => "0 " + f(-LIFT * h)).join(";")}"/>`
// zwrot glowy co 6 s, przy kazdym uniesieniu (Piotr 28.12: przerwa 8,9 s byla za dluga, teraz 2,9 s): 1,4-2,0 s w strone widza, 3,9-4,5 s z powrotem do profilu
const LONG = 6, t2 = [0], u2 = [0]
for (let n = 1; n <= 6; n++) { t2.push(1.4 + n / 10); u2.push(ease(n / 6)) }
for (let n = 1; n <= 6; n++) { t2.push(3.9 + n / 10); u2.push(1 - ease(n / 6)) }
const at = (ts, vs, t) => { let v = vs[0]; ts.forEach((x, i) => { if (x <= t + 1e-6) v = vs[i] }); return v }
const all = [...new Set([...times, ...t2].map((t) => +t.toFixed(2)))].sort((a, b) => a - b)
const keys = (ts) => ` keyTimes="${ts.map((t) => +(t / LONG).toFixed(5)).join(";")}"`
const head = (a, b, set = HEAD) => set.map(([thin, p, q, late]) => `<path stroke-width="${thin ? b : a}" d="${p}"${late ? ' opacity="0"' : ""}>${anim(u2.map((u) => mix(p, q, u)), LONG, keys(t2))}${late ? `<animate attributeName="opacity" dur="${LONG}s" repeatCount="indefinite" calcMode="discrete"${keys(t2)} values="${u2.map((u) => (u < 0.1 ? 0 : 1)).join(";")}"/>` : ""}</path>`).join("")
// ramka wyzsza o 6 px u gory (przy 106 x 68), dol bez zmian; skala bez zmian (0.9907)
const EXTRA = 6 * (107 / 106)
const boar = (a, b) => svg(`2.5 ${f(6.5 - EXTRA)} 107 ${f(68.5 + EXTRA)}`, 106, 74, `<path stroke-width="${a}" d="${BODY}">${anim(all.map((t) => body(at(times, hs, t % CYC), at(t2, u2, t))), LONG, keys(all))}</path><path stroke-width="${b}" d="${LEGS}"/><g>${move}<path stroke-width="${b}" d="${UPPER_THIN}"/>${head(a, b)}</g>`)

// ---- glowa olmecka (Piotr 28.12): lekkie uchylenie oczu i powrot do rysunku wyjsciowego ----
// Co 6,5 s, pierwszy raz 4,6 s po starcie: 0,7 s otwieranie, 0,4 s prosto, zrenice ida w lewo (ekranu, 0,3 s), a glowa obraca sie za nimi (0,6 s),
// ok. 1,1 s patrzy w lewo, 0,6 s wraca, 0,7 s zamyka oczy. Oczy zamkniete ok. 2,3 s (Piotr 28.12; na poczatku 3,4 s, bez spojrzenia i obrotu).
const OLMEC_THICK = "M 5.86 61.22 C 4.51 52.66 4.96 38.23 6.76 29.21 C 8.57 15.69 14.43 1.26 32.91 1.08 C 51.39 1.26 55.9 13.89 58.16 28.31 C 60.59 38.23 60.86 52.66 59.51 61.22 C 55.9 62.75 9.92 62.93 5.86 61.22 ZM 7.75 22.45 C 6.76 19.3 4.06 18.84 3.97 22.45 C 4.33 29.21 1.8 37.33 1.08 44.54 C 1.62 46.34 4.06 46.16 5.41 45.26M 57.52 22.45 C 58.16 18.84 60.86 18.84 60.86 22.45 C 60.23 29.21 63.57 37.33 64.92 45.44 C 64.02 46.8 61.76 46.16 60.41 44.54"
const OLMEC_THIN = "M 13.07 25.79 C 16.23 28.49 21.64 28.67 25.7 26.69M 37.87 27.23 C 41.48 29.03 47.79 28.85 50.94 26.69M 13.52 19.3 C 17.13 16.59 23.44 16.59 27.05 19.75M 37.42 19.75 C 41.48 16.14 47.79 16.59 51.39 19.3M 27.05 28.31 C 26.6 31.92 22.09 34.17 22.09 37.33 C 22.54 40.03 26.15 39.85 27.95 38.68 C 30.66 40.48 33.36 40.48 35.61 38.68 C 37.87 39.85 40.75 39.31 40.75 36.43 C 40.57 34.17 37.42 32.37 36.97 28.76M 21.64 49.23 C 25.25 42.74 28.85 42.74 31.74 43.82 C 34.71 42.74 39.22 43.19 41.93 49.23 C 36.07 47.7 27.05 47.7 21.64 49.23 C 25.25 53.56 37.87 53.11 41.93 49.23M 28.4 57.16 C 30.66 56.08 33.81 56.08 35.61 57.16"
// [zamkniete = na linii powieki, uchylone, teczowka w lewo]: gorna powieka i teczowka wystajaca spod niej; konce teczowki leza na powiece
const LIDS = [
  ["M13.07 25.79C16.23 28.49 21.64 28.67 25.7 26.69", "M13.07 25.79C16.23 20.6 21.64 20.7 25.7 26.69"],
  ["M37.87 27.23C41.48 29.03 47.79 28.85 50.94 26.69", "M37.87 27.23C41.48 21.2 47.79 21 50.94 26.69"],
  ["M17.1 27.6C17.3 27.7 21.5 27.8 21.7 27.7", "M16.7 22.6C16.5 27.6 22.1 27.6 21.9 22.8", "M14.1 24.26C14.3 27.5 19.3 27.9 19.2 22.06"],
  ["M42.2 28.4C42.4 28.5 46.6 28.5 46.8 28.2", "M41.7 23.4C41.5 28.2 47.1 28.2 46.9 23.1", "M39.1 25.6C39.3 28.4 44.3 28.6 44.2 22.6"],
]
const BLINK = 6.5, START = 4.6
// Obrot glowy: rysy twarzy leza na walcu o promieniu 29 i obracaja sie o ANGLE (nos i usta wystaja); podstawa stoi.
// Uszy obracaja sie razem z glowa (Piotr 28.12): lewe odwraca sie od widza i zweza o polowe, prawe wychodzi do przodu i poszerza sie o ok. 1/3.
// Kontur przesuwa sie w lewo: z lewej o 0,6 j., z prawej o 1,8 j., dzieki temu prawe ucho ma miejsce i nie wychodzi poza ramke rysunku.
const ANGLE = (8 * Math.PI) / 180
const pts = (d, fn) => d.replace(/(-?[\d.]+) (-?[\d.]+)/g, (_, x, y) => `${f(fn(+x, +y))} ${y}`)
const face = (out) => (x) => { const dx = x - 33, z = Math.sqrt(Math.max(0, 29 * 29 - dx * dx)) + out; return 33 + dx * Math.cos(ANGLE) - z * Math.sin(ANGLE) }
const skull = (x, y) => x - (0.6 + (1.2 * Math.min(1, Math.max(0, x - 6) / 53))) * Math.min(1, Math.max(0, (61 - y) / 16))
const earL = (x, y) => { const c = 7.9 - (y - 20) * 0.11; return skull(c + (x - c) * 0.5, y) }
const earR = (x, y) => { const c = 57.6 + (y - 20) * 0.115; return skull(c + (x - c) * 1.35, y) }
const subs = (d, fns) => d.split("M").filter(Boolean).map((p, i) => pts("M" + p, fns[i])).join("")
const THICK_TURN = subs(OLMEC_THICK, [skull, earL, earR])
const THIN_TURN = subs(OLMEC_THIN, [face(0), face(0), face(0), face(0), face(5), face(2), face(1)])
const frames3 = [] // [czas, uchylenie, spojrzenie, obrot]
for (let n = 1; n <= 7; n++) frames3.push([(n - 1) / 10, ease(n / 7), 0, 0])
for (let n = 1; n <= 7; n++) frames3.push([1 + n / 10, 1, ease(Math.min(1, n / 3)), ease(Math.max(0, n - 1) / 6)])
for (let n = 1; n <= 6; n++) frames3.push([2.8 + n / 10, 1, 1 - ease(n / 6), 1 - ease(n / 6)])
for (let n = 1; n <= 7; n++) frames3.push([3.5 + n / 10, 1 - ease(n / 7), 0, 0])
const kt3 = (fr) => ` begin="${START}s" keyTimes="${fr.map((x) => +(x[0] / BLINK).toFixed(5)).join(";")}"`
const show = (min) => `<animate attributeName="opacity" dur="${BLINK}s" repeatCount="indefinite" calcMode="discrete"${kt3(frames3)} values="${frames3.map((x) => (x[1] < min ? 0 : 1)).join(";")}"/>`
const turning = frames3.filter((x, i) => !i || x[3] !== frames3[i - 1][3])
const turned = (d, t) => anim(turning.map((x) => mix(d, t, x[3])), BLINK, kt3(turning))
const lid = ([p, q, left], [, u, g, h]) => { const d = left && g ? mix(q, left, g) : mix(p, q, u); return h ? mix(d, pts(d, face(0)), h) : d }
const olmec = (a, b) => svg("0 0 66 64", 66, 64, `<path stroke-width="${a}" d="${OLMEC_THICK}">${turned(OLMEC_THICK, THICK_TURN)}</path><path stroke-width="${b}" d="${OLMEC_THIN}">${turned(OLMEC_THIN, THIN_TURN)}</path><g stroke-width="${b}" opacity="0">${show(0.01)}${LIDS.map((l) => `<path d="${l[0]}">${anim(frames3.map((x) => lid(l, x)), BLINK, kt3(frames3))}${l[2] ? show(0.6) : ""}</path>`).join("")}</g>`)

// ---- dzik, propozycja (Piotr 28.12): wzor recznie poprawionej malej swinki ze Stada na Work (wektor kp_KWRP8Q, "Dzik mały") ----
// Ma ona prawie te sama wielkosc co dzik na Home (91 i 100 px): ucho konczy sie na konturze, 7 kresek szczeciny, 3 rzedy fal.
// Na Home byl do tej pory wzor duzej swinki (150 px): 10 kresek i 4 rzedy, stad zageszczenie.
const bez = (p, t) => [0, 1].map((k) => (1 - t) ** 3 * p[0][k] + 3 * (1 - t) ** 2 * t * p[1][k] + 3 * (1 - t) * t * t * p[2][k] + t ** 3 * p[3][k])
const onX = (p, x) => { let a = 0, b = 1; for (let n = 0; n < 40; n++) { const m = (a + b) / 2; if (bez(p, m)[0] < x) a = m; else b = m } return a }
const pt = (q) => `${f(q[0])} ${f(q[1])}`
const BROW = [[9, 37], [12, 29], [19, 25], [29, 21]], BROW_TURN = [[11.5, 35.5], [13, 28.5], [20, 24.5], [29, 21]], BACK = [[29, 21], [41, 15], [61, 13], [77, 17]]
const back = (x) => bez(BACK, onX(BACK, x))
// podstawa drugiego ucha lezy na konturze w tym samym punkcie krzywej w profilu i po zwrocie, wiec trzyma sie go w kazdej klatce
const eT = [20.8, 27.8].map((x) => onX(BROW_TURN, x)), [e0, e1] = eT.map((t) => bez(BROW, t)), [f0, f1] = eT.map((t) => bez(BROW_TURN, t))
const mid = (k) => [e0[0] + (e1[0] - e0[0]) * k, e0[1] + (e1[1] - e0[1]) * k]
const EARS = [
  `M${pt(back(30))}L32.6 11.9C33 10.4 34.1 10.2 35.1 11.3L${pt(back(39))}`, `M${pt(back(31.5))}L34.6 11.3C35.1 9.9 36.2 9.8 37.1 11L${pt(back(40.5))}`,
  `M${pt(e0)}L${pt(mid(0.2))}C${pt(mid(0.35))} ${pt(mid(0.5))} ${pt(mid(0.65))}L${pt(e1)}`, `M${pt(f0)}L21.3 15.6C21.5 14.2 22.6 13.9 23.5 14.9L${pt(f1)}`,
]
const HEAD_NEW = HEAD.map((h, i) => (i === 1 ? [1, EARS[0], EARS[1], 0] : i === 2 ? [1, EARS[2], EARS[3], 1] : h))
// kresek szczeciny jest 7 i kazda zaczyna sie dokladnie na konturze grzbietu
const RUMP = [[77, 17], [91, 20], [101, 29], [101, 41]]
const BRISTLES = [[45.2, -0.4, -4.9], [50.9, 0, -3.9], [57, 0.3, -5.4], [62.8, 1.1, -4.4], [68.9, 0.7, -5.2], [75, 0.7, -3.7], [80.4, 1.1, -2.9]]
  .map(([x, dx, dy]) => { const q = x > 77 ? bez(RUMP, onX(RUMP, x)) : back(x); return `M${pt(q)}l${dx} ${dy}` }).join("")
const LEGS_NEW = "M27 64H33.4M39.6 65.5H46.4M71.6 65.5H78.4M86.5 65H93"
const ROWS = { wzor: [[38.2, 27.7, 6.07, 6], [32, 37.2, 5.2, 10], [44.4, 46.6, 6.07, 7]], rzadsze: [[38.2, 27.7, 6.5, 6], [32, 37.2, 6.5, 8], [44.4, 46.6, 6.5, 7]] }
// Ogonek (Piotr 28.12): po zwrocie glowy, gdy swinka patrzy na widza (2,1-3,7 s cyklu 6 s), trzy machniecia wokol nasady; w strone tulowia tylko 8 stopni, zeby nie wchodzil w kontur
const TAIL = "M101 39.5c3.3-.6 5.2-3.4 4-5.8-.9-1.7-3-1.4-3.1.3", WAG = [[0, 0], [2.1, 0], [2.35, 38], [2.65, -8], [2.95, 36], [3.25, -6], [3.5, 18], [3.7, 0], [LONG, 0]]
const tail = (b) => `<path stroke-width="${b}" d="${TAIL}"><animateTransform attributeName="transform" type="rotate" dur="${LONG}s" repeatCount="indefinite" calcMode="spline" keyTimes="${WAG.map(([t]) => +(t / LONG).toFixed(5)).join(";")}" keySplines="${WAG.slice(1).map(() => ".4 0 .6 1").join(";")}" values="${WAG.map(([, d]) => `${d} 101 39.5`).join(";")}"/></path>`
const boarNew = (a, b, rows) => {
  const upper = BRISTLES + ROWS[rows].map(([x, y, w, n]) => `M${x} ${y}` + `q${f(w / 2)} 3.2 ${w} 0`.repeat(n)).join("")
  return boar(a, b).replace(LEGS, LEGS_NEW).replace(UPPER_THIN, upper).replace(head(a, b), tail(b) + head(a, b, HEAD_NEW))
}
// ---- slimak "Wirowanie" (Drawing & Stop-Motion): rysuje sie raz, potem kolysze rozkami i ogonem (Piotr 28.12) ----
// We Framerze siedzi w komponencie "Practice Snail": muszla (pierwsza kreska) to osobna, nieruchoma warstwa widoczna w kazdym wariancie (Piotr 30.12: "pierwsza jej czesc ... byla narysowana"); reszta kresek jest tylko w Drawn. Scroll Variant przelacza warianty, gdy wiersz wjezdza na ekran.
// Reszta trafia wtedy na strone od nowa, wiec jego zegar (SMIL) startuje dokladnie w tej chwili.
// [czy cienka, sciezka, poczatek, koniec rysowania, obrot: [x, y nasady, kat, opoznienie]]; pathLength 1, zeby kazda kreska miala te sama skale
const SNAIL = [
  [0, "M30 66C20 50 30 34 46 34 62 34 70 48 62 62 56 70 44 70 40 62 36 54 44 46 52 50"], // bez czasow: od razu gotowa; reszta rusza po 0,8 s, bo wiersz wjezdza i rozjasnia sie od 0,3 s
  [1, "M36 60C30 50 36 40 46 39", 0.8, 1.1],
  [1, "M50 62C56 58 58 50 54 44", 1, 1.3],
  [0, "M32 52C24 42 16 30 9 13 15 26 24 38 34 46", 1.3, 1.9, [33, 49, 6, 0]],
  [0, "M44 35C42 28 44 20 47 15 48 22 48 29 49 35", 1.8, 2.2, [46.5, 35, 8, 0.2]],
  [0, "M56 39C60 31 61 25 58 19 63 24 64 32 61 41", 2.15, 2.55, [58.5, 40, 8, 0.35]],
  [0, "M62 60C70 64 78 66 86 63 79 68 70 68 60 64", 2.5, 3.1, [61, 62, -7, 0.5]],
]
// kolysanie: 5 s cyklu, z czego ostatnie 1,2 s bez ruchu
const SWAY = 5, SWAY_AT = 3.5
const sway = ([x, y, deg, wait]) => `<animateTransform attributeName="transform" type="rotate" begin="${f(SWAY_AT + wait)}s" dur="${SWAY}s" repeatCount="indefinite" calcMode="spline" keyTimes="0;0.24;0.54;0.76;1" keySplines=".45 0 .55 1;.45 0 .55 1;.45 0 .55 1;0 0 1 1" values="${[0, deg, -0.6 * deg, 0, 0].map((v) => `${f(v)} ${x} ${y}`).join(";")}"/>`
// viewBox wiekszy o 8 px z kazdej strony niz ramka 88 x 64, zeby rozki sie nie obcinaly; skala rysunku bez zmian
// czesc: "muszla" (sama pierwsza kreska), "reszta" (animowane kreski) albo "calosc" (kopia na stronie "grafiki")
const snail = (a, b, part = "calosc") => svg("-2.155 1.94 98.31 75.62", 104, 80, SNAIL.filter((_, i) => part === "calosc" || (i === 0) === (part === "muszla")).map(([thin, d, t0, t1, move]) => t0 === undefined ? `<path stroke-width="${thin ? b : a}" d="${d}"/>` : `<path stroke-width="${thin ? b : a}" pathLength="1" stroke-dasharray="1.02 2" d="${d}"><animate attributeName="opacity" dur="${t0}s" values="0;0" /><animate attributeName="stroke-dashoffset" begin="${t0}s" dur="${f(t1 - t0)}s" calcMode="spline" keyTimes="0;1" keySplines=".4 0 .4 1" values="1.02;0"/>${move ? sway(move) : ""}</path>`).join(""))

const files = { "snail-muszla": snail(0.946, 0.871, "muszla"), "snail-desktop": snail(0.946, 0.871, "reszta"), "snail-phone": snail(1.088, 1.003, "reszta"), "snail-grafiki": snail(0.946, 0.871), "singers-desktop": singers(0.841, 0.774, 0.658), "singers-phone": singers(1.07, 0.987, 0.839), "boar-desktop": boarNew(1.01, 0.93, "rzadsze"), "boar-phone": boarNew(1.157, 1.066, "rzadsze"), "stary-boar-desktop": boar(1.01, 0.93), "stary-boar-phone": boar(1.044, 0.962), "olmec-desktop": olmec(1, 0.922), "olmec-phone": olmec(1.147, 1.058), "propozycja-boar-wzor-desktop": boarNew(1.01, 0.93, "wzor"), "propozycja-boar-wzor-phone": boarNew(1.044, 0.962, "wzor") }
for (const [n, s] of Object.entries(files)) { fs.writeFileSync(`${out}/${n}.svg`, s); console.log(n, s.length) }
