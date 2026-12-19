import math, random
from engine import *

def fi(t, t0, d=0.4): return clamp((t - t0) / d)
def fo(t, t1, d=0.4): return 1 - clamp((t - t1) / d)
def vis(t, a, b, d=0.4): return fi(t, a, d) * fo(t, b, d)
def veil(c, a=0.4): rgba(c, BG, a); c.rectangle(0, 0, W, H); c.fill()
def E(ev, i): return ev[i] if i < len(ev) else 9999

VIO = (0.62, 0.45, 0.95); SKY = (0.45, 0.72, 1.0); CREAM = (0.93, 0.90, 0.80)

_ST = None
def stars(c, t, al=1.0, drift=0.0, seed=3):
    global _ST
    if _ST is None:
        r = random.Random(seed); _ST = [(r.random(), r.random(), r.random() * 1.8 + 0.6, r.random() * 6.28) for _ in range(150)]
    for (x, y, s, ph) in _ST:
        xx = ((x * W + drift) % W); a = (0.35 + 0.35 * math.sin(t * 1.7 + ph)) * al
        rgba(c, (1, 1, 1), a); c.new_sub_path(); c.arc(xx, y * 880, s, 0, 6.2832); c.fill()

def pill(c, text, x, y, size, col, t, t0, fill=DIM, anc="cc"):
    p = t - t0
    if p < 0: return
    s = sp(text, size, 800, col); w, h = s[1] + 54, s[2] + 26; al = clamp(p / 0.2); k = lerp(0.85, 1, eo(p / 0.3))
    c.save(); c.translate(x, y); c.scale(k, k)
    rgba(c, fill, 0.95 * al); rrect(c, -w / 2, -h / 2, w, h, 18); c.fill()
    rgba(c, col, al); c.set_line_width(3); rrect(c, -w / 2, -h / 2, w, h, 18); c.stroke()
    put(c, s, 0, 0, al); c.restore()

# ---------------------------------------------------------------- hook
def sc_hook(c, t, ev, sd, geo=None):
    stars(c, t, 0.7, t * 6)
    radar(c, 960, 470, 400, t + 3, 0.9, 0.12, TEAL)
    a = fo(t, E(ev, 1) - 0.1, 0.3)
    if a > 0:
        n = int(count(t, 0.0, 1.6, 0, 72))
        T(c, f"{n}", 960, 400, 330, 900, WHITE, a * fi(t, 0.0, 0.2))
        slam(c, "SEGUNDOS", 960, 640, 110, t, 0.5, 900, AMBER) if a >= 1 else T(c, "SEGUNDOS", 960, 640, 110, 900, AMBER, a)
    if E(ev, 1) - 0.1 < t < E(ev, 2) - 0.1:
        al = vis(t, E(ev, 1), E(ev, 2) - 0.1)
        veil(c, 0.45 * al)
        T(c, "OHIO · 1977", 960, 330, 120, 900, WHITE, al * fi(t, E(ev, 1) + 0.1, 0.2))
        T(c, "NUNCA SE REPITIÓ", 960, 520, 100, 900, TEAL, al * fi(t, E(ev, 1) + 1.6, 0.2))
    if t > E(ev, 2) - 0.1:
        veil(c, 0.5 * fi(t, E(ev, 2), 0.3))
        slam(c, "UNA PALABRA", 960, 330, 120, t, E(ev, 2) + 0.1, 900, WHITE)
        slam(c, "“Wow!”", 960, 560, 230, t, E(ev, 2) + 1.2, 900, RED)
        slam(c, "¿QUÉ CAPTÓ?", 960, 780, 100, t, E(ev, 2) + 3.4, 900, AMBER)

