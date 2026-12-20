import os, math, random
os.environ.setdefault("BR_W", "1080"); os.environ.setdefault("BR_H", "1920")
from engine import *
from scenes_ss import Tf, slamf, pillf, fi, fo, veil, stars, CX
from scenes_dya import tent, person, snow, ICE, SNOW, NIGHT, ORANGE

WARM = (1.0, 0.62, 0.25); STONE = (0.55, 0.5, 0.45)

def dancer(c, x, y, s, t, ph, col, al=1.0):
    sw = math.sin(t * 6 + ph); sw2 = math.sin(t * 6 + ph + 1.7)
    rgba(c, col, al); c.set_line_width(7 * s); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.new_sub_path(); c.arc(x + sw * 6 * s, y - 70 * s, 13 * s, 0, 6.2832); c.fill()
    c.move_to(x + sw * 6 * s, y - 56 * s); c.line_to(x, y - 12 * s); c.stroke()
    c.move_to(x + sw * 4 * s, y - 46 * s); c.line_to(x + (28 + sw2 * 14) * s, y - (60 + sw * 20) * s); c.stroke()
    c.move_to(x + sw * 4 * s, y - 46 * s); c.line_to(x - (28 + sw * 14) * s, y - (56 + sw2 * 20) * s); c.stroke()
    c.move_to(x, y - 12 * s); c.line_to(x + (14 + sw * 12) * s, y + 30 * s); c.stroke()
    c.move_to(x, y - 12 * s); c.line_to(x - (14 + sw2 * 12) * s, y + 30 * s); c.stroke()

def cobbles(c, y0=1050):
    rgba(c, (0.13, 0.11, 0.1), 1); c.rectangle(0, y0, W, H - y0); c.fill()
    rgba(c, (0.22, 0.19, 0.17), 1)
    for r in range(6):
        for k in range(9): rrect(c, k * 130 + (r % 2) * 60 - 20, y0 + 10 + r * 40, 110, 28, 8); c.fill()

# ============================ Danza 1518
def D_hook(c, t, ev, sd, geo=None):
    stars(c, t, 0.4, 0); veil(c, 0.1); cobbles(c)
    g = cairo.RadialGradient(CX, 850, 20, CX, 850, 700); g.add_color_stop_rgba(0, 1, 0.7, 0.3, 0.35); g.add_color_stop_rgba(1, 1, 0.7, 0.3, 0); c.set_source(g); c.paint()
    slamf(c, "1518", CX, 260, 330, t, 0.0, 900, 900, WHITE)
    pillf(c, "JULIO · ESTRASBURGO", CX, 470, 54, WARM, t, 0.8)
    dancer(c, CX, 960, 3.2, t, 0.0, WHITE, fi(t, 1.0, 0.4))
    slamf(c, "NO PUEDE PARAR", CX, 1180, 100, t, 3.6, 980, 900, RED)
def D_troffea(c, t, ev, sd, geo=None):
    stars(c, t, 0.3, 0); cobbles(c)
    dancer(c, CX, 930, 3.0, t, 0.0, WHITE)
    d = int(count(t, 0.3, 3.0, 0, 6))
    T(c, f"DÍA {max(1, d)}", CX, 220, 190, 900, WARM, fi(t, 0.1, 0.2))
    pillf(c, "FRAU TROFFEA", CX, 400, 66, WHITE, t, 0.5)
    pillf(c, "SEGÚN HISTORY.COM", CX, 1150, 44, GRAY, t, 2.8)
def D_crowd(c, t, ev, sd, geo=None):
    stars(c, t, 0.3, 0); cobbles(c)
    n = int(count(t, 0.2, 3.2, 1, 400))
    r = random.Random(9)
    for i in range(min(n, 120)):
        x = 80 + r.random() * 920; y = 600 + r.random() * 560; s = 0.8 + (y - 600) / 560 * 1.0
        dancer(c, x, y, s * 0.75, t, r.random() * 6, (0.95, 0.9, 0.85) if i % 3 else WARM, fi(t, 0.2 + i * 0.02, 0.3))
    T(c, f"{n}", CX, 240, 280, 900, WHITE, 1.0)
    T(c, "BAILARINES", CX, 400, 80, 900, WARM, 1.0)
    pillf(c, "SEGÚN NATIONAL GEOGRAPHIC", CX, 1200, 44, GRAY, t, 3.0)
