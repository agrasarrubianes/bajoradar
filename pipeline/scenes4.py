import math
from engine import *
from geo4 import *

def fi(t, t0, d=0.4): return clamp((t - t0) / d)
def fo(t, t1, d=0.4): return 1 - clamp((t - t1) / d)
def veil(c, a=0.4): rgba(c, BG, a); c.rectangle(0, 0, W, H); c.fill()
def vis(t, a, b, d=0.4): return fi(t, a, d) * fo(t, b, d)   # visible entre a y b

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

def xc(y, cx=960, cy=470): return cx + 90 * math.sin((y - cy) / 240)

def river(c, t, k=0.0, sc=1.0, cx=960, cy=470, al=1.0, hw=165, show_flag=True):
    c.save(); c.translate(cx, cy); c.scale(sc, sc); c.translate(-cx, -cy)
    ys = list(range(-200, H + 220, 20))
    # orilla izquierda (España) y derecha (Francia)
    rgba(c, mix(LAND, ESP, 0.16), al); c.move_to(-600, ys[0])
    for y in ys: c.line_to(xc(y) - hw, y)
    c.line_to(-600, ys[-1]); c.close_path(); c.fill()
    rgba(c, mix(LAND, FRA, 0.16), al); c.move_to(2500, ys[0])
    for y in ys: c.line_to(xc(y) + hw, y)
    c.line_to(2500, ys[-1]); c.close_path(); c.fill()
    rgba(c, WATER, al); c.move_to(xc(ys[0]) - hw, ys[0])
    for y in ys: c.line_to(xc(y) - hw, y)
    for y in reversed(ys): c.line_to(xc(y) + hw, y)
    c.close_path(); c.fill()
    rgba(c, (0.75, 0.85, 0.95), 0.5 * al); c.set_line_width(3)
    for sgn in (-1, 1):
        c.move_to(xc(ys[0]) + sgn * hw, ys[0])
        for y in ys: c.line_to(xc(y) + sgn * hw, y)
        c.stroke()
    # corriente
    rgba(c, (0.55, 0.75, 0.95), 0.22 * al); c.set_line_width(2)
    for j in range(14):
        y0 = ((j * 97 + t * 55) % (H + 300)) - 150; off = ((j * 53) % 200) - 100
        c.move_to(xc(y0) + off, y0); c.line_to(xc(y0 + 40) + off, y0 + 40); c.stroke()
    # isla
    ix = xc(cy); col = mix(FRA, ESP, k)
    c.save(); c.translate(ix, cy); c.rotate(0.12); c.scale(58, 215); c.new_sub_path(); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
    rgba(c, col, 0.95 * al); c.fill_preserve(); rgba(c, WHITE, 0.9 * al); c.set_line_width(4); c.stroke()
    if show_flag: flag(c, "es" if k >= 0.5 else "fr", ix + 4, cy - 90, 70, 46, al, t)
    c.set_source_rgba(0.85, 0.87, 0.9, al); c.set_line_width(4); c.move_to(ix + 4, cy - 100); c.line_to(ix + 4, cy - 30); c.stroke()
    c.restore()

def cal_ring(c, cx, cy, R, p_es, p_fr, lw=46, al=1.0, today=None):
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
        T(c, name, cx + (R + 54) * math.cos(ang), cy + (R + 54) * math.sin(ang), 26, 700, GRAY, al)
    if today is not None:
        ang = a0 + 2 * math.pi * today
        x, y = cx + R * math.cos(ang), cy + R * math.sin(ang)
        rgba(c, WHITE, al); c.new_sub_path(); c.arc(x, y, 17, 0, 2 * math.pi); c.fill()
        rgba(c, RED, al); c.new_sub_path(); c.arc(x, y, 9, 0, 2 * math.pi); c.fill()

def wrap(c, lines, x, y, size, col=WHITE, al=1.0, w=700, anc="lc", lh=1.3):
    for i, ln in enumerate(lines): T(c, ln, x, y + i * size * lh, size, w, col, al, 1.0, anc)

