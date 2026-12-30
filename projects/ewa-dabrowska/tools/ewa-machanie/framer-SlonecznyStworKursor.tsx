import * as React from "react"
import { addPropertyControls, ControlType, RenderTarget } from "framer"

// Słoneczny Stwór (intro na Work) - głowa podąża za kursorem. Oczy zamknięte, jak na oryginalnym rysunku.
// Rysunek = warstwa „Słoneczny Stwór (wektor)” (230 x 356,64), skopiowany 30.12.2026.
// Cała głowa (twarz, okrąg, promienie, falowany obrys) odkształca się jak jedna bryła, rysy dostają perspektywę,
// brzeg grzywy lekko się spóźnia, górna część tułowia płynnie dochodzi do grzywy. Nogi stoją.
// Bez myszy (telefon, tablet), z „ogranicz ruch” i na canvasie: stoi nieruchomo jak oryginał.
// Źródło szkicu: repo projects/ewa-dabrowska/tools/ewa-machanie/glowa-kursor.html (+ glowa.js).

const D = {"mane":"M 93.332 17.329 C 100.669 12.329 107.336 13.334 112.998 20.328 C 121.332 18 127.329 20.663 131.333 28.336 C 140.663 27.665 145.664 31.995 146.334 41.661 C 153.998 44.333 157.666 49.995 156.996 58.329 C 164.995 62.659 166.997 69.326 162.667 77.325 C 168.664 83.992 168.664 90.659 162.667 97.326 C 165.665 104.99 163.663 111.322 156.996 116.322 C 158.663 125.327 155.329 130.988 146.334 133.326 C 144.667 141.324 139.332 145.654 131.333 146.325 C 127.664 154.659 121.667 157.322 112.998 154.659 C 107.336 160.655 100.669 161.317 93.332 157.322 C 86.003 161.652 79.336 160.655 73.665 154.659 C 65.005 157.322 59.009 154.659 55.675 146.325 C 45.674 147.321 40.674 142.991 40.338 133.326 C 32.34 130.327 28.671 124.991 29.677 116.322 C 22.339 111.657 20.672 105.325 24.006 97.326 C 17.338 90.659 17.338 83.992 24.006 77.325 C 18.67 68.991 20.337 62.333 29.677 58.329 C 27.674 48.998 31.343 43.663 40.338 41.661 C 41.335 32.666 46.67 28.336 55.675 28.336 C 58.338 18.661 64.335 15.998 73.665 20.328 C 79.336 14.331 86.003 13.334 93.332 17.329","rays":[[100.669,46.326,104.338,25.663],[109.329,48.663,119.004,25.328],[120.335,54.325,135.001,36.335],[128.66899999999998,64,144.993,52.992999999999995],[132.329,73.991,155.999,65.993],[135.001,86.991,158.998,86.991],[133.33499999999998,98.993,157.666,105.996],[127.664,110.326,147.665,123.99499999999999],[121.667,120.327,136.668,137.656],[112.337,126.994,120.335,143.65200000000002],[99.999,129.992,102.67099999999999,149.323],[87.67,127.655,84.001,152.657],[74.67099999999999,125.65299999999999,63.673,147.992],[65.666,120.327,51.334999999999994,137.656],[57.667,109.991,36.342999999999996,123.325],[52.340999999999994,97.327,29.340999999999998,102.988],[50.339,89.328,27.339,90.324],[52.340999999999994,72.995,33.336,66.328],[57.006,64.661,41.009,54.66],[66.33699999999999,56.327,52.340999999999994,40.329],[73.66499999999999,48.998999999999995,65.005,31.66],[86.338,46,81.999,20.663]],"ring":"M 143.997 87.661 C 143.662 93.993 142.665 101.656 140.663 107.662 C 138.335 113.324 135.328 117.328 130.336 121.993 C 125.336 126.994 117.663 133.661 111.331 136.324 C 104.999 138.987 98.332 138.326 92.335 137.991 C 86.338 137.655 81.338 137.32 75.667 134.992 C 70.006 132.655 63.003 128.66 58.003 123.66 C 53.338 118.995 48.672 111.657 46.335 105.66 C 43.672 99.989 42.34 94.989 42.34 88.657 C 42.005 82.66 43.002 75.332 45.674 68.665 C 48.337 61.998 52.667 53.664 57.668 48.998 C 62.333 44.333 68.674 42.666 74.671 39.994 C 80.332 37.331 86.003 33.997 92.67 33.662 C 99.338 33.662 108.333 36.334 114.665 39.668 C 120.997 42.666 126.332 47.332 130.662 52.332 C 135.328 57.332 139.667 63.329 141.995 69.326 C 143.997 74.997 144.332 80.994 143.997 87.661","face":"M 124.666 86.664 C 124.666 91.33 123.669 96.33 121.667 100.66 C 119.665 104.655 115.996 108.994 112.663 111.992 C 109.003 114.991 105.334 117.654 101.004 118.66 C 96.665 119.656 91.339 118.995 86.664 117.989 C 81.999 116.657 77.334 114.655 73.665 111.657 C 70.006 108.994 66.337 104.655 64.335 100.66 C 62.333 96.656 61.001 92.326 61.336 87.996 C 61.336 83.331 63.003 78.33 65.34 73.991 C 67.333 69.661 70.667 64.996 74 62.333 C 77.334 59.325 81.673 57.658 86.003 56.662 C 90.333 55.666 96.004 55.991 100.669 56.997 C 105.334 57.994 110 59.325 113.668 61.998 C 117.002 64.996 120.336 69.661 122.002 73.991 C 123.995 77.995 124.666 82.325 124.666 86.664","eyeL":"M 77.334 79.327 C 78.34 79.997 81.003 82.66 83.005 82.996 C 84.672 82.996 87.335 80.658 88.005 80.323","eyeR":"M 99.002 80.323 C 99.664 80.658 102.336 82.66 104.003 82.66 C 105.67 82.325 108.333 79.997 109.003 79.327","nose":"M 93.332 79.327 C 93.006 81.664 91.665 90.324 92 92.661 C 92.335 95.324 94.672 94.328 94.998 94.663","mouth":"M 86.003 102.662 C 87.335 102.988 90.668 105.66 93.006 105.66 C 95.669 105.66 99.338 102.988 100.334 102.662","torso":"M 53.338 147.321 C 54.008 153.653 56.001 172.323 57.668 183.991 C 59.009 195.649 61.336 204.653 61.672 217.653 C 62.007 230.317 60.005 246.314 59.334 260.645 C 59.009 275.311 58.673 291.979 58.673 304.643 C 58.673 317.307 56.001 330.977 59.334 336.973 C 62.333 342.644 73.665 346.304 77.669 339.636 C 81.338 332.979 80.006 303.311 81.999 296.309 C 84.001 289.642 88.005 290.983 89.337 298.311 C 90.668 305.313 87.335 332.979 90.333 339.311 C 93.332 345.643 104.338 344.637 107.672 336.312 C 110.996 327.978 109.003 302.976 110 289.642 C 111.331 276.643 110 262.982 114.33 256.976 C 118.669 250.644 128.67 251.985 135.663 252.311 C 142.665 252.311 152.666 250.318 156.661 257.982 C 160.665 265.645 159.333 284.315 159.994 297.64 C 161 310.975 158.328 330.977 161.661 337.644 C 164.995 344.311 175.992 344.637 179.996 338.64 C 183.665 332.643 182.659 307.977 184.326 301.645 C 185.993 295.313 189.326 295.313 190.658 300.974 C 191.999 306.98 189.662 331.312 192.995 336.638 C 196.329 342.309 208.322 343.64 211.33 334.645 C 214.328 325.976 209.989 299.978 210.66 283.645 C 210.995 267.647 214.328 250.318 213.993 236.984 C 213.658 223.985 213.323 214.654 209.328 204.653 C 204.989 194.653 196.664 183.991 188.991 176.653 C 181.663 169.651 170.666 166.987 164.334 162.322 C 157.666 157.657 151.66 150.99 149.332 148.653","waves":["M 60.005 180.657 C 65.666 185.322 71.002 184.987 76.673 179.987 C 82.334 184.652 87.67 184.317 93.332 179.316 C 99.002 185.322 104.338 185.983 110 180.983 C 115.67 185.322 120.997 184.652 126.668 179.987 C 132.329 184.987 137.665 184.987 143.336 179.987 C 148.997 185.322 154.333 185.322 159.994 180.322","M 61.672 210.985 C 67.668 216.647 74 216.982 80.006 211.982 C 86.003 215.986 92.335 215.315 98.332 210.65 C 104.338 216.321 110.67 216.982 116.667 211.982 C 122.664 216.982 128.996 216.982 135.002 211.982 C 140.998 215.651 147.33 214.98 153.327 209.98 C 159.333 214.654 165.665 214.319 171.662 209.654 C 177.659 214.654 183.991 214.654 189.997 209.654 C 195.994 215.986 202.326 216.321 208.322 211.647","M 116.667 230.987 C 122.999 236.313 129.331 236.649 135.663 231.648 C 141.995 236.649 148.327 236.649 154.668 231.983 C 161 236.313 167.332 235.978 173.664 230.987 C 179.996 235.652 186.328 235.652 192.66 230.652 C 198.992 234.647 205.324 234.311 211.656 229.646","M 61.672 249.313 C 69.67 255.645 77.669 256.315 86.003 251.315 C 94.002 255.98 102.001 255.98 110 250.979","M 159.994 271.316 C 165.665 275.981 171.327 275.646 177.333 270.981 C 182.994 275.981 188.665 275.981 194.327 270.981 C 200.323 275.981 205.994 275.981 211.656 270.981","M 88.992 296.309 C 95.511 300.982 102.029 301.258 108.547 297.138","M 60.005 298.462 C 67.045 302.408 74.086 301.686 81.422 296.309","M 192.204 311.484 C 198.849 314.789 205.113 314.495 211.758 309.979","M 161.661 310.314 C 168.631 316.09 175.177 316.432 182.147 311.672"]}
const VW = 230, VH = 356.64

