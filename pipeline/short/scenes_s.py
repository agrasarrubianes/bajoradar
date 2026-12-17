import math
from engine import *
from geo3 import *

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
DK = {"Egypt": (0.15, 0.17, 0.2), "Sudan": (0.15, 0.17, 0.2)}
CB = (33.62, 21.80)

def sc_hook(c, t, ev, sd, geo):
    cam = cam_lerp((30.5, 24.0, 3100), (33.6, 21.9, 9000), eio(t / 6.5))
    draw_map3(c, geo, cam, t, DK, 0.9); x, y = scr(cam, *CB); pulse(c, x, y, t, RED, fi(t, 0.2), 12)
    veil(c, 0.3)
    n = int(count(t, 0.0, 1.0, 0, 2060))
    Tf(c, f"{n:,}".replace(",", ".") + " km²", CX, 420, 160, 960, 900, WHITE, 1.0, lerp(1.2, 1.0, eo(t / 0.25)))
    slamf(c, "NINGÚN PAÍS", CX, 650, 120, t, 0.6, 960, 900, RED); slamf(c, "LO QUIERE", CX, 810, 120, t, 1.5, 960, 900, WHITE)
    if t > 3.2: Tf(c, "¿POR QUÉ?", CX, 1000, 100, 900, 900, AMBER, fi(t, 3.2, 0.2), lerp(1.3, 1.0, eo((t - 3.2) / 0.25)))

def sc_where(c, t, ev, sd, geo):
    cam = cam_lerp((33.6, 21.9, 9000), (34.6, 22.2, 9500), eio(t / sd[0]))
    draw_map3(c, geo, cam, t, {"Egypt": mix((0.15, 0.17, 0.2), EGY, 0.3), "Sudan": mix((0.15, 0.17, 0.2), SUD, 0.3)}, 0.95)
    hline(c, cam, 22.0, eio(t / 1.5), RED, 6)
    mlab(c, cam, 33.0, 23.3, "EGIPTO", 60, EGY, 0.95); mlab(c, cam, 33.0, 20.6, "SUDÁN", 60, SUD, 0.95)
    slamf(c, "1899", 300, 200, 150, t, 0.5, 500, 900, WHITE)
    slamf(c, "1902", 780, 200, 150, t, 3.6, 500, 900, TEAL)
    T(c, "DOS FRONTERAS BRITÁNICAS", CX, 330, 44, 800, GRAY, fi(t, 1.0))

def sc_flip(c, t, ev, sd, geo):
    cam = (34.9, 22.3, 15000)
    draw_map3(c, geo, cam, t, DK, 0.95)
    k = eio((t - ev[1] - 0.1) / 0.6)
    b = mix(SUD, EGY, k); h = mix(EGY, SUD, k)
    poly(c, cam, BIR, b, 0.85, 1, 6); poly(c, cam, HAL, h, 0.85, 1, 6)
    hline(c, cam, 22.0, 1.0, RED, 3, [14, 10], t)
    bx, by = scr(cam, *CB)
    T(c, "BIR TAWIL", bx, by + 90, 50, 900, WHITE, 1.0)
    if t < ev[1]: slamf(c, "1899 → SUDÁN", CX, 220, 120, t, 0.2, 960, 900, SUD)
    else: slamf(c, "1902 → EGIPTO", CX, 220, 120, t, ev[1] + 0.05, 960, 900, EGY)
    T(c, "esquema · no a escala", CX, 1230, 28, 500, GRAY, 0.8)

def sc_halaib(c, t, ev, sd, geo):
    cam = (35.0, 22.5, 14000)
    draw_map3(c, geo, cam, t, DK, 0.5); veil(c, 0.55)
    pa = eo((t - 0.3) / 1.4)
    Tf(c, "HALAIB", 120, 330, 60, 800, 900, WHITE, 1.0, 1.0, "lc")
    rgba(c, DIM, 0.9); rrect(c, 120, 370, 840, 100, 20); c.fill(); rgba(c, AMBER, 1); rrect(c, 120, 370, 840 * pa, 100, 20); c.fill()
    Tf(c, f"{int(20580 * pa):,}".replace(",", ".") + " km²", 150, 420, 56, 400, 900, BG, clamp((pa - 0.2) * 3), 1.0, "lc")
    Tf(c, "BIR TAWIL", 120, 560, 60, 800, 900, WHITE, 1.0, 1.0, "lc")
    rgba(c, DIM, 0.9); rrect(c, 120, 600, 840, 100, 20); c.fill(); rgba(c, WHITE, 1); rrect(c, 120, 600, 840 * 0.1 * pa, 100, 20); c.fill()
    Tf(c, f"{int(2060 * pa):,}".replace(",", ".") + " km²", 840 * 0.1 * pa + 150, 650, 50, 400, 900, WHITE, clamp((pa - 0.2) * 3), 1.0, "lc")
    if t > 2.0: slamf(c, "×10", CX, 860, 190, t, 2.0, 700, 900, RED)
    if t > 4.2:
        Tf(c, "COSTA EN EL MAR ROJO", CX, 1020, 56, 940, 900, TEAL, fi(t, 4.2))
        n = int(count(t, 5.2, 2.0, 0, 27000)); Tf(c, f"{n:,}".replace(",", ".") + " personas", CX, 1110, 64, 940, 900, WHITE, fi(t, 5.2))

