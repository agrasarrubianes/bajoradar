import math
from engine import *
from geo4 import *

CX = W / 2
def fi(t, t0, d=0.3): return clamp((t - t0) / d)
def fo(t, t1, d=0.3): return 1 - clamp((t - t1) / d)
def Tf(c, text, x, y, size, maxw=1000, w=900, col=WHITE, al=1.0, sc=1.0, anc="cc"):
    s = sp(text, int(size), w, col)
    if s[1] > maxw: size = size * maxw / s[1]
    T(c, text, x, y, size, w, col, al, sc, anc)
def slamf(c, text, x, y, size, t, t0, maxw=1000, w=900, col=WHITE):
    p = t - t0
    if p < 0: return
    s = sp(text, int(size), w, col)
    if s[1] > maxw: size = size * maxw / s[1]
    T(c, text, x, y, size, w, col, clamp(p / 0.08), lerp(1.3, 1.0, eo(p / 0.2)))
def veil(c, a): rgba(c, BG, a); c.rectangle(0, 0, W, H); c.fill()

ES_RED = (0.78, 0.09, 0.14); ES_YEL = (1.0, 0.78, 0.05); FR_BLU = (0.0, 0.22, 0.62); FR_RED = (0.93, 0.16, 0.22)
WATER = (0.06, 0.17, 0.27)

def flag(c, kind, x, y, w, h, al=1.0, t=0.0):
    n = 28; sw = w / n + 1
    for i in range(n):
        u = i / n; dy = math.sin(t * 4 - u * 5) * h * 0.035 * u; x0 = x + u * w
        if kind == "es":
            rgba(c, ES_RED, al); c.rectangle(x0, y + dy, sw, h * 0.25); c.fill()
            rgba(c, ES_YEL, al); c.rectangle(x0, y + dy + h * 0.25, sw, h * 0.5); c.fill()
            rgba(c, ES_RED, al); c.rectangle(x0, y + dy + h * 0.75, sw, h * 0.25); c.fill()
        else:
            rgba(c, FR_BLU if u < 1 / 3 else ((0.97, 0.97, 0.97) if u < 2 / 3 else FR_RED), al); c.rectangle(x0, y + dy, sw, h); c.fill()

def arrow(c, x0, y0, x1, y1, col, al, w=10):
    ang = math.atan2(y1 - y0, x1 - x0); rgba(c, col, al); c.set_line_width(w); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(x0, y0); c.line_to(x1, y1); c.stroke()
    c.move_to(x1, y1); c.line_to(x1 - 36 * math.cos(ang - 0.45), y1 - 36 * math.sin(ang - 0.45)); c.line_to(x1 - 36 * math.cos(ang + 0.45), y1 - 36 * math.sin(ang + 0.45)); c.close_path(); c.fill()

def xc(y, cx, cy): return cx + 60 * math.sin((y - cy) / 240)

def river(c, t, k=0.0, cx=540, cy=700, al=1.0, hw=120):
    ys = list(range(-200, H + 220, 20))
    rgba(c, mix(LAND, ESP, 0.16), al); c.move_to(-600, ys[0])
    for y in ys: c.line_to(xc(y, cx, cy) - hw, y)
    c.line_to(-600, ys[-1]); c.close_path(); c.fill()
    rgba(c, mix(LAND, FRA, 0.16), al); c.move_to(2500, ys[0])
    for y in ys: c.line_to(xc(y, cx, cy) + hw, y)
    c.line_to(2500, ys[-1]); c.close_path(); c.fill()
    rgba(c, WATER, al); c.move_to(xc(ys[0], cx, cy) - hw, ys[0])
    for y in ys: c.line_to(xc(y, cx, cy) - hw, y)
    for y in reversed(ys): c.line_to(xc(y, cx, cy) + hw, y)
    c.close_path(); c.fill()
    rgba(c, (0.75, 0.85, 0.95), 0.5 * al); c.set_line_width(3)
    for sgn in (-1, 1):
        c.move_to(xc(ys[0], cx, cy) + sgn * hw, ys[0])
        for y in ys: c.line_to(xc(y, cx, cy) + sgn * hw, y)
        c.stroke()
    rgba(c, (0.55, 0.75, 0.95), 0.22 * al); c.set_line_width(2)
    for j in range(16):
        y0 = ((j * 97 + t * 55) % (H + 300)) - 150; off = ((j * 53) % 160) - 80
        c.move_to(xc(y0, cx, cy) + off, y0); c.line_to(xc(y0 + 40, cx, cy) + off, y0 + 40); c.stroke()
    ix = xc(cy, cx, cy); col = mix(FRA, ESP, k)
    c.save(); c.translate(ix, cy); c.rotate(0.12); c.scale(46, 190); c.new_sub_path(); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
    rgba(c, col, 0.95 * al); c.fill_preserve(); rgba(c, WHITE, 0.9 * al); c.set_line_width(4); c.stroke()

