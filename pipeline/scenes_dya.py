import math, random
from engine import *

def fi(t, t0, d=0.4): return clamp((t - t0) / d)
def fo(t, t1, d=0.4): return 1 - clamp((t - t1) / d)
def vis(t, a, b, d=0.4): return fi(t, a, d) * fo(t, b, d)
def veil(c, a=0.4): rgba(c, BG, a); c.rectangle(0, 0, W, H); c.fill()
def E(ev, i): return ev[i] if i < len(ev) else 9999

ICE = (0.62, 0.82, 1.0); SNOW = (0.90, 0.94, 1.0); NIGHT = (0.03, 0.05, 0.10); ORANGE = (1.0, 0.55, 0.15)

# ------------------------------------------------------------ utilidades visuales
_SN = None
def snow(c, t, al=1.0, wind=40, n=170, ymax=1080):
    global _SN
    if _SN is None:
        r = random.Random(7); _SN = [(r.random(), r.random(), r.uniform(1.2, 4.0), r.uniform(30, 110)) for _ in range(260)]
    for (x, y, s, v) in _SN[:n]:
        xx = (x * W + t * wind * (s / 3) + math.sin(t + y * 9) * 12) % W
        yy = (y * ymax + t * v) % ymax
        rgba(c, SNOW, 0.55 * al * min(1, s / 2.5)); c.new_sub_path(); c.arc(xx, yy, s, 0, 6.2832); c.fill()

def sky(c, al=1.0):
    g = cairo.LinearGradient(0, 0, 0, 900); g.add_color_stop_rgba(0, 0.02, 0.04, 0.10, al); g.add_color_stop_rgba(1, 0.10, 0.15, 0.26, al)
    c.set_source(g); c.rectangle(0, 0, W, 900); c.fill()

def ridge(c, y0, amp, col, seed, al=1.0, off=0.0):
    r = random.Random(seed); pts = [(x, y0 - amp * (0.5 + 0.5 * math.sin(x / 260.0 + seed) * 0.8 + r.random() * 0.3)) for x in range(-40, W + 80, 80)]
    rgba(c, col, al); c.move_to(-40, 900)
    for (x, y) in pts: c.line_to(x + off, y)
    c.line_to(W + 80, 900); c.close_path(); c.fill()

def slope_pts(): return (0, 520), (W, 860)

