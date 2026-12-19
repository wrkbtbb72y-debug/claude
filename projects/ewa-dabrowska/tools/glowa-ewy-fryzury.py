import math, json

INK = "#1B1B1B"
def p(d, w=1.41, fill="none"):
    return f'<path d="{d}" fill="{fill}" stroke="{INK}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def fillonly(d):
    return f'<path d="{d}" fill="#fff" stroke="none"/>'
def mir(d):
    # mirror path around x=82.7
    out = []
    toks = d.replace(",", " ").split()
    i = 0; isx = True
    for t in toks:
        if t.isalpha():
            out.append(t); isx = True
        else:
            v = float(t)
            if isx: v = round(165.4 - v, 2)
            out.append(str(v)); isx = not isx
    return " ".join(out)

# --- jacket / bust (from Framer, Ewa cjO5Z2q8J) ---
JACKET_FILL = "M 77.2 50.2 C 75.6 50.4 71.6 50.5 67.7 51.3 C 63.9 52 58.3 52.9 53.9 54.6 C 49.5 56.3 45.4 58.6 41.4 61.3 C 37.5 63.9 33.9 67 30.3 70.4 L 30 100 L 136 100 L 135.6 70.4 C 132 66.9 127.9 63.4 123.7 60.7 C 119.5 58 115 55.6 110.7 54.1 C 106.3 52.5 101.4 51.9 97.7 51.3 C 93.9 50.6 89.8 50.4 88.2 50.2 Z"
BUST = [
    p("M 77.2 50.2 C 75.6 50.4 71.6 50.5 67.7 51.3 C 63.9 52 58.3 52.9 53.9 54.6 C 49.5 56.3 45.4 58.6 41.4 61.3 C 37.5 63.9 33.9 67 30.3 70.4 C 26.8 73.8 23.1 77.8 20.1 81.5 C 17.1 85.2 14.1 89.3 12.3 92.6", 1.53),
    p("M 88.2 50.2 C 89.8 50.4 93.9 50.6 97.7 51.3 C 101.4 51.9 106.3 52.5 110.7 54.1 C 115 55.6 119.5 58 123.7 60.7 C 127.9 63.4 132 66.9 135.6 70.4 C 139.2 73.9 142.7 77.8 145.3 81.5 C 147.9 85.2 150.1 89.1 151.4 92.6", 1.53),
    p("M 77.2 50.2 C 77.7 51.3 79.6 55.2 80.5 56.8 C 81.4 58.5 82 60.1 82.7 60.1 C 83.4 60.1 84 58.5 84.9 56.8 C 85.8 55.2 87.7 51.3 88.2 50.2"),
    p("M 82.7 60.1 C 82.9 63 83.4 71.2 83.8 77.3 C 84.2 83.4 84.4 90.3 84.9 96.7"),
    p("M 53.9 74 C 56.2 74.1 62.9 74.9 67.5 74.6 C 72 74.2 78.8 72.3 81 71.8"),
    p("M 51.7 93.4 C 54.2 93.6 61.6 94.7 66.6 94.5 C 71.6 94.3 79.1 92.6 81.6 92.3"),
    p("M 87.1 73.4 C 89.1 73.6 95 74.6 98.9 74.3 C 102.8 74 108.7 72.2 110.7 71.8"),
    p("M 87.1 92.8 C 89.4 93.1 96.4 94.3 101 94.2 C 105.6 94.1 112.5 92.6 114.8 92.3"),
    p("M 43.4 69 C 44.3 69.9 47.2 73.4 48.9 74.6 C 50.6 75.7 53.1 75.9 53.9 76.2"),
    p("M 32.3 80.1 C 33.6 81 37.5 84.3 40 85.6 C 42.5 86.9 46 87.5 47.2 87.9"),
    p("M 122 69 C 121.1 69.9 118.2 73.4 116.5 74.6 C 114.8 75.7 112.3 75.9 111.5 76.2"),
    p("M 133.7 80.1 C 132.4 81 128.4 84.3 125.9 85.6 C 123.4 86.9 119.9 87.5 118.7 87.9"),
    p("M 22.9 91.7 C 24.1 92.5 27.7 95.2 30.1 96.2 C 32.5 97.1 36.1 97.1 37.3 97.3"),
    p("M 143.1 91.7 C 141.9 92.5 138.3 95.2 135.9 96.2 C 133.5 97.1 129.9 97.1 128.7 97.3"),
]
NECK = [p("M 77.7 43.8 C 77.6 44.9 77.2 49.1 77.2 50.2", 1.53), p("M 87.7 43.8 C 87.8 44.9 88.2 49.1 88.2 50.2", 1.53)]
FACE_D = "M 96.8 21.4 C 96.9 23.1 97.6 28.7 97.1 31.6 C 96.6 34.6 95.5 37 94.1 39.1 C 92.6 41.2 90.4 43.1 88.5 44.1 C 86.6 45.1 84.6 45.2 82.7 45.2 C 80.8 45.2 78.8 45.1 76.9 44.1 C 75 43.1 72.8 41.2 71.3 39.1 C 69.9 37 68.8 34.6 68.3 31.6 C 67.8 28.7 68.5 23.1 68.6 21.4"
FACE_FILL = FACE_D + " C 69 14 75 9 82.7 9 C 90.4 9 96.4 14 96.8 21.4 Z"
FEATURES = [
    p("M 73.6 23 C 74.1 22.8 75.6 21.7 76.6 21.6 C 77.7 21.6 79.4 22.3 79.9 22.5"),
    p("M 85.5 22.5 C 86 22.3 87.7 21.6 88.8 21.6 C 89.8 21.7 91.3 22.8 91.8 23"),
    p("M 74.4 26.6 C 74.8 26.4 76.1 25.2 76.9 25.2 C 77.7 25.2 79 26.4 79.4 26.6"),
    p("M 86 26.6 C 86.4 26.4 87.7 25.2 88.5 25.2 C 89.3 25.2 90.6 26.4 91 26.6"),
    f'<circle cx="76.9" cy="27.2" r="1" fill="{INK}"/>', f'<circle cx="88.5" cy="27.2" r="1" fill="{INK}"/>',
    p("M 82.7 27.5 C 82.6 28.2 82.4 30.8 82.1 31.9 C 81.9 33 81 33.6 81 34.1 C 81.1 34.6 82.1 34.9 82.7 34.9 C 83.3 35 84.1 34.5 84.4 34.4"),
    p("M 77.2 37.2 C 77.8 37.8 79.3 38.8 80.2 39.1 C 81 39.4 81.9 39.5 82.7 39.5 C 83.5 39.5 84.4 39.4 85.2 39.1 C 86.1 38.8 87.6 37.8 88.2 37.2"),
]
EAR_L = "M 69.1 28 C 68.7 28.2 67 28.2 66.6 29.1 C 66.3 30 66.4 32.4 66.9 33.6 C 67.4 34.7 69 35.4 69.4 35.8"
EAR_R = mir(EAR_L)
EARS = [fillonly(EAR_L + " Z"), fillonly(EAR_R + " Z"), p(EAR_L), p(EAR_R)]
EARRINGS = [p("M 68.8 37.4 C 68.8 38 68.4 38.5 67.7 38.5 C 67.1 38.5 66.6 38 66.6 37.4 C 66.6 36.8 67.1 36.3 67.7 36.3 C 68.4 36.3 68.8 36.8 68.8 37.4 Z"),
            p("M 98.8 37.4 C 98.8 38 98.3 38.5 97.7 38.5 C 97 38.5 96.6 38 96.6 37.4 C 96.6 36.8 97 36.3 97.7 36.3 C 98.3 36.3 98.8 36.8 98.8 37.4 Z")]

