import math, random
from engine import *
from scenes_dya import fi, fo, vis, veil, E, pill, avatar
from scenes_mc import sea, sky, ship, wave_y, row, xmark, tick, labbox, ICE, SEA, SEA2, WOOD

PARCH = (0.86, 0.76, 0.56); INK = (0.22, 0.14, 0.08); GREEN = (0.10, 0.20, 0.15); SAND = (0.55, 0.50, 0.38)

# ---------------------------------------------------------------- primitivas
def night(c, al=1.0, warm=0.0):
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgba(0, 0.02, 0.04, 0.09, al); g.add_color_stop_rgba(0.6, 0.06 + 0.15 * warm, 0.09 + 0.05 * warm, 0.14, al); g.add_color_stop_rgba(1, 0.03, 0.05, 0.06, al)
    c.set_source(g); c.paint()
    r = random.Random(5)
    for _ in range(60): rgba(c, WHITE, 0.25 * al); c.new_sub_path(); c.arc(r.uniform(0, W), r.uniform(0, 380), r.uniform(0.8, 2), 0, 6.2832); c.fill()

def ground(c, y=820, al=1.0):
    rgba(c, (0.05, 0.09, 0.07), al); c.move_to(0, H)
    for x in range(0, W + 40, 40): c.line_to(x, y + 10 * math.sin(x / 210.0) + 6 * math.sin(x / 70.0))
    c.line_to(W, H); c.close_path(); c.fill()

def post(c, x, y, h=420, w=130, al=1.0, word=None, carve=1.0, size=40, glow=0.0):
    if glow > 0:
        g = cairo.RadialGradient(x, y - h / 2, 20, x, y - h / 2, 380); g.add_color_stop_rgba(0, 1, 0.75, 0.3, 0.45 * glow * al); g.add_color_stop_rgba(1, 1, 0.75, 0.3, 0); c.set_source(g); c.paint()
    rgba(c, (0.32, 0.21, 0.12), al); rrect(c, x - w / 2, y - h, w, h, 10); c.fill()
    rgba(c, (0.22, 0.14, 0.08), al); c.set_line_width(4)
    for k in range(1, 4): c.move_to(x - w / 2 + k * w / 4, y - h + 6); c.line_to(x - w / 2 + k * w / 4 + 3, y - 6); c.stroke()
    if word:
        n = max(0, int(len(word) * carve))
        for i, ch in enumerate(word[:n]): T(c, ch, x, y - h + 60 + i * (size * 1.18), size, 900, (0.06, 0.04, 0.02), al)

def tree(c, x, y, h=520, al=1.0, letters=None, carve=1.0):
    rgba(c, (0.20, 0.13, 0.08), al); c.move_to(x - 36, y); c.line_to(x - 24, y - h); c.line_to(x + 24, y - h); c.line_to(x + 40, y); c.close_path(); c.fill()
    rgba(c, (0.04, 0.12, 0.08), al * 0.95)
    for dx, dy, r in [(0, -h - 30, 150), (-110, -h + 40, 110), (110, -h + 40, 110), (0, -h + 110, 130)]:
        c.new_sub_path(); c.arc(x + dx, y + dy, r, 0, 6.2832); c.fill()
    if letters:
        n = int(len(letters) * carve)
        for i, ch in enumerate(letters[:n]): T(c, ch, x, y - 330 + i * 52, 46, 900, (0.95, 0.85, 0.6), al)

def ncmap(c, t, al=1.0, hl=None):
    """Mapa esquemático (NO a escala) de la costa de Carolina del Norte."""
    rgba(c, SEA2, al); rrect(c, 90, 150, 1740, 660, 30); c.fill()
    c.save(); rrect(c, 90, 150, 1740, 660, 30); c.clip()
    # continente (izquierda)
    rgba(c, (0.12, 0.17, 0.13), al); c.move_to(90, 150); c.line_to(980, 150); c.curve_to(1000, 300, 900, 400, 860, 520); c.curve_to(830, 640, 900, 740, 1020, 810); c.line_to(90, 810); c.close_path(); c.fill()
    # sonda Albemarle (agua interior)
    rgba(c, SEA, al * 0.95); c.move_to(700, 360); c.curve_to(820, 330, 960, 380, 1060, 470); c.curve_to(1020, 560, 900, 600, 780, 560); c.curve_to(680, 520, 660, 420, 700, 360); c.fill()
    # Outer Banks (franja)
    rgba(c, (0.20, 0.22, 0.17), al); c.set_line_width(46); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(1180, 330); c.curve_to(1150, 460, 1160, 560, 1250, 640); c.curve_to(1330, 700, 1380, 760, 1420, 800); c.stroke()
    c.restore()
    rgba(c, (1, 1, 1), 0.05 * al); c.set_line_width(2)
    for gx in range(150, 1800, 120): c.move_to(gx, 160); c.line_to(gx, 800); c.stroke()
    T(c, "OCÉANO ATLÁNTICO", 1560, 300, 34, 800, ICE, 0.5 * al); T(c, "ALBEMARLE SOUND", 880, 450, 26, 800, ICE, 0.7 * al)
    T(c, "ESQUEMA · NO A ESCALA", 1640, 785, 24, 700, GRAY, 0.7 * al)

PLACES = dict(roanoke=(1135, 440), hatteras=(1300, 675), sitex=(560, 460), chesapeake=(1010, 200), edenton=(560, 460))
def mark(c, key, label, t, t0, col=WHITE, dx=0, dy=-46, r=14, anc="cc"):
    a = fi(t, t0, 0.3)
    if a <= 0: return
    x, y = PLACES[key]; rgba(c, col, a); c.new_sub_path(); c.arc(x, y, r, 0, 6.2832); c.fill()
    pulse(c, x, y, t, col, a * 0.8, r)
    T(c, label, x + dx, y + dy, 34, 900, col, a, 1.0, anc)