def D_city(c, t, ev, sd, geo=None):
    stars(c, t, 0.3, 0); cobbles(c)
    rgba(c, (0.35, 0.22, 0.12), 1); c.rectangle(140, 760, 800, 40); c.fill(); c.rectangle(180, 800, 30, 250); c.fill(); c.rectangle(870, 800, 30, 250); c.fill()
    for i in range(3): dancer(c, 330 + i * 210, 740, 1.7, t, i * 1.3, WHITE)
    for i in range(3):
        a = fi(t, 1.4, 0.4); x = 260 + i * 270; y = 640 - ((t * 60 + i * 40) % 120)
        rgba(c, WARM, a * (1 - ((t * 60 + i * 40) % 120) / 120)); c.new_sub_path(); c.arc(x, y, 14, 0, 6.2832); c.fill(); c.rectangle(x + 12, y - 54, 5, 54); c.fill()
    slamf(c, "UN ESCENARIO", CX, 240, 110, t, 1.4, 980, 900, WHITE)
    pillf(c, "Y MÚSICOS", CX, 380, 70, WARM, t, 2.6)
    pillf(c, "«SANGRE CALIENTE» · SEGÚN LOS MÉDICOS", CX, 1130, 40, ICE, t, 0.3)
    pillf(c, "AGOTAMIENTO E INFARTOS", CX, 1210, 46, RED, t, 5.5)
def D_ques(c, t, ev, sd, geo=None):
    stars(c, t, 0.5, t * 5); veil(c, 0.1)
    card(c, 90, 330, 420, 460, WARM, fi(t, 0.4, 0.3)); card(c, 570, 330, 420, 460, ICE, fi(t, 0.8, 0.3))
    T(c, "HONGO", 300, 520, 58, 900, WARM, fi(t, 0.5)); T(c, "EN EL CENTENO", 300, 590, 34, 800, WHITE, fi(t, 0.5))
    T(c, "HISTERIA", 780, 520, 58, 900, ICE, fi(t, 0.9)); T(c, "COLECTIVA", 780, 590, 58, 900, ICE, fi(t, 0.9))
    slamf(c, "¿CUÁL?", CX, 190, 170, t, 0.1, 980, 900, WHITE)
    if t > 2.4: stamp(c, "SIN CONFIRMAR", AMBER, CX, 900, t, 2.4, 56, -0.03)
    if t > 6.0:
        radar(c, CX, 1050, 200, t + 5, 0.6, 0.12, TEAL)
        pillf(c, "@bajoradar_es", CX, 1180, 56, TEAL, t, 6.2)

# ============================ Teaser Diátlov
def groundv(c, y0=1000, y1=1180, col=(0.82, 0.88, 0.97)):
    rgba(c, col, 1); c.move_to(0, y0); c.line_to(W, y1); c.line_to(W, 1400); c.line_to(0, 1400); c.close_path(); c.fill()
def T_hook(c, t, ev, sd, geo=None):
    stars(c, t, 0.5, 0); snow(c, t, 1.0, 120, 140, 1350)
    groundv(c, 1000, 1160)
    tent(c, 540, 1090, 2.3, 1.0, cut=fi(t, 0.8, 0.6))
    n = int(count(t, 0, 1.0, 0, 9))
    T(c, f"{n}", CX, 330, 460, 900, WHITE, 1.0)
    T(c, "PERSONAS", CX, 560, 90, 900, ICE, fi(t, 0.4))
    if t > 1.3: pillf(c, "TIENDA CORTADA DESDE DENTRO", CX, 760, 52, RED, t, 1.6)
    if t > 3.0: slamf(c, "-25 °C", CX, 900, 150, t, 3.2, 980, 900, ICE)