def face(ears=True, earrings=True):
    out = []
    if ears: out += EARS
    if earrings and ears: out += EARRINGS
    out += [fillonly(FACE_FILL), p(FACE_D, 1.53)] + FEATURES
    return out

# --- NOW (current drawing) ---
NOW_HAIR = [
    p("M 68.8 27.5 C 68.6 26 67.1 21.4 67.2 18.6 C 67.3 15.8 68 13.1 69.4 10.8 C 70.8 8.6 73.3 6.6 75.5 5.3 C 77.7 4 80.2 3.2 82.7 3.1 C 85.2 3 88.2 3.6 90.5 4.7 C 92.7 5.9 94.7 7.6 96 9.7 C 97.3 11.9 98 14.5 98.2 17.5 C 98.4 20.5 97.5 25.8 97.4 27.5", 1.53),
    p("M 71.1 16.9 C 72.1 16.3 75.2 14.1 77.2 13.3 C 79.1 12.6 80.8 12.5 82.7 12.5 C 84.6 12.5 86.3 12.6 88.2 13.3 C 90.2 14.1 93.3 16.3 94.3 16.9"),
    p("M 81 3.6 C 80.8 4.4 80 6.7 79.4 8.1 C 78.7 9.5 78.3 10.8 77.2 11.9 C 76 13.1 73.5 13.3 72.2 14.7 C 70.9 16.1 69.9 19.3 69.4 20.3"),
    p("M 81 3.6 C 81.7 4.5 83.3 7.3 84.9 8.6 C 86.5 9.9 88.7 10.2 90.5 11.4 C 92.2 12.6 94.3 14.1 95.4 15.8 C 96.6 17.6 96.8 20.9 97.1 21.9"),
    p("M 76.1 7 C 75.5 7.7 73.8 9.7 72.7 11.4 C 71.7 13.1 70.4 16 70 16.9"),
    p("M 87.1 5.9 C 88 6.4 91.2 7.9 92.7 9.2 C 94.1 10.5 95.4 12.9 96 13.6"),
    p("M 69.4 21.4 C 69.2 22.2 68.3 24.9 68.3 26.4 C 68.2 27.8 69 29.6 69.1 30.2"),
    p("M 96.8 21.9 C 97 22.7 97.7 25 97.7 26.4 C 97.6 27.7 96.7 29.6 96.6 30.2"),
    p("M 67.7 30.8 C 67.3 31.9 65.5 35.1 65 37.4 C 64.4 39.7 64.2 42.5 64.4 44.6 C 64.6 46.8 66 49.3 66.4 50.2"),
    p("M 66.6 34.1 C 66.4 35.3 65.7 39.2 65.5 41.3 C 65.4 43.4 65.7 45.9 65.8 46.9"),
]
def v_now():
    # in original, face sits under hair; face drawn without its top fill so hair lines show
    return BUST + NECK + EARS + EARRINGS + [p(FACE_D, 1.53)] + FEATURES + NOW_HAIR

