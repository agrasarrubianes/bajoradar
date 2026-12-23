import os, math, random
os.environ.setdefault("BR_W", "1080"); os.environ.setdefault("BR_H", "1920")
from engine import *
from scenes_ss import Tf, slamf, pillf, fi, fo, veil, stars, CX
from scenes_mc import sea, xmark, tick

ICE = (0.62, 0.82, 1.0); PARCH = (0.86, 0.78, 0.60); INK = (0.22, 0.14, 0.08); JUN = (0.06, 0.16, 0.10); JUN2 = (0.10, 0.26, 0.16)
CODE = ["WRGOABABD", "MLIAOI", "WTBIMPANETP", "MLIABOAIAQC", "ITTMTSAMSTGAB"]

def jungle(c, t, al=1.0):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgba(0, 0.03, 0.09, 0.08, al); g.add_color_stop_rgba(1, 0.05, 0.16, 0.10, al); c.set_source(g); c.paint()
    r = random.Random(7)
    for k in range(9):
        x = r.uniform(0, W); h = r.uniform(500, 900); rgba(c, JUN2, 0.6 * al); c.set_line_width(26); c.move_to(x, H); c.curve_to(x + 30 * math.sin(t * 0.5 + k), H - h * 0.5, x - 40, H - h * 0.8, x + 60 * math.sin(t * 0.4 + k), H - h); c.stroke()
        for a in range(5):
            ang = -0.6 + a * 0.3; rgba(c, JUN2, 0.55 * al); c.save(); c.translate(x + 60 * math.sin(t * 0.4 + k), H - h); c.rotate(ang - 1.57); c.move_to(0, 0); c.curve_to(30, 60, 30, 160, 0, 240); c.curve_to(-30, 160, -30, 60, 0, 0); c.fill(); c.restore()