def arrow(c, p0, p1, prog, col=AMBER, w=8):
    if prog <= 0: return
    x = lerp(p0[0], p1[0], clamp(prog)); y = lerp(p0[1], p1[1], clamp(prog))
    rgba(c, col, 0.95); c.set_line_width(w); c.set_dash([16, 12]); c.move_to(*p0); c.line_to(x, y); c.stroke(); c.set_dash([])
    if prog > 0.98:
        ang = math.atan2(p1[1] - p0[1], p1[0] - p0[0]); c.save(); c.translate(p1[0], p1[1]); c.rotate(ang); c.move_to(0, 0); c.line_to(-26, -14); c.line_to(-26, 14); c.close_path(); c.fill(); c.restore()

def cross(c, x, y, s, col, al=1.0, w=14):
    rgba(c, col, al); c.set_line_width(w); c.set_line_cap(cairo.LINE_CAP_ROUND); c.move_to(x - s, y); c.line_to(x + s, y); c.stroke(); c.move_to(x, y - s * 1.2); c.line_to(x, y + s * 1.2); c.stroke()

def timeline(c, y, x0, x1, items, t, t0, al=1.0):
    """items: (frac, label_top, label_bottom, color)"""
    rgba(c, GRAY, 0.6 * al); c.set_line_width(6); c.move_to(x0, y); c.line_to(x1, y); c.stroke()
    for i, (f, a_, b_, col) in enumerate(items):
        a = fi(t, t0 + i * 0.9, 0.3)
        if a <= 0: continue
        x = lerp(x0, x1, f); rgba(c, col, a); c.new_sub_path(); c.arc(x, y, 16, 0, 6.2832); c.fill()
        T(c, a_, x, y - 50, 40, 900, col, a); T(c, b_, x, y + 56, 28, 800, WHITE, a)

def carved_word(c, x, y, word, size, t, t0, col=(0.95, 0.85, 0.6)):
    n = int(clamp((t - t0) / 1.2) * len(word))
    if n <= 0: return
    T(c, word[:n], x, y, size, 900, col, 1.0)

# ---------------------------------------------------------------- 1 hook
def sc_hook(c, t, ev, sd, geo=None):
    night(c, warm=0.3); ground(c, 800)
    post(c, 1450, 820, 470, 150, 1.0, "CROATOAN" if t > E(ev, 3) else None, clamp((t - E(ev, 3)) / 1.6), 42, glow=fi(t, E(ev, 3), 1.0))
    if t < E(ev, 1) - 0.1:
        n = int(count(t, 0.1, 1.2, 0, 115)); T(c, f"{n}+", 620, 330, 330, 900, WHITE, 1.0); slam(c, "COLONOS", 620, 560, 84, t, 1.0, 900, AMBER)
    elif t < E(ev, 3):
        veil(c, 0.2); T(c, "1590", 620, 300, 280, 900, WHITE, fi(t, E(ev, 1), 0.3)); slam(c, "NI UN CUERPO", 620, 520, 84, t, E(ev, 2) + 0.2, 900, RED)
        if t > E(ev, 2) + 1.5: pill(c, "SIN CENIZAS · SIN LUCHA", 620, 640, 44, AMBER, t, E(ev, 2) + 1.8)
    else:
        slam(c, "1 PALABRA", 620, 320, 120, t, E(ev, 3) + 1.4, 900, AMBER)
        if t > E(ev, 4): T(c, f"{int(count(t, E(ev, 4), 1.4, 1590, 2026))}", 620, 520, 150, 900, WHITE, fi(t, E(ev, 4), 0.2)); T(c, "AÑOS DE DEBATE", 620, 620, 50, 900, GRAY, fi(t, E(ev, 4) + 0.6))
        if t > E(ev, 5):
            for i, (lab, col) in enumerate([("DOCUMENTADO", TEAL), ("HIPÓTESIS", AMBER), ("INVENTADO DESPUÉS", RED)]): pill(c, lab, 620, 700 + i * 80, 40, col, t, E(ev, 5) + 0.4 + i * 1.2)

# ---------------------------------------------------------------- 2 first
def sc_first(c, t, ev, sd, geo=None):
    ncmap(c, t); T(c, "ROANOKE · EL PRIMER FRACASO", 960, 90, 56, 900, WHITE, fi(t, 0.1))
    mark(c, "roanoke", "ROANOKE", t, 0.4, WHITE, dx=-40, dy=-50)
    if t > E(ev, 1): pill(c, "1585 · 108 HOMBRES", 520, 250, 46, AMBER, t, E(ev, 1) + 0.3)
    if t > E(ev, 2): pill(c, "SOLO 4 MUEREN EN CASI UN AÑO", 520, 340, 36, TEAL, t, E(ev, 2) + 0.4); pill(c, "SE MARCHAN EN 1586", 520, 420, 40, WHITE, t, E(ev, 2) + 3.5)
    if t > E(ev, 3): pill(c, "SE QUEDAN 15 HOMBRES", 1500, 250, 42, AMBER, t, E(ev, 3) + 0.3)
    if t > E(ev, 4): T(c, "1", 1500, 520, 210, 900, RED, fi(t, E(ev, 4) + 0.2)); T(c, "ESQUELETO", 1500, 650, 50, 900, WHITE, fi(t, E(ev, 4) + 0.5))
    if t > E(ev, 5): stamp(c, "ROANOKE YA HABÍA FALLADO UNA VEZ", AMBER, 960, 725, t, E(ev, 5) + 0.2, 36, -0.02)
    src(c, "Servicio de Parques Nacionales de EE. UU. (Fort Raleigh)", t, 1.0, 842)