# ---------------------------------------------------------------- place
def scope(c, t, al=1.0, wave=True):
    gy = 760
    rgba(c, (0.16, 0.20, 0.17), al); c.rectangle(0, gy, W, 120); c.fill()
    rgba(c, (0.3, 0.4, 0.33), al); c.rectangle(0, gy, W, 4); c.fill()
    # reflector plano inclinado (izquierda)
    rgba(c, (0.78, 0.82, 0.88), al); c.move_to(360, gy); c.line_to(300, gy - 330); c.line_to(372, gy - 340); c.line_to(440, gy); c.close_path(); c.fill()
    rgba(c, (0.55, 0.6, 0.68), al); c.set_line_width(5); c.move_to(300, gy - 330); c.line_to(372, gy - 340); c.stroke()
    # reflector parabólico (derecha)
    c.save(); c.translate(1380, gy + 40); c.scale(470, 380); c.new_sub_path(); c.arc(0, 0, 1, math.pi * 1.1, math.pi * 1.9); c.restore()
    rgba(c, (0.78, 0.82, 0.88), al); c.set_line_width(26); c.stroke()
    # cuerno
    rgba(c, AMBER, al); c.rectangle(1360, gy - 250, 40, 60); c.fill()
    rgba(c, (0.6, 0.65, 0.7), al); c.set_line_width(5); c.move_to(1380, gy - 190); c.line_to(1380, gy - 20); c.stroke()
    if wave:
        for k in range(5):
            ph = ((t * 0.55) + k / 5) % 1.0
            rgba(c, TEAL, 0.55 * (1 - ph) * al); c.set_line_width(4)
            c.new_sub_path(); c.arc(330, 150, 80 + ph * 600, 0.15, 1.35); c.stroke()

def sc_place(c, t, ev, sd, geo=None):
    stars(c, t, 0.8, 0)
    scope(c, t)
    p = fi(t, 0.2, 0.3)
    T(c, "BIG EAR · UNIVERSIDAD ESTATAL DE OHIO", 960, 90, 54, 900, WHITE, p)
    pill(c, "15 AGO 1977", 960, 180, 72, AMBER, t, 0.5)
    if t > E(ev, 1) - 0.1:
        pill(c, "CONSTRUIDO EN 1963", 960, 300, 54, WHITE, t, E(ev, 1) + 0.1)
        pill(c, "TAMAÑO: 3 CAMPOS DE FÚTBOL", 960, 390, 54, TEAL, t, E(ev, 1) + 1.8)
    if t > E(ev, 2) - 0.1:
        pill(c, "BÚSQUEDA DE SEÑALES INTELIGENTES", 960, 500, 50, VIO, t, E(ev, 2) + 0.1)
    src(c, "National Geographic · History.com", t, 1.0, 842)

# ---------------------------------------------------------------- print
ROWS = None
def printout(c, t, hl, circ, wow):
    global ROWS
    if ROWS is None:
        r = random.Random(11); chars = "1112111121311"
        ROWS = ["  ".join(r.choice(chars) for _ in range(22)) for _ in range(9)]
    x0, y0, w, h = 260, 130, 1400, 650
    rgba(c, (0, 0, 0), 0.4); rrect(c, x0 + 12, y0 + 16, w, h, 12); c.fill()
    rgba(c, CREAM, 1); rrect(c, x0, y0, w, h, 12); c.fill()
    rgba(c, (0.78, 0.86, 0.78), 0.55)
    for i in range(0, 9, 2): c.rectangle(x0, y0 + 30 + i * 66, w, 66)
    c.fill()
    for i, rw in enumerate(ROWS):
        yy = y0 + 62 + i * 66
        if i == 4:
            T(c, "1  1  2  1  1", x0 + 60, yy, 46, 700, (0.2, 0.2, 0.25), 1, 1.0, "lc")
            T(c, "6   E   Q   U   J   5" if hl else "6   E   Q   U   J   5", x0 + 500, yy, 56, 900, (0.12, 0.12, 0.2), 1, 1.0, "lc")
            T(c, "1  1  1  1", x0 + 1100, yy, 46, 700, (0.2, 0.2, 0.25), 1, 1.0, "lc")
        else:
            T(c, rw, x0 + 60, yy, 46, 700, (0.24, 0.24, 0.3), 0.75, 1.0, "lc")
    if circ > 0:
        cx, cy = x0 + 700, y0 + 62 + 4 * 66; a0 = -2.2
        rgba(c, RED, 0.95); c.set_line_width(9); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.save(); c.translate(cx, cy); c.scale(310, 62); c.new_sub_path(); c.arc(0, 0, 1, a0, a0 + 6.6 * eo(circ)); c.restore(); c.stroke()
    if wow > 0:
        T(c, "Wow!", x0 + 1090, y0 + 62 + 2 * 66 - 10, 150, 900, RED, clamp(wow / 0.2), lerp(1.4, 1.0, eo(wow / 0.3)), "cc", -0.22)