def T_run(c, t, ev, sd, geo=None):
    veil(c, 0.0); snow(c, t, 1.0, 200, 170, 1350); groundv(c, 700, 1000)
    tent(c, 200, 740, 0.9, 1.0)
    for k in range(9):
        for j in range(int(clamp((t - 0.4) / 4.0) * 26)):
            u = j / 26; x = 260 + u * 700; y = 760 + u * 240 + (k - 4) * 12 + math.sin(u * 6 + k) * 6
            rgba(c, AMBER, 0.85); c.new_sub_path(); c.arc(x, y, 6, 0, 6.2832); c.fill()
    slamf(c, "1 FEB 1959", CX, 220, 120, t, 0.1, 980, 900, WHITE)
    pillf(c, "MONTES URALES", CX, 360, 58, ICE, t, 0.8)
    pillf(c, "EN CALCETINES · DESCALZOS", CX, 1140, 52, AMBER, t, 2.4)
    pillf(c, "HACIA EL BOSQUE", CX, 1230, 52, WHITE, t, 4.4)
def T_found(c, t, ev, sd, geo=None):
    rgba(c, NIGHT, 1); c.rectangle(0, 0, W, H); c.fill(); snow(c, t, 0.4, 20, 60, 1350)
    rgba(c, SNOW, 0.95); c.rectangle(0, 480, W, 600); c.fill()
    rgba(c, (0.55, 0.65, 0.8), 1); c.rectangle(0, 480, W, 6); c.fill()
    rgba(c, (0.2, 0.15, 0.12), 1); c.rectangle(0, 1080, W, 120); c.fill()
    T(c, "5", 300, 250, 300, 900, ICE, fi(t, 0.2)); pillf(c, "MURIERON DE FRÍO", 300, 400, 38, ICE, t, 0.6, 520)
    T(c, "4", 780, 250, 300, 900, AMBER, fi(t, 2.4)); pillf(c, "BAJO LA NIEVE", 780, 400, 38, AMBER, t, 2.8, 520)
    if t > 2.6:
        a = fi(t, 2.8, 0.5); rgba(c, (0.1, 0.15, 0.3), a); c.set_line_width(5); c.move_to(900, 486); c.line_to(900, 1080); c.stroke()
        T(c, "≈ 4 M", 960, 800, 60, 900, (0.1, 0.15, 0.3), a, 1.0, "rc")
        for i in range(4): person(c, 200 + i * 90, 1060, 1.5, (0.2, 0.25, 0.4), fi(t, 3.0 + i * 0.3, 0.3))
    pillf(c, "ALGUNOS, CON LESIONES GRAVES", CX, 1230, 46, RED, t, 5.4)
def T_case(c, t, ev, sd, geo=None):
    veil(c, 0.0); snow(c, t, 0.7, 40, 80, 1350)
    ang = math.radians(20); x0, y0 = 60, 640
    rgba(c, (0.6, 0.7, 0.85), 1); c.move_to(x0, y0); c.line_to(1020, y0 + 960 * math.tan(ang)); c.line_to(1020, 1250); c.line_to(x0, 1250); c.close_path(); c.fill()
    slamf(c, "2020 · CASO CERRADO", CX, 200, 100, t, 0.1, 980, 900, WHITE)
    stamp(c, "CAUSA: UN ALUD", TEAL, CX, 380, t, 0.9, 62, -0.03)
    pillf(c, "LADERA SUAVE", CX, 520, 58, AMBER, t, 3.0)
    pillf(c, "SIN NEVADAS ESA NOCHE", CX, 610, 52, AMBER, t, 4.6)
    T(c, "?", 700, 880, 380, 900, (0.2, 0.28, 0.45), fi(t, 5.2, 0.3) * 0.9)
