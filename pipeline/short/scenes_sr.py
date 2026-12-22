import os, math, random
os.environ.setdefault("BR_W", "1080"); os.environ.setdefault("BR_H", "1920")
from engine import *
from scenes_ss import Tf, slamf, pillf, fi, fo, veil, stars, CX
from scenes_mc import sea, wave_y, xmark, tick, SEA

ICE = (0.62, 0.82, 1.0); PARCH = (0.86, 0.78, 0.60); INK = (0.22, 0.14, 0.08)

def post(c, x, y, h, w, al=1.0, word=None, carve=1.0, size=60):
    g = cairo.RadialGradient(x, y - h / 2, 20, x, y - h / 2, 520); g.add_color_stop_rgba(0, 1, 0.75, 0.3, 0.4 * al); g.add_color_stop_rgba(1, 1, 0.75, 0.3, 0); c.set_source(g); c.paint()
    rgba(c, (0.32, 0.21, 0.12), al); rrect(c, x - w / 2, y - h, w, h, 12); c.fill()
    if word:
        for i, ch in enumerate(word[:int(len(word) * carve)]): T(c, ch, x, y - h + 70 + i * size * 1.2, size, 900, (0.06, 0.04, 0.02), al)
def cross(c, x, y, s, col, al=1.0, w=18):
    rgba(c, col, al); c.set_line_width(w); c.set_line_cap(cairo.LINE_CAP_ROUND); c.move_to(x - s, y); c.line_to(x + s, y); c.stroke(); c.move_to(x, y - s * 1.2); c.line_to(x, y + s * 1.2); c.stroke()
def ground(c, y=1500):
    rgba(c, (0.05, 0.09, 0.07), 1); c.move_to(0, H)
    for x in range(0, W + 40, 40): c.line_to(x, y + 12 * math.sin(x / 190.0))
    c.line_to(W, H); c.close_path(); c.fill()

# ================= R: teaser Roanoke
def R_hook(c, t, ev, sd, geo=None):
    stars(c, t, 0.5, 0); veil(c, 0.15); ground(c, 1500)
    post(c, 540, 1520, 760, 220, 1.0, "CROATOAN" if t > 2.0 else None, clamp((t - 2.0) / 1.2), 64)
    if t < 2.0: Tf(c, f"{int(count(t, 0.1, 1.4, 0, 115))}+", CX, 380, 330, 900, 900, WHITE, 1.0); slamf(c, "COLONOS", CX, 600, 100, t, 0.7, 980, 900, AMBER)
    else: slamf(c, "1 PALABRA", CX, 260, 150, t, 2.0, 980, 900, AMBER); pillf(c, "ROANOKE · 1590", CX, 420, 54, ICE, t, 2.6)
def R_signal(c, t, ev, sd, geo=None):
    stars(c, t, 0.4, 0); veil(c, 0.2); ground(c, 1560)
    slamf(c, "LA SEÑAL ACORDADA", CX, 200, 100, t, 0.1, 980, 900, WHITE)
    pillf(c, "1.º  GRABAR EL DESTINO", CX, 480, 54, TEAL, t, 1.2); pillf(c, "2.º  CRUZ = PELIGRO", CX, 620, 54, RED, t, 2.8)
    cross(c, CX, 960, 110, RED, fi(t, 3.0, 0.3), 30); pillf(c, "AVISO DE EMERGENCIA", CX, 1180, 46, AMBER, t, 3.6)
def R_found(c, t, ev, sd, geo=None):
    stars(c, t, 0.4, 0); veil(c, 0.15); ground(c, 1560)
    slamf(c, "18 AGO 1590", CX, 180, 110, t, 0.1, 980, 900, WHITE)
    post(c, 540, 1580, 880, 240, 1.0, "CROATOAN", clamp((t - 1.0) / 1.2), 68)
    if t > 3.4:
        a = fi(t, 3.4, 0.2); cross(c, 300, 760, 90, RED, a, 26); rgba(c, RED, a); c.set_line_width(26); c.move_to(190, 640); c.line_to(410, 900); c.stroke()
        slamf(c, "SIN CRUZ", CX, 420, 150, t, 3.6, 980, 900, RED)
    pillf(c, "NI LUCHA NI PRISA", CX, 300, 46, TEAL, t, 5.2); pillf(c, "CASAS DESMONTADAS, NO QUEMADAS", CX, 1640, 40, AMBER, t, 7.0)
