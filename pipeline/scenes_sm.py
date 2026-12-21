import os, math, random
os.environ.setdefault("BR_W", "1080"); os.environ.setdefault("BR_H", "1920")
from engine import *
from scenes_ss import Tf, slamf, pillf, fi, fo, veil, stars, CX
from scenes_mc import sea, ship, barrel, lifeboat, wave_y, xmark, SEA, FOAM, WARM, SAIL

ICE = (0.62, 0.82, 1.0); BRONZE = (0.78, 0.55, 0.28); PARCH = (0.86, 0.78, 0.60)

def gear(c, x, y, r, teeth, rot, col, al=1.0, hole=0.35):
    c.save(); c.translate(x, y); c.rotate(rot); rgba(c, col, al)
    n = teeth * 2
    for i in range(n):
        a = i * math.pi * 2 / n; rr = r * (1.0 if i % 2 == 0 else 0.82)
        (c.move_to if i == 0 else c.line_to)(rr * math.cos(a), rr * math.sin(a)); a2 = a + math.pi * 2 / n * 0.5
        c.line_to(rr * math.cos(a2), rr * math.sin(a2))
    c.close_path(); c.fill()
    rgba(c, BG, al); c.new_sub_path(); c.arc(0, 0, r * hole, 0, 6.2832); c.fill(); c.restore()

# ============================================================ M: teaser Mary Celeste
def M_hook(c, t, ev, sd, geo=None):
    sea(c, t, y0=1100, amp=16); veil(c, 0.15)
    n = int(count(t, 0.1, 0.9, 0, 10))
    if t < 2.0: Tf(c, f"{n}", CX, 300, 380, 900, 900, WHITE, fi(t, 0.0, 0.1))
    slamf(c, "PERSONAS A BORDO", CX, 520, 80, t, 0.6, 980, 900, AMBER)
    if t > 2.0: Tf(c, "0", CX, 300, 380, 900, 900, RED, fi(t, 2.0, 0.15)); slamf(c, "AÑO 1872", CX, 660, 70, t, 2.4, 980, 900, ICE)
    ship(c, 540 + 10 * math.sin(t), 1030 + wave_y(540, t, 0, 8), 0.75, t, 1.0, 0.9, torn=True)
def M_found(c, t, ev, sd, geo=None):
    sea(c, t, y0=1100, amp=16); veil(c, 0.2)
    ship(c, 540, 1000 + wave_y(540, t, 0, 8), 0.7, t, 1.0, 0.9, torn=True)
    slamf(c, "MARY CELESTE", CX, 200, 110, t, 0.1, 980, 900, WHITE)
    pillf(c, "A LA DERIVA · ATLÁNTICO · 1872", CX, 340, 44, ICE, t, 0.8)
    pillf(c, "COMIDA PARA 6 MESES", CX, 460, 52, TEAL, t, 2.2); pillf(c, "FALTA LA BARCA SALVAVIDAS", CX, 570, 52, RED, t, 3.8)