# --- shared hair helpers ---
DOME = "M 68.6 27 C 67.2 22 66.9 16.5 68.3 12.6 C 70.2 7.2 75.6 3.1 82.7 3.1 C 89.8 3.1 95.2 7.2 97.1 12.6 C 98.5 16.5 98.2 22 96.8 27"
def hairline_mid(y0=11.2):
    l = f"M 82.7 {y0} C 79 {y0-0.3} 75 {y0+1.4} 72.4 {y0+4.2} C 70.6 {y0+6.2} 69.5 {y0+9} 69.2 {y0+12.5}"
    return [p(l), p(mir(l))]

# A: kok na czubku (gładko zaczesane)
def v_A():
    bun_fill = "M 82.7 -7.8 C 87.2 -7.8 90.2 -4.6 90.2 -0.9 C 90.2 2.6 87.2 4.6 82.7 4.6 C 78.2 4.6 75.2 2.6 75.2 -0.9 C 75.2 -4.6 78.2 -7.8 82.7 -7.8 Z"
    hair = [fillonly(bun_fill), p(bun_fill, 1.53),
            p("M 77.4 -3.4 C 79.6 -6 85 -6.4 87.6 -3"), p("M 77 0.4 C 80 -2.6 85.4 -2.8 88.4 0.6"),
            p("M 79.4 3.2 C 81.2 1.4 84.4 1.4 86.2 3.4"),
            fillonly(DOME + " C 97 21 69 21 68.6 27 Z"), p(DOME, 1.53)]
    hair += hairline_mid(11.6)
    # combed lines from crown toward ears
    for d in ["M 80.6 5.4 C 76.4 6.8 72.4 10 70.4 15", "M 81.6 8 C 78 8.8 74.6 11 72.6 14.2"]:
        hair += [p(d, 1.2), p(mir(d), 1.2)]
    return BUST + NECK + hair + face(True, True)