# ------------------------------------------------------------------ escenas
def sc_hook(c, t, ev, sd, geo):
    p = eio(t / 9.0)
    cam = cam_lerp((-3.4, 41.6, 2900), (ISL[0], ISL[1], 70000), p)
    draw_map4(c, geo, cam, t, {"Spain": mix(LAND, ESP, 0.22), "France": mix(LAND, FRA, 0.22)}, 0.95)
    x, y = scr(cam, *ISL); pulse(c, x, y, t, RED, fi(t, 0.4), 11)
    veil(c, 0.42)
    a1 = fo(t, ev[1] - 0.1)
    if a1 > 0:
        for txt, yy, t0, col in (("MENOS DE 1 HECTÁREA", 330, 0.15, WHITE), ("CAMBIA DE PAÍS", 520, 1.3, WHITE), ("2 VECES AL AÑO", 700, 2.4, AMBER)):
            if a1 >= 1: slam(c, txt, W / 2, yy, 120, t, t0, 900, col)
            else: T(c, txt, W / 2, yy, 120, 900, col, a1)
    if ev[1] - 0.1 < t < ev[2] - 0.1:
        a = vis(t, ev[1], ev[2] - 0.1)
        flag(c, "fr", 250, 250, 520, 346, a, t); flag(c, "es", 1150, 250, 520, 346, a, t)
        T(c, "DIC 2026", 510, 650, 66, 900, WHITE, fi(t, ev[1] + 0.3) * a); T(c, "FRANCIA", 510, 725, 50, 900, FRA, fi(t, ev[1] + 0.3) * a)
        T(c, "1 FEB 2027", 1410, 650, 66, 900, WHITE, fi(t, ev[1] + 2.6) * a); T(c, "ESPAÑA", 1410, 725, 50, 900, ESP, fi(t, ev[1] + 2.6) * a)
        arrow(c, 830, 423, 830 + 260 * eio((t - ev[1] - 2.2) / 0.6), 423, WHITE, a * fi(t, ev[1] + 2.2, 0.1), 12)
    if t > ev[2] - 0.1:
        a = fi(t, ev[2], 0.4)
        slam(c, "NADIE VIVE AQUÍ", W / 2, 300, 100, t, ev[2] + 0.1, 900, WHITE)
        slam(c, "NADIE PUEDE VISITARLA", W / 2, 440, 100, t, ev[2] + 1.4, 900, WHITE)
        stamp(c, "DESHABITADA", RED, W / 2, 610, t, ev[2] + 2.4, 56, -0.04)
        slam(c, "¿POR QUÉ EXISTE?", W / 2, 790, 96, t, ev[2] + 3.4, 900, AMBER) if t < ev[2] + 99 else None

def sc_place(c, t, ev, sd, geo):
    sc = lerp(0.62, 1.0, eio(t / 6.0))
    river(c, t, 0.0, sc, 960, 470)
    veil(c, 0.18)
    slam(c, "ISLA DE LOS FAISANES", W / 2, 90, 66, t, 0.2, 900, WHITE)
    la = fi(t, 0.8)
    T(c, "ESPAÑA", 330, 250, 60, 900, ESP, la); T(c, "Irún", 330, 315, 36, 700, WHITE, la * 0.9)
    T(c, "FRANCIA", 1590, 250, 60, 900, FRA, la); T(c, "Hendaya", 1590, 315, 36, 700, WHITE, la * 0.9)
    T(c, "RÍO BIDASOA", 960, 175, 34, 800, (0.7, 0.85, 1.0), la * 0.8)
    stamp(c, "ESQUEMA · NO A ESCALA", GRAY, 1640, 835, t, 1.0, 22, 0.02)
    if ev[1] - 0.1 < t:
        a = fi(t, ev[1], 0.4) * fo(t, ev[2] - 0.1, 0.5)
        card(c, 100, 360, 640, 400, AMBER, a)
        n = int(count(t, ev[1] + 0.2, 1.6, 0, 6820)); T(c, f"{n:,}".replace(",", ".") + " m²", 420, 450, 104, 900, WHITE, a)
        T(c, "isla", 160, 540, 30, 700, GRAY, a, 1.0, "lc")
        rgba(c, DIM, a); rrect(c, 160, 555, 520, 34, 8); c.fill(); rgba(c, FRA, a); rrect(c, 160, 555, 520 * 6820 / 7140 * eo((t - ev[1] - 0.6) / 1.2), 34, 8); c.fill()
        T(c, "campo de fútbol (105×68 m) · 7.140 m²", 160, 625, 28, 700, GRAY, a, 1.0, "lc")
        rgba(c, DIM, a); rrect(c, 160, 645, 520, 34, 8); c.fill(); rgba(c, WHITE, a); rrect(c, 160, 645, 520 * eo((t - ev[1] - 1.2) / 1.2), 34, 8); c.fill()
        T(c, "MENOS QUE UN CAMPO", 420, 725, 34, 900, AMBER, a * fi(t, ev[1] + 2.6))
    if ev[2] - 0.1 < t:
        a = fo(t, ev[3] - 0.1, 0.5)
        for i, nm in enumerate(["ISLA DE LA CONFERENCIA", "ISLA DE LOS DIPLOMÁTICOS"]):
            al = fi(t, ev[2] + 0.2 + i * 0.9) * a
            card(c, 1150, 330 + i * 150, 670, 120, TEAL, al); T(c, nm, 1485, 395 + i * 150, 40, 800, WHITE, al)
        T(c, "TAMBIÉN LLAMADA", 1485, 305, 30, 700, GRAY, fi(t, ev[2]) * a)
    if t > ev[3] - 0.1:
        stamp(c, "SIN MUNICIPIO NI PROVINCIA", AMBER, W / 2, 700, t, ev[3] + 0.2, 56, -0.03)