def sc_print(c, t, ev, sd, geo=None):
    stars(c, t, 0.35, 0)
    veil(c, 0.35)
    k = lerp(0.9, 1.0, eo(t / 1.0))
    c.save(); c.translate(960, 455); c.scale(k, k); c.translate(-960, -455)
    printout(c, t, True, clamp((t - E(ev, 3)) / 0.9) if t > E(ev, 3) else 0, (t - E(ev, 3) - 0.9) if t > E(ev, 3) + 0.9 else 0)
    c.restore()
    stamp(c, "RECREACIÓN ILUSTRATIVA", GRAY, 1560, 835, t, 0.8, 22, 0.02)
    if E(ev, 1) - 0.1 < t < E(ev, 2) - 0.1:
        al = vis(t, E(ev, 1), E(ev, 2) - 0.1)
        pill(c, "1 = CASI NADA", 560, 810, 48, GRAY, t, E(ev, 1) + 0.4)
        pill(c, "LETRA = MUCHO MÁS", 1280, 810, 48, AMBER, t, E(ev, 1) + 3.0)
    if t > E(ev, 2):
        pill(c, "JERRY EHMAN · ASTRÓNOMO", 960, 70, 44, WHITE, t, E(ev, 2) + 0.2)

# ---------------------------------------------------------------- signal
def sc_signal(c, t, ev, sd, geo=None):
    stars(c, t, 0.3, 0)
    # gráfico de intensidad
    gx0, gx1, gy0, gy1 = 260, 1660, 700, 220
    def f(u): return math.exp(-((u - 0.5) / 0.17) ** 2) * 0.92 + 0.04 * math.sin(u * 60) * (1 - u) * 0.3
    if t < E(ev, 1):
        al = fo(t, E(ev, 1) - 0.1, 0.3)
        rgba(c, WHITE, 0.25 * al); c.set_line_width(2); c.move_to(gx0, gy0); c.line_to(gx1, gy0); c.move_to(gx0, gy0); c.line_to(gx0, gy1 - 40); c.stroke()
        T(c, "INTENSIDAD", gx0 - 10, gy1 - 70, 30, 700, GRAY, al, 1.0, "lc"); T(c, "TIEMPO (s)", gx1, gy0 + 40, 30, 700, GRAY, al, 1.0, "rc")
        for s in (0, 24, 48, 72): T(c, str(s), gx0 + (gx1 - gx0) * s / 72, gy0 + 38, 28, 700, GRAY, al)
        prog = clamp(t / max(0.5, E(ev, 1) - 0.4))
        rgba(c, TEAL, al); c.set_line_width(7); c.set_line_join(cairo.LINE_JOIN_ROUND)
        n = int(120 * prog); c.move_to(gx0, gy0 - (gy0 - gy1) * f(0))
        for i in range(1, n + 1):
            u = i / 120; c.line_to(gx0 + (gx1 - gx0) * u, gy0 - (gy0 - gy1) * f(u))
        c.stroke()
        if n > 0:
            u = n / 120; rgba(c, AMBER, al); c.new_sub_path(); c.arc(gx0 + (gx1 - gx0) * u, gy0 - (gy0 - gy1) * f(u), 13, 0, 6.2832); c.fill()
        T(c, f"{int(72 * prog)} s", 960, 130, 90, 900, WHITE, al * fi(t, 0.2))
    # frecuencia
    if E(ev, 1) - 0.1 < t < E(ev, 3) - 0.1:
        al = vis(t, E(ev, 1), E(ev, 3) - 0.1)
        veil(c, 0.55 * al)
        T(c, "1420 MHz", 960, 290, 200, 900, WHITE, al * fi(t, E(ev, 1) + 0.1, 0.2))
        T(c, "LÍNEA DEL HIDRÓGENO", 960, 440, 80, 900, TEAL, al * fi(t, E(ev, 1) + 1.2, 0.3))
        bx0, bx1, by = 360, 1560, 600
        rgba(c, DIM, al); rrect(c, bx0, by - 8, bx1 - bx0, 16, 8); c.fill()
        mx = lerp(bx0, bx1, 0.5)
        rgba(c, AMBER, al * fi(t, E(ev, 1) + 2.0, 0.3)); c.rectangle(mx - 5, by - 40, 10, 80); c.fill()
        T(c, "1400", bx0, by + 50, 32, 700, GRAY, al); T(c, "1440", bx1, by + 50, 32, 700, GRAY, al)
        pill(c, "EL ELEMENTO MÁS ABUNDANTE DEL UNIVERSO", 960, 730, 40, WHITE, t, E(ev, 1) + 4.5)
        if t > E(ev, 2) - 0.1: pill(c, "PROPUESTA EN 1959", 960, 800, 44, AMBER, t, E(ev, 2) + 0.1)
    # 30x
    if E(ev, 3) - 0.1 < t < E(ev, 4) - 0.1:
        al = vis(t, E(ev, 3), E(ev, 4) - 0.1)
        veil(c, 0.55 * al)
        T(c, "RUIDO DE FONDO", 560, 700, 40, 700, GRAY, al)
        rgba(c, GRAY, al); c.rectangle(500, 640, 120, 30); c.fill()
        h = 560 * eo((t - E(ev, 3) - 0.3) / 1.2); rgba(c, AMBER, al); c.rectangle(1240, 670 - h, 120, h + 0); c.fill()
        T(c, "SEÑAL", 1300, 700, 40, 700, AMBER, al)
        T(c, f"×{int(count(t, E(ev, 3) + 0.3, 1.2, 1, 30))}", 960, 330, 260, 900, WHITE, al)
    if t > E(ev, 4) - 0.1:
        al = fi(t, E(ev, 4), 0.3); veil(c, 0.5 * al)
        on = 31
        for i in range(50):
            gx, gy = 330 + (i % 10) * 140, 250 + (i // 10) * 110
            lit = (i == on)
            rgba(c, AMBER if lit else DIM, al); rrect(c, gx, gy, 110, 80, 14); c.fill()
            if lit:
                rgba(c, AMBER, al * 0.35); c.set_line_width(14); rrect(c, gx - 6, gy - 6, 122, 92, 18); c.stroke()
        T(c, "1 DE 50 CANALES", 960, 120, 80, 900, WHITE, al)

# ---------------------------------------------------------------- sky
SAG = [(0.0, 0.0), (0.18, -0.12), (0.34, -0.02), (0.30, 0.20), (0.10, 0.22), (0.5, -0.30), (0.62, -0.10), (0.52, 0.12)]
def sc_sky(c, t, ev, sd, geo=None):
    drift = t * 28
    stars(c, t, 1.0, drift)
    # haz del telescopio (banda vertical fija)
    bx = 960
    rgba(c, TEAL, 0.10); c.rectangle(bx - 90, 0, 180, 880); c.fill()
    rgba(c, TEAL, 0.55); c.set_line_width(3); c.move_to(bx - 90, 0); c.line_to(bx - 90, 880); c.move_to(bx + 90, 0); c.line_to(bx + 90, 880); c.stroke()
    T(c, "HAZ DEL TELESCOPIO (FIJO)", bx, 60, 36, 800, TEAL, 0.9)
    # constelación esquema que se desplaza
    off = ((t * 28) % 2600) - 700
    cx, cy = off, 470
    pts = [(cx + x * 900, cy + y * 900) for x, y in SAG]
    edges = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0), (2, 6), (6, 7), (7, 3), (5, 6)]
    al = fi(t, 0.2)
    rgba(c, WHITE, 0.4 * al); c.set_line_width(2)
    for a, b in edges: c.move_to(*pts[a]); c.line_to(*pts[b])
    c.stroke()
    for (x, y) in pts:
        rgba(c, AMBER, al); c.new_sub_path(); c.arc(x, y, 9, 0, 6.2832); c.fill()
    T(c, "SAGITARIO (ESQUEMA)", cx + 300, cy + 330, 36, 800, AMBER, al * clamp(1 - abs(cx + 300 - 960) / 1100))
    if t > E(ev, 1):
        tt = (t - E(ev, 1)); sec = int(clamp(tt / max(1, E(ev, 2) - E(ev, 1) - 0.5)) * 72)
        pill(c, f"{sec} s EN EL HAZ", 960, 760, 60, WHITE, t, E(ev, 1) + 0.2)
    if t > E(ev, 2):
        stamp(c, "NO REVELA SU ORIGEN", AMBER, 960, 600, t, E(ev, 2) + 0.2, 44, -0.03)