def R_ques(c, t, ev, sd, geo=None):
    stars(c, t, 0.6, t * 4); veil(c, 0.1)
    slamf(c, "¿ADÓNDE FUERON?", CX, 230, 120, t, 0.1, 980, 900, WHITE)
    rgba(c, PARCH, fi(t, 1.0, 0.3)); rrect(c, 130, 380, 820, 560, 20); c.fill()
    if t > 1.4:
        a = fi(t, 1.4, 0.3); rgba(c, INK, 0.6 * a); c.set_line_width(5); c.move_to(700, 420); c.curve_to(640, 560, 700, 700, 600, 860); c.stroke()
    if t > 2.8:
        a = fi(t, 2.8, 0.3)
        for k in range(4):
            c.save(); c.translate(380, 640); c.rotate(k * math.pi / 2 - math.pi / 4); rgba(c, RED if k % 2 == 0 else (0.15, 0.3, 0.9), a); c.move_to(0, 0); c.line_to(22, -22); c.line_to(0, -84); c.line_to(-22, -22); c.close_path(); c.fill(); c.restore()
        pulse(c, 380, 640, t, AMBER, a, 40)
    pillf(c, "UN SÍMBOLO OCULTO BAJO UN PARCHE", CX, 1040, 40, AMBER, t, 3.2); pillf(c, "APUNTA TIERRA ADENTRO", CX, 1130, 46, TEAL, t, 4.2)
    pillf(c, "VÍDEO COMPLETO HOY · 20:00", CX, 1290, 56, AMBER, t, 5.6)
SR_ = dict(hook=R_hook, signal=R_signal, found=R_found, ques=R_ques)

# ================= F: Flannan Isles
def lighthouse(c, x, y, s, t, beam=1.0, al=1.0, lit=True):
    c.save(); c.translate(x, y); c.scale(s, s)
    if lit and beam > 0:
        for sgn in (-1, 1):
            g = cairo.LinearGradient(0, -300, sgn * 700, -300); g.add_color_stop_rgba(0, 1, 0.9, 0.5, 0.45 * beam * al); g.add_color_stop_rgba(1, 1, 0.9, 0.5, 0); c.set_source(g)
            c.move_to(0, -300); c.line_to(sgn * 700, -300 - 90 * math.sin(t * 2)); c.line_to(sgn * 700, -300 + 90 + 40 * math.sin(t * 2)); c.close_path(); c.fill()
    rgba(c, (0.88, 0.88, 0.9), al); c.move_to(-60, 0); c.line_to(-38, -280); c.line_to(38, -280); c.line_to(60, 0); c.close_path(); c.fill()
    rgba(c, (0.8, 0.15, 0.15), al); c.rectangle(-52, -140, 104, 36); c.fill()
    rgba(c, (0.15, 0.15, 0.2), al); c.rectangle(-48, -320, 96, 40); c.fill()
    rgba(c, (1, 0.85, 0.35) if lit else (0.2, 0.2, 0.25), al); c.rectangle(-30, -312, 60, 26); c.fill()
    c.restore()
def F_hook(c, t, ev, sd, geo=None):
    sea(c, t, y0=1280, amp=26); veil(c, 0.35)
    lit = t < 2.2 or int(t * 6) % 2 == 0
    lighthouse(c, 540, 1280, 1.5, t, 1.0 if t < 2.2 else 0.0, 1.0, t < 2.2)
    Tf(c, "3", CX, 280, 420, 900, 900, WHITE, 1.0); slamf(c, "FAREROS", CX, 520, 110, t, 0.5, 980, 900, AMBER)
    if t > 2.4: slamf(c, "0 EN EL FARO", CX, 700, 100, t, 2.4, 980, 900, RED)