def T_ques(c, t, ev, sd, geo=None):
    stars(c, t, 0.5, t * 5); veil(c, 0.1)
    slamf(c, "¿UN ALUD", CX, 250, 150, t, 0.1, 980, 900, WHITE)
    slamf(c, "HORAS DESPUÉS?", CX, 420, 120, t, 0.9, 980, 900, AMBER)
    slamf(c, "SIN DEJAR RASTRO", CX, 570, 90, t, 1.8, 980, 900, RED)
    pillf(c, "LA RESPUESTA: VÍDEO COMPLETO", CX, 820, 54, TEAL, t, 4.2)
    pillf(c, "ENLACE EN EL 1ER COMENTARIO", CX, 920, 44, WHITE, t, 5.4)
    radar(c, CX, 1130, 160, t + 5, 0.5, 0.12, TEAL)

SD_ = dict(hook=D_hook, troffea=D_troffea, crowd=D_crowd, city=D_city, ques=D_ques)
ST_ = dict(hook=T_hook, run=T_run, found=T_found, case=T_case, ques=T_ques)
# ============================ Hessdalen
def valley(c, t, y0=1180):
    sk = cairo.LinearGradient(0, 0, 0, 1400); sk.add_color_stop_rgb(0, 0.01, 0.03, 0.08); sk.add_color_stop_rgb(1, 0.06, 0.12, 0.16); c.set_source(sk); c.rectangle(0, 0, W, 1400); c.fill()
    r = random.Random(5)
    for i, (col, amp, yy) in enumerate([((0.05, 0.09, 0.12), 260, y0 - 120), ((0.03, 0.06, 0.08), 200, y0 + 20)]):
        rgba(c, col, 1); c.move_to(0, 1400)
        for x in range(0, W + 60, 60): c.line_to(x, yy - amp * (0.5 + 0.5 * math.sin(x / 190.0 + i * 2.1)) * 0.8 - r.random() * 18)
        c.line_to(W, 1400); c.close_path(); c.fill()
def orb(c, x, y, rad, al=1.0, col=(0.75, 1.0, 0.85)):
    g = cairo.RadialGradient(x, y, 2, x, y, rad * 3); g.add_color_stop_rgba(0, col[0], col[1], col[2], 0.95 * al); g.add_color_stop_rgba(0.25, col[0], col[1], col[2], 0.35 * al); g.add_color_stop_rgba(1, col[0], col[1], col[2], 0)
    c.set_source(g); c.arc(x, y, rad * 3, 0, 6.2832); c.fill()
def H_hook(c, t, ev, sd, geo=None):
    stars(c, t, 0.6, 0); valley(c, t)
    ox = 300 + 480 * (0.5 + 0.5 * math.sin(t * 0.7)); oy = 760 + 60 * math.sin(t * 1.9)
    orb(c, ox, oy + 120, 50 + 10 * math.sin(t * 5), fi(t, 0.4, 0.5))
    slamf(c, "HESSDALEN", CX, 260, 140, t, 0.2, 980, 900, WHITE)
    pillf(c, "NORUEGA", CX, 410, 60, (0.75, 1.0, 0.85), t, 1.2)
    slamf(c, "LUCES SIN EXPLICAR", CX, 1250, 80, t, 3.0, 980, 900, AMBER)
def H_hist(c, t, ev, sd, geo=None):
    stars(c, t, 0.4, 0); valley(c, t)
    x0, x1, y = 190, 900, 760
    rgba(c, WHITE, 0.4); c.set_line_width(6); c.move_to(x0, y); c.line_to(x1, y); c.stroke()
    for yr, lab, u, tt in [("1811", "¿PRIMER INFORME?", 0.0, 2.6), ("1930s", "AL MENOS", 0.55, 1.0), ("1980s", "SE ESTUDIAN", 0.95, 4.2)]:
        a = fi(t, tt, 0.3)
        if a <= 0: continue
        x = lerp(x0, x1, u); rgba(c, (0.75, 1.0, 0.85), a); c.new_sub_path(); c.arc(x, y, 14, 0, 6.2832); c.fill()
        T(c, yr, x, y - 70, 70, 900, WHITE, a); T(c, lab, x, y + 60, 28, 800, (0.75, 1.0, 0.85), a)
    pillf(c, "SEGÚN IFLSCIENCE", CX, 1150, 44, GRAY, t, 5.0)