# ---------------------------------------------------------------- search
def sc_search(c, t, ev, sd, geo=None):
    stars(c, t, 0.3, 0)
    x0, x1, y = 200, 1720, 470
    rgba(c, WHITE, 0.35); c.set_line_width(6); c.move_to(x0, y); c.line_to(x1, y); c.stroke()
    for yr in (1977, 1990, 2000, 2010, 2020, 2026):
        x = lerp(x0, x1, (yr - 1977) / 49); rgba(c, WHITE, 0.5); c.rectangle(x - 2, y - 18, 4, 36); c.fill()
        T(c, str(yr), x, y + 56, 34, 700, GRAY, 0.9)
    pill(c, "1977 · LA SEÑAL", 330, y - 90, 40, AMBER, t, 0.3, DIM, "cc")
    if t > E(ev, 0):
        for k in range(8):
            xx = lerp(x0 + 60, x1 - 160, k / 8); a = fi(t, E(ev, 0) + 0.15 * k, 0.2)
            rgba(c, TEAL, 0.7 * a); c.new_sub_path(); c.arc(xx, y - 8, 10, 0, 6.2832); c.fill()
            T(c, "∅", xx, y - 60, 40, 800, RED, a * 0.9)
    if E(ev, 1) < t < E(ev, 3):
        slam(c, "NADA PARECIDO", 960, 250, 110, t, E(ev, 1) + 0.1, 900, WHITE)
    if t > E(ev, 2):
        n = int(count(t, E(ev, 2), 1.5, 0, 49))
        T(c, f"{n} AÑOS", 960, 690, 150, 900, WHITE, fi(t, E(ev, 2), 0.2))
        slam(c, "0 REPETICIONES", 960, 800, 70, t, E(ev, 2) + 1.6, 900, RED)
    if t > E(ev, 3):
        veil(c, 0.5 * fi(t, E(ev, 3), 0.3))
        x = lerp(x0, x1, (1998 - 1977) / 49)
        rgba(c, RED, 1); c.new_sub_path(); c.arc(x, y, 18, 0, 6.2832); c.fill()
        slam(c, "1998", 960, 300, 200, t, E(ev, 3) + 0.1, 900, WHITE)
        stamp(c, "BIG EAR DESMANTELADO", RED, 960, 520, t, E(ev, 3) + 0.8, 56, -0.03)