# B: bob do żuchwy z grzywką na bok
def v_B():
    outer = "M 82.7 2.4 C 90.6 2.4 97.1 7.4 98.5 15 C 99.7 21 99.4 28 99.9 33.5 C 100.2 37 100.9 40 102 42.2 C 99.6 43.4 96.9 42.8 95 41.2 L 94 39.6 L 71.4 39.6 L 70.4 41.2 C 68.5 42.8 65.8 43.4 63.4 42.2 C 64.5 40 65.2 37 65.5 33.5 C 66 28 65.7 21 66.9 15 C 68.3 7.4 74.8 2.4 82.7 2.4 Z"
    hair = [fillonly(outer),
            p("M 82.7 2.4 C 74.8 2.4 68.3 7.4 66.9 15 C 65.7 21 66 28 65.5 33.5 C 65.2 37 64.5 40 63.4 42.2 C 65.8 43.4 68.5 42.8 70.4 41.2", 1.53),
            p("M 82.7 2.4 C 90.6 2.4 97.1 7.4 98.5 15 C 99.7 21 99.4 28 99.9 33.5 C 100.2 37 100.9 40 102 42.2 C 99.6 43.4 96.9 42.8 95 41.2", 1.53),
            p("M 66.9 23 C 66.6 29 66.4 35 65.3 40.2", 1.2), p("M 98.6 23.5 C 98.9 29.5 99 35.5 100.1 40.4", 1.2),
            p("M 68.2 30 C 68 34 67.9 37.6 67.4 41", 1.2), p("M 97.2 30 C 97.4 34 97.5 37.6 98 41", 1.2)]
    f = face(False, False)
    fringe_fill = "M 74.6 4 C 72.2 8.5 70 13.5 68.6 21.5 C 72 17 74 14 76.6 12.4 C 79.6 14.8 82.5 16.2 85.6 16.8 C 89.6 17.6 94 18 97.2 20.6 C 96.8 13 93 6.8 86 4.2 C 82 3 77.6 3 74.6 4 Z"
    fringe = [fillonly(fringe_fill),
              p("M 74.6 4 C 76.2 8.6 79.2 13.4 84.2 15.6 C 88.6 17.4 93.6 17.6 97.2 20.6", 1.41),
              p("M 74.6 4 C 72.2 8.5 70 13.5 68.6 21.5", 1.41),
              p("M 77.6 4.6 C 79.6 9 83.4 12.2 89.2 13.6", 1.2), p("M 81 3.4 C 83.6 7 87.8 9.6 93.6 11", 1.2),
              p("M 73.4 8.6 C 72 12 70.8 15.4 70 18.6", 1.2)]
    return BUST + NECK + hair + f + fringe

# C: długie rozpuszczone, falujące, przedziałek pośrodku
def v_C():
    L_outer = "M 82.7 2.8 C 74 2.8 67.6 8.5 66.6 16 C 65.8 22 66 28 64.8 34 C 63.6 40 61 45 60.4 51 C 59.9 56 61.5 61 60.2 66 C 59.6 68.5 58.4 70 56.8 71.2"
    L_tips = "M 56.8 71.2 C 59.2 71.6 61 70.6 62.6 71.8 C 64.4 70.4 66.2 70.4 67.6 68.6 C 68.6 67.4 69.4 66.2 70.2 64.6"
    L_inner = "M 70.2 64.6 C 71.4 59.4 71.8 54 71.4 49 C 71.1 45.4 70.6 42 70 39.4"
    fill_path = (L_outer + " " + L_tips[L_tips.index("C"):] + " " + L_inner[L_inner.index("C"):] + " L 95.4 39.4 " +
                 mir(L_inner).replace("M 95.2 39.4", "").replace("M", "L") )
    # simpler: build polygon fill from both sides
    R_outer, R_tips, R_inner = mir(L_outer), mir(L_tips), mir(L_inner)
    def rev(d):
        # reverse a path made of M + C segments
        toks = d.split(); pts = []
        nums = [float(t) for t in toks if not t.isalpha()]
        pts = [(nums[i], nums[i+1]) for i in range(0, len(nums), 2)]
        pts = pts[::-1]
        s = f"M {pts[0][0]} {pts[0][1]}"
        for i in range(1, len(pts), 3):
            s += f" C {pts[i][0]} {pts[i][1]} {pts[i+1][0]} {pts[i+1][1]} {pts[i+2][0]} {pts[i+2][1]}"
        return s
    def body(d): return d[d.index("C"):]
    fill_d = (L_outer + " " + body(L_tips) + " " + body(L_inner) + " L 95.4 39.4 " +
              body(rev(R_inner)) + " " + body(rev(R_tips)) + " " + body(rev(R_outer)) + " Z")
    hair = [fillonly(fill_d)]
    for d in [L_outer, L_tips, L_inner]:
        hair += [p(d, 1.53 if d is L_outer else 1.41), p(mir(d), 1.53 if d is L_outer else 1.41)]
    for d in ["M 67.8 24 C 67.4 31 65.4 37.6 64 44 C 63 49.4 64.6 55.6 63.4 62", "M 69.4 42.6 C 68.6 48 68 54 66.6 60.4"]:
        hair += [p(d, 1.2), p(mir(d), 1.2)]
    f = [fillonly(FACE_FILL), p(FACE_D, 1.53)] + FEATURES
    top = []
    hl = "M 82.7 9.4 C 78.4 9.9 74 12.5 71.4 16.6 C 70 19 69.2 21.8 68.9 24.6"
    top += [p(hl), p(mir(hl)), p("M 82.7 3.2 L 82.7 9.4", 1.2)]
    for d in ["M 81.4 4.4 C 76.4 6 71.6 10 69.4 16.4", "M 80.2 7.6 C 76.6 8.6 73.4 11 71.8 14"]:
        top += [p(d, 1.2), p(mir(d), 1.2)]
    return BUST + NECK + hair + f + top

