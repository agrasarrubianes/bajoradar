import math, random
from engine import *
from scenes_dya import fi, fo, vis, veil, E, pill, avatar

SEA = (0.05, 0.17, 0.27); SEA2 = (0.03, 0.10, 0.18); FOAM = (0.75, 0.88, 0.95); WOOD = (0.55, 0.36, 0.20); SAIL = (0.90, 0.88, 0.80)
WARM = (1.0, 0.62, 0.25)

# ---------------------------------------------------------------- primitivas
def sky(c, al=1.0, warm=0.0):
    g = cairo.LinearGradient(0, 0, 0, 700)
    g.add_color_stop_rgba(0, 0.02 + 0.08 * warm, 0.05 + 0.04 * warm, 0.11, al); g.add_color_stop_rgba(1, 0.10 + 0.25 * warm, 0.17 + 0.1 * warm, 0.27, al)
    c.set_source(g); c.rectangle(0, 0, W, 700); c.fill()

def sea(c, t, y0=640, al=1.0, amp=14, warm=0.0):
    sky(c, al, warm)
    for k in range(5):
        yy = y0 + k * 70; col = (SEA[0] * (1 - k * 0.12), SEA[1] * (1 - k * 0.1), SEA[2] * (1 - k * 0.08))
        rgba(c, col, al); c.move_to(0, H)
        for x in range(0, W + 40, 40): c.line_to(x, yy + amp * (1 + k * 0.3) * math.sin(x / 150.0 + t * (0.8 + k * 0.25) + k))
        c.line_to(W, H); c.close_path(); c.fill()

def wave_y(x, t, y0=640, amp=14): return y0 + amp * math.sin(x / 150.0 + t * 0.8)

def ship(c, x, y, s=1.0, t=0.0, al=1.0, sails=1.0, torn=False, rock=0.04, hatch=False, flag=True, col=WOOD):
    c.save(); c.translate(x, y); c.rotate(rock * math.sin(t * 1.1)); c.scale(s, s)
    # casco
    rgba(c, (0.16, 0.10, 0.07), al); c.move_to(-230, -40); c.line_to(250, -50); c.line_to(200, 40); c.line_to(-180, 40); c.close_path(); c.fill()
    rgba(c, col, al); c.move_to(-230, -40); c.line_to(250, -50); c.line_to(238, -28); c.line_to(-222, -20); c.close_path(); c.fill()
    # mástiles
    rgba(c, (0.2, 0.14, 0.1), al); c.set_line_width(7)
    for mx, top in [(-110, -330), (90, -350)]: c.move_to(mx, -45); c.line_to(mx, top); c.stroke()
    # velas
    if sails > 0:
        for mx, top, w in [(-110, -320, 120), (90, -340, 130)]:
            for j in range(3):
                y0 = top + j * 85; hh = 75 * sails
                rgba(c, SAIL, al * 0.92); c.move_to(mx - w / 2, y0); c.curve_to(mx - w / 2 + 6, y0 + hh / 2, mx - w / 2, y0 + hh, mx - w / 2 + 10, y0 + hh)
                c.line_to(mx + w / 2 - 10, y0 + hh); c.curve_to(mx + w / 2, y0 + hh * 0.5, mx + w / 2 - 6, y0 + 8, mx + w / 2, y0); c.close_path(); c.fill()
                if torn and j == 1:
                    rgba(c, (0.1, 0.1, 0.12), al); c.move_to(mx - 10, y0); c.line_to(mx + 25, y0 + hh * 0.6); c.line_to(mx + 6, y0 + hh * 0.55); c.line_to(mx + 20, y0 + hh); c.line_to(mx - 20, y0 + hh); c.fill()
    # foque
    rgba(c, SAIL, al * 0.85); c.move_to(240, -50); c.line_to(-110, -330); c.line_to(130, -60); c.close_path(); c.fill() if sails > 0 else None
    if hatch:
        rgba(c, (0.03, 0.03, 0.05), al); c.rectangle(-60, -58, 70, 14); c.fill(); c.rectangle(30, -58, 70, 14); c.fill()
    if flag: rgba(c, RED, al); c.move_to(90, -350); c.line_to(130, -340); c.line_to(90, -330); c.fill()
    c.restore()