# ---------------------------------------------------------------- comet
def sc_comet(c, t, ev, sd, geo=None):
    stars(c, t, 0.8, t * 10)
    u = (t * 0.09) % 1.4 - 0.2
    hx, hy = lerp(-100, 2000, u), lerp(700, 220, u)
    for i in range(40):
        k = i / 40; rgba(c, SKY, 0.45 * (1 - k) ** 1.5); c.new_sub_path(); c.arc(hx - k * 330, hy + k * 130 + math.sin(i + t * 3) * 6, 28 * (1 - k) + 3, 0, 6.2832); c.fill()
    rgba(c, WHITE, 1); c.new_sub_path(); c.arc(hx, hy, 18, 0, 6.2832); c.fill()
    if E(ev, 1) - 0.1 < t < E(ev, 2) - 0.1: pill(c, "2017 · ANTONIO PARIS Y SU EQUIPO", 960, 90, 46, WHITE, t, E(ev, 1) + 0.1)
    if t < E(ev, 1) - 0.1:
        slam(c, "LA HIPÓTESIS DEL COMETA", 960, 130, 84, t, 0.2, 900, WHITE)
    if E(ev, 1) < t < E(ev, 2) - 0.1:
        pill(c, "266P/CHRISTENSEN · 1420 MHz", 960, 190, 56, AMBER, t, E(ev, 1) + 1.5)
        pill(c, "ORIGEN: SISTEMA SOLAR", 960, 290, 48, TEAL, t, E(ev, 1) + 3.5)
    if t > E(ev, 2):
        veil(c, 0.5 * fi(t, E(ev, 2), 0.3))
        T(c, "CRÍTICAS DE OTROS ASTRÓNOMOS", 960, 150, 66, 900, WHITE, fi(t, E(ev, 2) + 0.1))
        pill(c, "POCOS DATOS TÉCNICOS", 960, 300, 56, AMBER, t, E(ev, 2) + 1.0)
        pill(c, "¿Y POR QUÉ NO VOLVIÓ A VERSE?", 960, 420, 56, RED, t, E(ev, 2) + 3.2)
    if t > E(ev, 3):
        veil(c, 0.4 * fi(t, E(ev, 3), 0.3))
        stamp(c, "NO CONFIRMADA", AMBER, 960, 600, t, E(ev, 3) + 0.2, 90, -0.04)
    src(c, "Universe Today (2017)", t, 1.0, 842)