def sc_choice(c, t, ev, sd, geo):
    cam = (34.9, 22.3, 15000)
    draw_map3(c, geo, cam, t, DK, 0.4); veil(c, 0.6)
    a = fi(t, 0.1)
    card(c, 90, 250, 900, 330, RED, a); T(c, "RECLAMAR", CX, 340, 46, 800, GRAY, a); Tf(c, "BIR TAWIL", CX, 440, 110, 800, 900, WHITE, a); T(c, "+ un desierto", CX, 530, 40, 600, GRAY, a)
    T(c, "VS", CX, 650, 90, 900, RED, fi(t, 0.9))
    b = fi(t, 1.6)
    card(c, 90, 740, 900, 330, AMBER, b); T(c, "PERDER", CX, 830, 46, 800, GRAY, b); Tf(c, "HALAIB", CX, 930, 110, 800, 900, WHITE, b); T(c, "– la costa", CX, 1020, 40, 600, GRAY, b)
    if t > 3.2: slamf(c, "PREFIEREN PERDER EL DESIERTO", CX, 1160, 56, t, 3.2, 960, 900, WHITE)

def sc_kings(c, t, ev, sd, geo):
    cam = (33.62, 21.80, 40000)
    draw_map3(c, geo, cam, t, DK, 0.6); poly(c, cam, BIR, WHITE, 0.15, 0.8, 3); veil(c, 0.5)
    if t < ev[1]:
        for i in range(4):
            x = 190 + i * 235; tk = fi(t, 1.6 + i * 0.5, 0.2)
            icon_crown(c, x, 420, 1.9, (1, 0.8, 0.15), fi(t, 0.2 + i * 0.2))
            if tk > 0: icon_x(c, x, 420, 2.6 * lerp(1.7, 1.0, eo(tk)), RED, tk)
        Tf(c, "REYES DE BIR TAWIL", CX, 250, 80, 960, 900, WHITE, fi(t, 0.1))
        if t > 3.6: slamf(c, "NINGUNO RECONOCIDO", CX, 700, 90, t, 3.6, 960, 900, RED)
    else:
        u = t - ev[1]
        Tf(c, "BAJO RADAR", CX, 380, 130, 900, 900, WHITE, fi(t, ev[1]))
        p = eb((u - 0.3) / 0.5); pr = 1 - 0.07 * math.sin(clamp((u - 1.5) * 3, 0, 3.14))
        rgba(c, RED, clamp(p)); rrect(c, CX - 300 * pr, 560 - 70 * pr, 600 * pr, 140 * pr, 70 * pr); c.fill(); Tf(c, "SUSCRÍBETE", CX, 560, 70 * pr, 520, 900, WHITE, clamp(p))
        Tf(c, "VÍDEO COMPLETO EN EL CANAL", CX, 760, 50, 960, 800, WHITE, fi(t, ev[1] + 0.8))
        Tf(c, "MAÑANA · 20:00", CX, 850, 60, 960, 800, AMBER, fi(t, ev[1] + 1.4))

SCENES = dict(hook=sc_hook, where=sc_where, flip=sc_flip, halaib=sc_halaib, choice=sc_choice, kings=sc_kings)

def sfx_for(sid, ev, sd):
    if sid == "hook": return [(0.0, "slam"), (0.6, "slam"), (1.5, "slam"), (3.2, "hit")]
    if sid == "where": return [(0.1, "whoosh"), (0.5, "slam"), (3.6, "slam")]
    if sid == "flip": return [(0.2, "hit"), (ev[1] + 0.1, "whoosh"), (ev[1] + 0.5, "stamp")]
    if sid == "halaib": return [(0.3, "riser"), (2.0, "slam"), (4.2, "ping"), (5.2, "ping")]
    if sid == "choice": return [(0.1, "hit"), (0.9, "slam"), (1.6, "hit"), (3.2, "stamp")]
    if sid == "kings": return [(1.6 + i * 0.5, "slam") for i in range(4)] + [(3.6, "stamp"), (ev[1] + 0.3, "hit")]
    return []
