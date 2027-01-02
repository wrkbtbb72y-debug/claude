import * as React from "react"
import { addPropertyControls, ControlType, RenderTarget } from "framer"

// Ewa (intro na About) - głowa podąża za kursorem i Ewa co jakiś czas mruga.
// Rysuje tylko ruchome części głowy; reszta postaci i drzewa zostają zwykłymi wektorami w komponencie
// „About - grafika (Ewa i drzewa)”. Układ współrzędnych = warstwa „Ewa” (156,5 x 316), ścieżki skopiowane 30.12.2026.
// Ruch wg 9 rysunków Piotra (30.12): rysy mocno przesuwają się w stronę obrotu, owal twarzy mniej, włosy najmniej;
// nos: kształty zmierzone z jego rysunków, płynnie przechodzą jeden w drugi; w górę linia pod brodą, w dół opadające powieki.
// Bez myszy (telefon, tablet): mruganie i co jakiś czas spojrzenie w stronę Kłosa. „Ogranicz ruch” i canvas: nieruchomo, oczy otwarte.
// Szkic: repo projects/ewa-dabrowska/tools/ewa-machanie/glowa-kursor.html (+ glowa.js).

const PATHS: [string, string, number][] = [["oval","M 96.8 21.4 C 96.9 23.1 97.6 28.7 97.1 31.6 C 96.6 34.6 95.5 37 94.1 39.1 C 92.6 41.2 90.4 43.1 88.5 44.1 C 86.6 45.1 84.6 45.2 82.7 45.2 C 80.8 45.2 78.8 45.1 76.9 44.1 C 75 43.1 72.8 41.2 71.3 39.1 C 69.9 37 68.8 34.6 68.3 31.6 C 67.8 28.7 68.5 23.1 68.6 21.4",1.53],["hair","M 71.1 16.9 C 72.1 16.3 75.2 14.1 77.2 13.3 C 79.1 12.6 80.8 12.5 82.7 12.5 C 84.6 12.5 86.3 12.6 88.2 13.3 C 90.2 14.1 93.3 16.3 94.3 16.9",1.41],["shell","M 68.22 26 C 67.8 24.4 67.1 21.2 67.2 18.6 C 67.3 15.8 68 13.1 69.4 10.8 C 70.8 8.6 73.3 6.6 75.5 5.3 C 77.7 4 80.2 3.2 82.7 3.1 C 85.2 3 88.2 3.6 90.5 4.7 C 92.7 5.9 94.7 7.6 96 9.7 C 97.3 11.9 98 14.5 98.2 17.5 C 98.4 20.3 97.6 24.4 97.18 26",1.53],["hair","M 81 3.6 C 80.8 4.4 80 6.7 79.4 8.1 C 78.7 9.5 78.3 10.8 77.2 11.9 C 76 13.1 73.5 13.3 72.2 14.7 C 70.9 16.1 69.9 19.3 69.4 20.3",1.41],["hair","M 81 3.6 C 81.7 4.5 83.3 7.3 84.9 8.6 C 86.5 9.9 88.7 10.2 90.5 11.4 C 92.2 12.6 94.3 14.1 95.4 15.8 C 96.6 17.6 96.8 20.9 97.1 21.9",1.41],["hair","M 76.1 7 C 75.5 7.7 73.8 9.7 72.7 11.4 C 71.7 13.1 70.4 16 70 16.9",1.41],["hair","M 87.1 5.9 C 88 6.4 91.2 7.9 92.7 9.2 C 94.1 10.5 95.4 12.9 96 13.6",1.41],["ear","M 68.15 28.3 C 67.8 28.3 67 28.3 66.6 29.1 C 66.3 30 66.4 32.4 66.9 33.6 C 67.4 34.7 69 35.4 69.4 35.8",1.41],["ear","M 97.3 28.3 C 97.6 28.3 98.4 28.2 98.8 29.1 C 99.1 30 99 32.4 98.5 33.6 C 98 34.7 96.4 35.4 96 35.8",1.41],["bunfill","M 66.9 33.6 C 65.4 35.4 62 36.8 61.2 39 C 60.6 41.4 60.6 43.8 61.2 45.6 C 61.9 47.2 64.6 47.9 66.2 48.2 C 66.8 47 67.3 45.2 67.4 43.4 C 67.5 41.4 67.8 39 68.4 37.2 C 68.7 36.3 69.1 35.9 69.4 35.8 C 69 35.4 67.4 34.7 66.9 33.6 Z",0],["bun","M 66.9 33.6 C 65.4 35.4 62 36.8 61.2 39 C 60.6 41.4 60.6 43.8 61.2 45.6 C 61.9 47.2 64.6 47.9 66.2 48.2",1.41],["bun","M 66.2 48.2 C 66.8 47 67.3 45.2 67.4 43.4 C 67.5 41.4 67.8 39 68.4 37.2 C 68.7 36.3 69.1 35.9 69.4 35.8",1.41],["ring","M 68.8 37.4 C 68.8 38 68.4 38.5 67.7 38.5 C 67.1 38.5 66.6 38 66.6 37.4 C 66.6 36.8 67.1 36.3 67.7 36.3 C 68.4 36.3 68.8 36.8 68.8 37.4 Z",1.41],["ring","M 98.8 37.4 C 98.8 38 98.3 38.5 97.7 38.5 C 97 38.5 96.6 38 96.6 37.4 C 96.6 36.8 97 36.3 97.7 36.3 C 98.3 36.3 98.8 36.8 98.8 37.4 Z",1.41],["brow","M 73.6 23 C 74.1 22.8 75.6 21.7 76.6 21.6 C 77.7 21.6 79.4 22.3 79.9 22.5",1.41],["brow","M 85.5 22.5 C 86 22.3 87.7 21.6 88.8 21.6 C 89.8 21.7 91.3 22.8 91.8 23",1.41],["nose","M 82.7 27.5 C 82.6 28.2 82.4 30.8 82.1 31.9 C 81.9 33 81 33.6 81 34.1 C 81.1 34.6 82.1 34.9 82.7 34.9 C 83.3 35 84.1 34.5 84.4 34.4",1.41],["mouth","M 77.2 37.2 C 77.8 37.8 79.3 38.8 80.2 39.1 C 81 39.4 81.9 39.5 82.7 39.5 C 83.5 39.5 84.4 39.4 85.2 39.1 C 86.1 38.8 87.6 37.8 88.2 37.2",1.41],["neck","M 77.65 44.55 C 77.55 45.6 77.2 49.3 77.2 50.2",1.53],["neck","M 87.75 44.55 C 87.85 45.6 88.2 49.3 88.2 50.2",1.53]]
const VW = 156.5, VH = 316
const W_HEAD = 7, W_LAG = 4.5, W_EYES = 16, REACH_X = 260, REACH_Y = 300
const C = [82.7, 28], RR = [16, 19], PIVOT = [82.7, 46]
const YAW_PX = 2.4, PITCH_PX = 1.3, SHIFT = [0.5, 0.35], ROLL = 2.5
const F = [5.2, 3.4], OVAL = [1.8, 1.2], MOUTH_T = 0.95, GAZE = [0.9, 0.7], DOWN_LIDS = 0.8
// Spojrzenie w stronę Kłosa (Piotr 02.01.2027): gdy kursor stoi (albo na dotyku, bez myszy), Ewa co jakiś czas
// obraca głowę w prawo, w stronę Kłosa, i wraca. Pierwszy raz po IDLE s bez ruchu myszy, potem co EVERY s, spojrzenie trwa LOOK s.
const GLANCE: [number, number] = [0.75, -0.08], IDLE = 4, EVERY = 10, LOOK = 1.6
const CHIN = "M 80.2 43.2 C 81 42.4 84.4 42.4 85.2 43.2"