# ---------------------------------------------------------------- interf
def icon_sat(c, x, y, s, col, al):
    rgba(c, col, al); rrect(c, x - 22 * s, y - 22 * s, 44 * s, 44 * s, 6 * s); c.fill()
    for sg in (-1, 1): c.rectangle(x + sg * 30 * s - (0 if sg > 0 else 50 * s) + (0 if sg > 0 else 0), y - 12 * s, 50 * s, 24 * s)
    c.fill()
def icon_tower(c, x, y, s, col, al):
    rgba(c, col, al); c.set_line_width(7 * s); c.move_to(x, y - 60 * s); c.line_to(x - 36 * s, y + 56 * s); c.move_to(x, y - 60 * s); c.line_to(x + 36 * s, y + 56 * s); c.move_to(x - 22 * s, y + 10 * s); c.line_to(x + 22 * s, y + 10 * s); c.stroke()
    for k in (1, 2):
        c.new_sub_path(); c.arc(x, y - 60 * s, 26 * k * s, -2.4, -0.74); c.stroke()
def icon_glitch(c, x, y, s, col, al):
    rgba(c, col, al)
    for i, (dx, w) in enumerate([(-40, 80), (-10, 60), (-50, 90), (0, 50), (-30, 70)]): c.rectangle(x + dx * s, y - 50 * s + i * 22 * s, w * s, 12 * s)
    c.fill()

def sc_interf(c, t, ev, sd, geo=None):
    stars(c, t, 0.4, 0); veil(c, 0.35)
    slam(c, "OTRAS EXPLICACIONES", 960, 110, 84, t, 0.2, 900, WHITE)
    items = [("SATÉLITE", icon_sat, 380), ("FUENTE EN LA TIERRA", icon_tower, 960), ("FALLO DEL INSTRUMENTO", icon_glitch, 1540)]
    for i, (lab, ic, x) in enumerate(items):
        t0 = 0.8 + i * 1.6; a = fi(t, t0, 0.4)
        if a <= 0: continue
        card(c, x - 270, 230, 540, 470, AMBER, a)
        ic(c, x, 400, 1.8, WHITE, a)
        T(c, lab, x, 600, 30, 900, WHITE, a)
        if t > E(ev, 1) + 0.6 + i * 0.5: stamp(c, "NO CONFIRMADO", AMBER, x, 690, t, E(ev, 1) + 0.6 + i * 0.5, 30, -0.04)
    if t > E(ev, 2): pill(c, "NADIE PUEDE REPETIR LA OBSERVACIÓN", 960, 800, 50, RED, t, E(ev, 2) + 0.3)