# D: warkocz przez ramię (kontynuacja obecnego kosmyka po lewej)
def braid():
    P0, P1, P2, P3 = (66.0, 34), (61.0, 46), (63.5, 62), (59.0, 80)
    def bz(t):
        x = (1-t)**3*P0[0] + 3*(1-t)**2*t*P1[0] + 3*(1-t)*t**2*P2[0] + t**3*P3[0]
        y = (1-t)**3*P0[1] + 3*(1-t)**2*t*P1[1] + 3*(1-t)*t**2*P2[1] + t**3*P3[1]
        return x, y
    def ang(t):
        x0, y0 = bz(max(0, t-0.01)); x1, y1 = bz(min(1, t+0.01))
        return math.degrees(math.atan2(y1-y0, x1-x0))
    out = []
    n = 9
    for i in range(n):
        t = (i+0.5)/n
        x, y = bz(t); a = ang(t)
        w = 3.3 - 0.8*(i/(n-1))
        side = 1 if i % 2 == 0 else -1
        rad = math.radians(a+90)
        cx, cy = x + math.cos(rad)*w*0.38*side, y + math.sin(rad)*w*0.38*side
        rot = a - 90 + 38*side
        out.append(f'<ellipse cx="{cx:.2f}" cy="{cy:.2f}" rx="{w*0.78:.2f}" ry="{w*1.45:.2f}" transform="rotate({rot:.1f} {cx:.2f} {cy:.2f})" fill="#fff" stroke="{INK}" stroke-width="1.3"/>')
    xe, ye = bz(1.0); a = math.radians(ang(1.0)); tx, ty = math.cos(a), math.sin(a); nx, ny = -ty, tx
    out.append(p(f"M {xe+nx*2:.2f} {ye+ny*2:.2f} L {xe-nx*2:.2f} {ye-ny*2:.2f}", 1.53))
    for k in (-1, 0, 1):
        out.append(p(f"M {xe+tx*0.8:.2f} {ye+ty*0.8:.2f} C {xe+tx*3+nx*k*1.2:.2f} {ye+ty*3:.2f} {xe+tx*5+nx*k*2.4:.2f} {ye+ty*5:.2f} {xe+tx*6.5+nx*k*3:.2f} {ye+ty*6.5:.2f}", 1.3))
    return out

def v_D():
    hair = [fillonly(DOME + " C 97 21 69 21 68.6 27 Z"), p(DOME, 1.53)]
    side = "M 82.7 11.6 C 78.6 11.4 74.4 12.8 71.8 15.8 C 70 17.9 69.2 20.6 69 23.6"
    hair += [p(side), p(mir(side))]
    for d in ["M 80.8 5.2 C 76.2 6.6 72 10.4 70.2 15.6", "M 81.8 8 C 78.2 8.8 74.6 11.2 72.6 14.6"]:
        hair += [p(d, 1.2), p(mir(d), 1.2)]
    # hair gathered behind left ear into the braid
    gather = "M 68.4 24 C 67.4 27 66.6 30 66 33.4"
    return BUST + NECK + hair + face(True, True) + [p(gather, 1.3)] + braid()