def sc_rule(c, t, ev, sd, geo):
    cx, cy, R = 560, 470, 290
    veil(c, 0.0)
    p_es = eio((t - 0.4) / 3.0) if t < ev[1] else 1.0
    p_fr = eio((t - ev[1] - 0.2) / 3.0) if t > ev[1] else 0.0
    cal_ring(c, cx, cy, R, p_es, p_fr, 46)
    if t < ev[2]:
        T(c, "UN AÑO", cx, cy - 20, 58, 900, WHITE, 1.0); T(c, "365 días", cx, cy + 40, 36, 700, GRAY, 1.0)
    else:
        n1 = int(count(t, ev[2] + 0.1, 1.2, 0, 181)); n2 = int(count(t, ev[2] + 1.2, 1.2, 0, 184))
        T(c, str(n1), cx, cy - 55, 84, 900, ESP, 1.0); T(c, "días España", cx, cy - 5, 28, 700, GRAY, 1.0)
        T(c, str(n2), cx, cy + 75, 84, 900, FRA, fi(t, ev[2] + 1.0)); T(c, "días Francia", cx, cy + 125, 28, 700, GRAY, fi(t, ev[2] + 1.0))
    if t > 0.5:
        a = fi(t, 0.6)
        flag(c, "es", 1060, 160, 210, 140, a, t); T(c, "ESPAÑA", 1470, 195, 62, 900, ESP, a, 1.0, "cc"); T(c, "1 FEB → 31 JUL", 1470, 265, 44, 800, WHITE, a)
    if t > ev[1]:
        a = fi(t, ev[1] + 0.2)
        flag(c, "fr", 1060, 340, 210, 140, a, t); T(c, "FRANCIA", 1470, 375, 62, 900, FRA, a); T(c, "1 AGO → 31 ENE", 1470, 445, 44, 800, WHITE, a)
    if t > ev[2]:
        stamp(c, "AÑO NORMAL · SIN BISIESTO", GRAY, 1470, 540, t, ev[2] + 2.2, 28, -0.02)
    if t > ev[3] - 0.1:
        a = fi(t, ev[3], 0.5)
        card(c, 1020, 600, 780, 250, TEAL, a)
        T(c, "ARMADA ESPAÑOLA · 30 ENE 2026", 1410, 650, 28, 800, TEAL, a)
        wrap(c, ["«A partir del 1 de febrero, la Isla de los", "Faisanes, río Bidasoa, estará bajo", "jurisdicción española»"], 1410, 705, 32, WHITE, a, 700, "cc", 1.25)
        T(c, "vía Vozpópuli", 1410, 828, 22, 500, GRAY, a)