def tent(c, x, y, s=1.0, al=1.0, col=(0.93, 0.55, 0.15), cut=0.0, bury=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    rgba(c, (0, 0, 0), 0.35 * al); c.move_to(-170, 0); c.line_to(210, 0); c.line_to(170, 14); c.line_to(-150, 14); c.fill()
    rgba(c, col, al); c.move_to(-160, 0); c.line_to(0, -150); c.line_to(160, 0); c.close_path(); c.fill()
    rgba(c, (0.55, 0.3, 0.08), al); c.move_to(0, -150); c.line_to(160, 0); c.line_to(40, 0); c.close_path(); c.fill()
    rgba(c, (0.1, 0.06, 0.03), al); c.set_line_width(4); c.move_to(-160, 0); c.line_to(0, -150); c.line_to(160, 0); c.close_path(); c.stroke()
    if cut > 0:
        rgba(c, (0.02, 0.02, 0.04), al); c.set_line_width(14); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.move_to(-90, -60); c.line_to(-90 + 150 * cut, -60 - 55 * cut + 40 * cut); c.stroke()
        rgba(c, RED, al * 0.9); c.set_line_width(5); c.move_to(-90, -60); c.line_to(-90 + 150 * cut, -20 * cut - 60 + 40 * cut); c.stroke()
    if bury > 0:
        rgba(c, SNOW, al); c.move_to(-200, 20); c.line_to(-200, -60 * bury); c.curve_to(-90, -110 * bury, 90, -80 * bury, 200, -50 * bury); c.line_to(200, 20); c.close_path(); c.fill()
    c.restore()

def person(c, x, y, s, col, al=1.0):
    rgba(c, col, al); c.new_sub_path(); c.arc(x, y - 34 * s, 12 * s, 0, 6.2832); c.fill()
    rrect(c, x - 13 * s, y - 20 * s, 26 * s, 42 * s, 9 * s); c.fill()

def pill(c, text, x, y, size, col, t, t0, fill=DIM, anc="cc"):
    p = t - t0
    if p < 0: return
    s = sp(text, size, 800, col); w, h = s[1] + 54, s[2] + 26; al = clamp(p / 0.2); k = lerp(0.85, 1, eo(p / 0.3))
    c.save(); c.translate(x, y); c.scale(k, k)
    rgba(c, fill, 0.95 * al); rrect(c, -w / 2, -h / 2, w, h, 18); c.fill()
    rgba(c, col, al); c.set_line_width(3); rrect(c, -w / 2, -h / 2, w, h, 18); c.stroke()
    put(c, s, 0, 0, al); c.restore()

def base(c, t, al=1.0, snw=True, wind=40):
    sky(c, al)
    ridge(c, 760, 260, (0.07, 0.10, 0.17), 3, al, -t * 2)
    if snw: snow(c, t, al, wind)

def ground(c, ang_y0=640, ang_y1=860, col=(0.82, 0.88, 0.97)):
    rgba(c, col, 1); c.move_to(0, ang_y0); c.line_to(W, ang_y1); c.line_to(W, 900); c.line_to(0, 900); c.close_path(); c.fill()
    rgba(c, (0.6, 0.7, 0.85), 1); c.set_line_width(4); c.move_to(0, ang_y0); c.line_to(W, ang_y1); c.stroke()
def gy(x, y0=640, y1=860): return y0 + (y1 - y0) * x / W

# ------------------------------------------------------------ hook
def sc_hook(c, t, ev, sd, geo=None):
    base(c, t, wind=160)
    ground(c, 700, 830)
    tx = 1250; tent(c, tx, gy(tx, 700, 830), 1.4, 1.0, cut=fi(t, E(ev, 0) + 1.4, 0.5))
    n = int(count(t, 0.0, 1.2, 0, 9)); a = fo(t, E(ev, 1) - 0.1, 0.3)
    if a > 0:
        T(c, f"{n}", 560, 330, 420, 900, WHITE, a)
        slam(c, "EXCURSIONISTAS", 560, 560, 70, t, 0.9, 900, ICE) if a >= 1 else None
        if t > E(ev, 0) + 1.2: T(c, "-25 °C", 560, 710, 130, 900, ICE, fi(t, E(ev, 0) + 2.0, 0.2) * a)
    if E(ev, 1) - 0.1 < t < E(ev, 2) - 0.1:
        al = vis(t, E(ev, 1), E(ev, 2) - 0.1)
        for i in range(9):
            u = ((t - E(ev, 1)) * 0.22 + i * 0.0)
            px = 1180 - 60 * (u * 6) ; py = gy(px, 700, 830) + 6
            x = 1100 - (t - E(ev, 1)) * 150 + (i - 4) * 0
            for k in range(14):
                fx = 1100 - k * 40 - 0; fy = gy(fx, 700, 830) + 6 + (i - 4) * 8
                rgba(c, (0.35, 0.45, 0.6), 0.8 * al * fi(t, E(ev, 1) + k * 0.09, 0.2)); c.new_sub_path(); c.arc(fx, fy, 5, 0, 6.2832); c.fill()
        veil(c, 0.35 * al)
        slam(c, "HUYERON DE NOCHE", 960, 240, 110, t, E(ev, 1) + 0.2, 900, WHITE)
        slam(c, "SIN ZAPATOS", 960, 380, 80, t, E(ev, 1) + 1.8, 900, AMBER)
    if t > E(ev, 2) - 0.1:
        veil(c, 0.5 * fi(t, E(ev, 2), 0.3))
        T(c, f"{int(count(t, E(ev, 2), 1.4, 1959, 2026))}", 960, 300, 250, 900, WHITE, fi(t, E(ev, 2), 0.2))
        slam(c, "67 AÑOS DE DEBATE", 960, 500, 90, t, E(ev, 2) + 1.4, 900, ICE)
    if t > E(ev, 3):
        for i, (lab, col) in enumerate([("DOCUMENTADO", TEAL), ("HIPÓTESIS", AMBER), ("ESPECULACIÓN", RED)]):
            pill(c, lab, 960, 650 + i * 100, 56, col, t, E(ev, 3) + 0.3 + i * 1.4)

# ------------------------------------------------------------ group
PPL = [("DIÁTLOV", 23, "ID"), ("KOLMOGÓROVA", 22, "ZK"), ("DUBININA", 20, "LD"), ("ZOLOTARIOV", 38, "SZ"), ("KRIVONISHENKO", 23, "YK"),
       ("DOROSHENKO", 21, "YD"), ("SLOBODIN", 23, "RS"), ("THIBEAUX-B.", 23, "NT"), ("KOLEVATOV", 24, "AK"), ("YUDIN", 21, "YY")]
def avatar(c, x, y, r, ini, col, al, name=None, age=None):
    rgba(c, DIM, al); c.new_sub_path(); c.arc(x, y, r, 0, 6.2832); c.fill()
    rgba(c, col, al); c.set_line_width(6); c.new_sub_path(); c.arc(x, y, r, 0, 6.2832); c.stroke()
    T(c, ini, x, y, r * 0.8, 900, WHITE, al)
    if name: T(c, name, x, y + r + 30, 26, 800, WHITE, al)
    if age: T(c, f"{age} años", x, y + r + 60, 24, 600, GRAY, al)

def sc_group(c, t, ev, sd, geo=None):
    base(c, t, snw=False); veil(c, 0.35)
    T(c, "ENERO DE 1959 · UNIÓN SOVIÉTICA", 960, 70, 52, 900, WHITE, fi(t, 0.2))
    if t > E(ev, 1): pill(c, "INSTITUTO POLITÉCNICO DE LOS URALES · SVERDLOVSK", 960, 150, 38, ICE, t, E(ev, 1) + 0.2)
    if t > E(ev, 3) - 0.2:
        for i, (nm, ag, ini) in enumerate(PPL):
            x = 280 + (i % 5) * 340; y = 330 + (i // 5) * 270
            a = fi(t, E(ev, 3) + 0.15 * i, 0.3)
            col = AMBER if i == 0 and t > E(ev, 2) else (TEAL if i in (1, 2) and t > E(ev, 3) + 1.8 else ICE)
            if i == 3 and t > E(ev, 4): col = AMBER
            if i == 9 and t > 0: col = GRAY
            avatar(c, x, y, 70, ini, col, a, nm, ag)
    elif t > E(ev, 2) - 0.1:
        avatar(c, 960, 460, 130, "ID", AMBER, fi(t, E(ev, 2), 0.3)); T(c, "IGOR DIÁTLOV · 23 AÑOS · ESTUDIANTE DE INGENIERÍA", 960, 680, 40, 800, WHITE, fi(t, E(ev, 2) + 0.3))
    if t > E(ev, 4) + 0.4: pill(c, "ZOLOTARIOV: INSTRUCTOR Y VETERANO DE LA 2ª GUERRA MUNDIAL", 960, 810, 34, AMBER, t, E(ev, 4) + 0.4)
    if t > E(ev, 5): stamp(c, "EXCURSIONISTAS CON EXPERIENCIA", TEAL, 960, 230, t, E(ev, 5) + 0.2, 40, -0.02)

# ------------------------------------------------------------ route
def sc_route(c, t, ev, sd, geo=None):
    base(c, t, snw=False); veil(c, 0.3)
    pts = [(300, 760), (520, 620), (760, 560), (980, 430), (1200, 380), (1430, 270), (1620, 230)]
    prog = clamp(t / max(2, E(ev, 5) - 0.5))
    rgba(c, (0.25, 0.32, 0.45), 0.9); c.set_line_width(8); c.set_dash([18, 14])
    c.move_to(*pts[0])
    for p in pts[1:]: c.line_to(*p)
    c.stroke(); c.set_dash([])
    n = prog * (len(pts) - 1); i = int(min(n, len(pts) - 2)); f = n - i
    px = lerp(pts[i][0], pts[i + 1][0], f); py = lerp(pts[i][1], pts[i + 1][1], f)
    rgba(c, AMBER, 1); c.set_line_width(10); c.move_to(*pts[0])
    for k in range(1, i + 1): c.line_to(*pts[k])
    c.line_to(px, py); c.stroke()
    c.new_sub_path(); c.arc(px, py, 16, 0, 6.2832); c.fill()
    for p in pts: rgba(c, WHITE, 0.7); c.new_sub_path(); c.arc(p[0], p[1], 7, 0, 6.2832); c.fill()
    pill(c, "SVERDLOVSK · 23 ENE", 300, 830, 40, WHITE, t, E(ev, 0) + 0.1)
    if t > E(ev, 1): pill(c, "≈ 200 MILLAS · 320 KM", 960, 100, 56, TEAL, t, E(ev, 1) + 0.2)
    if t > E(ev, 2) + 0.5:
        pill(c, "28 ENE · YUDIN VUELVE ATRÁS", 640, 460, 40, AMBER, t, E(ev, 2) + 0.5)
    if t > E(ev, 3): stamp(c, "ÚNICO SUPERVIVIENTE", RED, 760, 250, t, E(ev, 3) + 0.4, 44, -0.04)
    if t > E(ev, 4):
        pill(c, "DIARIOS Y CÁMARAS", 1500, 460, 40, ICE, t, E(ev, 4) + 0.3)
        pill(c, "RUTA RECONSTRUIDA HASTA EL DÍA ANTES", 1400, 560, 34, WHITE, t, E(ev, 4) + 2.6)
    if t > E(ev, 5):
        T(c, "10", 1620, 780, 170, 900, GRAY, fo(t, E(ev, 5) + 0.6, 0.3))
        T(c, "9", 1620, 780, 170, 900, WHITE, fi(t, E(ev, 5) + 0.6, 0.3))
        T(c, "7 HOMBRES · 2 MUJERES", 1620, 640, 30, 800, WHITE, fi(t, E(ev, 5) + 0.8, 0.3))

# ------------------------------------------------------------ camp
def sc_camp(c, t, ev, sd, geo=None):
    dk = fi(t, E(ev, 4) - 0.2, 1.5)
    base(c, t, wind=80); ground(c, 560, 840)
    if t > E(ev, 2) - 0.2:
        x = 1150; tent(c, x, gy(x, 560, 840) + 6, 1.35, fi(t, E(ev, 2), 0.5))
    T(c, "1 FEB 1959", 960, 80, 80, 900, WHITE, fi(t, 0.2))
    T(c, "LADERA ESTE · KHOLAT SYAKHL", 960, 160, 44, 800, ICE, fi(t, 0.5))
    if t > E(ev, 1): pill(c, "EN MANSI, SEGÚN NATIONAL GEOGRAPHIC: «MONTAÑA MUERTA»", 960, 260, 34, AMBER, t, E(ev, 1) + 0.3)
    if t > E(ev, 3): pill(c, "FOTOS: ¿MAL MONTADA? · DISCUTIDO", 960, 350, 38, GRAY, t, E(ev, 3) + 1.5)
    if dk > 0: veil(c, 0.55 * dk)
    if t > E(ev, 4): slam(c, "LA ÚLTIMA NOCHE", 960, 500, 120, t, E(ev, 4) + 0.2, 900, WHITE)
    src(c, "National Geographic · Wikipedia", t, 1.0, 842)

# ------------------------------------------------------------ search
def sc_search(c, t, ev, sd, geo=None):
    base(c, t, wind=100); veil(c, 0.25)
    x0, x1, y = 200, 1720, 330
    rgba(c, WHITE, 0.4); c.set_line_width(6); c.move_to(x0, y); c.line_to(x1, y); c.stroke()
    marks = [(0, "1 FEB", "ÚLTIMA NOCHE", ICE, 0), (0.33, "~12 FEB", "SIN AVISO AL CLUB", AMBER, 0), (0.66, "20 FEB", "SALE LA BÚSQUEDA", TEAL, 1), (1.0, "26 FEB", "HALLAN LA TIENDA", RED, 2)]
    for u, d, lab, col, idx in marks:
        if d == "~12 FEB":
            if t < E(ev, 0): continue
            idx = 0
        if t < E(ev, idx) - 0.1: continue
        x = lerp(x0, x1, u); rgba(c, col, 1); c.new_sub_path(); c.arc(x, y, 16, 0, 6.2832); c.fill()
        T(c, d, x, y - 56, 46, 900, col, 1); T(c, lab, x, y + 56, 28, 700, WHITE, 1)
    if t > E(ev, 3) - 0.1:
        veil(c, 0.3 * fi(t, E(ev, 3), 0.4))
        ground(c, 560, 840)
        tent(c, 960, gy(960, 560, 840) + 8, 1.6, fi(t, E(ev, 3), 0.4), bury=0.85)
        stamp(c, "BAJO LA NIEVE · ABANDONADA", AMBER, 960, 500, t, E(ev, 3) + 0.8, 44, -0.03)
    src(c, "History.com · Wikipedia", t, 1.0, 842)

# ------------------------------------------------------------ tent
def sc_tent(c, t, ev, sd, geo=None):
    base(c, t, wind=30); veil(c, 0.35)
    tent(c, 960, 700, 2.6, 1.0, cut=fi(t, E(ev, 1), 0.7))
    T(c, "LA TIENDA", 960, 80, 80, 900, WHITE, fi(t, 0.2))
    if t > E(ev, 1) + 0.6: stamp(c, "CORTADA DESDE DENTRO", RED, 520, 320, t, E(ev, 1) + 0.6, 46, -0.05)
    if t > E(ev, 2):
        for i, lab in enumerate(["BOTAS", "ROPA DE ABRIGO", "EQUIPO ORDENADO"]):
            pill(c, lab, 1500, 200 + i * 90, 40, TEAL, t, E(ev, 2) + 0.3 + i * 1.2)
    if t > E(ev, 3): pill(c, "COMIDA CORTADA EN UN PLATO", 1450, 500, 40, AMBER, t, E(ev, 3) + 0.3)
    if t > E(ev, 4): pill(c, "SALIERON SIN EL CALZADO ADECUADO", 960, 790, 42, WHITE, t, E(ev, 4) + 0.3)
    if t > E(ev, 5): slam(c, "FUERA: HUELLAS", 960, 200, 90, t, E(ev, 5) + 0.1, 900, ICE)
    src(c, "History.com", t, 1.0, 842)

# ------------------------------------------------------------ tracks
def sc_tracks(c, t, ev, sd, geo=None):
    rgba(c, (0.82, 0.88, 0.97), 1); c.rectangle(0, 0, W, H); c.fill()
    rgba(c, (0.07, 0.1, 0.16), 0.55); c.rectangle(0, 0, W, H); c.fill()
    # bosque (abajo derecha)
    r = random.Random(4)
    for i in range(90):
        x, y = 1180 + r.random() * 640, 520 + r.random() * 300
        a = fi(t, 0.3 + i * 0.01, 0.4)
        rgba(c, (0.05, 0.18, 0.12), a * 0.95); c.move_to(x, y - 30); c.line_to(x - 14, y + 8); c.line_to(x + 14, y + 8); c.fill()
    T(c, "BOSQUE · A 1,5 KM", 1500, 460, 40, 800, TEAL, fi(t, 0.4))
    tent(c, 300, 320, 0.9, 1.0)
    T(c, "TIENDA", 300, 140, 40, 800, WHITE, 1)
    sx, sy, ex, ey = 300, 340, 1300, 600
    if t > E(ev, 0):
        p = clamp((t - E(ev, 0)) / 3.0)
        for k in range(9):
            for j in range(int(p * 28)):
                u = j / 28; xx = lerp(sx, ex, u) + math.sin(u * 5 + k) * 10; yy = lerp(sy, ey, u) + (k - 4) * 14 + math.cos(u * 4) * 6
                if u > 0.5 and t > E(ev, 2) + 0.3: continue
                rgba(c, AMBER, 0.85); c.new_sub_path(); c.arc(xx, yy, 5, 0, 6.2832); c.fill()
        pill(c, "9 JUEGOS DE HUELLAS", 760, 190, 48, AMBER, t, E(ev, 0) + 0.3)
    if t > E(ev, 1): pill(c, "CALCETINES · UN ZAPATO · DESCALZOS", 760, 780, 42, WHITE, t, E(ev, 1) + 0.2)
    if t > E(ev, 2):
        x = lerp(sx, ex, 0.34); y = lerp(sy, ey, 0.34)
        rgba(c, SNOW, fi(t, E(ev, 2), 0.4)); rrect(c, x + 20, y - 40, 640, 90, 20); c.fill()
        T(c, "A ~500 M: LA NIEVE LAS CUBRE", x + 340, y + 5, 34, 900, (0.1, 0.15, 0.25), fi(t, E(ev, 2) + 0.2, 0.3))
    if t > E(ev, 3): stamp(c, "NO DICEN POR QUÉ SALIERON", RED, 960, 940 - 100, t, E(ev, 3) + 0.2, 40, -0.02)
    src(c, "Wikipedia", t, 1.0, 1000)

# ------------------------------------------------------------ pine
def sc_pine(c, t, ev, sd, geo=None):
    base(c, t, wind=30); veil(c, 0.2); ground(c, 640, 700)
    tx, trx = 260, 1560
    tent(c, tx, 636, 0.7, 1.0)
    # árbol
    rgba(c, (0.35, 0.22, 0.12), 1); c.rectangle(trx - 14, 420, 28, 240); c.fill()
    rgba(c, (0.05, 0.22, 0.14), 1)
    for k in range(5): c.move_to(trx, 260 + k * 60); c.line_to(trx - 130 + k * 14, 440 + k * 40); c.line_to(trx + 130 - k * 14, 440 + k * 40); c.fill()
    T(c, "TIENDA", tx, 520, 32, 800, WHITE, 1); T(c, "ÁRBOL", trx, 220, 32, 800, WHITE, 1)
    if t > E(ev, 0):
        fa = fi(t, E(ev, 0), 0.4)
        for k in range(3):
            rgba(c, ORANGE, 0.9 * fa); fl = 18 + 10 * math.sin(t * 9 + k * 2); c.move_to(trx - 80 + k * 22, 670); c.line_to(trx - 80 + k * 22 + 11, 670 - fl * 1.6); c.line_to(trx - 80 + k * 22 + 22, 670); c.fill()
        pill(c, "RESTOS DE UNA PEQUEÑA HOGUERA", trx - 200, 810, 34, ORANGE, t, E(ev, 0) + 0.3)
    if t > E(ev, 1):
        for i in range(2): person(c, trx - 40 + i * 70, 672, 1.2, ICE, fi(t, E(ev, 1) + i * 0.8, 0.3))
        pill(c, "KRIVONISHENKO Y DOROSHENKO · EN ROPA INTERIOR", 960, 90, 40, TEAL, t, E(ev, 1) + 0.2)
    if t > E(ev, 2): pill(c, "RAMAS ROTAS HASTA 5 M DE ALTURA", 1180, 300, 32, AMBER, t, E(ev, 2) + 0.3)
    for i, (d, nm) in enumerate([(300, "DIÁTLOV"), (480, "SLOBODIN"), (630, "KOLMOGÓROVA")]):
        if t > E(ev, 3) + i * 0.9 - 0.2:
            x = trx - d * 1.4 - 80
            person(c, x, 672, 1.2, WHITE, fi(t, E(ev, 3) + i * 0.9, 0.3)); T(c, nm, x, 730, 24, 700, GRAY, fi(t, E(ev, 3) + i * 0.9, 0.3))
    if t > E(ev, 4): pill(c, "A 300 · 480 · 630 M DEL ÁRBOL · MIRANDO A LA TIENDA", 960, 840, 36, WHITE, t, E(ev, 4) + 0.2)
    if t > E(ev, 5): stamp(c, "HIPOTERMIA", ICE, 960, 200, t, E(ev, 5) + 0.2, 56, -0.03)
    src(c, "Wikipedia · History.com", t, 1.0, 880)

# ------------------------------------------------------------ ravine
def sc_ravine(c, t, ev, sd, geo=None):
    rgba(c, NIGHT, 1); c.rectangle(0, 0, W, H); c.fill(); snow(c, t, 0.4, 20, 60)
    T(c, "4 DE MAYO", 960, 80, 90, 900, WHITE, fi(t, E(ev, 1) - 0.2))
    T(c, "TARDARON ~2 MESES MÁS", 960, 80, 70, 900, WHITE, fo(t, E(ev, 1) - 0.2, 0.3))
    # corte transversal
    rgba(c, SNOW, 0.95); c.move_to(0, 330); c.line_to(W, 330); c.line_to(W, 760); c.line_to(0, 760); c.fill()
    rgba(c, (0.2, 0.15, 0.12), 1); c.rectangle(0, 760, W, 120); c.fill()
    rgba(c, (0.55, 0.65, 0.8), 1); c.set_line_width(5); c.move_to(0, 330); c.line_to(W, 330); c.stroke()
    T(c, "SUPERFICIE", 130, 300, 28, 700, GRAY, 1)
    if t > E(ev, 1):
        a = fi(t, E(ev, 1), 0.5)
        rgba(c, (0.1, 0.15, 0.3), a); c.set_line_width(4)
        c.move_to(1500, 330); c.line_to(1500, 760); c.stroke()
        T(c, "≈ 4 M DE NIEVE", 1520, 700, 32, 900, (0.1, 0.15, 0.3), a, 1.0, "lc")
        T(c, "≈ 75 M DEL ÁRBOL", 560, 820, 32, 800, ICE, a)
        for i in range(4):
            aa = fi(t, E(ev, 1) + 0.3 + i * 0.4, 0.3); person(c, 800 + i * 70, 740, 1.2, (0.2, 0.25, 0.4), aa)
        pill(c, "BARRANCO · 4 CUERPOS", 960, 200, 44, AMBER, t, E(ev, 1) + 0.2)
    if t > E(ev, 2): pill(c, "LESIONES GRAVES EN CRÁNEO Y TÓRAX (ALGUNOS)", 960, 430, 36, RED, t, E(ev, 2) + 0.3)
    if t > E(ev, 3):
        veil(c, 0.35 * fi(t, E(ev, 3), 0.3))
        T(c, "UN DETALLE DOCUMENTADO", 960, 280, 52, 900, WHITE, fi(t, E(ev, 3) + 0.1))
        pill(c, "DUBININA LLEVABA PANTALONES QUEMADOS DE KRIVONISHENKO", 960, 560, 38, AMBER, t, E(ev, 3) + 0.8)
    if t > E(ev, 4): pill(c, "SUGIERE: SE USÓ ROPA DE QUIENES YA HABÍAN MUERTO", 960, 640, 36, WHITE, t, E(ev, 4) + 0.2)
    if t > E(ev, 5): stamp(c, "LO DEMÁS NO ESTÁ CLARO", GRAY, 960, 780, t, E(ev, 5) + 0.2, 40, -0.02)
    src(c, "Wikipedia · TASS", t, 1.0, 905)

# ------------------------------------------------------------ official
def sc_official(c, t, ev, sd, geo=None):
    base(c, t, snw=False); veil(c, 0.55)
    k = lerp(0.92, 1.0, eo(t / 1.0))
    c.save(); c.translate(960, 440); c.scale(k, k); c.translate(-960, -440)
    rgba(c, (0, 0, 0), 0.4); rrect(c, 530 + 12, 110 + 16, 860, 640, 10); c.fill()
    rgba(c, (0.93, 0.90, 0.80), 1); rrect(c, 530, 110, 860, 640, 10); c.fill()
    T(c, "CAUSA PENAL · URALES · 1959", 960, 170, 34, 800, (0.2, 0.2, 0.25), 1)
    for i in range(7): rgba(c, (0.35, 0.35, 0.4), 0.55); rrect(c, 600, 230 + i * 56, 720 - (i % 3) * 90, 18, 6); c.fill()
    c.restore()
    if t > E(ev, 0) + 0.3: stamp(c, "CASO CERRADO · MAYO 1959", RED, 960, 330, t, E(ev, 0) + 0.3, 48, -0.06)
    if t > E(ev, 1): pill(c, "«FUERZA NATURAL IRRESISTIBLE»", 960, 500, 50, AMBER, t, E(ev, 1) + 0.3)
    if t > E(ev, 2): pill(c, "SIN PRUEBAS DE UN CRIMEN", 960, 600, 42, TEAL, t, E(ev, 2) + 0.2)
    if t > E(ev, 3): stamp(c, "ARCHIVO RESTRINGIDO", GRAY, 1380, 250, t, E(ev, 3) + 0.4, 36, 0.08)
    if t > E(ev, 4):
        veil(c, 0.55 * fi(t, E(ev, 4), 0.3))
        T(c, "1990", 960, 270, 190, 900, WHITE, fi(t, E(ev, 4), 0.2))
        T(c, "LEV IVÁNOV, INVESTIGADOR DEL CASO", 960, 440, 48, 900, ICE, fi(t, E(ev, 4) + 0.8, 0.3))
        T(c, "ADMITE: NO HAY EXPLICACIÓN RACIONAL", 960, 530, 46, 900, AMBER, fi(t, E(ev, 4) + 2.5, 0.3))
    src(c, "History.com · Wikipedia", t, 1.0, 842)

# ------------------------------------------------------------ menu
def sc_menu(c, t, ev, sd, geo=None):
    base(c, t, wind=20); veil(c, 0.4)
    slam(c, "6 TEORÍAS", 960, 200, 170, t, 0.2, 900, WHITE)
    names = ["MANSI / CRIMINALES", "ARMAS Y RADIACIÓN", "DESVESTIRSE", "VIENTO E INFRASONIDOS", "OVNIS Y YETIS", "ALUD DE PLACA"]
    for i, nm in enumerate(names):
        x = 380 + (i % 3) * 580; y = 460 + (i // 3) * 180
        a = fi(t, E(ev, 1) + 0.25 * i, 0.3)
        if a <= 0: continue
        card(c, x - 260, y - 60, 520, 120, AMBER if i < 5 else TEAL, a)
        T(c, f"{i + 1}", x - 200, y + 6, 60, 900, WHITE, a); T(c, nm, x + 20, y + 6, 28, 800, WHITE, a)

# ------------------------------------------------------------ teorías
def theory(c, t, ev, num, title, icon, verdict, vcol, points, tint=AMBER, final=None):
    base(c, t, wind=20); veil(c, 0.42)
    T(c, f"TEORÍA {num}", 400, 90, 40, 800, GRAY, fi(t, 0.1))
    slam(c, title, 960, 180, 88, t, 0.2, 900, WHITE)
    icon(c, 400, 520, t)
    for (idx, lab, y) in points:
        if t > E(ev, idx): pill(c, lab, 1220, y, 36, tint, t, E(ev, idx) + 0.3)
    if final is not None and t > E(ev, final): stamp(c, verdict, vcol, 960, 790, t, E(ev, final) + 0.3, 56, -0.03)

def ic_mansi(c, x, y, t):
    for i in range(3): person(c, x - 100 + i * 100, y + 30, 2.2, (0.3, 0.35, 0.5), 1)
    rgba(c, RED, 0.9); c.set_line_width(14); c.move_to(x - 190, y - 140); c.line_to(x + 190, y + 120); c.move_to(x + 190, y - 140); c.line_to(x - 190, y + 120); c.stroke()
def ic_rad(c, x, y, t):
    for k in range(3):
        a0 = k * 2.0944 + t * 0.5 - 0.5
        rgba(c, AMBER, 0.95); c.move_to(x, y); c.arc(x, y, 150, a0, a0 + 1.05); c.close_path(); c.fill()
    rgba(c, BG, 1); c.new_sub_path(); c.arc(x, y, 34, 0, 6.2832); c.fill()
def ic_therm(c, x, y, t):
    rgba(c, WHITE, 1); rrect(c, x - 30, y - 170, 60, 280, 30); c.fill()
    rgba(c, RED, 1); c.new_sub_path(); c.arc(x, y + 120, 56, 0, 6.2832); c.fill(); h = 100 + 100 * (0.5 + 0.5 * math.sin(t * 1.3)); c.rectangle(x - 16, y + 100 - h, 32, h); c.fill()
def ic_wind(c, x, y, t):
    rgba(c, ICE, 0.95); c.set_line_width(12); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(4):
        yy = y - 120 + k * 80; off = ((t * 220 + k * 90) % 300) - 150
        c.move_to(x - 200 + off, yy); c.line_to(x + 100 + off, yy); c.curve_to(x + 180 + off, yy, x + 180 + off, yy - 50, x + 120 + off, yy - 50); c.stroke()
def ic_ufo(c, x, y, t):
    rgba(c, (0.55, 0.6, 0.7), 1); c.save(); c.translate(x, y + math.sin(t * 2) * 10); c.scale(180, 44); c.new_sub_path(); c.arc(0, 0, 1, 0, 6.2832); c.restore(); c.fill()
    rgba(c, ICE, 0.9); c.new_sub_path(); c.arc(x, y - 30 + math.sin(t * 2) * 10, 70, math.pi, 6.2832); c.fill()
    rgba(c, AMBER, 0.25); c.move_to(x - 70, y + 60); c.line_to(x - 160, y + 230); c.line_to(x + 160, y + 230); c.line_to(x + 70, y + 60); c.fill()

def sc_mansi(c, t, ev, sd, geo=None):
    theory(c, t, ev, 1, "ATAQUE MANSI", ic_mansi, "EN GRAN PARTE DESCARTADA", RED,
           [(0, "INDÍGENAS DE LA ZONA", 330), (1, "SIN PRUEBAS DE UN CRIMEN (1959)", 430), (2, "TEORÍA 2: CRIMINALES / FUGITIVOS", 570)], AMBER, 1)
    if t > E(ev, 2) + 1.5: stamp(c, "TAMPOCO HAY PRUEBAS", RED, 1220, 680, t, E(ev, 2) + 1.5, 40, -0.03)
def sc_radiation(c, t, ev, sd, geo=None):
    theory(c, t, ev, 3, "ARMAS Y RADIACIÓN", ic_rad, "SIN EVIDENCIA DIRECTA", AMBER,
           [(1, "TRAZAS DE RADIACIÓN EN ROPA", 290), (2, "KYSHTYM (1957) · HISTORY.COM", 380), (3, "TORIO EN LINTERNAS · NAT GEO", 470), (4, "MINAS PARACAÍDAS · BOMBA DE DESTELLO", 560)], AMBER, 5)
def sc_undress(c, t, ev, sd, geo=None):
    theory(c, t, ev, 4, "DESVESTIRSE", ic_therm, "PLAUSIBLE, NO LO EXPLICA TODO", AMBER,
           [(1, "CUERPOS PARCIALMENTE SIN ROPA", 300), (2, "DESVESTIR PARADÓJICO · DOCUMENTADO", 400), (3, "EL CUERPO SIENTE CALOR EN HIPOTERMIA", 500)], ICE, 4)
def sc_wind(c, t, ev, sd, geo=None):
    theory(c, t, ev, 5, "VIENTO E INFRASONIDOS", ic_wind, "POCAS EVIDENCIAS DIRECTAS", AMBER,
           [(1, "VIENTO CATABÁTICO · EXPEDICIÓN 2019", 320), (2, "INFRASONIDOS · REMOLINO DE AIRE", 440)], ICE, 3)
def sc_ufo(c, t, ev, sd, geo=None):
    theory(c, t, ev, 6, "OVNIS Y YETIS", ic_ufo, "SIN NINGUNA PRUEBA", RED,
           [(1, "NI DOCUMENTOS NI MEDICIONES", 320), (2, "1990 · IVÁNOV: ME ORDENARON DESCARTAR «ESFERAS»", 440), (3, "SU DECLARACIÓN, NO UNA PRUEBA", 540)], AMBER, 1)

# ------------------------------------------------------------ avalanche
def sc_avalanche(c, t, ev, sd, geo=None):
    base(c, t, wind=20); veil(c, 0.45)
    x0, x1, y = 260, 1660, 250
    rgba(c, WHITE, 0.35); c.set_line_width(6); c.move_to(x0, y); c.line_to(x1, y); c.stroke()
    if t > E(ev, 0):
        for u, d, col in [(0.0, "2019", AMBER), (1.0, "11 JUL 2020", TEAL)]:
            if u == 1.0 and t < E(ev, 2): continue
            x = lerp(x0, x1, u); rgba(c, col, 1); c.new_sub_path(); c.arc(x, y, 16, 0, 6.2832); c.fill(); T(c, d, x, y - 56, 48, 900, col, 1)
        T(c, "RUSIA REABRE EL CASO", lerp(x0, x1, 0.0) + 190, y + 56, 30, 700, WHITE, fi(t, E(ev, 0) + 0.2))
    if t > E(ev, 1):
        for i, lab in enumerate(["ALUD", "ALUD DE PLACA", "HURACÁN"]):
            x = 560 + i * 400; card(c, x - 170, 430, 340, 100, TEAL, fi(t, E(ev, 1) + 0.3 + i * 0.8, 0.3)); T(c, lab, x, 490, 36, 900, WHITE, fi(t, E(ev, 1) + 0.4 + i * 0.8, 0.3))
        if t > E(ev, 1) + 3.0: stamp(c, "ASESINATO DESCARTADO", RED, 960, 600, t, E(ev, 1) + 3.0, 40, -0.03)
    if t > E(ev, 2): stamp(c, "CONCLUSIÓN OFICIAL: ALUD", TEAL, 1300, 330, t, E(ev, 2) + 0.2, 52, -0.03)
    if t > E(ev, 3): pill(c, "LESIONES «CARACTERÍSTICAS DE MONTAÑISTAS EN UN ALUD» · TASS", 960, 690, 32, WHITE, t, E(ev, 3) + 0.2)
    if t > E(ev, 4):
        for i, lab in enumerate(["PENDIENTE DEMASIADO SUAVE", "SIN SEÑALES DE ALUD AL LLEGAR"]): pill(c, lab, 960, 760 + i * 70, 34, AMBER, t, E(ev, 4) + 0.3 + i * 2.0)
    if t > E(ev, 5): pill(c, "SIN NEVADAS ESA NOCHE · RETRASO ≥ 9 H", 960, 130, 40, RED, t, E(ev, 5) + 0.2)
    src(c, "TASS · National Geographic · Wikipedia", t, 1.0, 880)

# ------------------------------------------------------------ study
def sc_study(c, t, ev, sd, geo=None):
    base(c, t, wind=60 + 40 * fi(t, E(ev, 4), 3), snw=True)
    ang = math.radians(28); sx0, sy0 = 160, 300; L = 1200
    ex, ey = sx0 + L * math.cos(ang), sy0 + L * math.sin(ang)
    # ladera
    rgba(c, (0.6, 0.7, 0.85), 1); c.move_to(sx0, sy0); c.line_to(ex, ey); c.line_to(ex, 900); c.line_to(sx0, 900); c.close_path(); c.fill()
    # capa débil
    if t > E(ev, 3):
        rgba(c, (0.45, 0.55, 0.75), fi(t, E(ev, 3), 0.4)); c.set_line_width(14); c.move_to(sx0, sy0 + 4); c.line_to(ex, ey + 4); c.stroke()
    # placa creciente
    slide = fi(t, E(ev, 6) + 0.6, 1.4) if t > E(ev, 6) else 0
    grow = fi(t, E(ev, 4), max(2.0, E(ev, 5) - E(ev, 4)))
    th = 20 + 90 * grow
    u0, u1 = 0.25, 0.62
    d = slide * 520
    def P(u, off): return (sx0 + L * u * math.cos(ang) + d * math.cos(ang) - off * math.sin(ang), sy0 + L * u * math.sin(ang) + d * math.sin(ang) + off * math.cos(ang) * -1)
    if t > E(ev, 4):
        rgba(c, SNOW, (1 - 0.6 * slide));
        a, b, c2, d2 = P(u0, 0), P(u1, 0), P(u1, th), P(u0, th)
        c.move_to(*a); c.line_to(*b); c.line_to(*c2); c.line_to(*d2); c.close_path(); c.fill()
    tx = sx0 + L * 0.44 * math.cos(ang) + d * math.cos(ang); ty = sy0 + L * 0.44 * math.sin(ang) + d * math.sin(ang)
    c.save(); c.translate(tx, ty); c.rotate(ang); tent(c, 0, 0, 0.8, 1.0); c.restore()
    T(c, "ENERO DE 2021", 960, 70, 70, 900, WHITE, fo(t, E(ev, 1), 0.3) * fi(t, 0.2))
    if t > E(ev, 1): pill(c, "GAUME (EPFL) · PUZRIN (ETH ZÚRICH)", 960, 70, 40, ICE, t, E(ev, 1) + 0.2)
    if E(ev, 1) < t: pill(c, "Communications Earth & Environment", 960, 150, 30, GRAY, t, E(ev, 1) + 1.5)
    if t > E(ev, 2): pill(c, "SIMULACIÓN POR ORDENADOR", 1500, 250, 38, TEAL, t, E(ev, 2) + 0.3)
    if t > E(ev, 3):
        pill(c, "PENDIENTE ≈ 28° (MEDIA ZONA: 23°)", 1300, 340, 34, AMBER, t, E(ev, 3) + 0.4)
        pill(c, "CAPA DÉBIL: «NIEVE DE AZÚCAR»", 1300, 420, 34, AMBER, t, E(ev, 3) + 2.4)
    if t > E(ev, 4):
        h = count(t, E(ev, 4), max(2.0, E(ev, 5) - E(ev, 4)), 0, 13.5)
        T(c, f"VIENTO ACUMULA NIEVE: {h:.1f} H", 1300, 520, 40, 900, WHITE, fi(t, E(ev, 4), 0.3) * (1 - slide))
        if t > E(ev, 5): pill(c, "ENTRE 9,5 Y 13,5 H · EXPLICARÍA EL RETRASO", 1200, 610, 34, TEAL, t, E(ev, 5) + 0.2)
    if t > E(ev, 6) + 1.4: pill(c, "BLOQUE ≈ 5 M · COMO UN TODOTERRENO", 1200, 700, 38, WHITE, t, E(ev, 6) + 1.4)
    if t > E(ev, 7): pill(c, "LESIONES: DATOS DE PRUEBAS DE CHOQUE DE GM (AÑOS 70)", 960, 800, 34, ICE, t, E(ev, 7) + 0.2)
    if t > E(ev, 8): stamp(c, "GRAVES, NO NECESARIAMENTE MORTALES", AMBER, 960, 230, t, E(ev, 8) + 0.2, 42, -0.02)
    src(c, "Live Science · National Geographic", t, 1.0, 880)

# ------------------------------------------------------------ after
def sc_after(c, t, ev, sd, geo=None):
    base(c, t, wind=40); veil(c, 0.4)
    if t < E(ev, 2) - 0.1:
        for i in range(3): pill(c, f"EXPEDICIÓN {i + 1}", 460 + i * 500, 300, 46, TEAL, t, E(ev, 0) + 0.3 + i * 0.9)
        pill(c, "TERRENO PROPENSO A AVALANCHAS", 960, 440, 52, WHITE, t, E(ev, 0) + 3.0)
        if t > E(ev, 1): stamp(c, "ENE 2022: 2 ALUDES DE PLACA NUEVOS", AMBER, 960, 640, t, E(ev, 1) + 0.3, 48, -0.03)
    else:
        card(c, 360, 240, 1200, 220, ICE, fi(t, E(ev, 2), 0.3))
        T(c, "JIM MCELWAINE · UNIV. DE DURHAM (AJENO AL ESTUDIO)", 960, 300, 32, 800, ICE, fi(t, E(ev, 2) + 0.1))
        T(c, "EL BLOQUE TENDRÍA QUE SER MUY RÍGIDO Y MOVERSE MUY RÁPIDO", 960, 380, 36, 900, WHITE, fi(t, E(ev, 2) + 0.5))
        if t > E(ev, 3):
            card(c, 360, 520, 1200, 220, AMBER, fi(t, E(ev, 3), 0.3))
            T(c, "JOHAN GAUME", 960, 580, 32, 800, AMBER, fi(t, E(ev, 3) + 0.1))
            T(c, "TEME QUE LA EXPLICACIÓN SEA «DEMASIADO NORMAL»", 960, 650, 36, 900, WHITE, fi(t, E(ev, 3) + 0.5))
            T(c, "PARA QUE EL PÚBLICO LA ACEPTE", 960, 700, 36, 900, WHITE, fi(t, E(ev, 3) + 1.2))
    src(c, "National Geographic · Live Science", t, 1.0, 842)

# ------------------------------------------------------------ open
def sc_open(c, t, ev, sd, geo=None):
    base(c, t, wind=20); veil(c, 0.5)
    slam(c, "¿RESUELTO?", 960, 250, 190, t, 0.2, 900, WHITE)
    T(c, "?", 1560, 300, 420, 900, (0.15, 0.2, 0.3), fi(t, 0.4) * 0.8)
    if t > E(ev, 1): pill(c, "EL ALUD EXPLICA CÓMO PUDO OCURRIR", 960, 460, 44, TEAL, t, E(ev, 1) + 0.2); pill(c, "NO ES PRUEBA DEFINITIVA DE QUE OCURRIERA ASÍ", 960, 550, 38, AMBER, t, E(ev, 1) + 3.2)
    if t > E(ev, 2):
        for i, lab in enumerate(["¿POR QUÉ ANDAR HASTA EL BOSQUE?", "¿POR QUÉ NO SE VISTIERON?", "¿CÓMO SE PRODUJO CADA LESIÓN?"]): pill(c, lab, 960, 650 + i * 70, 36, RED, t, E(ev, 2) + 0.3 + i * 1.6)
    if t > E(ev, 3): stamp(c, "LOS EXPERTOS NO ESTÁN DE ACUERDO", GRAY, 960, 380, t, E(ev, 3) + 0.2, 36, -0.02)

# ------------------------------------------------------------ facts
def sc_facts(c, t, ev, sd, geo=None):
    base(c, t, wind=10); veil(c, 0.45)
    cols = [("DOCUMENTADO", TEAL, ["9 muertos", "Tienda cortada", "desde dentro", "Huellas al bosque"], 1, icon_check),
            ("HIPÓTESIS", AMBER, ["Alud de placa", "Viento catabático", "Infrasonidos", "Alud: la más sólida"], 2, icon_bang),
            ("ESPECULACIÓN", RED, ["Armas secretas", "Ovnis · yetis", "Sin pruebas", ""], 3, icon_quote)]
    for i, (ti, col, items, idx, ic) in enumerate(cols):
        x = 340 + i * 620; a = fi(t, E(ev, idx), 0.4)
        if a <= 0: continue
        card(c, x - 280, 130, 560, 640, col, a)
        ic(c, x, 230, 1.5, col, a)
        T(c, ti, x, 340, 52, 900, col, a)
        for k, it in enumerate(items): T(c, it, x, 440 + k * 70, 40, 700, WHITE, a * fi(t, E(ev, idx) + 0.5 + k * 0.7, 0.3))
    if t < E(ev, 1): slam(c, "SEPAREMOS LAS COSAS", 960, 400, 110, t, 0.1, 900, WHITE)

# ------------------------------------------------------------ outro
def sc_outro(c, t, ev, sd, geo=None):
    base(c, t, wind=30)
    radar(c, 960, 430, 330, t + 5, 0.8, 0.12, TEAL)
    T(c, "BAJO RADAR", 960, 430, 100, 900, WHITE, fi(t, 0.2))
    T(c, "9 PERSONAS · 1 NOCHE · 67 AÑOS DE PREGUNTAS", 960, 660, 38, 800, ICE, fi(t, 0.8))
    if t > E(ev, 1): pill(c, "SUSCRÍBETE · MAÑANA 20:00", 960, 770, 60, AMBER, t, E(ev, 1) + 0.3)

SCENES = dict(hook=sc_hook, group=sc_group, route=sc_route, camp=sc_camp, search=sc_search, tent=sc_tent, tracks=sc_tracks, pine=sc_pine,
              ravine=sc_ravine, official=sc_official, menu=sc_menu, mansi=sc_mansi, radiation=sc_radiation, undress=sc_undress, wind=sc_wind,
              ufo=sc_ufo, avalanche=sc_avalanche, study=sc_study, after=sc_after, open=sc_open, facts=sc_facts, outro=sc_outro)

def sfx_for(sid, ev, sd):
    out = [(0.0, "hit")]
    for i in range(1, len(ev)): out.append((ev[i] - 0.05, "ping" if i % 2 else "whoosh"))
    if sid in ("hook", "official", "avalanche", "open", "ravine"): out.append((ev[-1] + 0.1, "stamp"))
    return out