def cal_ring(c, cx, cy, R, p_es, p_fr, lw=46, al=1.0):
    d_es = 181 / 365; a0 = -math.pi / 2
    rgba(c, DIM, al); c.set_line_width(lw); c.new_sub_path(); c.arc(cx, cy, R, 0, 2 * math.pi); c.stroke()
    if p_es > 0:
        rgba(c, ESP, al); c.set_line_width(lw); c.new_sub_path(); c.arc(cx, cy, R, a0, a0 + 2 * math.pi * d_es * p_es); c.stroke()
    if p_fr > 0:
        rgba(c, FRA, al); c.set_line_width(lw); c.new_sub_path(); c.arc(cx, cy, R, a0 + 2 * math.pi * d_es, a0 + 2 * math.pi * (d_es + (1 - d_es) * p_fr)); c.stroke()
    months = [("FEB", 28), ("MAR", 31), ("ABR", 30), ("MAY", 31), ("JUN", 30), ("JUL", 31), ("AGO", 31), ("SEP", 30), ("OCT", 31), ("NOV", 30), ("DIC", 31), ("ENE", 31)]
    acc = 0
    for name, d in months:
        mid = (acc + d / 2) / 365; ang = a0 + 2 * math.pi * mid; acc += d
        T(c, name, cx + (R + 56) * math.cos(ang), cy + (R + 56) * math.sin(ang), 30, 700, GRAY, al)

def sc_hook(c, t, ev, sd, geo):
    cam = cam_lerp((-3.4, 41.6, 2300), (ISL[0], ISL[1], 52000), eio(t / 4.6))
    draw_map4(c, geo, cam, t, {"Spain": mix(LAND, ESP, 0.22), "France": mix(LAND, FRA, 0.22)}, 0.95)
    x, y = scr(cam, *ISL); pulse(c, x, y, t, RED, fi(t, 0.2), 11)
    veil(c, 0.45)
    slamf(c, "CAMBIA DE PAÍS", CX, 330, 130, t, 0.0, 980, 900, WHITE)
    slamf(c, "2 VECES AL AÑO", CX, 480, 130, t, 0.5, 980, 900, AMBER)
    a = fi(t, 1.4, 0.3)
    flag(c, "fr", 110, 680, 360, 240, a, t); flag(c, "es", 610, 680, 360, 240, a, t)
    arrow(c, 490, 800, 490 + 100 * eio((t - 2.4) / 0.5), 800, WHITE, a * fi(t, 2.4, 0.1), 10)
    Tf(c, "FRANCIA", 290, 970, 50, 340, 900, FRA, fi(t, 1.8)); Tf(c, "ESPAÑA", 790, 970, 50, 340, 900, ESP, fi(t, 2.8))
    Tf(c, "<1 HECTÁREA", CX, 1090, 70, 700, 900, WHITE, fi(t, 3.2))

def sc_place(c, t, ev, sd, geo):
    river(c, t, 0.0, 540, 720)
    veil(c, 0.15)
    slamf(c, "ISLA DE LOS FAISANES", CX, 230, 84, t, 0.1, 980, 900, WHITE)
    la = fi(t, 0.6)
    Tf(c, "ESPAÑA", 210, 480, 58, 340, 900, ESP, la); Tf(c, "Irún", 210, 540, 38, 300, 700, WHITE, la)
    Tf(c, "FRANCIA", 870, 480, 58, 340, 900, FRA, la); Tf(c, "Hendaya", 870, 540, 38, 300, 700, WHITE, la)
    Tf(c, "RÍO BIDASOA", CX, 340, 36, 600, 800, (0.7, 0.85, 1.0), la)
    n = int(count(t, 1.0, 1.6, 0, 6820))
    Tf(c, f"{n:,}".replace(",", ".") + " m²", CX, 1010, 120, 900, 900, WHITE, fi(t, 1.0, 0.2))
    Tf(c, "menos que un campo de fútbol", CX, 1100, 38, 900, 700, AMBER, fi(t, 3.0))
    T(c, "esquema · no a escala", CX, 1190, 26, 500, GRAY, 0.8)