# ---------------------------------------------------------------- 3 white
def sc_white(c, t, ev, sd, geo=None):
    sea(c, t, y0=720, warm=0.1); veil(c, 0.25)
    ship(c, 1450 + 15 * math.sin(t * 0.4), 700, 1.1, t, 1.0, 0.9)
    T(c, "1587 · JOHN WHITE", 520, 110, 64, 900, WHITE, fi(t, 0.2))
    if t > E(ev, 1): pill(c, "ARTISTA · GOBERNADOR", 520, 200, 40, ICE, t, E(ev, 1) + 0.2)
    if t > E(ev, 2):
        T(c, f"{int(count(t, E(ev, 2), 1.5, 0, 115))}", 520, 400, 230, 900, AMBER, fi(t, E(ev, 2), 0.3)); T(c, "COLONOS · 16 MUJERES · ~12 NIÑOS", 520, 520, 34, 800, WHITE, fi(t, E(ev, 2) + 1.0))
    if t > E(ev, 3): pill(c, "OTRA FUENTE: 118 · NO CIERRO LA CIFRA", 520, 590, 34, RED, t, E(ev, 3) + 0.2)
    if t > E(ev, 4): avatar(c, 1100, 270, 58, "ED", ICE, fi(t, E(ev, 4), 0.3), "ELEANOR DARE", None)
    if t > E(ev, 5): pill(c, "PLAN: CHESAPEAKE", 520, 670, 40, TEAL, t, E(ev, 5) + 0.3)
    if t > E(ev, 6): pill(c, "ACABAN EN ROANOKE · JULIO", 520, 750, 40, AMBER, t, E(ev, 6) + 0.2)
    if t > E(ev, 7): stamp(c, "18 AGO 1587 · NACE VIRGINIA DARE", AMBER, 1380, 330, t, E(ev, 7) + 0.3, 40, -0.03)
    src(c, "NPS · National Geographic", t, 1.0, 842)

# ---------------------------------------------------------------- 4 leave
def sc_leave(c, t, ev, sd, geo=None):
    night(c, warm=0.2); ground(c, 830)
    post(c, 330, 800, 380, 120, 1.0, None); tree(c, 1560, 820, 460, 1.0)
    T(c, "EL CÓDIGO ACORDADO", 960, 100, 64, 900, WHITE, fi(t, 0.1))
    if t > E(ev, 1): pill(c, "25 AGO · PIDEN QUE VUELVA A POR SUMINISTROS", 960, 200, 38, ICE, t, E(ev, 1) + 0.2)
    if t > E(ev, 2): pill(c, "29 AGO 1587 · ZARPA", 960, 280, 42, AMBER, t, E(ev, 2) + 1.0)
    if t > E(ev, 4):
        card(c, 560, 350, 800, 120, TEAL, fi(t, E(ev, 4), 0.3)); T(c, "DESTINO GRABADO EN UN ÁRBOL O POSTE", 960, 412, 36, 900, WHITE, fi(t, E(ev, 4) + 0.2))
    if t > E(ev, 5):
        card(c, 560, 500, 800, 140, RED, fi(t, E(ev, 5), 0.3)); cross(c, 680, 570, 36, RED, fi(t, E(ev, 5) + 0.2)); T(c, "CRUZ = SALIDA POR EMERGENCIA", 1030, 570, 36, 900, WHITE, fi(t, E(ev, 5) + 0.3))
    if t > E(ev, 6): pill(c, "IDEA: ~50 MILLAS TIERRA ADENTRO", 960, 700, 38, AMBER, t, E(ev, 6) + 0.2)
    if t > E(ev, 7): slam(c, "LA CRUZ", 960, 790, 100, t, E(ev, 7) + 0.1, 900, RED)
    src(c, "Servicio de Parques Nacionales de EE. UU.", t, 1.0, 842)

# ---------------------------------------------------------------- 5 delay
def sc_delay(c, t, ev, sd, geo=None):
    sea(c, t, y0=760, al=0.8); veil(c, 0.5)
    T(c, "TRES AÑOS SIN VOLVER", 960, 100, 64, 900, WHITE, fi(t, 0.1))
    items = [(0.0, "1587", "WHITE ZARPA", AMBER), (0.18, "NOV 1587", "LLEGA A INGLATERRA", ICE), (0.55, "1588", "LA ARMADA ESPAÑOLA", RED), (1.0, "AGO 1590", "VUELVE A ROANOKE", TEAL)]
    timeline(c, 420, 260, 1660, items, t, 0.8)
    if t > E(ev, 1): pill(c, "GUERRA CON ESPAÑA · LOS BARCOS HACEN FALTA", 960, 600, 40, RED, t, E(ev, 1) + 0.3)
    if t > E(ev, 2): pill(c, "AZORES: 5 DE 15 MARINEROS APTOS", 960, 690, 38, AMBER, t, E(ev, 2) + 0.3)
    if t > E(ev, 3): T(c, f"{int(count(t, E(ev, 3), 1.8, 0, 3))}", 960, 800, 100, 900, WHITE, fi(t, E(ev, 3), 0.2)); T(c, "AÑOS", 1100, 805, 44, 800, GRAY, fi(t, E(ev, 3) + 0.4))
    src(c, "NPS · National Geographic", t, 1.0, 842)