def barrel(c, x, y, s=1.0, al=1.0, col=(0.55, 0.36, 0.2), glow=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    if glow > 0:
        g = cairo.RadialGradient(0, 0, 5, 0, 0, 70); g.add_color_stop_rgba(0, 1, 0.7, 0.2, 0.7 * glow * al); g.add_color_stop_rgba(1, 1, 0.7, 0.2, 0); c.set_source(g); c.arc(0, 0, 70, 0, 6.2832); c.fill()
    rgba(c, col, al); c.move_to(-26, -34); c.curve_to(-38, -12, -38, 12, -26, 34); c.line_to(26, 34); c.curve_to(38, 12, 38, -12, 26, -34); c.close_path(); c.fill()
    rgba(c, (0.15, 0.1, 0.07), al); c.set_line_width(5)
    for yy in (-18, 18): c.move_to(-35, yy); c.line_to(35, yy); c.stroke()
    c.restore()

def lifeboat(c, x, y, s=1.0, al=1.0, col=(0.8, 0.8, 0.85)):
    c.save(); c.translate(x, y); c.scale(s, s); rgba(c, col, al)
    c.move_to(-60, -10); c.line_to(60, -10); c.line_to(40, 20); c.line_to(-40, 20); c.close_path(); c.fill()
    rgba(c, (0.3, 0.3, 0.35), al); c.set_line_width(4); c.move_to(-60, -10); c.line_to(60, -10); c.stroke(); c.restore()

def person_i(c, x, y, s, col, al=1.0):
    rgba(c, col, al); c.new_sub_path(); c.arc(x, y - 34 * s, 12 * s, 0, 6.2832); c.fill(); rrect(c, x - 13 * s, y - 20 * s, 26 * s, 42 * s, 9 * s); c.fill()

def xmark(c, x, y, s, t, t0, col=RED):
    p = clamp((t - t0) / 0.25)
    if p <= 0: return
    rgba(c, col, 1); c.set_line_width(12 * s / 40); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(x - s, y - s); c.line_to(x - s + 2 * s * min(1, p * 2), y - s + 2 * s * min(1, p * 2)); c.stroke()
    if p > 0.5: c.move_to(x + s, y - s); c.line_to(x + s - 2 * s * (p - 0.5) * 2, y - s + 2 * s * (p - 0.5) * 2); c.stroke()

def tick(c, x, y, s, t, t0, col=TEAL):
    p = clamp((t - t0) / 0.3)
    if p <= 0: return
    rgba(c, col, 1); c.set_line_width(12 * s / 40); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    c.move_to(x - s, y); c.line_to(x - s * 0.3, y + s * 0.7 * min(1, p * 2));
    if p > 0.5: c.line_to(x - s * 0.3 + (s * 1.3) * (p - 0.5) * 2, y + s * 0.7 - s * 1.5 * (p - 0.5) * 2)
    c.stroke()

def row(c, label, x, y, w, col, t, t0, size=40, mark=None, hh=84):
    p = clamp((t - t0) / 0.3)
    if p <= 0: return
    card(c, x, y, w, hh, col, p, bar=8); T(c, label, x + 90, y + hh / 2 + 4, size, 800, WHITE, p, 1.0, 'lc')
    if mark == "x": xmark(c, x + 46, y + hh / 2 + 4, 20, t, t0 + 0.3)
    elif mark == "ok": tick(c, x + 46, y + hh / 2 + 4, 22, t, t0 + 0.3)

def mapxy(lon, lat): return 230 + (lon + 78) * 17.0, 760 - (lat - 33) * 30.0
PORTS = {"NY": (-74.0, 40.7), "AZ": (-27.0, 38.5), "GIB": (-5.4, 36.1), "GEN": (8.9, 44.4)}
def atlas(c, t, al=1.0, dim=0.0):
    rgba(c, SEA2, al); rrect(c, 90, 160, 1740, 640, 30); c.fill()
    rgba(c, (1, 1, 1), 0.05 * al); c.set_line_width(2)
    for gx in range(150, 1800, 120): c.move_to(gx, 170); c.line_to(gx, 790); c.stroke()
    for gy in range(200, 790, 100): c.move_to(100, gy); c.line_to(1820, gy); c.stroke()
    T(c, "ESQUEMA · NO A ESCALA", 1650, 775, 24, 700, GRAY, 0.7 * al)
def port(c, key, label, t, t0, col=WHITE, dy=-44, dx=0):
    a = fi(t, t0, 0.3)
    if a <= 0: return
    x, y = mapxy(*PORTS[key]); rgba(c, col, a); c.new_sub_path(); c.arc(x, y, 12, 0, 6.2832); c.fill()
    T(c, label, x + dx, y + dy, 34, 900, col, a)
def route(c, pts, prog, col=AMBER, w=8, dash=True):
    if prog <= 0: return None
    rgba(c, col, 0.95); c.set_line_width(w)
    if dash: c.set_dash([16, 12])
    segs = [math.hypot(pts[i + 1][0] - pts[i][0], pts[i + 1][1] - pts[i][1]) for i in range(len(pts) - 1)]; tot = sum(segs); d = tot * clamp(prog)
    c.move_to(*pts[0]); cur = d; last = pts[0]
    for i, sg in enumerate(segs):
        if cur <= 0: break
        f = min(1, cur / sg); last = (lerp(pts[i][0], pts[i + 1][0], f), lerp(pts[i][1], pts[i + 1][1], f)); c.line_to(*last); cur -= sg
    c.stroke(); c.set_dash([]); return last

# ---------------------------------------------------------------- 1 hook
def sc_hook(c, t, ev, sd, geo=None):
    sea(c, t, warm=0.2 * fi(t, E(ev, 1), 2))
    if t < E(ev, 1) - 0.1:
        n = int(count(t, 0.1, 1.0, 0, 10))
        if t < E(ev, 0) + 2.6: T(c, f"{n}", 560, 330, 420, 900, WHITE, 1.0)
        if t < E(ev, 0) + 2.6: slam(c, "PERSONAS", 560, 560, 90, t, 0.9, 900, AMBER)
        if t > E(ev, 0) + 2.6: veil(c, 0.2); T(c, "0", 560, 330, 420, 900, RED, fi(t, E(ev, 0) + 2.6, 0.2)); slam(c, "A BORDO", 560, 560, 90, t, E(ev, 0) + 2.9, 900, RED)
        ship(c, 1350, 720, 1.1, t, 1.0, 0.9, torn=True)
    else:
        sx = lerp(1700, 1000, eio((t - E(ev, 1)) / 6)); ship(c, sx, 730 + wave_y(sx, t, 0, 8), 1.1, t, 1.0, 0.9, torn=True)
        if t < E(ev, 2) + 1: T(c, "4 DIC 1872 · ATLÁNTICO", 960, 90, 62, 900, WHITE, fi(t, E(ev, 1) + 0.2))
        if E(ev, 2) - 0.1 < t < E(ev, 3) - 0.1:
            pill(c, "CARGA INTACTA", 480, 250, 52, TEAL, t, E(ev, 2) + 0.2); pill(c, "FALTA LA BARCA", 480, 350, 52, RED, t, E(ev, 2) + 3.4)
            pill(c, "SIN RESPUESTA A LAS SEÑALES", 480, 450, 44, AMBER, t, E(ev, 2) + 1.6)
        if t > E(ev, 3) - 0.1:
            veil(c, 0.55 * fi(t, E(ev, 3), 0.3)); T(c, f"{int(count(t, E(ev, 3), 1.4, 1872, 2026))}", 960, 330, 260, 900, WHITE, fi(t, E(ev, 3), 0.2))
            slam(c, "154 AÑOS DE DEBATE", 960, 540, 84, t, E(ev, 3) + 1.4, 900, AMBER)
        if t > E(ev, 4):
            for i, (lab, col) in enumerate([("DOCUMENTADO", TEAL), ("HIPÓTESIS", AMBER), ("INVENTADO DESPUÉS", RED)]): pill(c, lab, 960, 660 + i * 95, 52, col, t, E(ev, 4) + 0.4 + i * 1.3)

# ---------------------------------------------------------------- 2 ship
def sc_ship(c, t, ev, sd, geo=None):
    sea(c, t); veil(c, 0.1)
    ship(c, 1330 + 20 * math.sin(t * 0.4), 660, 1.5, t, 1.0, 1.0)
    T(c, "MARY CELESTE", 560, 130, 80, 900, WHITE, fi(t, 0.2))
    if t > E(ev, 0) + 0.5: pill(c, "BERGANTÍN · ≈282 TONELADAS", 560, 230, 40, ICE, t, E(ev, 0) + 0.5)
    if t > E(ev, 1): pill(c, "1861 · NUEVA ESCOCIA", 560, 330, 42, AMBER, t, E(ev, 1) + 0.2); pill(c, "ANTES: «AMAZON»", 560, 420, 42, WHITE, t, E(ev, 1) + 2.2)
    if t > E(ev, 2): pill(c, "VELERO DE CARGA", 560, 510, 42, TEAL, t, E(ev, 2) + 0.2)
    if t > E(ev, 3): stamp(c, "NUEVA YORK · NOV 1872", AMBER, 560, 640, t, E(ev, 3) + 0.2, 38, -0.03)
    src(c, "Smithsonian Magazine · elDiario.es", t, 1.0, 842)
ICE = (0.62, 0.82, 1.0)

# ---------------------------------------------------------------- 3 cargo
def sc_cargo(c, t, ev, sd, geo=None):
    sea(c, t, y0=760); veil(c, 0.3)
    n = int(count(t, 0.2, 3.0, 0, 1701)); T(c, f"{n:,}".replace(",", "."), 960, 130, 190, 900, WHITE, fi(t, 0.1, 0.2))
    T(c, "BARRILES DE ALCOHOL INDUSTRIAL", 960, 250, 54, 900, AMBER, fi(t, 0.8))
    r = random.Random(3); k = int(min(60, n / 28))
    for i in range(k):
        bx = 260 + (i % 12) * 120 + (i // 12 % 2) * 60; by = 400 + (i // 12) * 80
        barrel(c, bx, by, 1.0, fi(t, 0.3 + i * 0.04, 0.2))
    if t > E(ev, 0) + 2.5: pill(c, "DESTINO: GÉNOVA (ITALIA)", 960, 760, 48, ICE, t, E(ev, 0) + 2.5)
    if t > E(ev, 2): stamp(c, "EL ALCOHOL, UNA PISTA CLAVE", AMBER, 960, 650, t, E(ev, 2) + 0.2, 46, -0.03)
    src(c, "Smithsonian · Skeptoid", t, 1.0, 842)

# ---------------------------------------------------------------- 4 crew
CREW = [("CAPITÁN BRIGGS", "BB", AMBER), ("SARAH", "SB", ICE), ("SOPHIA · 2 AÑOS", "SO", ICE), ("1.er OFICIAL", "1", GRAY), ("2.º OFICIAL", "2", GRAY),
        ("MAYORDOMO", "M", GRAY), ("MARINERO", "M", GRAY), ("MARINERO", "M", GRAY), ("MARINERO", "M", GRAY), ("MARINERO", "M", GRAY)]
def sc_crew(c, t, ev, sd, geo=None):
    sea(c, t, y0=800, al=0.6); veil(c, 0.55)
    T(c, "10 PERSONAS A BORDO", 960, 80, 66, 900, WHITE, fi(t, 0.1))
    for i, (nm, ini, col) in enumerate(CREW):
        x = 280 + (i % 5) * 340; y = 290 + (i // 5) * 270
        start = E(ev, 1) + 0.2 * i if i < 3 else E(ev, 2) + 0.3 * (i - 3)
        if i == 0: start = E(ev, 1) + 0.3
        if i == 1: start = E(ev, 1) + 2.0
        if i == 2: start = E(ev, 1) + 3.4
        a = fi(t, start, 0.3)
        if a > 0: avatar(c, x, y, 62, ini, col, a, nm, None)
    if t > E(ev, 3):
        avatar(c, 1700, 740, 40, "AR", DIM, fi(t, E(ev, 3), 0.3) * 0.8, None, None)
        T(c, "ARTHUR · 7 AÑOS · EN CASA", 1420, 745, 28, 800, GRAY, fi(t, E(ev, 3) + 0.3))
    if t > E(ev, 4): stamp(c, "SALEN DE NUEVA YORK · 7 NOV", AMBER, 600, 790, t, E(ev, 4) + 1.0, 40, -0.02)
    src(c, "Museo Marítimo Nacional (RMG) · Smithsonian", t, 1.0, 842)

# ---------------------------------------------------------------- 5 log
def sc_log(c, t, ev, sd, geo=None):
    atlas(c, t); T(c, "EL ÚLTIMO REGISTRO", 960, 80, 60, 900, WHITE, fi(t, 0.1))
    pts = [mapxy(*PORTS["NY"]), (700, 560), mapxy(*PORTS["AZ"])]
    port(c, "NY", "NUEVA YORK", t, 0.3, WHITE, 50); port(c, "AZ", "AZORES", t, 0.6, WHITE, -50); port(c, "GEN", "GÉNOVA", t, 0.9, GRAY, -50)
    last = route(c, pts, clamp((t - 0.8) / 4.0), AMBER)
    if t > E(ev, 1):
        card(c, 140, 200, 600, 190, AMBER, fi(t, E(ev, 1), 0.3)); T(c, "CUADERNO DE BITÁCORA", 440, 260, 34, 900, AMBER, fi(t, E(ev, 1) + 0.1)); T(c, "25 NOV 1872 · MAÑANA", 440, 330, 42, 900, WHITE, fi(t, E(ev, 1) + 0.3))
    if t > E(ev, 2): pill(c, "≈ 6 MILLAS DE SANTA MARÍA (AZORES)", 900, 700, 36, ICE, t, E(ev, 2) + 0.3)
    if t > E(ev, 3):
        x, y = mapxy(*PORTS["AZ"]); rgba(c, RED, 1); c.set_line_width(10); c.move_to(x + 20, y - 4); c.line_to(x + 380, y + 90); c.stroke()
        slam(c, "NADA MÁS", 1300, 480, 110, t, E(ev, 3) + 0.2, 900, RED)
    if t > E(ev, 4): T(c, f"{int(count(t, E(ev, 4), 1.5, 0, 9))}–10 DÍAS", 1450, 270, 80, 900, WHITE, fi(t, E(ev, 4), 0.3)); T(c, "SIN NOTICIAS DEL BARCO", 1450, 340, 34, 800, GRAY, fi(t, E(ev, 4) + 0.8))
    src(c, "Museo Marítimo Nacional · Smithsonian", t, 1.0, 842)

# ---------------------------------------------------------------- 6 sighted
def sc_sighted(c, t, ev, sd, geo=None):
    sea(c, t, y0=650)
    mx = 1250 + 12 * math.sin(t * 0.5); ship(c, mx, 700 + wave_y(mx, t, 0, 6), 0.95, t, 1.0, 0.8, torn=True)
    dx = lerp(-300, 520, eio(t / 5)); ship(c, dx, 700 + wave_y(dx, t, 0, 6), 0.8, t + 1, 1.0, 1.0, flag=False, col=(0.35, 0.3, 0.3))
    T(c, "DEI GRATIA", dx, 260, 46, 900, WHITE, fi(t, 1.5)); T(c, "CAPITÁN DAVID MOREHOUSE", dx, 310, 30, 800, ICE, fi(t, 1.8))
    if t > E(ev, 1): pill(c, "4 O 5 DIC 1872", 960, 90, 56, AMBER, t, E(ev, 1) + 0.1); pill(c, "≈ 400 MILLAS AL ESTE DE LAS AZORES", 960, 180, 36, ICE, t, E(ev, 1) + 0.8)
    if t > E(ev, 2): pill(c, "RUMBO IRREGULAR", 1420, 330, 38, AMBER, t, E(ev, 2) + 0.2); pill(c, "NADIE RESPONDE", 1420, 410, 38, RED, t, E(ev, 2) + 2.4)
    if t > E(ev, 3):
        bx = lerp(620, 1100, eio((t - E(ev, 3)) / 4)); lifeboat(c, bx, 735 + wave_y(bx, t, 0, 6), 1.0, 1.0); person_i(c, bx - 20, 715, 0.8, WHITE); person_i(c, bx + 20, 715, 0.8, WHITE)
        T(c, "OLIVER DEVEAU · JOHN WRIGHT", 960, 830, 36, 900, WHITE, fi(t, E(ev, 3) + 0.2))
    if t > E(ev, 4): stamp(c, "BARCO VACÍO", RED, 960, 480, t, E(ev, 4) + 0.5, 70, -0.03)
    src(c, "Museo Marítimo Nacional · Smithsonian", t, 1.0, 842)

# ---------------------------------------------------------------- 7 found
def sc_found(c, t, ev, sd, geo=None):
    sea(c, t, y0=700); veil(c, 0.35)
    ship(c, 600 + 15 * math.sin(t * 0.5), 650, 1.45, t, 1.0, 0.8, torn=True, hatch=t > E(ev, 1))
    T(c, "DOCUMENTADO", 1400, 70, 54, 900, TEAL, fi(t, 0.1))
    items = [("ESCOTILLAS ABIERTAS", 1), ("≈1 M DE AGUA EN LA BODEGA", 2), ("UNA BOMBA DESMONTADA", 3), ("VELAS Y APAREJO DAÑADOS", 4), ("COMIDA Y AGUA PARA 6 MESES", 5)]
    for i, (lab, idx) in enumerate(items): row(c, lab, 1000, 130 + i * 110, 840, TEAL, t, E(ev, idx) + 0.1, 34, "ok")
    if t > E(ev, 5) + 4: stamp(c, "PERTENENCIAS EN SU SITIO", TEAL, 560, 120, t, E(ev, 5) + 4.0, 36, -0.02)
    src(c, "Smithsonian · Skeptoid · Museo Marítimo Nacional", t, 1.0, 842)

# ---------------------------------------------------------------- 8 missing
def sc_missing(c, t, ev, sd, geo=None):
    sea(c, t, y0=800, al=0.5); veil(c, 0.55)
    slam(c, "¿QUÉ FALTABA?", 960, 110, 90, t, 0.1, 900, WHITE)
    row(c, "BARCA AUXILIAR", 120, 220, 800, RED, t, E(ev, 1) + 0.1, 42, "x"); row(c, "PAPELES DEL BARCO", 120, 330, 800, RED, t, E(ev, 2) + 0.1, 42, "x")
    row(c, "INSTRUMENTOS DEL CAPITÁN (RMG)", 120, 440, 800, AMBER, t, E(ev, 2) + 3.0, 36, None)
    if t > E(ev, 3): pill(c, "SMITHSONIAN: CRONÓMETRO «POCO FIABLE»", 1380, 260, 34, ICE, t, E(ev, 3) + 0.2); pill(c, "LAS FUENTES NO COINCIDEN", 1380, 350, 34, AMBER, t, E(ev, 3) + 3.0)
    if t > E(ev, 4):
        c.save(); c.translate(1380, 560); c.rotate(-0.6); rgba(c, GRAY, fi(t, E(ev, 4), 0.3)); c.rectangle(-90, -5, 180, 10); c.fill(); c.rectangle(-95, -22, 10, 44); c.fill(); c.restore()
        T(c, "UNA ESPADA EN EL CAMAROTE", 1380, 650, 36, 900, WHITE, fi(t, E(ev, 4) + 0.2)); pill(c, "SIN SEÑALES CLARAS DE VIOLENCIA", 1380, 730, 34, TEAL, t, E(ev, 4) + 3.0)
    if t > E(ev, 5): stamp(c, "PARECE UN ABANDONO, NO UNA HUIDA", AMBER, 480, 640, t, E(ev, 5) + 0.3, 36, -0.02)
    src(c, "Museo Marítimo Nacional · Smithsonian", t, 1.0, 842)

# ---------------------------------------------------------------- 9 gib
def sc_gib(c, t, ev, sd, geo=None):
    atlas(c, t); T(c, "RUMBO A GIBRALTAR", 960, 80, 60, 900, WHITE, fi(t, 0.1))
    az = mapxy(*PORTS["AZ"]); gb = mapxy(*PORTS["GIB"])
    port(c, "AZ", "DONDE LO HALLARON", t, 0.3, AMBER, -50); port(c, "GIB", "GIBRALTAR", t, 0.6, WHITE, 60)
    route(c, [az, gb], clamp((t - 0.6) / 3.0), TEAL)
    if t > E(ev, 1): stamp(c, "13 DIC · LLEGAN (UN DÍA DESPUÉS)", TEAL, 960, 250, t, E(ev, 1) + 0.2, 38, -0.02)
    if t > E(ev, 2): pill(c, "TRIBUNAL DE SALVAMENTO", 960, 340, 44, AMBER, t, E(ev, 2) + 0.2)
    if t > E(ev, 3):
        x0, x1, y = 300, 1620, 640; rgba(c, DIM, 1); rrect(c, x0, y, x1 - x0, 36, 18); c.fill(); rgba(c, AMBER, 1); rrect(c, x0, y, (x1 - x0) * eo((t - E(ev, 3)) / 3.5), 36, 18); c.fill()
        T(c, "17 DIC 1872", x0, y - 40, 36, 900, WHITE, fi(t, E(ev, 3))); T(c, "25 FEB 1873", x1, y - 40, 36, 900, WHITE, fi(t, E(ev, 3) + 2.5))
    src(c, "Museo Marítimo Nacional", t, 1.0, 842)

# ---------------------------------------------------------------- 10 solly
def sc_solly(c, t, ev, sd, geo=None):
    sea(c, t, y0=820, al=0.4); veil(c, 0.55)
    avatar(c, 380, 300, 100, "SF", AMBER, fi(t, 0.1)); T(c, "FREDERICK SOLLY-FLOOD", 380, 460, 34, 900, WHITE, fi(t, 0.3)); T(c, "FISCAL GENERAL DE GIBRALTAR", 380, 505, 26, 700, GRAY, fi(t, 0.4))
    if t > E(ev, 1): card(c, 700, 190, 1100, 200, RED, fi(t, E(ev, 1), 0.3)); T(c, "SU TEORÍA", 1250, 245, 30, 900, RED, fi(t, E(ev, 1) + 0.1)); T(c, "LA TRIPULACIÓN MATÓ A LA FAMILIA Y HUYÓ", 1250, 320, 40, 900, WHITE, fi(t, E(ev, 1) + 0.5))
    if t > E(ev, 2):
        stamp(c, "SIN INDICIOS TRAS MÁS DE 3 MESES", TEAL, 1250, 470, t, E(ev, 2) + 0.2, 40, -0.02)
    if t > E(ev, 3): pill(c, "OPINIÓN, NO HECHO", 1250, 570, 44, AMBER, t, E(ev, 3) + 0.2)
    if t > E(ev, 4):
        cx, cy, R = 380, 680, 110; a = fi(t, E(ev, 4), 0.4)
        rgba(c, DIM, a); c.new_sub_path(); c.arc(cx, cy, R, 0, 6.2832); c.fill()
        rgba(c, AMBER, a); c.move_to(cx, cy); c.arc(cx, cy, R, -1.5708, -1.5708 + 6.2832 / 6 * eo((t - E(ev, 4)) / 1.2)); c.close_path(); c.fill()
        T(c, "1/6 DE 46.000 $", 760, 640, 44, 900, WHITE, a); T(c, "PARA LOS RESCATADORES (SEGURO DE BARCO Y CARGA)", 960, 710, 28, 700, GRAY, a)
    if t > E(ev, 5): stamp(c, "SIN EXPLICACIÓN OFICIAL", RED, 1250, 780, t, E(ev, 5) + 0.2, 44, -0.03)
    src(c, "Smithsonian Magazine · Museo Marítimo Nacional", t, 1.0, 842)

# ---------------------------------------------------------------- 11 menu
def sc_menu(c, t, ev, sd, geo=None):
    sea(c, t, y0=760, al=0.6); veil(c, 0.5)
    slam(c, "LAS TEORÍAS", 960, 230, 130, t, 0.1, 900, WHITE)
    for i, lab in enumerate(["EL CRIMEN", "EL MAR", "EL ALCOHOL", "EL ABANDONO PREVENTIVO"]): pill(c, lab, 960, 400 + i * 95, 46, [RED, ICE, AMBER, TEAL][i], t, 0.7 + i * 0.5)
    if t > E(ev, 1): stamp(c, "PRIMERO: LO QUE NUNCA OCURRIÓ", RED, 960, 800, t, E(ev, 1) + 0.2, 44, -0.02)

# ---------------------------------------------------------------- 12 myths
def sc_myths(c, t, ev, sd, geo=None):
    sky(c); veil(c, 0.2)
    if t < E(ev, 3) - 0.1:
        for i, lab in enumerate(["EL TÉ SEGUÍA CALIENTE", "LA MESA ESTABA SERVIDA", "EL BARCO ENTRÓ SOLO EN GIBRALTAR"]):
            row(c, lab, 360, 180 + i * 150, 1200, AMBER, t, E(ev, 0) + 0.4 + i * 1.6, 44); xmark(c, 400, 222 + i * 150, 22, t, E(ev, 1) + 0.4 + i * 0.8)
        if t > E(ev, 1): slam(c, "NO CONSTA EN LOS DOCUMENTOS", 960, 700, 70, t, E(ev, 1) + 0.2, 900, RED)
    else:
        card(c, 220, 150, 640, 560, AMBER, fi(t, E(ev, 2) - 0.3, 0.3)); a = fi(t, E(ev, 2) - 0.3, 0.3)
        T(c, "CORNHILL MAGAZINE", 540, 230, 44, 900, AMBER, a); T(c, "1884", 540, 330, 150, 900, WHITE, a); T(c, "«La declaración de J. Habakuk Jephson»", 540, 460, 28, 700, ICE, a); T(c, "PUBLICADO SIN FIRMA", 540, 520, 30, 800, GRAY, a)
        if t > E(ev, 3): pill(c, "AUTOR: ARTHUR CONAN DOYLE", 1330, 220, 42, WHITE, t, E(ev, 3) + 0.2); pill(c, "ANTES DE SHERLOCK HOLMES", 1330, 310, 36, ICE, t, E(ev, 3) + 1.8)
        if t > E(ev, 4):
            stamp(c, "FICCIÓN", RED, 1330, 430, t, E(ev, 4) + 0.2, 70, -0.04)
            pill(c, "«MARIE CELESTE»", 1330, 540, 40, AMBER, t, E(ev, 4) + 1.4); pill(c, "HALLAZGO MOVIDO UN AÑO", 1330, 620, 36, GRAY, t, E(ev, 4) + 2.8)
        if t > E(ev, 5): pill(c, "MESA SERVIDA · TÉ HIRVIENDO: SALEN DEL CUENTO", 960, 780, 38, TEAL, t, E(ev, 5) + 0.3)
    src(c, "Skeptoid (ep. 289) · History Today · Smithsonian", t, 1.0, 842)

# ---------------------------------------------------------------- 13 hoax
def sc_hoax(c, t, ev, sd, geo=None):
    sky(c); veil(c, 0.35)
    for i, (yr, nm) in enumerate([("1913", "TESTIMONIO DE «FOSDYK»"), ("AÑOS 20", "TESTIMONIO DE «PEMBERTON»")]):
        x = 260 + i * 760; a = fi(t, E(ev, 0) + 0.3 + i * 2.0, 0.3)
        card(c, x, 190, 640, 420, GRAY, a); T(c, yr, x + 320, 290, 90, 900, WHITE, a); T(c, nm, x + 320, 380, 34, 800, ICE, a)
        for k in range(4): rgba(c, GRAY, 0.4 * a); c.rectangle(x + 60, 440 + k * 30, 520 - (k % 2) * 90, 8); c.fill()
        if t > E(ev, 1) + i * 2.2: stamp(c, "FALSIFICACIÓN", RED, x + 320, 520, t, E(ev, 1) + i * 2.2, 46, -0.1 + i * 0.12)
    if t > E(ev, 1) + 4.4: pill(c, "UN AUTOR USÓ LA FOTO DE SU PADRE COMO «TESTIGO»", 960, 680, 36, AMBER, t, E(ev, 1) + 4.4)
    if t > E(ev, 2): stamp(c, "MÁS DE UN SIGLO DE FICCIÓN MEZCLADA CON HECHOS", AMBER, 960, 770, t, E(ev, 2) + 0.2, 36, -0.02)
    src(c, "Skeptoid (ep. 289)", t, 1.0, 842)

# ---------------------------------------------------------------- 14 crime
def sc_crime(c, t, ev, sd, geo=None):
    sea(c, t, y0=820, al=0.5); veil(c, 0.55)
    T(c, "TEORÍA 1 · UN CRIMEN", 960, 80, 62, 900, RED, fi(t, 0.1))
    for i, lab in enumerate(["SIN SANGRE", "SIN FORCEJEO", "CARGA Y OBJETOS: INTACTOS"]): row(c, lab, 140, 180 + i * 110, 820, TEAL, t, E(ev, 1) + 0.2 + i * 1.5, 42, "ok")
    if t > E(ev, 2):
        card(c, 1000, 180, 780, 230, AMBER, fi(t, E(ev, 2), 0.3)); T(c, "HERMANOS LORENZEN · MARINEROS ALEMANES", 1390, 240, 30, 900, AMBER, fi(t, E(ev, 2) + 0.1))
        T(c, "SUS PERTENENCIAS NO APARECIERON", 1390, 300, 34, 800, WHITE, fi(t, E(ev, 2) + 0.6)); T(c, "UN DESCENDIENTE: LAS PERDIERON EN OTRO NAUFRAGIO", 1390, 360, 24, 700, ICE, fi(t, E(ev, 2) + 3.0))
    if t > E(ev, 3): row(c, "FRAUDE DE SEGUROS · NO HABRÍA SALIDO A CUENTA", 140, 560, 1100, AMBER, t, E(ev, 3) + 0.3, 36, "x")
    if t > E(ev, 4): stamp(c, "SIN PRUEBAS · CASI NADIE LA DEFIENDE", RED, 960, 760, t, E(ev, 4) + 0.2, 46, -0.02)
    src(c, "Smithsonian · Skeptoid", t, 1.0, 842)

# ---------------------------------------------------------------- 15 sea
def sc_sea(c, t, ev, sd, geo=None):
    sea(c, t, y0=560, amp=40, al=1.0); veil(c, 0.2)
    T(c, "TEORÍA 2 · ALGO DEL MAR", 960, 80, 62, 900, ICE, fi(t, 0.1))
    a = fi(t, E(ev, 0) + 0.6, 0.4)
    if a > 0:  # tromba
        rgba(c, FOAM, 0.6 * a); c.move_to(360, 200); c.line_to(560, 200); c.line_to(480, 560); c.line_to(440, 560); c.close_path(); c.fill(); T(c, "TROMBA MARINA", 460, 640, 34, 900, WHITE, a)
    a = fi(t, E(ev, 0) + 2.4, 0.4)
    if a > 0:
        rgba(c, FOAM, 0.7 * a); c.move_to(780, 560); c.curve_to(860, 260, 1100, 260, 1180, 560); c.curve_to(1100, 400, 860, 400, 780, 560); c.fill(); T(c, "OLA GIGANTE", 980, 640, 34, 900, WHITE, a)
    a = fi(t, E(ev, 0) + 4.2, 0.4)
    if a > 0:
        rgba(c, AMBER, 0.8 * a); c.set_line_width(8)
        for k in range(4): c.arc(1500, 560, 40 + k * 55, 3.4, 6.0); c.stroke()
        T(c, "SEÍSMO SUBMARINO", 1500, 640, 34, 900, WHITE, a)
    if t > E(ev, 1): stamp(c, "NINGÚN DAÑO LO RESPALDA", TEAL, 960, 740, t, E(ev, 1) + 0.2, 44, -0.02)
    if t > E(ev, 2): pill(c, "MONSTRUOS MARINOS", 480, 300, 38, RED, t, E(ev, 2) + 0.2); pill(c, "EXTRATERRESTRES", 1440, 300, 38, RED, t, E(ev, 2) + 1.4)
    if t > E(ev, 3): stamp(c, "ESPECULACIÓN SIN PRUEBAS", RED, 960, 830, t, E(ev, 3) + 0.2, 52, -0.03)

# ---------------------------------------------------------------- 16 alcohol
def sc_alcohol(c, t, ev, sd, geo=None):
    sea(c, t, y0=840, al=0.5); veil(c, 0.5)
    T(c, "TEORÍA 3 · EL ALCOHOL", 960, 70, 62, 900, AMBER, fi(t, 0.1))
    for i in range(20):
        bx = 330 + (i % 10) * 140; by = 250 + (i // 10) * 120; empty = i < 9 and t > E(ev, 1)
        barrel(c, bx, by, 1.2, fi(t, 0.4 + i * 0.05, 0.2), (0.62, 0.2, 0.15) if empty else (0.55, 0.36, 0.2), glow=0.8 * fi(t, E(ev, 1), 0.4) if empty else 0.0)
    if t > E(ev, 1): pill(c, "9 BARRILES VACÍOS · ROBLE ROJO", 960, 470, 46, RED, t, E(ev, 1) + 0.3)
    if t > E(ev, 2):
        r = random.Random(4)
        for i in range(40):
            px = 300 + r.random() * 1320; py = 560 - ((t - E(ev, 2)) * (40 + r.random() * 50) + r.random() * 200) % 220
            rgba(c, (0.8, 1.0, 0.85), 0.35 * fi(t, E(ev, 2), 0.5)); c.new_sub_path(); c.arc(px, py, 4 + r.random() * 6, 0, 6.2832); c.fill()
        pill(c, "FUGAS → VAPORES EN LA BODEGA CERRADA", 960, 600, 40, TEAL, t, E(ev, 2) + 0.4)
    if t > E(ev, 3): pill(c, "¿CHISPA O RUIDO PARECIDO A UNA EXPLOSIÓN?", 960, 690, 38, AMBER, t, E(ev, 3) + 0.3)
    if t > E(ev, 4): slam(c, "TAPAS LEVANTADAS", 960, 780, 66, t, E(ev, 4) + 0.3, 900, WHITE)
    src(c, "Smithsonian · Skeptoid · elDiario.es", t, 1.0, 842)

# ---------------------------------------------------------------- 17 sella
def labbox(c, x, y, w, h, col, al=1.0): rgba(c, DIM, al); rrect(c, x, y, w, h, 14); c.fill(); rgba(c, col, al); c.set_line_width(5); rrect(c, x, y, w, h, 14); c.stroke()
def sc_sella(c, t, ev, sd, geo=None):
    sky(c); veil(c, 0.3)
    T(c, "2006 · ANDREA SELLA (UCL)", 960, 70, 56, 900, WHITE, fi(t, 0.1))
    if t > E(ev, 1) - 0.1:
        a = fi(t, E(ev, 1), 0.4); labbox(c, 160, 190, 760, 420, ICE, a)
        for i in range(6):
            for j in range(3): rgba(c, SAIL, 0.9 * a); rrect(c, 190 + i * 118, 450 - j * 90, 98, 78, 8); c.fill()
        fl = clamp(1 - abs(t - (E(ev, 2) + 0.4)) / 0.5) if t > E(ev, 2) else 0
        if fl > 0:
            g = cairo.RadialGradient(540, 400, 10, 540, 400, 420); g.add_color_stop_rgba(0, 1, 0.9, 0.5, 0.95 * fl); g.add_color_stop_rgba(1, 1, 0.5, 0.1, 0); c.set_source(g); c.rectangle(160, 190, 760, 420); c.fill()
        T(c, "RÉPLICA DE LA BODEGA · CUBOS DE PAPEL", 540, 650, 30, 800, ICE, a)
    if t > E(ev, 2): pill(c, "ONDA DE PRESIÓN · LLAMARADA BREVE", 1370, 230, 36, AMBER, t, E(ev, 2) + 0.2); pill(c, "SIN HOLLÍN NI QUEMADURAS", 1370, 320, 38, TEAL, t, E(ev, 2) + 2.6)
    if t > E(ev, 3): pill(c, "ENCAJA CON UN BARCO SIN MARCAS DE FUEGO", 1370, 410, 32, TEAL, t, E(ev, 3) + 0.2)
    if t > E(ev, 4):
        row(c, "BUTANO ≠ ALCOHOL", 1000, 500, 820, RED, t, E(ev, 4) + 0.3, 40, "x"); row(c, "PAPEL ≠ MADERA", 1000, 600, 820, RED, t, E(ev, 4) + 1.6, 40, "x"); row(c, "LA CHISPA: SIN EVIDENCIA", 1000, 700, 820, RED, t, E(ev, 4) + 3.0, 36, "x")
    if t > E(ev, 5): stamp(c, "«MÁS CONVINCENTE» ≠ DEMOSTRADA", AMBER, 540, 760, t, E(ev, 5) + 0.3, 36, -0.02)
    src(c, "UCL News (2006) · Skeptoid", t, 1.0, 842)

# ---------------------------------------------------------------- 18 manch
def sc_manch(c, t, ev, sd, geo=None):
    sky(c); veil(c, 0.3)
    T(c, "UNIVERSIDAD DE MANCHESTER · MAQUETA 1:18", 960, 70, 52, 900, WHITE, fi(t, 0.1))
    labbox(c, 160, 190, 760, 380, TEAL, fi(t, E(ev, 0) + 0.8, 0.4))
    hot = eo((t - E(ev, 2)) / 2.0) if t > E(ev, 2) else 0.0
    if t > E(ev, 1):  # termómetro
        a = fi(t, E(ev, 1), 0.3); rgba(c, DIM, a); rrect(c, 1000, 200, 60, 340, 30); c.fill()
        rgba(c, (0.3 + 0.7 * hot, 0.6 - 0.3 * hot, 1.0 - 0.8 * hot), a); rrect(c, 1006, 540 - 330 * (0.25 + 0.7 * hot), 48, 330 * (0.25 + 0.7 * hot), 24); c.fill()
        T(c, "ETANOL FRÍO + CHISPA", 1450, 260, 40, 900, ICE, a); T(c, "→ NO PASA NADA", 1450, 320, 40, 900, WHITE, a)
    if t > E(ev, 2):
        T(c, "CALOR + CHISPA", 1450, 420, 40, 900, AMBER, fi(t, E(ev, 2), 0.3)); T(c, "→ EXPLOSIÓN BREVE", 1450, 480, 40, 900, RED, fi(t, E(ev, 2) + 0.4, 0.3))
        fl = clamp(1 - abs(t - (E(ev, 2) + 1.6)) / 0.5)
        if fl > 0: g = cairo.RadialGradient(540, 420, 10, 540, 420, 380); g.add_color_stop_rgba(0, 1, 0.9, 0.5, 0.95 * fl); g.add_color_stop_rgba(1, 1, 0.5, 0.1, 0); c.set_source(g); c.rectangle(160, 190, 760, 380); c.fill()
        lift = 40 * eo((t - E(ev, 2) - 1.6) / 0.4) if t > E(ev, 2) + 1.6 else 0
        rgba(c, WOOD, 1); rrect(c, 400, 195 - lift, 280, 22, 6); c.fill()
    if t > E(ev, 3): pill(c, "SIN QUEMADURAS EN LA MADERA", 540, 640, 42, TEAL, t, E(ev, 3) + 0.2)
    if t > E(ev, 4):
        pill(c, "ES UNA MAQUETA PEQUEÑA", 560, 730, 36, AMBER, t, E(ev, 4) + 0.3); pill(c, "SIN DATOS DE TEMPERATURA NI CHISPA REALES", 1220, 730, 34, AMBER, t, E(ev, 4) + 2.5); stamp(c, "POSIBLE EXPLICACIÓN, NO CONCLUSIÓN", RED, 960, 800, t, E(ev, 4) + 5.0, 38, -0.02)
    src(c, "elDiario.es (cita Chemistry World) · Skeptoid", t, 1.0, 842)

# ---------------------------------------------------------------- 19 drift
def sc_drift(c, t, ev, sd, geo=None):
    sky(c); veil(c, 0.3)
    if t < E(ev, 4) - 0.1:
        T(c, "TEORÍA 4 · ABANDONO PREVENTIVO", 960, 70, 56, 900, TEAL, fi(t, 0.1))
        # sección del casco con agua
        labbox(c, 160, 180, 760, 420, TEAL, 1.0)
        lvl = 150 + 90 * clamp((t - E(ev, 3)) / 6) if t > E(ev, 3) else 60
        rgba(c, (0.1, 0.3, 0.6), 0.85); c.rectangle(166, 600 - lvl, 748, lvl - 6); c.fill()
        if t > E(ev, 2):
            for i in range(14): rgba(c, (0.1, 0.1, 0.1), 0.9); c.new_sub_path(); c.arc(300 + (i % 7) * 60, 540 - (i // 7) * 30, 14, 0, 6.2832); c.fill()
        T(c, "CARBÓN Y RESTOS → BOMBAS ATASCADAS", 540, 650, 28, 800, WHITE, fi(t, E(ev, 2) + 0.3))
        pill(c, "ANNE MACGREGOR (DESDE 2002)", 1370, 200, 36, ICE, t, E(ev, 1) + 0.3)
        if t > E(ev, 2): pill(c, "BARCO RECIÉN REFORMADO · ANTES CARBÓN", 1370, 300, 32, AMBER, t, E(ev, 2) + 0.2)
        if t > E(ev, 3): pill(c, "SIN PODER MEDIR EL AGUA…", 1370, 400, 36, AMBER, t, E(ev, 3) + 0.2); pill(c, "…¿ORDENÓ ABANDONAR POR PRECAUCIÓN?", 1370, 480, 34, TEAL, t, E(ev, 3) + 2.4)
        if t > E(ev, 0): stamp(c, "HIPÓTESIS", AMBER, 1370, 650, t, E(ev, 0) + 0.3, 50, -0.03)
    else:
        atlas(c, t, 0.9); T(c, "PHIL RICHARDSON · WOODS HOLE", 960, 80, 52, 900, WHITE, fi(t, E(ev, 4))); port(c, "AZ", "AZORES", t, E(ev, 4) + 0.3, WHITE, -50)
        az = mapxy(-27, 38.5); a2 = (az[0] + 120, az[1] - 20)
        rgba(c, AMBER, 1); c.new_sub_path(); c.arc(az[0] - 200, az[1] + 20, 12, 0, 6.2832); c.fill(); T(c, "POSICIÓN ESTIMADA", az[0] - 200, az[1] + 70, 28, 800, AMBER, fi(t, E(ev, 5)))
        route(c, [(az[0] - 200, az[1] + 20), (az[0] - 60, az[1] - 10), a2], clamp((t - E(ev, 4) - 1) / 4), TEAL)
        T(c, "DERIVA POSIBLE SIN TRIPULACIÓN (DATOS DE VIENTOS Y CORRIENTES)", 960, 230, 32, 800, TEAL, fi(t, E(ev, 4) + 1.0))
        if t > E(ev, 5): pill(c, "≈120 MILLAS AL OESTE · CRONÓMETRO DEFECTUOSO", 960, 700, 38, AMBER, t, E(ev, 5) + 0.3)
    src(c, "Smithsonian Magazine", t, 1.0, 842)

# ---------------------------------------------------------------- 20 open
def sc_open(c, t, ev, sd, geo=None):
    sea(c, t, y0=760, al=0.8); veil(c, 0.45)
    slam(c, "¿RESUELTO?", 960, 200, 180, t, 0.2, 900, WHITE)
    if t > E(ev, 0) + 1.2: slam(c, "NO", 960, 370, 170, t, E(ev, 0) + 1.2, 900, RED)
    if t > E(ev, 1):
        for i, lab in enumerate(["¿EXPLOSIÓN?", "¿MIEDO AL AGUA?", "¿ALGO QUE NADIE ANOTÓ?"]): pill(c, lab, 960, 585 + i * 90, 44, AMBER, t, E(ev, 1) + 0.3 + i * 1.8)
    if t > E(ev, 2): stamp(c, "NI CUERPOS, NI BARCA, NI UNA PISTA", GRAY, 960, 505, t, E(ev, 2) + 0.2, 38, -0.02)
    if t > E(ev, 3): pill(c, "10 PERSONAS · UNA NIÑA DE 2 AÑOS", 960, 835, 40, WHITE, t, E(ev, 3) + 0.3)

# ---------------------------------------------------------------- 21 facts
def sc_facts(c, t, ev, sd, geo=None):
    sea(c, t, y0=800, al=0.5); veil(c, 0.55)
    cols = [("DOCUMENTADO", TEAL, ["Barco intacto", "Barca desaparecida", "Sin violencia aparente", "Tribunal: sin delito"], 0, icon_check),
            ("HIPÓTESIS", AMBER, ["Vapores de alcohol", "Abandono preventivo", "Ninguna demostrada", ""], 1, icon_bang),
            ("ESPECULACIÓN", RED, ["Piratas · motín", "Monstruos marinos", "El té de Conan Doyle", ""], 2, icon_quote)]
    for i, (ti, col, items, idx, ic) in enumerate(cols):
        x = 340 + i * 620; a = fi(t, E(ev, idx) + 0.1, 0.4)
        if a <= 0: continue
        card(c, x - 280, 130, 560, 640, col, a); ic(c, x, 230, 1.5, col, a); T(c, ti, x, 340, 52, 900, col, a)
        for k, it in enumerate(items): T(c, it, x, 440 + k * 70, 38, 700, WHITE, a * fi(t, E(ev, idx) + 0.5 + k * 0.7, 0.3))

# ---------------------------------------------------------------- 22 outro
def sc_outro(c, t, ev, sd, geo=None):
    sea(c, t, y0=800, al=0.7); veil(c, 0.35)
    radar(c, 960, 430, 330, t + 5, 0.8, 0.12, TEAL)
    T(c, "BAJO RADAR", 960, 430, 100, 900, WHITE, fi(t, 0.2))
    T(c, "10 PERSONAS · 1 BARCO VACÍO · 154 AÑOS DE PREGUNTAS", 960, 660, 36, 800, ICE, fi(t, 0.8))
    if t > E(ev, 1): pill(c, "¿QUÉ TEORÍA TE CONVENCE? · COMENTA", 960, 740, 44, WHITE, t, E(ev, 1) + 0.2)
    if t > E(ev, 2): pill(c, "SUSCRÍBETE · MAÑANA 20:00", 960, 830, 56, AMBER, t, E(ev, 2) + 0.2)

SCENES = dict(hook=sc_hook, ship=sc_ship, cargo=sc_cargo, crew=sc_crew, log=sc_log, sighted=sc_sighted, found=sc_found, missing=sc_missing,
              gib=sc_gib, solly=sc_solly, menu=sc_menu, myths=sc_myths, hoax=sc_hoax, crime=sc_crime, sea=sc_sea, alcohol=sc_alcohol,
              sella=sc_sella, manch=sc_manch, drift=sc_drift, open=sc_open, facts=sc_facts, outro=sc_outro)

def sfx_for(sid, ev, sd):
    out = [(0.0, "hit")]
    for i in range(1, len(ev)): out.append((ev[i] - 0.05, "ping" if i % 2 else "whoosh"))
    if sid in ("hook", "sighted", "hoax", "crime", "open", "sea"): out.append((ev[-1] + 0.1, "stamp"))
    return out