const W_HEAD = 7, W_LAG = 4.5, REACH_X = 260, REACH_Y = 300
// obrót w prawo słabszy o 28% (Piotr 30.12: przy „Contact” i świnkach głowa szła za bardzo w prawo); w lewo bez zmian
const RIGHT = 0.72
const C = [93, 87], PIVOT = [100, 150], SHIFT = [2, 1.2], ROLL_DEG = 4, NECK_FROM = 147, NECK_TO = 195
const F = { R: 75, S: [11, 6.5], faceR: 34, S2: [4, 2.6], lagFrom: 50, lagTo: 75, lagMix: 0.6 }

type S = { yaw: number; pitch: number }
const clamp = (x: number, a: number, b: number) => Math.max(a, Math.min(b, x))
const smooth = (x: number) => { x = clamp(x, 0, 1); return x * x * (3 - 2 * x) }
function rot(x: number, y: number, a: number): [number, number] {
    const c = Math.cos(a), s = Math.sin(a), dx = x - PIVOT[0], dy = y - PIVOT[1]
    return [PIVOT[0] + dx * c - dy * s, PIVOT[1] + dx * s + dy * c]
}
function head(x: number, y: number, st: S, lag: S, depth = 0): [number, number] {
    const dx = x - C[0], dy = y - C[1], r = Math.hypot(dx, dy)
    const w = smooth((r - F.lagFrom) / (F.lagTo - F.lagFrom)) * F.lagMix
    const yaw = st.yaw + (lag.yaw - st.yaw) * w, pitch = st.pitch + (lag.pitch - st.pitch) * w
    const k = Math.max(0, 1 - (r / F.R) ** 2)
    const k2 = (r < F.faceR ? Math.sqrt(1 - (r / F.faceR) ** 2) : 0) + depth
    const X = x + yaw * (F.S[0] * k + F.S2[0] * k2 + SHIFT[0])
    const Y = y + pitch * (F.S[1] * k + F.S2[1] * k2 + SHIFT[1])
    return rot(X, Y, (yaw * ROLL_DEG * Math.PI) / 180)
}
function body(x: number, y: number, st: S, lag: S): [number, number] {
    const w = 1 - smooth((y - NECK_FROM) / (NECK_TO - NECK_FROM))
    if (w <= 0) return [x, y]
    const p = head(x, y, st, lag)
    return [x + (p[0] - x) * w, y + (p[1] - y) * w]
}
function mapPath(d: string, f: (x: number, y: number) => [number, number]) {
    const tok = d.match(/[MLCZ]|-?\d*\.?\d+(?:e-?\d+)?/g) || []
    let out = "", i = 0
    while (i < tok.length) {
        if (/[MLCZ]/.test(tok[i])) { const cmd = tok[i++]; out += cmd + " "; if (cmd === "Z") continue }
        const p = f(parseFloat(tok[i++]), parseFloat(tok[i++]))
        out += p[0].toFixed(2) + " " + p[1].toFixed(2) + " "
    }
    return out.trim()
}
function draw(st: S, lag: S) {
    const H = (d: string, depth = 0) => mapPath(d, (x, y) => head(x, y, st, lag, depth))
    return {
        mane: H(D.mane), ring: H(D.ring), face: H(D.face),
        rays: D.rays.map((r) => { const a = head(r[0], r[1], st, lag), b = head(r[2], r[3], st, lag); return `M ${a[0].toFixed(2)} ${a[1].toFixed(2)} L ${b[0].toFixed(2)} ${b[1].toFixed(2)}` }),
        eyeL: H(D.eyeL, 0.05), eyeR: H(D.eyeR, 0.05), mouth: H(D.mouth, 0.05),
        nose: mapPath(D.nose, (x, y) => head(x, y, st, lag, 0.35 * clamp((y - 79) / 14, 0, 1))),
        torso: mapPath(D.torso, (x, y) => body(x, y, st, lag)),
        waves: D.waves.map((w) => mapPath(w, (x, y) => body(x, y, st, lag))),
    }
}
const REST = { yaw: 0, pitch: 0 }
const STATIC = draw(REST, REST)