def F_log(c, t, ev, sd, geo=None):
    sea(c, t, y0=1500, amp=20, al=0.5); veil(c, 0.45)
    slamf(c, "FLANNAN ISLES · 1900", CX, 170, 80, t, 0.1, 980, 900, WHITE)
    rgba(c, PARCH, fi(t, 0.6, 0.3)); rrect(c, 120, 300, 840, 430, 18); c.fill()
    for i, (lab, ok) in enumerate([("12 DIC", True), ("13 DIC", True), ("14 DIC", False), ("15 DIC", False)]):
        a = fi(t, 1.0 + i * 0.9, 0.3); T(c, lab, 330, 380 + i * 80, 46, 900, INK if ok else RED, a, 1.0, "cc"); T(c, "LIBRO" if ok else "PIZARRA", 700, 380 + i * 80, 42, 900, INK if ok else RED, a)
    pillf(c, "ÚLTIMA ANOTACIÓN EN EL LIBRO: 13 DIC", CX, 860, 40, AMBER, t, 4.2); pillf(c, "14 Y 15 EN UNA PIZARRA", CX, 960, 48, TEAL, t, 5.4)
def F_found(c, t, ev, sd, geo=None):
    sea(c, t, y0=1500, amp=20, al=0.5); veil(c, 0.4)
    slamf(c, "26 DIC 1900", CX, 180, 120, t, 0.1, 980, 900, WHITE)
    pillf(c, "EL RELEVO NO ENCUENTRA A NADIE", CX, 330, 42, RED, t, 0.8)
    items = [("LÁMPARAS PREPARADAS", TEAL), ("COCINA ORDENADA", TEAL), ("FALTAN 2 ABRIGOS", AMBER)]
    for i, (lab, col) in enumerate(items):
        a = fi(t, 2.0 + i * 1.5, 0.3)
        if a > 0: rgba(c, DIM, a); rrect(c, 110, 460 + i * 150, 860, 110, 18); c.fill(); rgba(c, col, a); c.set_line_width(5); rrect(c, 110, 460 + i * 150, 860, 110, 18); c.stroke(); T(c, lab, CX, 516 + i * 150, 48, 900, WHITE, a)
    if t > 6.2: stamp(c, "SIN RASTRO DE LOS TRES HOMBRES", RED, CX, 1040, t, 6.2, 40, -0.03)
def F_myth(c, t, ev, sd, geo=None):
    stars(c, t, 0.3, 0); veil(c, 0.2)
    slamf(c, "NO ESTÁ CONFIRMADO", CX, 200, 90, t, 0.1, 980, 900, WHITE)
    for i, lab in enumerate(["SILLA VOLCADA", "COMIDA SIN TOCAR"]):
        pillf(c, lab, CX, 420 + i * 150, 66, AMBER, t, 0.5 + i * 0.7); xmark(c, 110, 420 + i * 150, 34, t, 1.6 + i * 0.6)
    slamf(c, "VIENE DE UN POEMA", CX, 800, 110, t, 2.6, 980, 900, RED)
    pillf(c, "LOS DOCUMENTOS NO LO CONFIRMAN", CX, 980, 42, ICE, t, 3.4)
def F_ques(c, t, ev, sd, geo=None):
    sea(c, t, y0=1400, amp=40); veil(c, 0.35)
    slamf(c, "¿UNA OLA GIGANTE?", CX, 220, 120, t, 0.1, 980, 900, WHITE)
    pillf(c, "CONCLUSIÓN DEL INFORME OFICIAL (1901)", CX, 420, 40, TEAL, t, 1.2); pillf(c, "SE LLEVÓ A LOS 3 AL MAR", CX, 520, 52, AMBER, t, 2.4)
    pillf(c, "HIPÓTESIS · NADIE LO VIO", CX, 640, 46, RED, t, 3.6)
    lighthouse(c, 540, 1500, 1.1, t, 0.6, 1.0)
    pillf(c, "SUSCRÍBETE · BAJO RADAR", CX, 820, 60, AMBER, t, 5.0)
SF_ = dict(hook=F_hook, log=F_log, found=F_found, myth=F_myth, ques=F_ques)

SCENES = {"R": SR_, "F": SF_}[os.environ.get("SHORTR", "R")]
def sfx_for(sid, ev, sd):
    out = [(0.0, "hit")]
    for i in range(1, len(ev)): out.append((ev[i] - 0.05, "whoosh"))
    out += [(1.0, "ping"), (2.4, "ping")]
    if sid == "ques": out.append((2.4, "stamp"))
    return out