# ---------------------------------------------------------------- 6 return
def sc_return(c, t, ev, sd, geo=None):
    night(c, warm=0.4); ground(c, 790)
    T(c, "18 DE AGOSTO DE 1590", 960, 100, 70, 900, WHITE, fi(t, 0.1))
    if t > E(ev, 1): pill(c, "3.er CUMPLEAÑOS DE VIRGINIA DARE", 960, 190, 38, AMBER, t, E(ev, 1) + 0.2)
    if t > E(ev, 2): pill(c, "NI VOCES · NI HUMO · NADIE", 960, 270, 40, RED, t, E(ev, 2) + 0.4)
    tree(c, 520, 800, 480, 1.0, "CRO" if t > E(ev, 3) else None, clamp((t - E(ev, 3)) / 1.2))
    post(c, 1320, 820, 470, 150, 1.0, "CROATOAN" if t > E(ev, 4) else None, clamp((t - E(ev, 4)) / 1.6), 42, glow=fi(t, E(ev, 4), 1.0))
    if t > E(ev, 5): pill(c, "SIN SEÑALES DE LUCHA NI DE PRISA", 960, 360, 40, TEAL, t, E(ev, 5) + 0.2)
    src(c, "Servicio de Parques Nacionales de EE. UU.", t, 1.0, 842)

# ---------------------------------------------------------------- 7 nocross
def sc_nocross(c, t, ev, sd, geo=None):
    night(c, warm=0.2); ground(c, 830)
    post(c, 440, 800, 440, 150, 1.0, "CROATOAN", 1.0, 40, glow=0.6)
    if t > E(ev, 1):
        a = fi(t, E(ev, 1), 0.3); cross(c, 440, 330, 80, RED, a * 0.9, 18); rgba(c, RED, a); c.set_line_width(16); c.move_to(300, 200); c.line_to(580, 460); c.stroke()
        T(c, "SIN CRUZ", 440, 120, 70, 900, RED, a)
    if t > E(ev, 2): pill(c, "SE FUERON POR SU PROPIO PIE", 1250, 160, 40, TEAL, t, E(ev, 2) + 0.2)
    if t > E(ev, 3): row(c, "Empalizada levantada tras irse White", 900, 260, 900, AMBER, t, E(ev, 3) + 0.2, 34, "ok")
    if t > E(ev, 4): row(c, "Casas desmontadas, no quemadas", 900, 370, 900, TEAL, t, E(ev, 4) + 0.2, 34, "ok")
    if t > E(ev, 4) + 1.5: row(c, "Sin señales de lucha", 900, 480, 900, TEAL, t, E(ev, 4) + 1.5, 34, "ok")
    if t > E(ev, 5): stamp(c, "NO PARECE UNA HUIDA. PARECE UNA MUDANZA", WHITE, 1350, 690, t, E(ev, 5) + 0.3, 34, -0.02)
    src(c, "National Geographic · NPS", t, 1.0, 842)

# ---------------------------------------------------------------- 8 storm
def sc_storm(c, t, ev, sd, geo=None):
    ncmap(c, t); mark(c, "roanoke", "ROANOKE", t, 0.3, WHITE, dx=-30, dy=-50); mark(c, "hatteras", "CROATOAN (HATTERAS)", t, E(ev, 0) + 0.2, AMBER, dx=-30, dy=48, anc="rc")
    arrow(c, (PLACES["roanoke"][0] + 10, PLACES["roanoke"][1] + 20), (PLACES["hatteras"][0] - 10, PLACES["hatteras"][1] - 20), (t - E(ev, 1)) / 2.0, AMBER)
    if t > E(ev, 2):
        a = fi(t, E(ev, 2), 0.3)
        for k, (dx, dy, r) in enumerate([(-50, 0, 70), (20, -30, 80), (90, 0, 65)]): rgba(c, (0.3, 0.35, 0.45), 0.9 * a); c.new_sub_path(); c.arc(1330 + dx, 520 + dy, r, 0, 6.2832); c.fill()
        slam(c, "TORMENTA", 1500, 360, 90, t, E(ev, 2) + 0.1, 900, RED)
    if t > E(ev, 3): pill(c, "WHITE MUERE HACIA 1606 · UN AÑO ANTES DE JAMESTOWN", 820, 730, 34, ICE, t, E(ev, 3) + 0.3)
    if t > E(ev, 4): T(c, "NUNCA SUPO QUÉ PASÓ", 640, 250, 56, 900, WHITE, fi(t, E(ev, 4)))
    src(c, "Servicio de Parques Nacionales de EE. UU.", t, 1.0, 842)

# ---------------------------------------------------------------- 9 menu
def sc_menu(c, t, ev, sd, geo=None):
    night(c, warm=0.2); ground(c, 850)
    T(c, "LAS EXPLICACIONES", 960, 220, 100, 900, WHITE, fi(t, 0.2))
    for i, (lab, col) in enumerate([("DOCUMENTADO", TEAL), ("HIPÓTESIS", AMBER), ("INVENTADO", RED)]): pill(c, lab, 960, 400 + i * 110, 56, col, t, 0.8 + i * 1.0)
    if t > E(ev, 1): T(c, "EMPECEMOS POR LO QUE NUNCA OCURRIÓ", 960, 760, 44, 900, GRAY, fi(t, E(ev, 1) + 0.2))

# ---------------------------------------------------------------- 10 stones
def stone(c, x, y, s, al, col=(0.42, 0.42, 0.45), txt=None):
    c.save(); c.translate(x, y); c.scale(s, s); rgba(c, col, al); c.move_to(-60, 50); c.curve_to(-70, -20, -40, -60, 0, -60); c.curve_to(40, -60, 70, -20, 60, 50); c.close_path(); c.fill()
    if txt: T(c, txt, 0, -5, 28, 900, (0.15, 0.15, 0.17), al)
    c.restore()