interface Props {
    color: string
    lineWidth: number
    rayWidth: number
    follow: boolean
    style?: React.CSSProperties
}

/**
 * @framerSupportedLayoutWidth fixed
 * @framerSupportedLayoutHeight fixed
 */
export default function SlonecznyStworKursor(props: Props) {
    const { color, lineWidth, rayWidth, follow, style } = props
    const svgRef = React.useRef<SVGSVGElement>(null)
    const [g, setG] = React.useState(STATIC)

    React.useEffect(() => {
        if (!follow || RenderTarget.current() === RenderTarget.canvas) return
        if (typeof window === "undefined") return
        const mqHover = window.matchMedia("(hover: hover) and (pointer: fine)")
        const mqReduce = window.matchMedia("(prefers-reduced-motion: reduce)")
        if (!mqHover.matches || mqReduce.matches) return
        const sp = (w: number) => ({ x: 0, v: 0, w })
        const step = (s: { x: number; v: number; w: number }, t: number, dt: number) => { const a = s.w * s.w * (t - s.x) - 2 * s.w * s.v; s.v += a * dt; s.x += s.v * dt }
        const hy = sp(W_HEAD), hp = sp(W_HEAD), ly = sp(W_LAG), lp = sp(W_LAG)
        const ptr = { x: 0, y: 0, active: false }
        let raf = 0, last = 0, still = 0
        const onMove = (e: MouseEvent) => { ptr.x = e.clientX; ptr.y = e.clientY; ptr.active = true; kick() }
        const onLeave = () => { ptr.active = false; kick() }
        const onOut = (e: MouseEvent) => { if (!e.relatedTarget) onLeave() }
        const tick = (now: number) => {
            const dt = Math.min(0.05, last ? (now - last) / 1000 : 1 / 60); last = now
            let ty = 0, tp = 0
            const el = svgRef.current
            if (ptr.active && el) {
                const r = el.getBoundingClientRect()
                const sc = r.width / VW
                const dx = ptr.x - (r.left + C[0] * sc), dy = ptr.y - (r.top + C[1] * (r.height / VH))
                ty = dx / Math.hypot(dx, REACH_X); if (ty > 0) ty *= RIGHT; tp = dy / Math.hypot(dy, REACH_Y)
            }
            step(hy, ty, dt); step(hp, tp, dt); step(ly, ty, dt); step(lp, tp, dt)
            setG(draw({ yaw: hy.x, pitch: hp.x }, { yaw: ly.x, pitch: lp.x }))
            const moving = Math.abs(hy.v) + Math.abs(hp.v) + Math.abs(ly.v) + Math.abs(lp.v) + Math.abs(ty - ly.x) + Math.abs(tp - lp.x)
            still = moving < 0.0005 ? still + 1 : 0
            raf = still > 20 ? 0 : requestAnimationFrame(tick)
        }
        const kick = () => { still = 0; if (!raf) { last = 0; raf = requestAnimationFrame(tick) } }
        const onScroll = () => { if (ptr.active) kick() }
        window.addEventListener("mousemove", onMove, { passive: true })
        window.addEventListener("scroll", onScroll, { passive: true })
        document.addEventListener("mouseout", onOut)
        window.addEventListener("blur", onLeave)
        return () => {
            cancelAnimationFrame(raf)
            window.removeEventListener("mousemove", onMove)
            window.removeEventListener("scroll", onScroll)
            document.removeEventListener("mouseout", onOut)
            window.removeEventListener("blur", onLeave)
        }
    }, [follow])

    const line = { fill: "none", stroke: color, strokeWidth: lineWidth, strokeLinecap: "round" as const, strokeLinejoin: "round" as const }
    const ray = { ...line, strokeWidth: rayWidth }
    return (
        <svg ref={svgRef} viewBox={`0 0 ${VW} ${VH}`} width="100%" height="100%" style={{ display: "block", overflow: "visible", ...style }} role="img" aria-label="Słoneczny Stwór - rysunek liniowy">
            <path d={g.mane} {...line} />
            {g.rays.map((d, i) => <path key={i} d={d} {...ray} />)}
            <path d={g.ring} {...line} />
            <path d={g.face} {...line} />
            <path d={g.eyeL} {...line} />
            <path d={g.eyeR} {...line} />
            <path d={g.nose} {...line} />
            <path d={g.mouth} {...line} />
            <path d={g.torso} {...line} />
            {g.waves.map((d, i) => <path key={i} d={d} {...line} />)}
        </svg>
    )
}

SlonecznyStworKursor.defaultProps = { color: "#1B1B1B", lineWidth: 1.53, rayWidth: 1.79, follow: true }

addPropertyControls(SlonecznyStworKursor, {
    color: { type: ControlType.Color, title: "Kolor", defaultValue: "#1B1B1B" },
    lineWidth: { type: ControlType.Number, title: "Linia", defaultValue: 1.53, min: 0.3, max: 6, step: 0.01 },
    rayWidth: { type: ControlType.Number, title: "Promienie", defaultValue: 1.79, min: 0.3, max: 6, step: 0.01 },
    follow: { type: ControlType.Boolean, title: "Za kursorem", defaultValue: true },
})
