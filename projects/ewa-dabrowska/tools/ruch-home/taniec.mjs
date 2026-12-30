// Taniec deszczu (About robocza, Recognition): ruch przeniesiony z ArtworkMorph404.tsx (ED robocze) do natywnego SVG, bez kodu.
// node taniec.mjs <px na jednostke rysunku> <grubosc glownej kreski w px> > plik.svg
const [, , SCALE = 2.68, PX = 1.5] = process.argv
const FPS = 10, CYCLE = 6.2, START = 0.3, DANCE_T = 3.2, RAIN_T = 3.4
const VB = [-10, -14, 90, 114] // x, y, szerokosc, wysokosc
const JOINTS = [ // staw x,y, poczatek konturu, obszar kreskowania x0 x1 y0 y1, amplituda, faza (jak DANCE na 404)
  [29, 34, 29, 37, 0, 20, 0, 34, 12, 0], [45, 37, 43, 35, 47, 70, 0, 27, -12, 0],
  [33, 62, 29, 60, 0, 29, 74, 100, 6, Math.PI], [43, 59, 41, 60, 46, 70, 72, 100, -6, Math.PI]]
const w = (u) => +((PX / SCALE) * u).toFixed(3)
const f = (n) => String(+n.toFixed(2))
const LIMBS = "M29 37L14 36L7 18L12 16L17 30L29 31M43 35L52 20L57 3L62 5L59 22L47 40M29 60L22 73L25 95L31 95L29 76L37 64M41 60L52 70L45 95L51 95L58 70L46 58"
const BODY = "M33 33C30 25 32 16 37 11C41 16 42 26 39 33ZM29 35L43 34L47 58L27 60Z"
const HATCH = "M30.9 37L31.5 57M32.6 37.1L32.8 57M34.5 37.2L34.5 56.9M35.9 37.2L36.6 56.7M38.2 37.3L38.4 57.1M39.4 36.7L40 56.7M41.2 36.9L41.5 57M43.1 37.2L43.5 57.1"
const HATCH_L = "M24 76.1L24 92.9M26.3 76.3L26.2 93.1M27.9 75.8L27.9 92.7M48.5 73.9L47.5 92.9M51.3 74.2L49.7 92.8M53.9 74L53 92.9M8.7 19.1L15.2 32.9M11.8 21.9L18.3 32.2M53.8 7.9L48.8 25.7M58.2 8.8L53 26"
const subs = (d) => d.split("M").slice(1).map((s) => s.split("L").map((p) => p.trim().split(" ").map(Number)))
const limbOf = (p) => {
  const i = JOINTS.findIndex((l) => Math.hypot(p[0][0] - l[2], p[0][1] - l[3]) < 0.6)
  if (i >= 0) return i
  const mx = (p[0][0] + p.at(-1)[0]) / 2, my = (p[0][1] + p.at(-1)[1]) / 2
  return JOINTS.findIndex((l) => mx >= l[4] && mx <= l[5] && my >= l[6] && my <= l[7])
}
// blisko stawu obrot slabnie, wiec odcinki dziele tam gesciej
const prep = (d) => subs(d).map((p) => {
  const l = JOINTS[limbOf(p)], out = [p[0]]
  for (let i = 1; i < p.length; i++) {
    const a = p[i - 1], b = p[i], near = Math.min(...[0, .25, .5, .75, 1].map((t) => Math.hypot(a[0] + (b[0] - a[0]) * t - l[0], a[1] + (b[1] - a[1]) * t - l[1]))) < 7
    const n = near ? Math.ceil(Math.hypot(b[0] - a[0], b[1] - a[1]) / 2.5) : 1
    for (let k = 1; k <= n; k++) out.push([a[0] + ((b[0] - a[0]) * k) / n, a[1] + ((b[1] - a[1]) * k) / n])
  }
  return { l, p: out }
})
const pose = (parts, t) => {
  const dt = t - START, on = dt >= 0 && dt < DANCE_T ? Math.min(1, dt / 0.3, (DANCE_T - dt) / 0.3) : 0
  return parts.map(({ l, p }) => "M" + p.map(([x, y]) => {
    const dx = x - l[0], dy = y - l[1], k = Math.max(0, Math.min(1, (Math.hypot(dx, dy) - 1) / 5))
    const a = ((l[8] * Math.PI) / 180) * on * k * Math.sin((2 * Math.PI * dt) / 1.6 + l[9])
    return f(l[0] + dx * Math.cos(a) - dy * Math.sin(a)) + " " + f(l[1] + dx * Math.sin(a) + dy * Math.cos(a))
  }).join("L")).join("")
}
const rnd = (a, b) => { const s = Math.sin(a * 127.1 + b * 311.7) * 43758.5453; return s - Math.floor(s) }
// deszcz jak na 404, tylko pas zwezony do szerokosci postaci (na tablecie obok jest tekst) i bez kropel ponizej ziemi
const rain = (t) => Array.from({ length: 14 }, (_, j) => {
  const y = ((t * (55 + rnd(j, 9) * 25) + rnd(j, 2) * 120) % 112) - 13, x = 7 + j * 5 + rnd(j, 5) * 3 - (y + 13) * 0.12
  return y > 91 ? "" : `M${f(x)} ${f(y)}L${f(x - 0.5)} ${f(y + 3.6)}`
}).join("")
const rainOn = (t) => { const dt = t - START; return dt >= 0 && dt < RAIN_T ? Math.min(1, dt / 0.4, (RAIN_T - dt) / 0.4) : 0 }
const N = Math.round((START + RAIN_T) * FPS) + 1, ts = Array.from({ length: N }, (_, n) => n / FPS)
const kt = ts.map((t) => +(t / CYCLE).toFixed(4)).join(";")
const anim = (attr, vals) => `<animate attributeName="${attr}" dur="${CYCLE}s" repeatCount="indefinite" calcMode="discrete" keyTimes="${kt}" values="${vals.join(";")}"/>`
const L = prep(LIMBS), H = prep(HATCH_L)
const path = (sw, d, op = 1, kids = "") => `<path stroke-width="${w(sw)}"${op < 1 ? ` opacity="${op}"` : ""} d="${d}"${kids ? `>${kids}</path>` : "/>"}`
process.stdout.write(`<svg xmlns="http://www.w3.org/2000/svg" width="${VB[2]}" height="${VB[3]}" viewBox="${VB.join(" ")}" fill="none" stroke="#1B1B1B" stroke-linecap="round" stroke-linejoin="round">` +
  path(1, "M14 97C28.4 95.8 47.6 98.2 62 97") + path(1, BODY) + path(1, pose(L, 0), 1, anim("d", ts.map((t) => pose(L, t)))) +
  path(.65, "M35 29C34 24 35 19 37 16C38 20 38 25 35 29Z") + path(.75, HATCH, .7) + path(.75, pose(H, 0), .7, anim("d", ts.map((t) => pose(H, t)))) +
  path(.86, "M28 44L31 46L34 44L37 46L40 44L43 46L46 44L48 46M27 51L30 53L33 51L36 53L39 51L42 53L45 51L48 53", .8) +
  `<path stroke-width="${w(.65)}" opacity="0" d="${rain(0)}">${anim("opacity", ts.map((t) => f(.55 * rainOn(t))))}${anim("d", ts.map((t) => rain(t) || "M0 0"))}</path></svg>`)