def sc_who(c, t, ev, sd, geo):
    if t < ev[1]:
        slam(c, "¿QUIÉN MANDA?", W / 2, 360, 150, t, 0.2, 900, WHITE)
        slam(c, "LOS MILITARES", W / 2, 560, 130, t, 1.5, 900, AMBER)
    # tarjetas
    c.save(); c.translate(0, 100)
    if t > ev[1] - 0.1:
        a = fi(t, ev[1], 0.5) * (1 if t < ev[3] - 0.2 else fo(t, ev[3] - 0.2, 0.4))
        # isla central
        ix, iy = W / 2, 330
        rgba(c, mix(FRA, ESP, 0.5), a); c.save(); c.translate(ix, iy); c.scale(60, 90); c.new_sub_path(); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.fill()
        rgba(c, WHITE, a); c.set_line_width(3); c.save(); c.translate(ix, iy); c.scale(60, 90); c.new_sub_path(); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.stroke()
        for sx_, col, nm, cc in ((330, ESP, "HONDARRIBIA", "ES"), (1590, FRA, "HENDAYA", "FR")):
            card(c, sx_ - 280, 190, 560, 270, col, a * fi(t, ev[1] + (0.3 if cc == "ES" else 1.0)))
            al = a * fi(t, ev[1] + (0.3 if cc == "ES" else 1.0))
            T(c, nm, sx_, 270, 62, 900, WHITE, al); T(c, "estación naval", sx_, 335, 36, 700, GRAY, al); T(c, "COMANDANTE", sx_, 392, 40, 900, col, al)
            rgba(c, col, al * 0.8); c.set_line_width(5); c.set_dash([14, 10], -t * 40)
            c.move_to(sx_ + (280 if cc == "ES" else -280), 325); c.line_to(ix + (-62 if cc == "ES" else 62), iy); c.stroke(); c.set_dash([])
        T(c, "FINALES DEL SIGLO XIX · SEGÚN EL DIARIO PÚBLICO", W / 2, 520, 32, 800, GRAY, a * fi(t, ev[1] + 1.4) * fo(t, ev[2] - 0.1, 0.3))
    c.restore()
    if ev[2] - 0.1 < t < ev[3] - 0.2:
        a = vis(t, ev[2], ev[3] - 0.2)
        by = 700
        rgba(c, WATER, 0.9 * a); c.rectangle(0, by - 80, W, 200); c.fill()
        rgba(c, (0.55, 0.75, 0.95), 0.25 * a); c.set_line_width(2)
        for j in range(18):
            xx = (j * 130 + t * 40) % (W + 200) - 100; c.move_to(xx, by - 50 + (j % 3) * 50); c.line_to(xx + 60, by - 50 + (j % 3) * 50); c.stroke()
        for j, (col, dirn, y0) in enumerate([(ESP, 1, by - 20), (FRA, -1, by + 40), (ESP, 1, by + 80), (FRA, -1, by - 50)]):
            u = ((t - ev[2]) * 0.16 + j * 0.27) % 1.0; bx = (u if dirn > 0 else 1 - u) * (W + 200) - 100
            rgba(c, col, a); c.move_to(bx - 40, y0); c.line_to(bx + 40, y0); c.line_to(bx + 26, y0 + 18); c.line_to(bx - 26, y0 + 18); c.close_path(); c.fill()
            rgba(c, WHITE, a * 0.9); c.move_to(bx, y0 - 52); c.line_to(bx + 26 * dirn, y0 - 4); c.line_to(bx, y0 - 4); c.close_path(); c.fill()
        slam(c, "DISPUTAS ENTRE PESCADORES", W / 2, 845, 56, t, ev[2] + 0.4, 900, WHITE)
    if t > ev[3] - 0.1:
        a = fi(t, ev[3], 0.5)
        px1, px2 = 700, 1220; ytop, ybot = 160, 470; u = clamp((t - ev[3] - 1.2) / 5.0); k = eio(u)
        for px in (px1, px2):
            rgba(c, (0.85, 0.87, 0.9), a); c.set_line_width(7); c.move_to(px, ytop - 20); c.line_to(px, 600); c.stroke()
        flag(c, "es", px1 + 6, lerp(ytop, ybot, k), 260, 173, a, t)
        flag(c, "fr", px2 + 6, lerp(ybot, ytop, k), 260, 173, a, t)
        T(c, "BAJA", px1 + 130, 650, 40, 900, ESP, a * fi(t, ev[3] + 1.0)); T(c, "SUBE", px2 + 130, 650, 40, 900, FRA, a * fi(t, ev[3] + 1.0))
        for i, tx in enumerate(["DISCURSOS", "HOMENAJE A LOS CAÍDOS", "CAMBIO DE BANDERA"]):
            al = fi(t, ev[3] + 0.6 + i * 0.9) * a; xx = [330, 960, 1590][i]
            card(c, xx - 280, 730, 560, 100, TEAL, al, DIM, 8); T(c, tx, xx, 785, 32, 800, WHITE, al)