def sc_rule(c, t, ev, sd, geo):
    cx, cy, R = CX, 620, 300
    p_es = eio((t - 0.2) / 2.4) if t < ev[1] else 1.0
    p_fr = eio((t - ev[1] - 0.1) / 2.4) if t > ev[1] else 0.0
    cal_ring(c, cx, cy, R, p_es, p_fr, 56)
    T(c, "UN AÑO", cx, cy - 10, 64, 900, WHITE, 1.0); T(c, "365 días", cx, cy + 56, 38, 700, GRAY, 1.0)
    flag(c, "es", 130, 1010, 200, 133, fi(t, 0.3), t); Tf(c, "ESPAÑA", 640, 1040, 64, 600, 900, ESP, fi(t, 0.3)); Tf(c, "1 FEB → 31 JUL", 640, 1105, 46, 600, 800, WHITE, fi(t, 0.3))
    if t > ev[1]:
        c.save(); c.translate(0, 190)
        flag(c, "fr", 130, 1010 - 190 + 0, 200, 133, fi(t, ev[1] + 0.1), t) if False else None
        c.restore()
    if t > ev[1]:
        a = fi(t, ev[1] + 0.1)
        # franja francesa encima de la española (sube) para no pasar de y=1250
        rgba(c, BG, a); c.rectangle(0, 975, W, 215); c.fill()
        flag(c, "fr", 130, 1010, 200, 133, a, t); Tf(c, "FRANCIA", 640, 1040, 64, 600, 900, FRA, a); Tf(c, "1 AGO → 31 ENE", 640, 1105, 46, 600, 800, WHITE, a)

def sc_nobody(c, t, ev, sd, geo):
    river(c, t, 0.0, 540, 720, 0.8); veil(c, 0.55)
    slamf(c, "NADIE VIVE AQUÍ", CX, 420, 110, t, 0.1, 980, 900, WHITE)
    slamf(c, "NO SE PUEDE VISITAR", CX, 600, 96, t, 1.2, 980, 900, WHITE)
    stamp(c, "DESHABITADA", RED, CX, 820, t, 2.2, 66, -0.04)

def sc_treaty(c, t, ev, sd, geo):
    river(c, t, 0.5, 540, 720, 0.35); veil(c, 0.6)
    slamf(c, "7 NOV 1659", CX, 330, 150, t, 0.1, 980, 900, WHITE)
    slamf(c, "TRATADO DE LOS PIRINEOS", CX, 480, 76, t, 0.9, 980, 900, AMBER)
    stamp(c, "FIRMADO EN LA ISLA", TEAL, CX, 640, t, 2.0, 50, -0.03)
    if t > 4.0:
        n = int(count(t, 4.0, 2.4, 0, 24)); Tf(c, f"{n} años", CX, 860, 150, 900, 900, RED, fi(t, 4.0, 0.2))
        Tf(c, "de guerra España–Francia", CX, 975, 46, 960, 700, GRAY, fi(t, 4.6))

def sc_outro(c, t, ev, sd, geo):
    radar(c, CX, 560, 380, t + 3, 0.6, 0.12, TEAL)
    Tf(c, "BAJO RADAR", CX, 380, 130, 900, 900, WHITE, fi(t, 0.0))
    p = eb((t - 0.3) / 0.5); pr = 1 - 0.07 * math.sin(clamp((t - 1.5) * 3, 0, 3.14))
    rgba(c, RED, clamp(p)); rrect(c, CX - 300 * pr, 600 - 70 * pr, 600 * pr, 140 * pr, 70 * pr); c.fill(); Tf(c, "SUSCRÍBETE", CX, 600, 70 * pr, 520, 900, WHITE, clamp(p))
    Tf(c, "VÍDEO COMPLETO EN EL CANAL", CX, 800, 50, 960, 800, WHITE, fi(t, 0.8))
    Tf(c, "MAÑANA · 20:00", CX, 890, 60, 960, 800, AMBER, fi(t, 1.4))

SCENES = dict(hook=sc_hook, place=sc_place, rule=sc_rule, nobody=sc_nobody, treaty=sc_treaty, outro=sc_outro)

def sfx_for(sid, ev, sd):
    if sid == "hook": return [(0.0, "slam"), (0.5, "slam"), (1.4, "whoosh"), (2.4, "ding"), (3.2, "hit")]
    if sid == "place": return [(0.1, "slam"), (1.0, "riser"), (3.0, "ping")]
    if sid == "rule": return [(0.2, "riser"), (ev[1] + 0.1, "riser")]
    if sid == "nobody": return [(0.1, "slam"), (1.2, "slam"), (2.2, "stamp")]
    if sid == "treaty": return [(0.1, "slam"), (0.9, "slam"), (2.0, "stamp"), (4.0, "riser"), (6.4, "hit")]
    if sid == "outro": return [(0.3, "hit"), (1.5, "stamp")]
    return []