type S = { yaw: number; pitch: number }
type Pt = [number, number]
const clamp = (x: number, a: number, b: number) => Math.max(a, Math.min(b, x))
const smooth = (x: number) => { x = clamp(x, 0, 1); return x * x * (3 - 2 * x) }
const lerp = (a: number, b: number, c: number) => a + (b - a) * c
function rot(x: number, y: number, a: number): Pt {
    const c = Math.cos(a), s = Math.sin(a), dx = x - PIVOT[0], dy = y - PIVOT[1]
    return [PIVOT[0] + dx * c - dy * s, PIVOT[1] + dx * s + dy * c]
}
const rollA = (st: S) => (st.yaw * ROLL * Math.PI) / 180
function mapPath(d: string, f: (x: number, y: number) => Pt) {
    const tok = d.match(/[MLCZ]|-?\d*\.?\d+(?:e-?\d+)?/g) || []
    let out = "", i = 0
    while (i < tok.length) {
        if (/[MLCZ]/.test(tok[i])) { const cmd = tok[i++]; out += cmd + " "; if (cmd === "Z") continue }
        const p = f(parseFloat(tok[i++]), parseFloat(tok[i++]))
        out += p[0].toFixed(2) + " " + p[1].toFixed(2) + " "
    }
    return out.trim()
}
const T = (st: S): Pt => [st.yaw * F[0], st.pitch * F[1]]
const feat = (st: S, k: number) => { const t = T(st), a = rollA(st); return (x: number, y: number) => rot(x + t[0] * k, y + t[1] * k, a) }
function base(x: number, y: number, s: S, kk: number): Pt {
    return rot(x + s.yaw * (YAW_PX * kk + SHIFT[0]), y + s.pitch * (PITCH_PX * kk + SHIFT[1]), rollA(s))
}
function front(x: number, y: number) { const u = (x - C[0]) / RR[0], v = (y - C[1]) / RR[1]; return 0.12 + 0.88 * Math.sqrt(Math.max(0, 1 - u * u - v * v)) }
function point(x: number, y: number, kind: string, st: S, lag: S): Pt {
    switch (kind) {
        case "shell": return base(x, y, st, front(x, y))
        case "hair": {
            const u = (x - C[0]) / RR[0], v = (y - C[1]) / RR[1], w = Math.pow(Math.sqrt(Math.max(0, 1 - u * u - v * v)), 1.6)
            const a = base(x, y, st, front(x, y)), b = feat(st, 1)(x, y)
            return [a[0] + (b[0] - a[0]) * w, a[1] + (b[1] - a[1]) * w]
        }
        case "oval": return rot(x + st.yaw * OVAL[0], y + st.pitch * OVAL[1], rollA(st))
        case "ear": return base(x, y, st, -0.15)
        case "ring": { const p = base(x, y, st, -0.15); return [p[0] + (lag.yaw - st.yaw) * 1.6, p[1] + Math.abs(lag.yaw - st.yaw) * 0.3] }
        case "bun": case "bunfill": { const w = smooth((50.2 - y) / (50.2 - 30)); const p = base(x, y, lag, -0.4); return [x + (p[0] - x) * w, y + (p[1] - y) * w] }
        case "neck": { const w = smooth((50.2 - y) / (50.2 - 44.5)); const p = base(x, y, st, front(x, y)); return [x + (p[0] - x) * w, y + (p[1] - y) * w] }
    }
    return [x, y]
}
// Nos: 9 kształtów zmierzonych z rysunków Piotra (30.12), kolejność: góra-lewo, góra, góra-prawo, lewo, środek,
// prawo, dół-lewo, dół, dół-prawo. Każdy: [kreska nosa (9 pkt grzbietu + 5 stopki), ramię „^” (tylko w górę)].
// Dół-lewo i dół-prawo: nos skrócony w pionie do 90% (od nasady), prośba Piotra 01.01.2027.
// Między nimi punkty mieszają się liniowo, więc nos zmienia kształt bez obracania się.
const NOSE_KEYS: [number, number][][][] = [[[[81.85,27.04],[81.65,27.82],[81.45,28.6],[81.21,29.37],[80.87,30.1],[80.46,30.8],[80.0,31.47],[79.52,32.12],[79.27,32.89],[79.52,33.63],[80.1,34.13],[80.81,34.44],[81.59,34.48],[82.38,34.51]],[[79.27,32.89],[79.27,32.89],[79.27,32.89],[79.27,32.89],[79.27,32.89],[79.27,32.89]]],[[[82.13,25.9],[81.84,26.71],[81.56,27.52],[81.27,28.34],[80.98,29.15],[80.7,29.96],[80.41,30.78],[80.13,31.59],[79.84,32.4],[80.59,32.66],[81.34,32.92],[82.1,33.18],[82.85,33.44],[83.6,33.7]],[[79.84,32.4],[79.84,32.4],[79.84,32.4],[79.84,32.4],[79.84,32.4],[79.84,32.4]]],[[[83.49,27.09],[83.67,27.93],[83.9,28.76],[84.2,29.57],[84.57,30.35],[85.04,31.08],[85.57,31.76],[85.97,32.52],[85.99,33.39],[85.66,34.02],[85.05,34.39],[84.35,34.52],[83.65,34.59],[82.96,34.51]],[[85.99,33.39],[85.99,33.39],[85.99,33.39],[85.99,33.39],[85.99,33.39],[85.99,33.39]]],[[[81.58,27.37],[81.24,28.25],[80.93,29.16],[80.55,30.02],[80.16,30.89],[79.78,31.76],[79.25,32.56],[78.69,33.33],[78.2,34.14],[78.39,34.94],[79.11,35.36],[79.94,35.45],[80.77,35.28],[81.58,35.06]],[[78.2,34.14],[78.2,34.14],[78.2,34.14],[78.2,34.14],[78.2,34.14],[78.2,34.14]]],[[[82.7,27.5],[82.6,28.36],[82.51,29.23],[82.41,30.09],[82.29,30.95],[82.12,31.81],[81.85,32.63],[81.38,33.36],[81.01,34.13],[81.53,34.63],[82.25,34.86],[82.99,34.91],[83.71,34.7],[84.4,34.4]],[[81.01,34.13],[81.01,34.13],[81.01,34.13],[81.01,34.13],[81.01,34.13],[81.01,34.13]]],[[[83.68,27.37],[83.94,28.32],[84.31,29.24],[84.66,30.16],[85.1,31.04],[85.53,31.92],[86.05,32.77],[86.66,33.54],[87.06,34.44],[86.68,35.1],[85.95,35.32],[85.18,35.37],[84.43,35.21],[83.68,35.06]],[[87.06,34.44],[87.06,34.44],[87.06,34.44],[87.06,34.44],[87.06,34.44],[87.06,34.44]]],[[[81.86,27.44],[81.5,28.29],[81.24,29.18],[80.99,30.07],[80.66,30.94],[80.39,31.82],[79.98,32.67],[79.47,33.47],[79.25,34.36],[79.8,34.86],[80.57,35.05],[81.38,34.96],[82.16,34.83],[82.78,34.36]],[[79.25,34.36],[79.25,34.36],[79.25,34.36],[79.25,34.36],[79.25,34.36],[79.25,34.36]]],[[[82.77,27.09],[82.63,27.95],[82.49,28.83],[82.41,29.71],[82.3,30.59],[82.1,31.46],[81.87,32.31],[81.42,33.09],[81.23,33.94],[81.7,34.47],[82.41,34.64],[83.13,34.64],[83.84,34.47],[84.45,34.08]],[[81.23,33.94],[81.23,33.94],[81.23,33.94],[81.23,33.94],[81.23,33.94],[81.23,33.94]]],[[[83.54,27.44],[83.82,28.31],[84.03,29.2],[84.31,30.09],[84.54,30.99],[84.95,31.82],[85.33,32.68],[85.82,33.49],[86.09,34.36],[85.65,34.88],[84.94,35.05],[84.19,35.02],[83.46,34.89],[82.77,34.64]],[[86.09,34.36],[86.09,34.36],[86.09,34.36],[86.09,34.36],[86.09,34.36],[86.09,34.36]]]]
// kształt z rysunku osiągany już przy ok. 60% zwrotu, żeby w połowie drogi nos nie był mieszanką (uwaga Piotra 30.12)
const noseAxis = (x: number) => Math.sign(x) * smooth((Math.abs(x) - 0.08) / (0.55 - 0.08))
function noseShape(st: S): [Pt[], Pt[]] {
    const u = noseAxis(st.yaw), v = noseAxis(st.pitch)
    const wx = [Math.max(0, -u), 1 - Math.abs(u), Math.max(0, u)], wy = [Math.max(0, -v), 1 - Math.abs(v), Math.max(0, v)]
    const blend = (j: number): Pt[] => NOSE_KEYS[4][j].map((_, i) => {
        let x = 0, y = 0
        for (let r = 0; r < 3; r++) for (let c = 0; c < 3; c++) { const w = wy[r] * wx[c]; if (!w) continue; const q = NOSE_KEYS[r * 3 + c][j][i]; x += w * q[0]; y += w * q[1] }
        return [x, y]
    })
    return [blend(0), blend(1)]
}
function smoothPath(P: Pt[]) {
    const f = (n: number) => n.toFixed(3)
    let d = `M ${f(P[0][0])} ${f(P[0][1])}`
    for (let i = 0; i < P.length - 1; i++) {
        const p0 = P[Math.max(0, i - 1)], p1 = P[i], p2 = P[i + 1], p3 = P[Math.min(P.length - 1, i + 2)]
        d += ` C ${f(p1[0] + (p2[0] - p0[0]) / 6)} ${f(p1[1] + (p2[1] - p0[1]) / 6)} ${f(p2[0] - (p3[0] - p1[0]) / 6)} ${f(p2[1] - (p3[1] - p1[1]) / 6)} ${f(p2[0])} ${f(p2[1])}`
    }
    return d
}
function nose(st: S): [string, string] { const [m, a] = noseShape(st), F = feat(st, 1); return [mapPath(smoothPath(m), F), mapPath(smoothPath(a), F)] }
function lid(x0: number, cx: number, c: number) {
    const e = 26.6 + 0.3 * c, k = lerp(26.4, 27.2, c), m = lerp(25.2, 28, c)
    return `M ${x0} ${e} C ${x0 + 0.4} ${k} ${cx - 0.8} ${m} ${cx} ${m} C ${cx + 0.8} ${m} ${x0 + 4.6} ${k} ${x0 + 5} ${e}`
}
// mruganie jak dotąd: co 2,5-6 s, czasem podwójnie (stały „los”, żeby było powtarzalne)
const BLINKS: number[] = (() => { let seed = 7; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647; const b: number[] = []; let t = 1.2; while (t < 3600) { b.push(t); if (rnd() < 0.2) b.push(t + 0.38); t += 2.5 + rnd() * 3.5 } return b })()
const CLOSE = 0.07, HOLD = 0.04, OPEN = 0.15
function closed(time: number) {
    let c = 0
    for (const b of BLINKS) {
        const d = time - b; if (d < 0) break; if (d > 1) continue
        if (d < CLOSE) c = Math.max(c, smooth(d / CLOSE)); else if (d < CLOSE + HOLD) c = 1; else if (d < CLOSE + HOLD + OPEN) c = Math.max(c, 1 - smooth((d - CLOSE - HOLD) / OPEN))
    }
    return c
}
type G = { paths: string[]; noseArm: string; chin: string; chinO: number; lids: [string, string]; pupils: [number, number, number][]; }
function draw(st: S, lag: S, eyes: S, blink: number): G {
    const nz = nose(st)
    const paths = PATHS.map(([kind, d]) => kind === "brow" ? mapPath(d, feat(st, 1)) : kind === "nose" ? nz[0] : kind === "mouth" ? mapPath(d, feat(st, MOUTH_T)) : mapPath(d, (x, y) => point(x, y, kind, st, lag)))
    const side = smooth(Math.abs(st.yaw) * 1.2)
    const c = Math.max(blink, DOWN_LIDS * smooth(st.pitch) * (1 - side))
    const FE = feat(st, 1), ex = eyes.yaw * GAZE[0], ey = eyes.pitch * GAZE[1], ry = Math.max(0, 1 - c * 1.15)
    const pupils = [76.9, 88.5].map((cx) => { const q = FE(cx + ex * (1 - c), 27.2 + 0.5 * c + ey * (1 - c)); return [q[0], q[1], ry] as [number, number, number] })
    return {
        paths, noseArm: nz[1], chin: mapPath(CHIN, feat(st, 0.55)), chinO: smooth((-st.pitch - 0.3) / 0.6) * (1 - smooth(Math.abs(st.yaw) * 1.6)),
        lids: [mapPath(lid(74.4, 76.9, c), FE), mapPath(lid(86, 88.5, c), FE)], pupils,
    }
}
const REST = { yaw: 0, pitch: 0 }
const STATIC = draw(REST, REST, REST, 0)