def sc_treaty(c, t, ev, sd, geo):
    river(c, t, 0.5, 1.0, 960, 470, 0.35, 165, False)
    veil(c, 0.55)
    if t < ev[1]:
        slam(c, "UNA ISLA CON HISTORIA", W / 2, 440, 110, t, 0.2, 900, WHITE)
    if ev[1] - 0.1 < t < ev[2] - 0.2:
        a = vis(t, ev[1], ev[2] - 0.2)
        slam(c, "7 NOV 1659", W / 2, 330, 190, t, ev[1] + 0.1, 900, WHITE)
        slam(c, "TRATADO DE LOS PIRINEOS", W / 2, 520, 84, t, ev[1] + 1.4, 900, AMBER)
        stamp(c, "FIRMADO EN LA ISLA", TEAL, W / 2, 700, t, ev[1] + 2.6, 52, -0.03)
    if ev[2] - 0.1 < t < ev[3] - 0.2:
        a = vis(t, ev[2], ev[3] - 0.2)
        x0, x1, y = 260, 1660, 420
        rgba(c, DIM, a); rrect(c, x0, y - 22, x1 - x0, 44, 22); c.fill()
        pr = eio((t - ev[2] - 0.5) / 3.2)
        rgba(c, RED, a); rrect(c, x0, y - 22, (x1 - x0) * pr, 44, 22); c.fill()
        T(c, "1635", x0, y - 80, 70, 900, WHITE, a); T(c, "1659", x1, y - 80, 70, 900, WHITE, a)
        T(c, "GUERRA ESPAÑA–FRANCIA", W / 2, y - 120, 34, 800, GRAY, a)
        n = int(count(t, ev[2] + 0.5, 3.2, 0, 24)); T(c, f"{n} años", W / 2, y + 140, 120, 900, RED, a)
        T(c, "de conflicto", W / 2, y + 230, 44, 700, GRAY, a)
    if ev[3] - 0.1 < t < ev[4] - 0.2:
        a = vis(t, ev[3], ev[4] - 0.2)
        for xx, nm, sub in ((560, "LUIS XIV", "rey de Francia"), (1360, "MARÍA TERESA", "de Austria")):
            rgba(c, DIM, a); c.new_sub_path(); c.arc(xx, 400, 130, 0, 2 * math.pi); c.fill()
            rgba(c, TEAL if xx < 900 else AMBER, a); c.set_line_width(7); c.new_sub_path(); c.arc(xx, 400, 130, 0, 2 * math.pi); c.stroke()
            T(c, nm, xx, 400, 38, 900, WHITE, a); T(c, sub, xx, 450, 26, 600, GRAY, a)
        k = eio((t - ev[3] - 0.5) / 1.2)
        rgba(c, WHITE, a); c.set_line_width(8); c.move_to(700, 400); c.line_to(700 + 160 * k, 400); c.stroke()
        c.new_sub_path(); c.arc(960, 400, 26, 0, 2 * math.pi); c.set_line_width(9); c.stroke() if k > 0.9 else c.new_path()
        slam(c, "MATRIMONIO", W / 2, 640, 100, t, ev[3] + 1.4, 900, WHITE)
    if t > ev[4] - 0.1:
        slam(c, "MENOS DE 1 HECTÁREA", W / 2, 320, 100, t, ev[4] + 0.1, 900, WHITE)
        slam(c, "LA PAZ ENTRE DOS POTENCIAS", W / 2, 500, 78, t, ev[4] + 1.8, 900, AMBER)
        stamp(c, "DOCUMENTADO", TEAL, W / 2, 680, t, ev[4] + 3.4, 52, -0.03)