def M_cargo(c, t, ev, sd, geo=None):
    sea(c, t, y0=1250, al=0.5); veil(c, 0.45)
    Tf(c, f"{int(count(t, 0.1, 1.5, 0, 1701)):,}".replace(",", "."), CX, 260, 230, 980, 900, WHITE, 1.0)
    Tf(c, "BARRILES DE ALCOHOL", CX, 410, 70, 980, 900, AMBER, fi(t, 0.4))
    for i in range(20):
        x = 150 + (i % 5) * 195; y = 600 + (i // 5) * 130; empty = i < 9 and t > 2.6
        barrel(c, x, y, 1.5, fi(t, 0.4 + i * 0.05, 0.2), (0.62, 0.2, 0.15) if empty else (0.55, 0.36, 0.2), glow=0.8 * fi(t, 2.6, 0.3) if empty else 0.0)
    if t > 2.6: slamf(c, "9 ESTABAN VACÍOS", CX, 1180, 90, t, 2.6, 980, 900, RED)
def M_myth(c, t, ev, sd, geo=None):
    stars(c, t, 0.3, 0); veil(c, 0.2)
    for i, lab in enumerate(["TÉ CALIENTE", "MESA SERVIDA"]):
        pillf(c, lab, CX, 300 + i * 150, 70, AMBER, t, 0.3 + i * 0.8); xmark(c, 100, 300 + i * 150, 34, t, 1.6 + i * 0.6)
    slamf(c, "MENTIRA", CX, 740, 160, t, 2.6, 980, 900, RED)
    pillf(c, "LO INVENTÓ CONAN DOYLE · 1884", CX, 940, 48, ICE, t, 3.3); pillf(c, "EN UN CUENTO", CX, 1040, 52, WHITE, t, 4.0)
def M_ques(c, t, ev, sd, geo=None):
    stars(c, t, 0.6, t * 4); veil(c, 0.1)
    slamf(c, "¿POR QUÉ LO ABANDONARON?", CX, 230, 96, t, 0.1, 980, 900, WHITE)
    pillf(c, "SEGUÍA A FLOTE", CX, 440, 54, TEAL, t, 1.2); pillf(c, "¿UNA EXPLOSIÓN SIN RASTRO?", CX, 550, 54, AMBER, t, 2.6)
    stamp(c, "DOS EXPERIMENTOS LO INTENTARON", RED, CX, 700, t, 4.0, 36, -0.03)
    radar(c, CX, 960, 190, t + 5, 0.6, 0.12, TEAL)
    pillf(c, "VÍDEO COMPLETO HOY · 20:00", CX, 1180, 56, AMBER, t, 6.0)
SM_ = dict(hook=M_hook, found=M_found, cargo=M_cargo, myth=M_myth, ques=M_ques)

# ============================================================ N: Anticitera
def N_hook(c, t, ev, sd, geo=None):
    stars(c, t, 0.35, 0); veil(c, 0.15)
    gear(c, 540, 700, 330, 37, t * 0.3, BRONZE, 0.95 * fi(t, 0.0, 0.4)); gear(c, 330, 430, 140, 15, -t * 0.3 * 37 / 15, (0.62, 0.42, 0.2), fi(t, 0.4, 0.4)); gear(c, 760, 960, 160, 20, -t * 0.3 * 37 / 20, (0.62, 0.42, 0.2), fi(t, 0.6, 0.4))
    n = int(count(t, 0.2, 1.4, 0, 37)); Tf(c, f"{n}", CX, 700, 300, 900, 900, WHITE, fi(t, 0.2)); slamf(c, "ENGRANAJES", CX, 880, 100, t, 1.0, 980, 900, AMBER)
    slamf(c, "HACE 2.000 AÑOS", CX, 160, 100, t, 2.5, 980, 900, WHITE)
def N_wreck(c, t, ev, sd, geo=None):
    sea(c, t, y0=900, amp=20); veil(c, 0.25)
    slamf(c, "SACADA DE UN NAUFRAGIO", CX, 170, 80, t, 0.1, 980, 900, WHITE); pillf(c, "HACIA 1900 · SEGÚN EL SMITHSONIAN", CX, 290, 40, ICE, t, 0.9)
    n = int(count(t, 1.0, 2.0, 0, 82)); Tf(c, f"{n}", CX, 560, 300, 900, 900, BRONZE, 1.0); Tf(c, "FRAGMENTOS DE BRONCE", CX, 740, 66, 980, 900, WHITE, fi(t, 1.2))
    r = random.Random(8)
    for i in range(min(n, 60)):
        x = 100 + r.random() * 880; y = 900 + r.random() * 280; rgba(c, BRONZE, 0.9 * fi(t, 1.0 + i * 0.03, 0.2)); c.new_sub_path(); c.arc(x, y, 6 + r.random() * 12, 0, 6.2832); c.fill()
def N_use(c, t, ev, sd, geo=None):
    stars(c, t, 0.5, 0); veil(c, 0.2)
    slamf(c, "PREDECÍA ECLIPSES", CX, 190, 100, t, 0.1, 980, 900, WHITE)
    cx, cy = CX, 600; ph = clamp((t - 0.8) / 4.0)
    rgba(c, (0.95, 0.9, 0.7), 1); c.new_sub_path(); c.arc(cx, cy, 180, 0, 6.2832); c.fill()
    mx = cx - 420 + 840 * ph; rgba(c, (0.05, 0.06, 0.1), 1); c.new_sub_path(); c.arc(mx, cy, 178, 0, 6.2832); c.fill()
    pillf(c, "TAMBIÉN: POSICIÓN DE LA LUNA", CX, 920, 46, ICE, t, 2.4); pillf(c, "FECHA: ≈150 a. C.", CX, 1030, 54, AMBER, t, 4.2); pillf(c, "SEGÚN LAS INSCRIPCIONES DE LA CARCASA", CX, 1130, 34, GRAY, t, 5.2)
def N_now(c, t, ev, sd, geo=None):
    stars(c, t, 0.35, 0); veil(c, 0.2)
    gear(c, 540, 560, 240, 37, t * 0.35, BRONZE, 0.9); gear(c, 760, 330, 100, 15, -t * 0.35 * 37 / 15, (0.62, 0.42, 0.2), 0.9)
    slamf(c, "MECANISMO DE ANTICITERA", CX, 960, 76, t, 0.2, 980, 900, WHITE)
    pillf(c, "MUSEO ARQUEOLÓGICO NACIONAL · ATENAS", CX, 1090, 40, TEAL, t, 1.8)
def N_ques(c, t, ev, sd, geo=None):
    stars(c, t, 0.6, t * 4); veil(c, 0.1)
    slamf(c, "¿QUÉ MÁS SABRÍAN", CX, 330, 96, t, 0.1, 980, 900, WHITE); slamf(c, "CONSTRUIR?", CX, 470, 140, t, 0.9, 980, 900, AMBER)
    stamp(c, "NO LO SABEMOS", RED, CX, 660, t, 2.2, 52, -0.03)
    radar(c, CX, 920, 180, t + 5, 0.6, 0.12, TEAL); pillf(c, "SUSCRÍBETE · BAJO RADAR", CX, 1180, 56, AMBER, t, 3.4)
SN_ = dict(hook=N_hook, wreck=N_wreck, use=N_use, now=N_now, ques=N_ques)

# ============================================================ V: Voynich
def glyphs(c, x, y, w, rows, t, col, seed=1, al=1.0):
    r = random.Random(seed)
    for k in range(rows):
        xx = x
        while xx < x + w - 30:
            ww = 14 + r.random() * 26; a = fi(t, 0.3 + k * 0.1, 0.4) * al
            rgba(c, col, a); c.set_line_width(4); c.move_to(xx, y + k * 44); c.curve_to(xx + ww * 0.3, y + k * 44 - 16 - r.random() * 10, xx + ww * 0.7, y + k * 44 + 16, xx + ww, y + k * 44 - r.random() * 8); c.stroke(); xx += ww + 10
def V_hook(c, t, ev, sd, geo=None):
    stars(c, t, 0.3, 0); veil(c, 0.1)
    rgba(c, PARCH, fi(t, 0.1, 0.3)); rrect(c, 140, 260, 800, 760, 20); c.fill(); rgba(c, (0.45, 0.32, 0.18), 1); c.set_line_width(8); rrect(c, 140, 260, 800, 760, 20); c.stroke()
    glyphs(c, 190, 330, 700, 14, t, (0.25, 0.17, 0.1), 2)
    slamf(c, "NADIE PUEDE LEERLO", CX, 140, 100, t, 0.8, 980, 900, WHITE)
    slamf(c, "+600 AÑOS", CX, 1130, 130, t, 2.4, 980, 900, AMBER)
def V_what(c, t, ev, sd, geo=None):
    stars(c, t, 0.3, 0); veil(c, 0.2)
    slamf(c, "MANUSCRITO VOYNICH", CX, 170, 100, t, 0.1, 980, 900, WHITE)
    rgba(c, PARCH, 1); rrect(c, 140, 300, 800, 520, 20); c.fill(); glyphs(c, 190, 360, 700, 9, t, (0.25, 0.17, 0.1), 5)
    pillf(c, "ESCRITURA DESCONOCIDA", CX, 920, 56, AMBER, t, 1.4); pillf(c, "NO SE PARECE A NINGÚN IDIOMA CONOCIDO", CX, 1030, 38, ICE, t, 2.8)
    pillf(c, "ALGUNOS SÍMBOLOS RECUERDAN AL LATÍN", CX, 1130, 34, GRAY, t, 4.4)
def V_date(c, t, ev, sd, geo=None):
    stars(c, t, 0.3, 0); veil(c, 0.2)
    slamf(c, "2011 · UNIV. DE ARIZONA", CX, 170, 84, t, 0.1, 980, 900, WHITE)
    for i in range(4):
        rgba(c, PARCH, fi(t, 0.8 + i * 0.5, 0.2)); rrect(c, 140 + i * 205, 320, 170, 220, 10); c.fill(); rgba(c, RED, fi(t, 0.8 + i * 0.5, 0.2)); c.rectangle(140 + i * 205 + 130, 320 + 10, 30, 8); c.fill()
    pillf(c, "4 MUESTRAS DE PERGAMINO", CX, 620, 54, ICE, t, 1.0)
    Tf(c, "SIGLO XV", CX, 850, 200, 980, 900, AMBER, fi(t, 3.0)); pillf(c, "UN SIGLO MÁS ANTIGUO DE LO PENSADO", CX, 1030, 44, TEAL, t, 4.0)
def V_found(c, t, ev, sd, geo=None):
    stars(c, t, 0.3, 0); veil(c, 0.2)
    Tf(c, f"{int(count(t, 0.2, 1.2, 1400, 1912))}", CX, 280, 240, 980, 900, WHITE, 1.0)
    pillf(c, "WILFRID VOYNICH · LIBRERO", CX, 480, 52, AMBER, t, 1.2); pillf(c, "VILLA MONDRAGONE · CERCA DE ROMA", CX, 590, 42, ICE, t, 2.4); pillf(c, "UN BAÚL DE LOS JESUITAS", CX, 690, 42, GRAY, t, 3.6)
    stamp(c, "MURIÓ 18 AÑOS DESPUÉS SIN DESCIFRARLO", RED, CX, 900, t, 5.0, 36, -0.03)
def V_ques(c, t, ev, sd, geo=None):
    stars(c, t, 0.6, t * 4); veil(c, 0.1)
    for i, (lab, col) in enumerate([("¿UN IDIOMA?", TEAL), ("¿UN CÓDIGO?", AMBER), ("¿UN ENGAÑO?", RED)]): slamf(c, lab, CX, 300 + i * 190, 130, t, 0.3 + i * 0.9, 980, 900, col)
    stamp(c, "NADIE LO SABE", WHITE, CX, 940, t, 3.4, 56, -0.03)
    pillf(c, "HOY, EN YALE (BEINECKE)", CX, 1060, 40, ICE, t, 3.8); pillf(c, "SUSCRÍBETE · BAJO RADAR", CX, 1180, 56, AMBER, t, 5.0)
SV_ = dict(hook=V_hook, what=V_what, date=V_date, found=V_found, ques=V_ques)

SCENES = {"M": SM_, "N": SN_, "V": SV_}[os.environ.get("SHORTM", "M")]
def sfx_for(sid, ev, sd):
    out = [(0.0, "hit")]
    for i in range(1, len(ev)): out.append((ev[i] - 0.05, "whoosh"))
    out += [(1.0, "ping"), (2.4, "ping")]
    if sid == "ques": out.append((2.4, "stamp"))
    return out