# E: wyraźna czapka (jak na zdjęciu) + włosy spod czapki
def v_E():
    dome = "M 67.4 14 C 66.8 6.6 73.6 0.6 82.7 0.6 C 91.8 0.6 98.6 6.6 98 14"
    cuff = "M 67.4 13.6 C 72 11.8 77 11.1 82.7 11.1 C 88.4 11.1 93.4 11.8 98 13.6 C 98.6 15.6 98.6 17.6 98.1 19.6 C 93.4 17.9 88.4 17.2 82.7 17.2 C 77 17.2 72 17.9 67.3 19.6 C 66.8 17.6 66.8 15.6 67.4 13.6 Z"
    hair_L = "M 67.6 19.4 C 66.2 24.6 65.8 30.4 65 36 C 64.5 40 63.6 43.6 62.8 46.4"
    hair_L2 = "M 69 19.2 C 68.6 21.6 68.4 24.4 68.6 27"
    tips_L = "M 62.8 46.4 C 64.4 46.6 65.6 45.6 66.6 46.4 C 67.6 45.2 68.6 44.4 69.4 42.6"
    fill_hair = hair_L + " " + tips_L[tips_L.index('C'):] + " L 96 42.6 C 96.8 44.4 97.8 45.2 98.8 46.4 C 99.8 45.6 101 46.6 102.6 46.4 C 101.8 43.6 100.9 40 100.4 36 C 99.6 30.4 99.2 24.6 97.8 19.4 Z"
    out = BUST + NECK + [fillonly(fill_hair), p(hair_L, 1.41), p(mir(hair_L), 1.41), p(tips_L, 1.2), p(mir(tips_L), 1.2),
                         p("M 66.6 28 C 66 33 65.6 38 64.6 43", 1.1), p(mir("M 66.6 28 C 66 33 65.6 38 64.6 43"), 1.1)]
    out += face(True, True)
    out += [p(hair_L2, 1.2), p(mir(hair_L2), 1.2)]
    out += [fillonly(dome + " L 98 14 Z"), p(dome, 1.53), p("M 82.7 0.9 C 82.4 4 82.4 8 82.7 11.1", 1.1),
            p("M 76.4 1.8 C 74.8 4.6 74.2 8 74.4 11.6", 1.1), p(mir("M 76.4 1.8 C 74.8 4.6 74.2 8 74.4 11.6"), 1.1),
            fillonly(cuff), p(cuff, 1.53)]
    for i in range(12):
        x = 69.4 + i * 2.4
        out.append(p(f"M {x:.1f} {12.3 + abs(x-82.7)*0.035:.2f} L {x:.1f} {17.8 + abs(x-82.7)*0.04:.2f}", 0.9))
    return out

VARIANTS = [
    ("Teraz", "obecny rysunek", v_now()),
    ("A", "Kok na czubku, gładko zaczesane", v_A()),
    ("B", "Bob do żuchwy, grzywka na bok", v_B()),
    ("C", "Długie, rozpuszczone, przedziałek", v_C()),
    ("D", "Warkocz przez ramię", v_D()),
    ("E", "Wyraźna czapka, jak na zdjęciu", v_E()),
]

def svg(els, vb, w, h):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" width="{w}" height="{h}">' + "".join(els) + "</svg>"

cards = []
for key, label, els in VARIANTS:
    big = svg(els, "50 -10 65.4 78", 262, 312)
    small = svg(els, "0 -10 165.4 110", 165, 110)
    cards.append(f'''<div class="card"><div class="k">{key}</div><div class="l">{label}</div>
    <div class="big">{big}</div><div class="cap">zbliżenie ×4</div><div class="small">{small}</div><div class="cap">skala jak na stronie (1:1)</div></div>''')

html = f'''<!doctype html><html><head><meta charset="utf-8"><style>
body{{margin:0;background:#f4f2ee;font-family:DejaVu Sans,sans-serif;color:#1b1b1b}}
.wrap{{padding:28px 28px 20px}} h1{{font:600 20px DejaVu Sans;margin:0 0 4px}} .sub{{font-size:12px;color:#666;margin-bottom:18px}}
.row{{display:flex;gap:14px}} .card{{background:#fff;border-radius:10px;padding:14px 12px 12px;width:270px}}
.k{{font:700 22px DejaVu Serif}} .l{{font-size:12px;color:#444;margin:2px 0 8px;height:16px}}
.big svg,.small svg{{display:block;margin:0 auto}} .cap{{font-size:10px;color:#999;text-align:center;margin:2px 0 8px}}
.small{{border-top:1px solid #eee;padding-top:8px}}
</style></head><body><div class="wrap"><h1>Głowa Ewy - propozycje fryzury (grafika About)</h1>
<div class="sub">Makiety poza Framerem, nic nie zmienione w projekcie. Twarz, uszy i kurtka bez zmian - zmienia się tylko fryzura. W wariantach A-E zniknęła pozioma „opaska” nad czołem, przez którą głowa wyglądała jak w czapce.</div>
<div class="row">{"".join(cards)}</div></div></body></html>'''
open("/tmp/wlosy/sheet.html", "w").write(html)
# per-variant big files too
for key, label, els in VARIANTS:
    open(f"/tmp/wlosy/{key}.svg", "w").write(svg(els, "50 -10 65.4 78", 654, 780))
print("ok")