def sc_claims(c, t, ev, sd, geo):
    veil(c, 0.0)
    slam(c, "HECHOS  VS  RUMORES", W / 2, 90, 66, t, 0.2, 900, WHITE)
    xs = [330, 960, 1590]
    # documentado
    if t > ev[1] - 0.1:
        a = fi(t, ev[1], 0.5)
        card(c, xs[0] - 290, 170, 580, 600, TEAL, a)
        T(c, "DOCUMENTADO", xs[0], 235, 46, 900, TEAL, a); icon_check(c, xs[0], 310, 1.5, TEAL, a)
        for i, ln in enumerate([["Calendario:", "1 feb–31 jul → España"], ["Tratado de los", "Pirineos, 1659"], ["Anuncio de la", "Armada, ene 2026"]]):
            al = fi(t, ev[1] + 0.8 + i * 1.6) * a
            T(c, ln[0], xs[0], 420 + i * 108, 34, 800, WHITE, al); T(c, ln[1], xs[0], 458 + i * 108, 28, 600, GRAY, al)
    if t > ev[2] - 0.1:
        a = fi(t, ev[2], 0.5)
        card(c, xs[1] - 290, 170, 580, 600, AMBER, a)
        T(c, "SE REPITE", xs[1], 235, 46, 900, AMBER, a); icon_quote(c, xs[1], 310, 1.5, AMBER, a)
        wrap(c, ["«El condominio de", "soberanía alterna más", "antiguo y más pequeño", "del mundo»"], xs[1], 400, 36, WHITE, a * fi(t, ev[2] + 0.6), 800, "cc", 1.3)
        T(c, "lo publica la prensa", xs[1], 595, 28, 600, GRAY, a * fi(t, ev[2] + 1.6))
        stamp(c, "SIN CONTRASTAR", AMBER, xs[1], 690, t, ev[2] + 4.0, 34, -0.04)
    if t > ev[3] - 0.1:
        a = fi(t, ev[3], 0.5)
        card(c, xs[2] - 290, 170, 580, 600, RED, a)
        T(c, "CONTRADICTORIO", xs[2], 235, 42, 900, RED, a); icon_bang(c, xs[2], 310, 1.6, RED, a)
        T(c, "350 años", xs[2], 440, 76, 900, WHITE, a * fi(t, ev[3] + 0.8)); T(c, "según un medio", xs[2], 490, 28, 600, GRAY, a * fi(t, ev[3] + 0.8))
        T(c, "≠", xs[2], 555, 60, 900, RED, a * fi(t, ev[3] + 2.0))
        T(c, "~370 años", xs[2], 635, 76, 900, WHITE, a * fi(t, ev[3] + 2.6)); T(c, "según otro", xs[2], 685, 28, 600, GRAY, a * fi(t, ev[3] + 2.6))
        stamp(c, "NO DAMOS CIFRA", RED, xs[2], 750, t, ev[3] + 4.6, 30, -0.04)

def sc_today(c, t, ev, sd, geo):
    river(c, t, eio((t - ev[1] - 8.0) / 1.5) if t > ev[1] + 8.0 else 0.0, 0.7, 520, 470, 0.9, 150)
    veil(c, 0.35)
    if t < ev[1]:
        slam(c, "ESTE MISMO DICIEMBRE", W / 2, 420, 100, t, 0.2, 900, WHITE)
    if t > ev[1] - 0.1:
        a = fi(t, ev[1], 0.5) * fo(t, ev[2] - 0.2, 0.5)
        x0, x1, y = 1000, 1800, 300
        T(c, "JURISDICCIÓN FRANCESA", 1400, 150, 36, 900, FRA, a); T(c, "1 AGO 2026 → 31 ENE 2027", 1400, 200, 30, 700, GRAY, a)
        rgba(c, DIM, a); rrect(c, x0, y - 24, x1 - x0, 48, 24); c.fill()
        pr = 139 / 184 * eio((t - ev[1] - 0.5) / 2.2)
        rgba(c, FRA, a); rrect(c, x0, y - 24, (x1 - x0) * pr, 48, 24); c.fill()
        T(c, "HOY · 18 DIC", x0 + (x1 - x0) * pr, y - 60, 28, 900, WHITE, a * fi(t, ev[1] + 2.4), 1.0, "cc")
        n = int(count(t, ev[1] + 1.0, 3.0, 0, 45)); T(c, str(n), 1400, 470, 200, 900, WHITE, a)
        T(c, "DÍAS PARA EL 1 DE FEBRERO", 1400, 585, 36, 800, ESP, a)
        flag(c, "es", 1290, 650, 220, 146, a * fi(t, ev[1] + 3.6), t)
    if t > ev[2] - 0.1:
        a = fi(t, ev[2], 0.5) * fo(t, ev[3] - 0.2, 0.5)
        cal_ring(c, 1400, 430, 220, 1.0, 1.0, 36, a)
        T(c, "OTRA VEZ", 1400, 410, 52, 900, WHITE, a); T(c, "EL CICLO", 1400, 465, 40, 800, GRAY, a)
    if t > ev[3] - 0.1:
        a = fi(t, ev[3], 0.5)
        flag(c, "fr", 1020, 250, 300, 200, a, t); flag(c, "es", 1500, 250, 300, 200, a, t)
        arrow(c, 1350, 330, 1470, 330, WHITE, a, 10); arrow(c, 1470, 380, 1350, 380, WHITE, a, 10)
        slam(c, "SE TURNA", 1410, 580, 130, t, ev[3] + 0.4, 900, AMBER)