# ---------------------------------------------------------------- magnetar
def sc_magnetar(c, t, ev, sd, geo=None):
    stars(c, t, 0.5, 0)
    r = random.Random(5)
    for i in range(26):
        x, y = 1050 + r.uniform(-380, 380), 520 + r.uniform(-230, 230); rad = r.uniform(40, 110)
        g = cairo.RadialGradient(x, y, 2, x, y, rad); g.add_color_stop_rgba(0, 0.4, 0.7, 1.0, 0.16); g.add_color_stop_rgba(1, 0.4, 0.7, 1.0, 0)
        c.set_source(g); c.arc(x, y, rad, 0, 6.2832); c.fill()
    mx, my = 420, 520
    for k in range(4):
        ph = (t * 0.5 + k / 4) % 1.0; rgba(c, VIO, 0.6 * (1 - ph)); c.set_line_width(5); c.new_sub_path(); c.arc(mx, my, 30 + ph * 700, 0, 6.2832); c.stroke()
    rgba(c, (0.95, 0.9, 1.0), 1); c.new_sub_path(); c.arc(mx, my, 24, 0, 6.2832); c.fill()
    T(c, "MAGNETAR", mx, my + 70, 36, 800, VIO, 0.95); T(c, "NUBE DE HIDRÓGENO", 1100, 720, 36, 800, SKY, 0.9)
    T(c, "ESQUEMA ILUSTRATIVO", 960, 842, 24, 500, (0.45, 0.5, 0.56))
    slam(c, "LA PROPUESTA DE 2024", 960, 90, 70, t, 0.2, 900, WHITE)
    if t > E(ev, 0) + 5.5: pill(c, "PROYECTO WOW · ARECIBO · ABEL MÉNDEZ", 960, 180, 38, AMBER, t, E(ev, 0) + 5.5)
    if t > E(ev, 1):
        veil(c, 0.55 * fi(t, E(ev, 1), 0.3))
        T(c, f"{count(t, E(ev, 1) + 0.5, 1.5, 1, 4):.1f}×".replace(".0", ".0"), 960, 330, 260, 900, WHITE, fi(t, E(ev, 1) + 0.2, 0.2))
        T(c, "MÁS FUERTE DE LO QUE SE CREÍA", 960, 520, 64, 900, TEAL, fi(t, E(ev, 1) + 1.5, 0.3))
        T(c, "según National Geographic", 960, 600, 34, 600, GRAY, fi(t, E(ev, 1) + 2.0, 0.3))
    if t > E(ev, 2):
        veil(c, 0.35 * fi(t, E(ev, 2), 0.3))
        stamp(c, "BUENA, PERO NO PROBADA", AMBER, 960, 720, t, E(ev, 2) + 0.4, 62, -0.03)

# ---------------------------------------------------------------- facts
def sc_facts(c, t, ev, sd, geo=None):
    stars(c, t, 0.25, 0); veil(c, 0.3)
    cols = [("DOCUMENTADO", TEAL, ["15 de agosto de 1977", "72 segundos", "1420 MHz", "Nunca se repitió"], 1, icon_check),
            ("HIPÓTESIS", AMBER, ["Cometas", "Interferencias", "Nube de hidrógeno", "Ninguna confirmada"], 2, icon_bang),
            ("ESPECULACIÓN", RED, ["¿Mensaje de otra", "civilización?", "Sin pruebas a favor", "ni descarte total"], 3, icon_quote)]
    for i, (ti, col, items, idx, ic) in enumerate(cols):
        x = 340 + i * 620; a = fi(t, E(ev, idx), 0.4)
        if a <= 0: continue
        card(c, x - 280, 130, 560, 640, col, a)
        ic(c, x, 230, 1.5, col, a)
        T(c, ti, x, 340, 52, 900, col, a)
        for k, it in enumerate(items): T(c, it, x, 440 + k * 70, 40, 700, WHITE, a * fi(t, E(ev, idx) + 0.5 + k * 0.7, 0.3))
    if t < E(ev, 1): slam(c, "SEPAREMOS LAS COSAS", 960, 400, 110, t, 0.1, 900, WHITE)

# ---------------------------------------------------------------- outro
def sc_outro(c, t, ev, sd, geo=None):
    stars(c, t, 0.6, t * 5)
    radar(c, 960, 430, 330, t + 5, 0.8, 0.12, TEAL)
    T(c, "BAJO RADAR", 960, 430, 100, 900, WHITE, fi(t, 0.2))
    if t > E(ev, 1): pill(c, "SUSCRÍBETE · MAÑANA 20:00", 960, 760, 60, AMBER, t, E(ev, 1) + 0.3)

SCENES = dict(hook=sc_hook, place=sc_place, print=sc_print, signal=sc_signal, sky=sc_sky, search=sc_search, comet=sc_comet,
              interf=sc_interf, magnetar=sc_magnetar, facts=sc_facts, outro=sc_outro)

def sfx_for(sid, ev, sd):
    out = [(0.0, "hit")]
    for i in range(1, len(ev)): out.append((ev[i] - 0.05, "ping" if i % 2 else "whoosh"))
    if sid in ("hook", "search", "comet", "magnetar"): out.append((ev[-1] + 0.1, "stamp"))
    if sid == "print": out.append((ev[3] + 0.9, "stamp"))
    return out