def H_study(c, t, ev, sd, geo=None):
    stars(c, t, 0.4, 0); valley(c, t)
    slamf(c, "ERLING STRAND", CX, 230, 110, t, 0.2, 980, 900, WHITE)
    pillf(c, "DESDE LOS AÑOS 80", CX, 360, 54, ICE, t, 0.8)
    for i, lab in enumerate(["RADAR", "CÁMARAS", "CONTADOR GEIGER"]): pillf(c, lab, CX, 560 + i * 110, 60, (0.75, 1.0, 0.85), t, 1.6 + i * 1.0)
    if t > 5.2: stamp(c, "OBSERVATORIO PERMANENTE", AMBER, CX, 980, t, 5.2, 50, -0.03)
def H_size(c, t, ev, sd, geo=None):
    stars(c, t, 0.4, 0); valley(c, t)
    rgba(c, (0.55, 0.6, 0.65), 1); rrect(c, 120, 1000, 360, 90, 30); c.fill(); rrect(c, 190, 940, 220, 80, 28); c.fill()
    for wx in (200, 400): rgba(c, (0.05, 0.05, 0.08), 1); c.new_sub_path(); c.arc(wx, 1095, 36, 0, 6.2832); c.fill()
    orb(c, 800, 1000, 80 + 8 * math.sin(t * 5), fi(t, 0.6, 0.4))
    pillf(c, "TAMAÑO: COMO UN COCHE", CX, 330, 60, WHITE, t, 0.4)
    T(c, "DURACIÓN", CX, 520, 70, 900, ICE, fi(t, 2.4))
    if t > 2.8:
        rgba(c, DIM, 1); rrect(c, 100, 600, 880, 40, 20); c.fill(); rgba(c, AMBER, 1); rrect(c, 100, 600, 880 * eo((t - 2.8) / 2.6), 40, 20); c.fill()
        T(c, "SEGUNDOS", 200, 680, 36, 800, WHITE, 1); T(c, "+ 1 HORA", 880, 680, 36, 800, WHITE, fi(t, 5.0))
def H_ques(c, t, ev, sd, geo=None):
    stars(c, t, 0.5, t * 4); valley(c, t, 1100)
    for i, (lab, col) in enumerate([("PILA NATURAL DE ROCAS", ICE), ("PIEZOELECTRICIDAD", AMBER), ("PLASMA DE POLVO", (0.75, 1.0, 0.85))]):
        a = fi(t, 0.3 + i * 0.9, 0.3); card(c, 110, 250 + i * 190, 860, 150, col, a); T(c, lab, CX, 340 + i * 190, 52, 900, WHITE, a)
    if t > 3.4: stamp(c, "SIN CONSENSO", RED, CX, 920, t, 3.4, 70, -0.03)
    if t > 6.0:
        orb(c, CX, 1130, 20, fi(t, 6.0, 0.4)); pillf(c, "@bajoradar_es", CX, 1230, 52, TEAL, t, 6.3)
SH_ = dict(hook=H_hook, hist=H_hist, study=H_study, size=H_size, ques=H_ques)
SCENES = {"dance": SD_, "dya": ST_, "hess": SH_}[os.environ.get("SHORTX", "dance")]
def sfx_for(sid, ev, sd):
    out = [(0.0, "hit")]
    for i in range(1, len(ev)): out.append((ev[i] - 0.05, "whoosh"))
    out += [(1.0, "ping"), (2.4, "ping")]
    if sid in ("ques", "found", "case"): out.append((2.4, "stamp"))
    return out