def sc_outro(c, t, ev, sd, geo):
    radar(c, W / 2, H / 2 - 40, 380, t + 3, 0.8, 0.12, TEAL)
    slam(c, "SE TURNAN", W / 2, 300, 120, t, 0.2, 900, WHITE)
    T(c, "UN TROZO DE RÍO", W / 2, 440, 60, 800, GRAY, fi(t, 1.0))
    if t > ev[1] - 0.1:
        slam(c, "MAÑANA A LAS 20:00", W / 2, 620, 96, t, ev[1] + 0.1, 900, AMBER)
        T(c, "OTRA HISTORIA BAJO EL RADAR", W / 2, 730, 50, 800, WHITE, fi(t, ev[1] + 1.0))
        stamp(c, "SUSCRÍBETE", RED, W / 2, 830, t, ev[1] + 3.0, 40, -0.03)

SCENES = dict(hook=sc_hook, place=sc_place, rule=sc_rule, who=sc_who, treaty=sc_treaty, claims=sc_claims, today=sc_today, outro=sc_outro)

def sfx_for(sid, ev, sd):
    if sid == "hook": return [(0.15, "slam"), (1.3, "slam"), (2.4, "hit"), (ev[1] + 0.3, "whoosh"), (ev[1] + 2.6, "ding"), (ev[2] + 0.1, "slam"), (ev[2] + 1.4, "slam"), (ev[2] + 2.4, "stamp"), (ev[2] + 3.4, "hit")]
    if sid == "place": return [(0.2, "slam"), (0.8, "whoosh"), (ev[1] + 0.2, "riser"), (ev[1] + 2.6, "ping"), (ev[2] + 0.2, "ping"), (ev[2] + 1.1, "ping"), (ev[3] + 0.2, "stamp")]
    if sid == "rule": return [(0.4, "riser"), (ev[1] + 0.2, "riser"), (ev[2] + 0.1, "ding"), (ev[2] + 1.2, "ding"), (ev[2] + 2.2, "stamp"), (ev[3], "whoosh")]
    if sid == "who": return [(0.2, "slam"), (1.5, "hit"), (ev[1] + 0.3, "whoosh"), (ev[1] + 1.0, "whoosh"), (ev[2] + 0.4, "slam"), (ev[3] + 0.6, "ping"), (ev[3] + 1.5, "ping"), (ev[3] + 2.4, "ping")]
    if sid == "treaty": return [(0.2, "slam"), (ev[1] + 0.1, "hit"), (ev[1] + 1.4, "slam"), (ev[1] + 2.6, "stamp"), (ev[2] + 0.5, "riser"), (ev[2] + 3.7, "hit"), (ev[3] + 0.5, "whoosh"), (ev[3] + 1.4, "slam"), (ev[4] + 0.1, "slam"), (ev[4] + 1.8, "slam"), (ev[4] + 3.4, "stamp")]
    if sid == "claims": return [(0.2, "slam"), (ev[1], "whoosh"), (ev[1] + 0.8, "ding"), (ev[1] + 2.4, "ding"), (ev[1] + 4.0, "ding"), (ev[2], "whoosh"), (ev[2] + 4.0, "stamp"), (ev[3], "whoosh"), (ev[3] + 2.6, "hit"), (ev[3] + 4.6, "stamp")]
    if sid == "today": return [(0.2, "slam"), (ev[1], "whoosh"), (ev[1] + 1.0, "riser"), (ev[1] + 4.0, "hit"), (ev[1] + 8.0, "whoosh"), (ev[2], "whoosh"), (ev[3] + 0.4, "slam")]
    if sid == "outro": return [(0.2, "slam"), (ev[1] + 0.1, "hit"), (ev[1] + 3.0, "stamp")]
    return []