interface Props { color: string; paper: string; follow: boolean; blink: boolean; style?: React.CSSProperties }

/**
 * @framerSupportedLayoutWidth fixed
 * @framerSupportedLayoutHeight fixed
 */
export default function EwaGlowaKursor(props: Props) {
    const { color, paper, follow, blink, style } = props
    const svgRef = React.useRef<SVGSVGElement>(null)
    const [g, setG] = React.useState<G>(STATIC)

    React.useEffect(() => {
        if (typeof window === "undefined" || RenderTarget.current() === RenderTarget.canvas) return
        if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) return
        const canFollow = follow && window.matchMedia("(hover: hover) and (pointer: fine)").matches
        if (!follow && !blink) return
        const sp = (w: number) => ({ x: 0, v: 0, w })
        const step = (s: { x: number; v: number; w: number }, t: number, dt: number) => { const a = s.w * s.w * (t - s.x) - 2 * s.w * s.v; s.v += a * dt; s.x += s.v * dt }
        const hy = sp(W_HEAD), hp = sp(W_HEAD), ly = sp(W_LAG), lp = sp(W_LAG), ey = sp(W_EYES), ep = sp(W_EYES)
        const ptr = { x: 0, y: 0, active: false }
        const t0 = performance.now()
        let raf = 0, last = 0, lastKey = "", lastMove = t0
        const onMove = (e: MouseEvent) => { ptr.x = e.clientX; ptr.y = e.clientY; ptr.active = true; lastMove = performance.now() }
        const onLeave = () => { ptr.active = false }
        const onOut = (e: MouseEvent) => { if (!e.relatedTarget) onLeave() }
        const tick = (now: number) => {
            const dt = Math.min(0.05, last ? (now - last) / 1000 : 1 / 60); last = now
            let ty = 0, tp = 0
            const el = svgRef.current
            if (canFollow && ptr.active && el) {
                const r = el.getBoundingClientRect(), sx = r.width / VW, sy = r.height / VH
                const dx = (ptr.x - (r.left + C[0] * sx)) / (sx || 1), dy = (ptr.y - (r.top + C[1] * sy)) / (sy || 1)
                // odległość liczona w px strony (rysunek ma ok. 1 px na jednostkę)
                ty = dx / Math.hypot(dx, REACH_X); tp = dy / Math.hypot(dy, REACH_Y)
            }
            if (follow) {
                const idle = (now - lastMove) / 1000 - IDLE
                if (idle >= 0 && idle % EVERY < LOOK) { ty = GLANCE[0]; tp = GLANCE[1] }
            }
            step(hy, ty, dt); step(hp, tp, dt); step(ly, ty, dt); step(lp, tp, dt); step(ey, ty, dt); step(ep, tp, dt)
            const b = blink ? closed((now - t0) / 1000) : 0
            const key = [hy.x, hp.x, ly.x, lp.x, ey.x, ep.x, b].map((v) => v.toFixed(3)).join(",")
            if (key !== lastKey) { lastKey = key; setG(draw({ yaw: hy.x, pitch: hp.x }, { yaw: ly.x, pitch: lp.x }, { yaw: ey.x, pitch: ep.x }, b)) }
            raf = requestAnimationFrame(tick)
        }
        raf = requestAnimationFrame(tick)
        if (canFollow) {
            window.addEventListener("mousemove", onMove, { passive: true })
            document.addEventListener("mouseout", onOut)
            window.addEventListener("blur", onLeave)
        }
        return () => {
            cancelAnimationFrame(raf)
            window.removeEventListener("mousemove", onMove)
            document.removeEventListener("mouseout", onOut)
            window.removeEventListener("blur", onLeave)
        }
    }, [follow, blink])

    const line = { fill: "none", stroke: color, strokeLinecap: "round" as const, strokeLinejoin: "round" as const }
    return (
        <svg ref={svgRef} viewBox={`0 0 ${VW} ${VH}`} width="100%" height="100%" style={{ display: "block", overflow: "visible", pointerEvents: "none", ...style }} aria-hidden="true">
            {PATHS.map(([kind, , w], i) =>
                kind === "bunfill" ? <path key={i} d={g.paths[i]} fill={paper} stroke="none" />
                : kind === "ring" ? <path key={i} d={g.paths[i]} {...line} fill={paper} strokeWidth={w} />
                : <path key={i} d={g.paths[i]} {...line} strokeWidth={w} />
            )}
            <path d={g.noseArm} {...line} strokeWidth={1.41} />
            <path d={g.lids[0]} {...line} strokeWidth={1.41} />
            <path d={g.lids[1]} {...line} strokeWidth={1.41} />
            {g.pupils.map(([x, y, ry], i) => <ellipse key={i} cx={x} cy={y} rx={1} ry={ry} fill={color} />)}
        </svg>
    )
}

EwaGlowaKursor.defaultProps = { color: "#1B1B1B", paper: "#FFFFFF", follow: true, blink: true }

addPropertyControls(EwaGlowaKursor, {
    color: { type: ControlType.Color, title: "Kolor", defaultValue: "#1B1B1B" },
    paper: { type: ControlType.Color, title: "Tło", defaultValue: "#FFFFFF" },
    follow: { type: ControlType.Boolean, title: "Za kursorem", defaultValue: true },
    blink: { type: ControlType.Boolean, title: "Mruganie", defaultValue: true },
})