def soldier(c, x, y, s, al=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    rgba(c, (0.2, 0.24, 0.16), al); rrect(c, -45, -150, 90, 150, 16); c.fill()
    rgba(c, (0.8, 0.68, 0.55), al); c.new_sub_path(); c.arc(0, -185, 36, 0, 6.2832); c.fill()
    rgba(c, (0.18, 0.2, 0.12), al); c.move_to(-42, -192); c.curve_to(-30, -240, 30, -240, 42, -192); c.close_path(); c.fill()
    rgba(c, (0.12, 0.1, 0.08), al); c.set_line_width(10); c.move_to(30, -120); c.line_to(150, -190); c.stroke()
    c.restore()

def O_hook(c, t, ev, sd, geo=None):
    jungle(c, t); veil(c, 0.25)
    T(c, "1945", CX, 380, 260, 900, TEAL, fi(t, 0.0, 0.1)); T(c, "FIN DE LA GUERRA", CX, 530, 56, 900, WHITE, fi(t, 0.4))
    if t > 2.2: slamf(c, "1974", CX, 800, 330, t, 2.2, 980, 900, RED); pillf(c, "SE RINDE", CX, 1000, 70, AMBER, t, 3.0)
    if t > 4.2: T(c, f"{int(count(t, 4.2, 1.0, 0, 29))} AÑOS DESPUÉS", CX, 1160, 64, 900, WHITE, fi(t, 4.2, 0.2))
def O_order(c, t, ev, sd, geo=None):
    jungle(c, t); veil(c, 0.2)
    slamf(c, "LUBANG · FILIPINAS", CX, 190, 90, t, 0.1, 980, 900, WHITE)
    soldier(c, CX, 1060, 2.4, fi(t, 0.3))
    pillf(c, "DICIEMBRE 1944", CX, 340, 54, AMBER, t, 0.8); pillf(c, "ORDEN: NUNCA RENDIRSE", CX, 470, 60, RED, t, 2.2)
    pillf(c, "TAMPOCO QUITARSE LA VIDA", CX, 590, 46, ICE, t, 3.6)
def O_leaf(c, t, ev, sd, geo=None):
    jungle(c, t); veil(c, 0.25)
    slamf(c, "FOLLETOS", CX, 200, 120, t, 0.1, 980, 900, WHITE)
    for i in range(7):
        a = fi(t, 0.3 + i * 0.25, 0.3); y = (t * 110 + i * 260) % 1500 + 250; x = 140 + (i * 157) % 800
        c.save(); c.translate(x, y); c.rotate(0.3 * math.sin(t * 1.3 + i)); rgba(c, PARCH, 0.9 * a); rrect(c, -70, -50, 140, 100, 6); c.fill(); rgba(c, INK, 0.5 * a); c.set_line_width(4); c.move_to(-50, -20); c.line_to(50, -20); c.move_to(-50, 8); c.line_to(30, 8); c.stroke(); c.restore()
    pillf(c, "«LA GUERRA HA TERMINADO»", CX, 1000, 60, TEAL, t, 1.0)
    pillf(c, "ÉL: «PROPAGANDA ENEMIGA»", CX, 1130, 60, RED, t, 3.2)
def O_end(c, t, ev, sd, geo=None):
    jungle(c, t); veil(c, 0.2)
    slamf(c, "10 MAR 1974", CX, 200, 130, t, 0.1, 980, 900, WHITE)
    soldier(c, 340, 1100, 2.0, 1.0)
    c.save(); c.translate(720, 1100); rgba(c, (0.3, 0.3, 0.38), 1.0); rrect(c, -45, -150, 90, 150, 16); c.fill(); rgba(c, (0.8, 0.68, 0.55), 1.0); c.new_sub_path(); c.arc(0, -185, 36, 0, 6.2832); c.fill(); c.restore()
    pillf(c, "SU EX-COMANDANTE VIAJA HASTA ALLÍ", CX, 420, 46, AMBER, t, 1.0)
    pillf(c, "SE LO ORDENA EN PERSONA", CX, 540, 54, TEAL, t, 2.6)
    pillf(c, "ENTREGA SU ESPADA", CX, 660, 54, WHITE, t, 5.0)
def O_dark(c, t, ev, sd, geo=None):
    jungle(c, t); veil(c, 0.5)
    slamf(c, "LA OTRA CARA", CX, 200, 130, t, 0.1, 980, 900, RED)
    T(c, f"{int(count(t, 1.0, 1.2, 0, 30))}", CX, 560, 330, 900, RED, fi(t, 1.0, 0.2)); pillf(c, "MUERTES DE CIVILES ATRIBUIDAS", CX, 780, 52, WHITE, t, 1.6)
    pillf(c, "SEGÚN TESTIMONIOS DE VECINOS", CX, 900, 46, AMBER, t, 2.4)
    pillf(c, "NO LO RECOGE SU AUTOBIOGRAFÍA", CX, 1020, 42, ICE, t, 4.4)
    pillf(c, "HISTORIADORES DUDAN: TENÍA PRENSA Y RADIO", CX, 1140, 40, AMBER, t, 6.6)
def O_ques(c, t, ev, sd, geo=None):
    jungle(c, t); veil(c, 0.35)
    slamf(c, "¿FIEL O CIEGO?", CX, 330, 150, t, 0.1, 980, 900, WHITE)
    pillf(c, "SOLDADO FIEL", CX, 640, 70, TEAL, t, 1.0); pillf(c, "NO QUISO SABER", CX, 800, 70, RED, t, 2.0)
    pillf(c, "SUSCRÍBETE · BAJO RADAR", CX, 1040, 64, AMBER, t, 3.6)
SO_ = dict(hook=O_hook, order=O_order, leaf=O_leaf, end=O_end, dark=O_dark, ques=O_ques)

# ---------------- S: teaser Somerton (estética papel/sepia)
def paper(c, x, y, w, h, al=1.0, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); rgba(c, PARCH, al); rrect(c, -w / 2, -h / 2, w, h, 8); c.fill(); c.restore()
def sepia(c, t):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgba(0, 0.10, 0.08, 0.06, 1); g.add_color_stop_rgba(1, 0.04, 0.03, 0.03, 1); c.set_source(g); c.paint()
    rgba(c, (0.55, 0.45, 0.3), 0.05); c.set_line_width(3)
    for k in range(0, H, 60): c.move_to(0, k); c.line_to(W, k); c.stroke()
def S_hook(c, t, ev, sd, geo=None):
    sepia(c, t)
    Tf(c, "1948", CX, 260, 300, 900, 900, (0.95, 0.85, 0.6), fi(t, 0, 0.1)); T(c, "ADELAIDA · AUSTRALIA", CX, 430, 54, 900, WHITE, fi(t, 0.4))
    slamf(c, "SIN NOMBRE", CX, 680, 150, t, 1.2, 980, 900, RED)
    pillf(c, "SIN CARTERA · SIN DOCUMENTOS", CX, 880, 48, AMBER, t, 2.4)
    for i in range(6):
        a = fi(t, 3.6 + i * 0.3, 0.2); y = 1030 + (i // 3) * 120; x = 230 + (i % 3) * 310
        rgba(c, (0.4, 0.35, 0.3), a); rrect(c, x - 110, y - 32, 220, 64, 8); c.fill(); rgba(c, RED, a); c.set_line_width(8); c.move_to(x - 110, y - 32); c.line_to(x + 110, y + 32); c.stroke()
    pillf(c, "ETIQUETAS CORTADAS", CX, 1250, 54, RED, t, 5.0)
def S_paper(c, t, ev, sd, geo=None):
    sepia(c, t)
    slamf(c, "BOLSILLO ESCONDIDO", CX, 220, 90, t, 0.1, 980, 900, WHITE)
    a = fi(t, 1.0, 0.3); paper(c, CX, 640, 800, 300, a, -0.05); T(c, "TAMÁM SHUD", CX, 645, 88, 900, INK, a, 1.0, "cc", -0.05)
    pillf(c, "ARRANCADO DE UN LIBRO DE POEMAS", CX, 920, 44, AMBER, t, 2.6)
    pillf(c, "SIGNIFICA: «ACABÓ»", CX, 1050, 60, TEAL, t, 4.8)
def S_code(c, t, ev, sd, geo=None):
    sepia(c, t)
    slamf(c, "EL CÓDIGO", CX, 200, 120, t, 0.1, 980, 900, WHITE)
    paper(c, CX, 640, 900, 520, fi(t, 0.4, 0.3))
    for i, ln in enumerate(CODE): T(c, ln, CX, 440 + i * 96, 66, 800, INK, fi(t, 0.9 + i * 0.4, 0.25))
    pillf(c, "SIN DESCIFRAR", CX, 1020, 70, RED, t, 3.4); T(c, f"{int(count(t, 3.8, 1.2, 0, 78))} AÑOS", CX, 1160, 80, 900, WHITE, fi(t, 3.8, 0.2))
def S_ques(c, t, ev, sd, geo=None):
    sepia(c, t)
    T(c, "2022", CX, 240, 260, 900, (0.95, 0.85, 0.6), fi(t, 0, 0.1)); pillf(c, "«SABEMOS QUIÉN ERA»", CX, 440, 56, AMBER, t, 1.0)
    slamf(c, "¿Y LA POLICÍA?", CX, 680, 130, t, 3.0, 980, 900, WHITE)
    pillf(c, "NO LO HA CONFIRMADO", CX, 880, 64, RED, t, 4.6)
    pillf(c, "VÍDEO COMPLETO EN EL CANAL", CX, 1060, 54, TEAL, t, 7.0); pillf(c, "ENLACE EN EL 1.er COMENTARIO", CX, 1170, 46, AMBER, t, 8.0)
SS_ = dict(hook=S_hook, paper=S_paper, code=S_code, ques=S_ques)

SCENES = {"O": SO_, "S": SS_}[os.environ.get("SHORTO", "O")]
def sfx_for(sid, ev, sd):
    out = [(0.0, "hit")]
    for i in range(1, len(ev)): out.append((ev[i] - 0.05, "whoosh"))
    out += [(1.0, "ping"), (2.4, "ping"), (4.2, "ping")]
    if sid in ("hook", "dark", "ques"): out.append((2.4, "stamp"))
    return out