def sc_stones(c, t, ev, sd, geo=None):
    night(c, warm=0.1); ground(c, 840)
    T(c, "LAS PIEDRAS DE DARE", 960, 100, 70, 900, WHITE, fi(t, 0.1))
    if t > E(ev, 0): stamp(c, "1937 · «MENSAJE DE ELEANOR DARE»", AMBER, 960, 200, t, E(ev, 0) + 0.2, 36, -0.02)
    n = int(count(t, E(ev, 2), 1.8, 0, 48)) if t > E(ev, 2) else (1 if t > E(ev, 0) else 0)
    r = random.Random(4)
    for i in range(min(n, 24)): stone(c, 330 + (i % 8) * 180, 470 + (i // 8) * 130, 1.0, fi(t, E(ev, 0) + 0.5 + i * 0.05, 0.2), txt="EWD" if i == 0 else None)
    if t > E(ev, 2): T(c, f"{n}", 1650, 400, 200, 900, AMBER, fi(t, E(ev, 2), 0.2)); T(c, "PIEDRAS", 1650, 520, 44, 900, WHITE, fi(t, E(ev, 2) + 0.4))
    if t > E(ev, 3): pill(c, "42 LAS ENTREGÓ UN CANTERO DE GEORGIA, POR DINERO", 960, 740, 32, RED, t, E(ev, 3) + 0.2)
    if t > E(ev, 4): pill(c, "1941 · SATURDAY EVENING POST: FRAUDE", 960, 810, 34, TEAL, t, E(ev, 4) + 0.2)
    if t > E(ev, 5): pill(c, "PALABRAS ANACRÓNICAS · ACRÓSTICOS · ORTOGRAFÍA UNIFORME", 960, 280, 30, AMBER, t, E(ev, 5) + 0.2)
    if t > E(ev, 6):
        rgba(c, RED, 0.9 * fi(t, E(ev, 6), 0.2)); c.save(); c.translate(960, 560); c.rotate(-0.12); T(c, "FRAUDE", 0, 0, 200, 900, RED, fi(t, E(ev, 6), 0.2)); c.restore()
    src(c, "NCpedia (Archivos de Carolina del Norte)", t, 1.0, 842)

# ---------------------------------------------------------------- 11 storm2 (huracán / hambre)
def sc_storm2(c, t, ev, sd, geo=None):
    sea(c, t, y0=760, amp=24); veil(c, 0.35)
    T(c, "TEORÍAS 1 Y 2", 960, 90, 56, 900, WHITE, fi(t, 0.1))
    if t > E(ev, 0): T(c, "HURACÁN", 520, 200, 70, 900, AMBER, fi(t, E(ev, 0)))
    if t > E(ev, 1): pill(c, "1586: HUNDE BARCOS DE DRAKE", 520, 290, 34, TEAL, t, E(ev, 1) + 0.2); pill(c, "1588: OTRO EN LA HABANA", 520, 360, 34, TEAL, t, E(ev, 1) + 2.4)
    if t > E(ev, 2): pill(c, "AÑOS CONSECUTIVOS: RARO", 520, 450, 34, RED, t, E(ev, 2) + 0.2); pill(c, "EDIFICIOS DESMONTADOS, NO DESTRUIDOS", 520, 520, 30, RED, t, E(ev, 2) + 1.6)
    if t > E(ev, 3): T(c, "HAMBRE · SEQUÍA", 1400, 200, 62, 900, AMBER, fi(t, E(ev, 3))); pill(c, "SEQUÍA DE 3 AÑOS DESDE 1587", 1400, 290, 34, TEAL, t, E(ev, 3) + 0.4)
    if t > E(ev, 4): pill(c, "SIN TUMBAS", 1400, 380, 38, RED, t, E(ev, 4) + 0.2); xmark(c, 1130, 380, 22, t, E(ev, 4) + 0.5)
    if t > E(ev, 5): stamp(c, "NINGUNA EXPLICA UNA PALABRA TALLADA CON ORDEN", WHITE, 960, 700, t, E(ev, 5) + 0.3, 34, -0.02)
    src(c, "Servicio de Parques Nacionales de EE. UU.", t, 1.0, 842)

# ---------------------------------------------------------------- 12 spain (ataque / Chesapeake)
def sc_spain(c, t, ev, sd, geo=None):
    ncmap(c, t); T(c, "TEORÍAS 3 Y 4", 960, 90, 56, 900, WHITE, fi(t, 0.1))
    mark(c, "roanoke", "ROANOKE", t, 0.3, WHITE, dx=-30, dy=-50); mark(c, "chesapeake", "CHESAPEAKE", t, E(ev, 3), TEAL, dx=60, dy=-10, anc="lc")
    if t > E(ev, 0): pill(c, "ATAQUE ESPAÑOL", 450, 230, 44, RED, t, E(ev, 0) + 0.2)
    if t > E(ev, 1): pill(c, "1588 · V. GONZÁLEZ: INDICIOS DE EMBARCADERO, SIN INGLESES", 520, 320, 28, AMBER, t, E(ev, 1) + 0.2)
    if t > E(ev, 2): pill(c, "1590: SIN SEÑALES DE ATAQUE · SIN CRUZ", 520, 400, 32, TEAL, t, E(ev, 2) + 0.4)
    if t > E(ev, 3): arrow(c, (1135, 410), (1020, 230), (t - E(ev, 3)) / 1.5, TEAL)
    if t > E(ev, 4): pill(c, "JAMESTOWN (~1607): «MUCHOS MURIERON EN UNA BATALLA»", 1200, 720, 32, AMBER, t, E(ev, 4) + 0.2)
    if t > E(ev, 5): pill(c, "RELATO DE SEGUNDA MANO · SIN RESTOS EN LA ZONA", 1200, 790, 32, RED, t, E(ev, 5) + 0.2)
    src(c, "Servicio de Parques Nacionales de EE. UU.", t, 1.0, 842)

# ---------------------------------------------------------------- 13 map
def sc_map(c, t, ev, sd, geo=None):
    night(c, warm=0.15)
    T(c, "TEORÍA 5 · TIERRA ADENTRO", 960, 80, 58, 900, WHITE, fi(t, 0.1))
    # pergamino
    px, py, pw, ph = 330, 150, 1260, 640
    rgba(c, PARCH, fi(t, E(ev, 2), 0.4)); rrect(c, px, py, pw, ph, 24); c.fill()
    if t > E(ev, 2):
        a = fi(t, E(ev, 2) + 0.2, 0.4); rgba(c, INK, 0.7 * a); c.set_line_width(5); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.move_to(1100, 220); c.curve_to(1000, 330, 1050, 480, 960, 560); c.curve_to(900, 650, 980, 720, 1040, 760); c.stroke()
        rgba(c, INK, 0.4 * a); c.new_sub_path(); c.arc(820, 440, 120, 0, 6.2832); c.stroke()
        T(c, "LA VIRGINEA PARS · JOHN WHITE · MUSEO BRITÁNICO", 960, 210, 30, 800, INK, a)
    # parche y estrella
    ps = fi(t, E(ev, 3) - 1.0, 0.5)
    if ps > 0 and t < E(ev, 3) + 6.5:
        scan = clamp((t - E(ev, 3)) / 2.0)
        rgba(c, (0.78, 0.68, 0.48), ps * (1 - 0.7 * eo(scan))); rrect(c, 700, 380, 240, 150, 6); c.fill()
        rgba(c, INK, 0.3 * ps); c.set_line_width(3); rrect(c, 700, 380, 240, 150, 6); c.stroke()
    if t > E(ev, 4):
        a = fi(t, E(ev, 4), 0.4); sx, sy = 820, 455
        for k in range(4):
            ang = k * math.pi / 2 - math.pi / 4; c.save(); c.translate(sx, sy); c.rotate(ang); rgba(c, RED if k % 2 == 0 else (0.15, 0.3, 0.9), a); c.move_to(0, 0); c.line_to(18, -18); c.line_to(0, -70); c.line_to(-18, -18); c.close_path(); c.fill(); c.restore()
        pulse(c, sx, sy, t, AMBER, a, 30); T(c, "RAYOS X · 2012", 820, 620, 34, 900, AMBER, a)
    if t > E(ev, 4) + 0.8: pill(c, "ESTRELLA DE 4 PUNTAS ROJA Y AZUL = MARCA DE UN FUERTE", 960, 840, 34, WHITE, t, E(ev, 4) + 0.8)
    if t > E(ev, 5): pill(c, "≈50 MILLAS · JUNTO A ALBEMARLE SOUND · NO ES UNA PRUEBA", 960, 770, 32, TEAL, t, E(ev, 5) + 0.2)
    src(c, "History.com · National Geographic", t, 1.0, 880)

# ---------------------------------------------------------------- 14 sitex
def sc_sitex(c, t, ev, sd, geo=None):
    ncmap(c, t); T(c, "SITIO X · CERCA DE EDENTON", 960, 90, 56, 900, WHITE, fi(t, 0.1))
    mark(c, "sitex", "SITIO X", t, 0.4, AMBER, dx=0, dy=-50); mark(c, "roanoke", "ROANOKE", t, 0.8, WHITE, dx=-30, dy=-50)
    if t > E(ev, 0): arrow(c, (1100, 450), (600, 460), (t - E(ev, 0)) / 2.0, AMBER); pill(c, "≈50 MILLAS", 840, 530, 34, AMBER, t, E(ev, 0) + 1.5)
    if t > E(ev, 1):
        for i, lab in enumerate(["CERÁMICA «BORDER WARE»", "PEDERNAL DE ARMAS", "UN GANCHO METÁLICO", "TUBO DE COBRE"]): pill(c, lab, 380, 600 + i * 0 if False else 230 + i * 80, 32, ICE, t, E(ev, 1) + 0.3 + i * 1.5, anc="cc")
    if t > E(ev, 2): T(c, "~24", 1500, 250, 150, 900, AMBER, fi(t, E(ev, 2), 0.3)); T(c, "PIEZAS INGLESAS", 1500, 340, 34, 900, WHITE, fi(t, E(ev, 2) + 0.4)); pill(c, "+ EN EL SITIO Y", 1500, 410, 34, TEAL, t, E(ev, 2) + 2.0)
    if t > E(ev, 3): pill(c, "SIN PIPAS DE ARCILLA DEL S. XVII", 1450, 560, 32, TEAL, t, E(ev, 3) + 0.2)
    if t > E(ev, 4): pill(c, "HIPÓTESIS: VIVIERON CON VECINOS INDÍGENAS", 960, 730, 36, AMBER, t, E(ev, 4) + 0.3)
    src(c, "National Geographic (2020) · History.com · First Colony Foundation", t, 1.0, 842)

# ---------------------------------------------------------------- 15 sitex2 (dudas)
def sc_sitex2(c, t, ev, sd, geo=None):
    night(c, warm=0.1); ground(c, 860)
    T(c, "LAS DUDAS DEL SITIO X", 960, 100, 64, 900, RED, fi(t, 0.1))
    labs = ["Fechar la cerámica es difícil: estilos de décadas", "Podría ser de comerciantes de Jamestown", "Tierra removida · sin hogar isabelino claro", "Sin tumbas, casas ni restos humanos", "Los nativos recogían objetos europeos útiles"]
    for i, lab in enumerate(labs):
        st = E(ev, min(i + 1, len(ev) - 1)) if i < 4 else E(ev, 3) + 2.5
        row(c, lab, 260, 190 + i * 100, 1400, AMBER if i < 4 else RED, t, st + 0.1, 34, "x")
    if t > E(ev, 4): pill(c, "ESCÉPTICO: C. EWEN (ECU)", 960, 730, 38, ICE, t, E(ev, 4) + 0.2)
    if t > E(ev, 5): stamp(c, "UN INDICIO INTERESANTE. NO UNA PRUEBA", WHITE, 960, 810, t, E(ev, 5) + 0.3, 40, -0.02)
    src(c, "National Geographic (2020)", t, 1.0, 880)

# ---------------------------------------------------------------- 16 hatteras
def sc_hatteras(c, t, ev, sd, geo=None):
    ncmap(c, t); T(c, "TEORÍA 6 · CROATOAN (HATTERAS)", 960, 90, 56, 900, WHITE, fi(t, 0.1))
    mark(c, "hatteras", "CAPE CREEK", t, 0.4, AMBER, dx=-30, dy=-50, anc="rc"); mark(c, "roanoke", "ROANOKE", t, 0.8, WHITE, dx=-30, dy=-50)
    if t > E(ev, 1): pill(c, "MARK HORTON · SOC. ARQUEOLÓGICA CROATOAN", 560, 220, 32, ICE, t, E(ev, 1) + 0.2)
    if t > E(ev, 2): pill(c, "2015 · EMPUÑADURA DE ESPADA ROPERA", 560, 320, 34, AMBER, t, E(ev, 2) + 0.3)
    if t > E(ev, 3):
        for i, lab in enumerate(["PIZARRA DE ESCRIBIR CON «M»", "LÁPIZ DE PLOMO", "CERÁMICA INGLESA Y ALEMANA", "CUENTAS DE VIDRIO VENECIANO"]): pill(c, lab, 560, 400 + i * 70, 30, TEAL, t, E(ev, 3) + 0.3 + i * 1.6)
    if t > E(ev, 4): pill(c, "¿INTEGRADOS CON LOS CROATOAN?", 1420, 520, 30, AMBER, t, E(ev, 4) + 0.3)
    if t > E(ev, 5): pill(c, "ANILLO DE ORO CON SELLO (1998)", 1420, 600, 30, WHITE, t, E(ev, 5) + 0.3)
    src(c, "National Geographic (2015)", t, 1.0, 842)

# ---------------------------------------------------------------- 17 hatteras2 (dudas)
def sc_hatteras2(c, t, ev, sd, geo=None):
    night(c, warm=0.1); ground(c, 860)
    T(c, "LAS CAUTELAS", 960, 100, 70, 900, RED, fi(t, 0.1))
    labs = ["El anillo estaba mezclado con objetos de c. 1650", "Los nativos recogían todo material europeo útil", "Escépticos: C. Ewen (ECU) espera pruebas", "En 2015, sin estudios académicos publicados"]
    for i, lab in enumerate(labs): row(c, lab, 260, 220 + i * 120, 1400, RED if i < 3 else AMBER, t, E(ev, min(i + 1, len(ev) - 1)) + 0.1, 34, "x")
    if t > E(ev, 4): stamp(c, "EL OBJETO NO PRUEBA AL DUEÑO", WHITE, 960, 780, t, E(ev, 4) + 0.5, 40, -0.02)
    src(c, "National Geographic (2015)", t, 1.0, 880)

# ---------------------------------------------------------------- 18 hammer
def sc_hammer(c, t, ev, sd, geo=None):
    night(c, warm=0.1)
    T(c, "ESCORIA DE FORJA · «HAMMER SCALE»", 960, 90, 54, 900, WHITE, fi(t, 0.1))
    # corte del terreno
    px, py, pw = 300, 190, 1000
    for i, (col, lab) in enumerate([((0.45, 0.42, 0.35), "MONTÍCULO DE CONCHAS"), ((0.30, 0.24, 0.17), "CAPA DE TIERRA · RADIOCARBONO: FINALES S. XVI"), ((0.22, 0.17, 0.12), "POZO")]):
        a = fi(t, E(ev, 1) + 0.3 + i * 0.9, 0.4)
        if a > 0: rgba(c, col, a); c.rectangle(px, py + i * 150, pw, 150); c.fill(); T(c, lab, px + pw / 2, py + i * 150 + 75, 30, 800, WHITE, a)
    if t > E(ev, 2): T(c, "HIERRO EUROPEO", 1700, 300, 40, 900, AMBER, fi(t, E(ev, 2))); pill(c, "¿FORJA DE CLAVOS?", 1620, 390, 30, AMBER, t, E(ev, 2) + 0.4)
    if t > E(ev, 3): pill(c, "K. DUVAL (UNC): ENCAJA CON LA HISTORIA", 1000, 780, 34, TEAL, t, E(ev, 3) + 0.3)
    if t > E(ev, 4): pill(c, "EWEN: FALTA UN HOGAR DE FORJA · ¿BASURA DE EXPLORADORES?", 1000, 700, 32, RED, t, E(ev, 4) + 0.3)
    if t > E(ev, 5): stamp(c, "AÚN SIN REVISIÓN POR PARES", AMBER, 1620, 560, t, E(ev, 5) + 0.3, 34, -0.04)
    src(c, "Live Science", t, 1.0, 842)

# ---------------------------------------------------------------- 19 dna
def sc_dna(c, t, ev, sd, geo=None):
    night(c, warm=0.1)
    T(c, "¿Y EL ADN?", 960, 130, 100, 900, WHITE, fi(t, 0.1))
    for i in range(36):
        x = 280 + i * 40; ph = i * 0.5 + t * 1.6; y1 = 480 + 120 * math.sin(ph); y2 = 480 - 120 * math.sin(ph)
        a = 0.35 + 0.35 * abs(math.cos(ph))
        rgba(c, TEAL, a); c.set_line_width(6); c.move_to(x, y1); c.line_to(x, y2); c.stroke()
        rgba(c, AMBER, 0.95); c.new_sub_path(); c.arc(x, y1, 10, 0, 6.2832); c.fill(); rgba(c, ICE, 0.95); c.new_sub_path(); c.arc(x, y2, 10, 0, 6.2832); c.fill()
    if t > E(ev, 1): slam(c, "SIN RESOLVER", 960, 700, 90, t, E(ev, 1) + 0.2, 900, RED)
    if t > E(ev, 2): pill(c, "SIN RESTOS HUMANOS DEL S. XVI NI TUMBAS", 960, 790, 34, AMBER, t, E(ev, 2) + 0.2)
    if t > E(ev, 3): T(c, "HIPÓTESIS RAZONABLE ≠ HECHO", 960, 240, 46, 900, TEAL, fi(t, E(ev, 3)))
    src(c, "National Geographic", t, 1.0, 880)

# ---------------------------------------------------------------- 20 facts
def sc_facts(c, t, ev, sd, geo=None):
    night(c, warm=0.1); ground(c, 880)
    cols = [("DOCUMENTADO", TEAL, ["Colonia dejada en 1587", "White vuelve en 1590", "Poste: CROATOAN", "Sin cruz de peligro"], 0, icon_check),
            ("HIPÓTESIS", AMBER, ["Dispersión tierra adentro", "Integración con los croatoan", "Indicios, no pruebas", ""], 1, icon_bang),
            ("ESPECULACIÓN", RED, ["Piedras de Dare (fraude)", "Ataque como hecho", "Finales «cerrados»", ""], 2, icon_quote)]
    for i, (ti, col, items, idx, ic) in enumerate(cols):
        x = 340 + i * 620; a = fi(t, E(ev, idx) + 0.1, 0.4)
        if a <= 0: continue
        card(c, x - 280, 130, 560, 640, col, a); ic(c, x, 230, 1.5, col, a); T(c, ti, x, 340, 52, 900, col, a)
        for k, it in enumerate(items): T(c, it, x, 440 + k * 70, 34, 700, WHITE, a * fi(t, E(ev, idx) + 0.5 + k * 0.7, 0.3))

# ---------------------------------------------------------------- 21 open
def sc_open(c, t, ev, sd, geo=None):
    night(c, warm=0.3); ground(c, 850); post(c, 1560, 840, 430, 140, 1.0, "CROATOAN", 1.0, 38, glow=0.8)
    slam(c, "¿RESUELTO?", 700, 200, 170, t, 0.2, 900, WHITE)
    if t > E(ev, 0) + 1.2: slam(c, "NO", 700, 370, 160, t, E(ev, 0) + 1.2, 900, RED)
    if t > E(ev, 1): pill(c, "NO HUBO UNA SOLA RESPUESTA", 700, 540, 44, AMBER, t, E(ev, 1) + 0.3)
    if t > E(ev, 2): pill(c, "LO SEGURO: LA PALABRA Y NINGUNA CRUZ", 700, 640, 38, TEAL, t, E(ev, 2) + 0.3)
    if t > E(ev, 3): pill(c, "NINGUNA TUMBA CONFIRMADA", 700, 740, 40, WHITE, t, E(ev, 3) + 0.3)

# ---------------------------------------------------------------- 22 outro
def sc_outro(c, t, ev, sd, geo=None):
    night(c, warm=0.2); ground(c, 880)
    radar(c, 960, 430, 330, t + 5, 0.8, 0.12, TEAL)
    T(c, "BAJO RADAR", 960, 430, 100, 900, WHITE, fi(t, 0.2))
    T(c, "115 COLONOS · 1 PALABRA · 436 AÑOS DE PREGUNTAS", 960, 660, 36, 800, ICE, fi(t, 0.8))
    if t > E(ev, 1): pill(c, "¿QUÉ TEORÍA TE CONVENCE? · COMENTA", 960, 740, 44, WHITE, t, E(ev, 1) + 0.2)
    if t > E(ev, 2): pill(c, "SUSCRÍBETE · MAÑANA 20:00", 960, 830, 56, AMBER, t, E(ev, 2) + 0.2)

SCENES = dict(hook=sc_hook, first=sc_first, white=sc_white, leave=sc_leave, delay=sc_delay, ret=sc_return, nocross=sc_nocross, storm=sc_storm, menu=sc_menu,
              stones=sc_stones, storm2=sc_storm2, spain=sc_spain, map=sc_map, sitex=sc_sitex, sitex2=sc_sitex2, hatteras=sc_hatteras, hatteras2=sc_hatteras2,
              hammer=sc_hammer, dna=sc_dna, facts=sc_facts, open=sc_open, outro=sc_outro)
SCENES["return"] = sc_return

def sfx_for(sid, ev, sd):
    out = [(0.0, "hit")]
    for i in range(1, len(ev)): out.append((ev[i] - 0.05, "ping" if i % 2 else "whoosh"))
    if sid in ("hook", "nocross", "stones", "open", "storm", "leave"): out.append((ev[-1] + 0.1, "stamp"))
    return out
