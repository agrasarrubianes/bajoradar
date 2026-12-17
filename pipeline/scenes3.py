import math
from engine import *
from geo3 import *

def fi(t, t0, d=0.4): return clamp((t - t0) / d)
def fo(t, t1, d=0.4): return 1 - clamp((t - t1) / d)

C_AFR = (30.5, 24.0, 5400); C_ES = (34.0, 22.0, 15500); C_BIR = (33.62, 21.80, 62000); C_HAL = (35.5, 22.5, 26000)
BIRC = (33.65, 21.80)

def veil(c, a=0.4):
    rgba(c, BG, a); c.rectangle(0, 0, W, H); c.fill()

def title(c, t, text, y=110, size=58, col=WHITE, t0=0.2, x=W / 2, anc="cc"):
    slam(c, text, x, y, size, t, t0, 900, col, anc)

def sc_hook(c, t, ev, sd, geo):
    p = eio(t / 16.0)
    cam = cam_lerp((29.0, 26.0, 4300), (33.6, 21.9, 9000), p)
    draw_map3(c, geo, cam, t, {"Egypt": (0.15, 0.17, 0.2), "Sudan": (0.15, 0.17, 0.2)}, 0.85)
    bx, by = scr(cam, *BIRC)
    pulse(c, bx, by, t, RED, fi(t, 1.0), 12)
    veil(c, 0.35 * (1 - fi(t, ev[1] + 1.0, 1.0)))
    a1 = fo(t, ev[1] - 0.1, 0.4)
    if a1 > 0:
        n = int(count(t, 0.15, 1.3, 0, 2060)); s = f"{n:,}".replace(",", ".")
        T(c, s + " km²", W / 2, 330, 170, 900, WHITE, fi(t, 0.1, 0.15) * a1, lerp(1.25, 1.0, eo((t - 0.1) / 0.3)))
        slam(c, "NINGÚN PAÍS", W / 2, 540, 150, t, 1.5, 900, RED) if a1 >= 1 else T(c, "NINGÚN PAÍS", W / 2, 540, 150, 900, RED, a1)
        slam(c, "LO QUIERE", W / 2, 710, 130, t, 2.6, 900, WHITE) if a1 >= 1 else T(c, "LO QUIERE", W / 2, 710, 130, 900, WHITE, a1)
    if t >= ev[1]:
        a2 = fi(t, ev[1], 0.4) * fo(t, ev[2] - 0.1, 0.4)
        T(c, "EGIPTO", scr(cam, 31.5, 24.6)[0], scr(cam, 31.5, 24.6)[1], 70, 900, WHITE, a2 * 0.9)
        T(c, "SUDÁN", scr(cam, 31.5, 20.6)[0], scr(cam, 31.5, 20.6)[1], 70, 900, WHITE, a2 * 0.9)
        T(c, "UN PEDAZO DE DESIERTO", W / 2, 130, 56, 900, WHITE, a2)
    if t >= ev[2] - 0.1:
        al = fi(t, ev[2], 0.4)
        slam(c, "UNA PARADOJA", W / 2, 180, 110, t, ev[2] + 0.1, 900, AMBER)
        T(c, "de la geografía", W / 2, 270, 48, 600, GRAY, fi(t, ev[2] + 1.4))

def sc_place(c, t, ev, sd, geo):
    p = eio((t - 0.2) / 5.0); cam = cam_lerp(C_ES, C_BIR, p)
    q = eio((t - ev[1] - 0.2) / 2.2); cam = cam_lerp(cam, C_AFR, q)
    draw_map3(c, geo, cam, t, {"Egypt": (0.15, 0.17, 0.2), "Sudan": (0.15, 0.17, 0.2)}, 0.9)
    hline(c, cam, 22.0, 1.0, (0.7, 0.7, 0.75), 2, [10, 8], t)
    pulse_a = 1.0
    poly(c, cam, BIR, WHITE, 0.22 + 0.1 * math.sin(t * 3), 1.0, 5 if cam[2] > 20000 else 3)
    bx, by = scr(cam, *BIRC)
    if cam[2] > 20000: T(c, "BIR TAWIL", bx, by - 6, 66, 900, WHITE, fi(t, 2.0))
    else: pulse(c, bx, by, t, RED, 1.0, 10); T(c, "BIR TAWIL", bx + 40, by + 70, 44, 900, WHITE, fi(t, ev[1] + 1.8), 1, "lc")
    if t < ev[1]:
        n = int(count(t, 1.0, 1.8, 0, 2060))
        card(c, 120, 640, 640, 250, AMBER, fi(t, 1.0))
        T(c, f"{n:,}".replace(",", ".") + " km²", 440, 735, 104, 900, WHITE, fi(t, 1.0)); T(c, "≈ ISLA DE TENERIFE (2.034 km²)", 440, 825, 32, 700, AMBER, fi(t, 3.2))
        stamp(c, "ESQUEMA · NO A ESCALA", GRAY, W - 330, 100, t, 0.8, 26, 0.03)
    else:
        title(c, t, "LA ÚNICA TIERRA SIN RECLAMAR", 120, 60, WHITE, ev[1] + 0.2)
        T(c, "fuera de la Antártida", W / 2, 190, 36, 600, GRAY, fi(t, ev[1] + 1.2))
        stamp(c, "DOCUMENTADO", TEAL, W / 2, 900, t, ev[1] + 2.4, 40, -0.03)

def fills_99(f): return {"Egypt": mix((0.15, 0.17, 0.2), EGY, 0.35 * f), "Sudan": mix((0.15, 0.17, 0.2), SUD, 0.30 * f)}

def sc_l1899(c, t, ev, sd, geo):
    cam = cam_lerp((30.5, 24.5, 4600), C_ES, eio((t - 0.3) / 6.0))
    f = fi(t, 1.0, 1.2)
    draw_map3(c, geo, cam, t, fills_99(f), 0.95)
    lp = eio((t - ev[0] - 0.8) / 3.0) if t > ev[0] else 0
    ex, ey = hline(c, cam, 22.0, lp, RED, 6)
    if lp > 0: rgba(c, RED, 0.5); c.new_sub_path(); c.arc(ex, ey, 14 + 6 * math.sin(t * 9), 0, 2 * math.pi); c.fill()
    mlab(c, cam, 31.0, 27.2, "EGIPTO", 72, EGY, fi(t, 1.2) * 0.95); mlab(c, cam, 31.0, 18.0, "SUDÁN", 72, SUD, fi(t, 1.2) * 0.95)
    slam(c, "1899", 200, 130, 130, t, 0.3, 900, WHITE, "lc")
    if t > ev[1]:
        T(c, "19 ENE · REINO UNIDO–EGIPTO", 200, 215, 34, 700, GRAY, fi(t, ev[1] + 0.2), 1, "lc")
        slam(c, "SUDÁN = AL SUR DEL PARALELO 22º N", W / 2, 860, 50, t, ev[1] + 1.0, 900, WHITE)
    if t > ev[2] - 0.2:
        poly(c, cam, BIR, SUD, 0.7 * fi(t, ev[2]), 1, 4); poly(c, cam, HAL, EGY, 0.7 * fi(t, ev[2] + 0.5), 1, 4)
        mlab(c, cam, 33.62, 21.6, "BIR TAWIL → SUDÁN", 30, WHITE, fi(t, ev[2] + 0.4), 800, 0, 70)
        mlab(c, cam, 35.5, 23.2, "HALAIB → EGIPTO", 30, WHITE, fi(t, ev[2] + 1.0), 800, 0, -50)
        stamp(c, "ESQUEMA · NO A ESCALA", GRAY, W - 330, 880, t, ev[2] + 0.5, 22, 0.02)

def sc_l1902(c, t, ev, sd, geo):
    cam = cam_lerp(C_ES, (34.6, 22.2, 17500), eio((t - 0.5) / 8.0))
    draw_map3(c, geo, cam, t, fills_99(1), 0.95)
    hline(c, cam, 22.0, 1.0, RED, 4, [14, 10], t)
    slam(c, "1902", 200, 130, 130, t, 0.3, 900, TEAL, "lc")
    T(c, "4 NOV · FRONTERA ADMINISTRATIVA", 200, 215, 34, 700, GRAY, fi(t, 1.0), 1, "lc")
    # 1899 colores -> 1902 colores
    bcol = mix(SUD, EGY, eio((t - ev[2] - 0.4) / 0.8)); hcol = mix(EGY, SUD, eio((t - ev[3] - 0.4) / 0.8))
    tr = clamp((t - ev[0] - 0.4) / 5.0)
    poly(c, cam, BIR, bcol, 0.72, 1, 5, [16, 10] if t < ev[2] else None, t)
    poly(c, cam, HAL, hcol, 0.72, 1, 5, [16, 10] if t < ev[3] else None, t)
    if t > ev[1]:
        T(c, "según el uso de la tierra por las tribus", W / 2, 860, 44, 700, WHITE, fi(t, ev[1] + 0.3) * fo(t, ev[2] - 0.2, 0.4))
    if t > ev[2] - 0.1:
        mlab(c, cam, 33.62, 21.6, "PASTOS ABABDA", 32, EGY, fi(t, ev[2] + 0.2), 900, 0, 78)
        slam(c, "BIR TAWIL → EGIPTO", 200, 320, 52, t, ev[2] + 0.3, 900, EGY, "lc")
    if t > ev[3] - 0.1:
        mlab(c, cam, 35.4, 22.55, "HALAIB · MAR ROJO → SUDÁN", 32, BG, fi(t, ev[3] + 0.2), 900, 0, 0)
        slam(c, "HALAIB → SUDÁN", 200, 390, 52, t, ev[3] + 0.3, 900, SUD, "lc")
    stamp(c, "ESQUEMA · NO A ESCALA", GRAY, W - 330, 880, t, 1.0, 22, 0.02)

def half(c, geo, x0, x1, shift, cam, t, bcol, hcol, fa):
    c.save(); c.rectangle(x0, 0, x1 - x0, H); c.clip(); c.translate(shift, 0)
    draw_map3(c, geo, cam, t, fills_99(1) if False else {"Egypt": (0.15, 0.17, 0.2), "Sudan": (0.15, 0.17, 0.2)}, 0.9)
    poly(c, cam, BIR, bcol, 0.75 * fa, fa, 5); poly(c, cam, HAL, hcol, 0.75 * fa, fa, 5)
    c.restore()

def sc_split(c, t, ev, sd, geo):
    cam = cam_lerp((34.9, 22.3, 10500), (34.9, 22.3, 13500), eio(t / 22.0))
    if t < ev[1] - 0.2:
        draw_map3(c, geo, C_ES, t, {"Egypt": (0.15, 0.17, 0.2), "Sudan": (0.15, 0.17, 0.2)}, 0.9)
        slam(c, "1956", W / 2, 400, 260, t, 0.2, 900, WHITE); slam(c, "SUDÁN SE INDEPENDIZA", W / 2, 600, 80, t, 1.0, 900, TEAL)
        T(c, "y empieza el problema", W / 2, 700, 44, 600, GRAY, fi(t, 2.4))
        return
    a = fi(t, ev[1] - 0.2, 0.5)
    rgba(c, BG, 1); c.rectangle(0, 0, W, H); c.fill()
    # izquierda: 1899 (Egipto) -> Halaib egipcio, Bir Tawil sudanés
    half(c, geo, 0, 958, -480, cam, t, SUD, EGY, a)
    half(c, geo, 962, W, 480, cam, t, EGY, SUD, a)
    rgba(c, WHITE, 0.8 * a); c.rectangle(958, 0, 4, H); c.fill()
    # etiquetas
    T(c, "EGIPTO", 480, 85, 56, 900, EGY, a); T(c, "defiende la línea de 1899", 480, 140, 32, 700, WHITE, fi(t, ev[1] + 0.5))
    T(c, "SUDÁN", 1440, 85, 56, 900, SUD, a); T(c, "defiende la línea de 1902", 1440, 140, 32, 700, WHITE, fi(t, ev[1] + 1.3))
    if t > ev[2]:
        bx, by = scr(cam, *BIRC); hx, hy = scr(cam, 35.5, 22.8)
        T(c, "HALAIB: EGIPTO", hx - 480 + 480 + 0, hy - 480 * 0 - 0 + 0, 34, 900, EGY, fi(t, ev[2] + 0.3)) if False else None
        hx -= 480; bx -= 480
        T(c, "HALAIB", hx, hy - 20, 38, 900, BG, fi(t, ev[2] + 0.3)); T(c, "EGIPTO", hx, hy + 22, 30, 800, BG, fi(t, ev[2] + 0.3))
        T(c, "BIR TAWIL", bx, by + 70, 34, 900, WHITE, fi(t, ev[2] + 0.9)); T(c, "SUDÁN", bx, by + 106, 28, 800, SUD, fi(t, ev[2] + 0.9))
    if t > ev[3]:
        hx, hy = scr(cam, 35.5, 22.8); bx, by = scr(cam, *BIRC)
        T(c, "HALAIB", hx + 480, hy - 20, 38, 900, BG, fi(t, ev[3] + 0.3)); T(c, "SUDÁN", hx + 480, hy + 22, 30, 800, BG, fi(t, ev[3] + 0.3))
        T(c, "BIR TAWIL", bx + 480, by + 70, 34, 900, WHITE, fi(t, ev[3] + 0.9)); T(c, "EGIPTO", bx + 480, by + 106, 28, 800, EGY, fi(t, ev[3] + 0.9))
    stamp(c, "ESQUEMA · NO A ESCALA", GRAY, W / 2, 880, t, ev[1], 20, 0.0)

def sc_paradox(c, t, ev, sd, geo):
    cam = cam_lerp(C_ES, C_HAL, eio((t - ev[1]) / 3.0)) if t > ev[1] else C_ES
    draw_map3(c, geo, cam, t, {"Egypt": (0.15, 0.17, 0.2), "Sudan": (0.15, 0.17, 0.2)}, 0.7)
    poly(c, cam, BIR, WHITE, 0.25, 1, 4); poly(c, cam, HAL, AMBER, 0.28, 1, 4)
    veil(c, 0.35 + 0.3 * fi(t, ev[1] - 0.2))
    a0 = fo(t, ev[1] - 0.1, 0.4)
    if a0 > 0: slam(c, "LA PARADOJA", W / 2, 470, 190, t, 0.2, 900, AMBER) if a0 >= 1 else T(c, "LA PARADOJA", W / 2, 470, 190, 900, AMBER, a0)
    if t > ev[1] - 0.1:
        a = fi(t, ev[1], 0.4) * fo(t, ev[3] - 0.1, 0.5)
        pa = eo((t - ev[1] - 0.8) / 1.6)
        T(c, "HALAIB", 260, 250, 48, 900, WHITE, a, 1, "lc")
        rgba(c, DIM, 0.9 * a); rrect(c, 260, 285, 1400, 90, 18); c.fill(); rgba(c, AMBER, a); rrect(c, 260, 285, 1400 * pa, 90, 18); c.fill()
        T(c, f"{int(20580 * pa):,}".replace(",", ".") + " km²", 300, 330, 50, 900, BG, clamp((pa - 0.2) * 3) * a, 1, "lc")
        T(c, "BIR TAWIL", 260, 450, 48, 900, WHITE, a, 1, "lc")
        rgba(c, DIM, 0.9 * a); rrect(c, 260, 485, 1400, 90, 18); c.fill(); rgba(c, WHITE, a); rrect(c, 260, 485, 1400 * 0.1 * pa, 90, 18); c.fill()
        T(c, f"{int(2060 * pa):,}".replace(",", ".") + " km²", 1400 * 0.1 * pa + 285, 530, 44, 900, WHITE, clamp((pa - 0.2) * 3) * a, 1, "lc")
        if t > ev[1] + 2.6 and t < ev[3]: slam(c, "×10", 1760, 400, 120, t, ev[1] + 2.6, 900, RED)
    if t > ev[2] - 0.1:
        a = fi(t, ev[2], 0.4) * fo(t, ev[3] - 0.1, 0.5)
        rgba(c, BG, 0.0)
        T(c, "COSTA EN EL MAR ROJO", 560, 760, 46, 900, TEAL, a)
        n = int(count(t, ev[2] + 0.4, 2.0, 0, 27000))
        T(c, f"{n:,}".replace(",", ".") + " personas (2021)", 1360, 760, 46, 900, WHITE, a)
        for k in range(9): icon_person(c, 1050 + k * 55, 850, 1.0, WHITE, a * fi(t, ev[2] + 0.4 + k * 0.1))
        rgba(c, TEAL, 0.8 * a); c.set_line_width(5)
        for k in range(3):
            y0 = 840 + k * 22; c.move_to(300, y0)
            for xx in range(300, 760, 10): c.line_to(xx, y0 + 9 * math.sin(xx * 0.05 + t * 4 + k))
            c.stroke()
    if t > ev[3] - 0.1:
        a = fi(t, ev[3], 0.4)
        card(c, 180, 250, 700, 300, RED, a); T(c, "RECLAMAR", 530, 330, 40, 800, GRAY, a); T(c, "BIR TAWIL", 530, 410, 80, 900, WHITE, a); T(c, "+ gana un desierto", 530, 490, 34, 600, GRAY, a)
        card(c, 1040, 250, 700, 300, AMBER, fi(t, ev[3] + 1.3)); T(c, "PERDER", 1390, 330, 40, 800, GRAY, fi(t, ev[3] + 1.3)); T(c, "HALAIB", 1390, 410, 80, 900, WHITE, fi(t, ev[3] + 1.3)); T(c, "– pierde la costa", 1390, 490, 34, 600, GRAY, fi(t, ev[3] + 1.3))
        T(c, "VS", W / 2, 400, 70, 900, RED, fi(t, ev[3] + 0.9))
        slam(c, "PREFIEREN PERDER EL DESIERTO", W / 2, 690, 62, t, ev[3] + 3.4, 900, WHITE)
        stamp(c, "EXPLICACIÓN HABITUAL", AMBER, W / 2, 830, t, ev[3] + 4.4, 34, -0.02)

def arrow(c, x0, y0, x1, y1, col, al, w=10):
    ang = math.atan2(y1 - y0, x1 - x0); rgba(c, col, al); c.set_line_width(w); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(x0, y0); c.line_to(x1, y1); c.stroke()
    c.move_to(x1, y1); c.line_to(x1 - 36 * math.cos(ang - 0.45), y1 - 36 * math.sin(ang - 0.45)); c.line_to(x1 - 36 * math.cos(ang + 0.45), y1 - 36 * math.sin(ang + 0.45)); c.close_path(); c.fill()

def sc_halaib(c, t, ev, sd, geo):
    cam = (35.5 + 0.05 * t * 0, 22.6, 26000 + 400 * t)
    draw_map3(c, geo, cam, t, {"Egypt": (0.17, 0.15, 0.12), "Sudan": (0.10, 0.17, 0.17)}, 0.85)
    hcol = SUD if t < ev[3] else EGY
    poly(c, cam, HAL, AMBER if t >= ev[3] else (SUD if t < ev[1] else AMBER), 0.25, 1, 4)
    hline(c, cam, 22.0, 1.0, RED, 3, [14, 10], t)
    mlab(c, cam, 35.5, 22.55, "HALAIB", 60, WHITE, 0.9)
    T(c, "HALAIB NO ES UN ASUNTO MENOR", W / 2, 90, 50, 900, WHITE, fi(t, 0.2) * fo(t, ev[1] - 0.1, 0.4))
    # línea de tiempo
    tl = [(1958, ev[1]), (1992, ev[2]), (2000, ev[3])]
    for i, (yr, t0) in enumerate(tl):
        if t < t0 - 0.1: continue
        al = fi(t, t0, 0.3); x = 380 + i * 580
        rgba(c, BG, 0.78 * al); rrect(c, x - 270, 690, 540, 200, 20); c.fill()
        T(c, str(yr), x, 745, 70, 900, [RED, AMBER, TEAL][i], al)
        T(c, ["TROPAS EGIPCIAS · FEB", "PETROLERA CANADIENSE SE RETIRA", "SUDÁN RETIRA SUS FUERZAS · ENE"][i], x, 815, 25, 800, WHITE, al)
        T(c, ["se retiran ese mismo mes", "tras las protestas de Egipto", "desde entonces administra Egipto"][i], x, 852, 23, 500, GRAY, al)
    if ev[1] <= t < ev[2] - 0.1:
        u = (t - ev[1]) / 4.0; ax, ay = scr(cam, 35.4, 23.9); bx, by = scr(cam, 35.4, 22.5)
        k = eio(u * 2) if u < 0.5 else 1 - eio((u - 0.5) * 2 * 1.2)
        arrow(c, ax, ay, lerp(ax, bx, k), lerp(ay, by, k), RED, 0.95)
    if t >= ev[2]:
        x, y = scr(cam, 36.2, 23.0); al = fi(t, ev[2], 0.4) * (1 if t < ev[3] else 0.5)
        icon_derrick(c, x, y, 1.3, AMBER, al); T(c, "EXPLORACIÓN OFFSHORE · 1992", x, y + 100, 26, 800, AMBER, al)
    if t >= ev[3]:
        u = eio((t - ev[3] - 0.2) / 1.2); ax, ay = scr(cam, 35.4, 21.6); bx, by = scr(cam, 35.4, 22.5)
        arrow(c, lerp(bx, ax, u), lerp(by, ay, u) + 0, lerp(bx, ax, u) + 0, lerp(by, ay, u) + 1, TEAL, fo(t, ev[3] + 2.0, 0.6)) if False else None
        arrow(c, bx, by - 80, lerp(bx, ax, u), lerp(by - 80, ay + 40, u), TEAL, fo(t, ev[3] + 2.2, 0.5))
        stamp(c, "DOCUMENTADO", TEAL, W - 270, 100, t, ev[3] + 0.5, 32, 0.03)

def sc_people(c, t, ev, sd, geo):
    cam = (33.6, 21.80, 62000 + 600 * t)
    draw_map3(c, geo, cam, t, {"Egypt": (0.16, 0.15, 0.13), "Sudan": (0.12, 0.15, 0.15)}, 0.85)
    poly(c, cam, BIR, WHITE, 0.14, 0.9, 4)
    for k in range(60):  # polvo
        xx = (k * 331 + t * (60 + k % 7 * 10)) % (W + 200) - 100; yy = (k * 173) % H + 14 * math.sin(t + k)
        rgba(c, (0.8, 0.7, 0.5), 0.10 + 0.05 * (k % 3)); c.new_sub_path(); c.arc(xx, yy, 2 + k % 3, 0, 2 * math.pi); c.fill()
    title(c, t, "¿QUIÉN HAY EN BIR TAWIL?", 100, 56, WHITE, 0.2) if t < ev[1] else None
    if t >= ev[1]:
        al = fi(t, ev[1], 0.4)
        route = [(33.30, 21.97), (33.55, 21.80), (33.80, 21.85), (34.00, 21.90)]
        P = [scr(cam, *p) for p in route]
        rgba(c, AMBER, 0.85 * al); c.set_line_width(5); c.set_dash([16, 12], -t * 40); c.move_to(*P[0])
        for q in P[1:]: c.line_to(*q)
        c.stroke(); c.set_dash([])
        u = ((t - ev[1]) * 0.18) % 1.0; sg = u * (len(P) - 1); i = min(int(sg), len(P) - 2); f = sg - i
        for off in (0, 0.07, 0.14):
            sg2 = clamp(u - off) * (len(P) - 1); i2 = min(int(sg2), len(P) - 2); f2 = sg2 - i2
            icon_person(c, lerp(P[i2][0], P[i2 + 1][0], f2), lerp(P[i2][1], P[i2 + 1][1], f2) - 10, 1.2, AMBER, al)
        T(c, "ABABDA Y BISHARIN · DE PASO", 220, 100, 44, 900, AMBER, al, 1, "lc")
        stamp(c, "DOCUMENTADO", TEAL, W - 270, 100, t, ev[1] + 0.5, 32, 0.03)
    if t >= ev[2]:
        al = fi(t, ev[2], 0.4)
        for k, (lo, la) in enumerate([(33.45, 21.72), (33.80, 21.70), (33.65, 21.92)]):
            x, y = scr(cam, lo, la); tk = fi(t, ev[2] + 0.4 + k * 0.5)
            rgba(c, (1.0, 0.82, 0.2), 0.95 * tk); c.new_sub_path(); c.arc(x, y, 16 + 4 * math.sin(t * 4 + k), 0, 2 * math.pi); c.fill()
            rgba(c, (1.0, 0.82, 0.2), 0.4 * tk); c.new_sub_path(); c.arc(x, y, 34, 0, 2 * math.pi); c.stroke()
        T(c, "CAMPAMENTOS MINEROS DE ORO", 220, 190, 40, 900, (1.0, 0.82, 0.2), al, 1, "lc")
        stamp(c, "TESTIMONIO · DIFÍCIL DE COMPROBAR", AMBER, 700, 280, t, ev[2] + 1.4, 30, -0.02)
    if t >= ev[3]:
        al = fi(t, ev[3], 0.4); veil(c, 0.55 * al)
        for i, (n, lab) in enumerate([("0", "CIUDADES"), ("0", "GOBIERNOS")]):
            x = 560 + i * 800; p = eb((t - ev[3] - 0.3 - i * 0.7) / 0.5)
            T(c, n, x, 450, 330 * clamp(p, 0, 1.1), 900, RED, clamp(p)); T(c, lab, x, 640, 64, 900, WHITE, clamp(p))

def flag_heaton(c, x, y, s, al, t):
    icon_flag(c, x, y, s, (0.12, 0.28, 0.75), al, t)
    icon_crown(c, x + 65 * s, y - 55 * s + 24 * s, 0.55 * s, (1.0, 0.8, 0.15), al)
    for k in range(4): star(c, x + (28 + k * 24) * s, y - 62 * s + 0 * s, 6 * s, (1.0, 0.8, 0.15), al) if False else None
    for k in range(4): star(c, x + (22 + k * 29) * s, y - 15 * s, 7 * s, (1.0, 0.8, 0.15), al)

def sc_kings(c, t, ev, sd, geo):
    cam = (33.62, 21.80, 62000)
    draw_map3(c, geo, cam, t, {"Egypt": (0.16, 0.15, 0.13), "Sudan": (0.12, 0.15, 0.15)}, 0.8)
    poly(c, cam, BIR, WHITE, 0.12, 0.8, 3)
    veil(c, 0.4)
    if t < ev[1] - 0.1:
        slam(c, "TERRENO SIN DUEÑO", W / 2, 380, 120, t, 0.2, 900, WHITE); slam(c, "ATRAE A SOÑADORES", W / 2, 540, 104, t, 1.2, 900, AMBER)
        for k in range(6): icon_crown(c, 360 + k * 240, 760 + 14 * math.sin(t * 2 + k), 1.0, (1, 0.8, 0.15), fi(t, 2.2 + k * 0.25) * fo(t, ev[1] - 0.2))
    a1 = fi(t, ev[1] - 0.1, 0.3) * fo(t, ev[3] - 0.1, 0.5)
    if t >= ev[1] - 0.1 and a1 > 0:
        slam(c, "16 JUN 2014", 220, 150, 100, t, ev[1] + 0.1, 900, WHITE, "lc")
        T(c, "7º CUMPLEAÑOS DE SU HIJA", 220, 235, 38, 800, AMBER, fi(t, ev[1] + 1.0) * a1, 1, "lc")
        p = eb((t - ev[1] - 1.8) / 0.6)
        bx, by = scr(cam, *BIRC)
        flag_heaton(c, W / 2 + 120, 560 + (1 - clamp(p)) * -300, 2.3, clamp(p) * a1, t)
        T(c, "JEREMIAH HEATON · GRANJERO DE VIRGINIA", W / 2 + 200, 800, 34, 800, WHITE, fi(t, ev[1] + 3.4) * a1)
    if t >= ev[2] - 0.1 and t < ev[3] - 0.1:
        al = fi(t, ev[2], 0.4) * fo(t, ev[3] - 0.1, 0.5)
        icon_crown(c, 360, 560, 3.2, (1, 0.8, 0.15), al)
        TL(c, ["REINO DE", "SUDÁN DEL NORTE"], 1130, 470, 96, 900, WHITE, al, 1.1)
        T(c, "para que ella fuera princesa", 1130, 700, 40, 600, GRAY, fi(t, ev[2] + 2.0) * al)
    if t >= ev[3] - 0.1:
        items = [("2017", "REINO DE DIXIT", "empresario indio", ev[3] + 0.3), ("2017", "REINO DE LA TIERRA MEDIA", "DJ ruso", ev[3] + 3.0), ("2019", "REINO DE LA MONTAÑA AMARILLA", "otro grupo", ev[4] + 0.2)]
        for i, (yr, nm, who, t0) in enumerate(items):
            if t < t0: continue
            p = eb((t - t0) / 0.5); x = 110 + i * 590; y = 250 + (1 - p) * 90; al = fi(t, t0, 0.3)
            card(c, x, y, 560, 470, AMBER, al)
            icon_crown(c, x + 280, y + 120, 1.8, (1, 0.8, 0.15), al)
            T(c, yr, x + 280, y + 235, 80, 900, WHITE, al)
            for j, ln in enumerate(nm.replace("LA TIERRA", "LA TIERRA|").replace("LA MONTAÑA", "LA MONTAÑA|").split("|") if False else [nm]):
                T(c, ln, x + 280, y + 330, 28 if len(ln) > 18 else 34, 900, AMBER, al)
            T(c, who, x + 280, y + 395, 30, 600, GRAY, al)
        if t > ev[4] + 2.5: stamp(c, "NINGUNO RECONOCIDO", RED, W / 2, 850, t, ev[4] + 2.5, 54, -0.02)

def sc_verdict(c, t, ev, sd, geo):
    cam = cam_lerp(C_BIR, C_AFR, eio((t - ev[3] + 0.2) / 3.0))
    draw_map3(c, geo, cam, t, {"Egypt": (0.15, 0.17, 0.2), "Sudan": (0.15, 0.17, 0.2)}, 0.8)
    bx, by = scr(cam, *BIRC); poly(c, cam, BIR, WHITE, 0.25, 1, 4)
    if t >= ev[3]: pulse(c, bx, by, t, RED, fi(t, ev[3]), 10)
    veil(c, 0.55 if t < ev[3] else 0.3)
    if t < ev[1]:
        TL(c, ["¿PUEDE ALGUIEN", "QUEDARSE CON BIR TAWIL?"], W / 2, 400, 90, 900, WHITE, fi(t, 0.2), 1.15)
    elif t < ev[3]:
        names = ["SUDÁN DEL NORTE", "DIXIT", "TIERRA MEDIA", "MONTAÑA AMARILLA"]
        a = fi(t, ev[1] - 0.1, 0.4)
        for i, nm in enumerate(names):
            x = 270 + i * 460; tk = fi(t, ev[1] + 0.4 + i * 0.7, 0.2)
            card(c, x - 200, 330, 400, 300, AMBER, a); icon_crown(c, x, 440, 1.8, (1, 0.8, 0.15), a); T(c, nm, x, 560, 28, 900, WHITE, a)
            if tk > 0: icon_x(c, x, 470, 3.0 * lerp(1.8, 1.0, eo(tk)), RED, tk)
        n = int(count(t, ev[1] + 0.2, 0.1, 0, 0)); T(c, "0 RECONOCIMIENTOS", W / 2, 690, 90, 900, RED, fi(t, ev[1] + 3.2))
        if t > ev[2] - 0.1:
            a2 = fi(t, ev[2], 0.4); rgba(c, BG, 0.9 * a2); c.rectangle(0, 770, W, 190); c.fill()
            T(c, "BANDERA  ≠  PAÍS", W / 2, 830, 100, 900, WHITE, a2); T(c, "hace falta que alguien lo reconozca", W / 2, 915, 38, 600, GRAY, fi(t, ev[2] + 1.5))
    else:
        slam(c, "SIGUE SIN DUEÑO", W / 2, 230, 120, t, ev[3] + 0.4, 900, WHITE)
        T(c, "Egipto y Sudán prefieren la costa", W / 2, 800, 52, 700, GRAY, fi(t, ev[3] + 2.5))

def sc_sum(c, t, ev, sd, geo):
    radar(c, W / 2, 450, 640, t, 0.22, 0.10, TEAL)
    slam(c, "¿QUÉ SABEMOS?", W / 2, 150, 96, t, 0.2, 900, WHITE)
    data = [("DOCUMENTADO", TEAL, ["dos líneas: 1899 y 1902", "cada país defiende", "una distinta"], "check"),
            ("TESTIMONIO", AMBER, ["campamentos mineros", "de oro: informes", "difíciles de comprobar"], "quote"),
            ("EXAGERADO", RED, ["que cualquiera pueda", "hacerse rey de", "Bir Tawil"], "bang")]
    for i, (lab, col, lines, ic) in enumerate(data):
        t0 = ev[i + 1]
        if t < t0: continue
        p = eb((t - t0) / 0.5); al = fi(t, t0, 0.25); x = 125 + i * 580; y = 300 + (1 - p) * 70
        card(c, x, y, 540, 520, col, al)
        rgba(c, col, 0.18 * al); c.new_sub_path(); c.arc(x + 270, y + 120, 66, 0, 2 * math.pi); c.fill()
        {"check": icon_check, "quote": icon_quote, "bang": icon_bang}[ic](c, x + 270, y + 120, 1.7, col, al)
        T(c, lab, x + 270, y + 245, 46, 800, col, al); TL(c, lines, x + 270, y + 320, 36, 600, WHITE, al, 1.3)
    src(c, "Fuentes: Wikipedia (Bir Tawil, Halaib Triangle, Egypt–Sudan border), Al Jazeera (2015), The Collector", t, 1.0, 860)

def sc_outro(c, t, ev, sd, geo):
    radar(c, W / 2, 450, 560, t, 0.55, 0.14, TEAL)
    a = fo(t, ev[1] - 0.1, 0.5)
    T(c, "NO ES UN VACÍO", W / 2, 390, 84, 900, WHITE, fi(t, 0.3) * a); T(c, "POR FALTA DE INTERÉS", W / 2, 505, 100, 900, RED, fi(t, 1.0) * a)
    if t > ev[1] - 0.1:
        a1 = fi(t, ev[1], 0.4) * fo(t, ev[2] - 0.1, 0.5)
        TL(c, ["ES UN VACÍO", "POR CÁLCULO"], W / 2, 330, 110, 900, WHITE, a1, 1.15)
        T(c, "nadie quiere el desierto si pierde la costa", W / 2, 660, 42, 600, GRAY, fi(t, ev[1] + 3.0) * a1)
    if t > ev[2] - 0.1:
        al = fi(t, ev[2], 0.4)
        T(c, "BAJO RADAR", W / 2, 300, 120, 900, WHITE, al)
        p = eb((t - ev[2] - 1.2) / 0.5); pr = 1 - 0.07 * math.sin(clamp((t - ev[2] - 3.0) * 3, 0, 3.14))
        if t > ev[2] + 1.0:
            rgba(c, RED, clamp(p)); rrect(c, W / 2 - 250 * pr, 480 - 55 * pr, 500 * pr, 110 * pr, 55 * pr); c.fill()
            T(c, "SUSCRÍBETE", W / 2, 480, 56 * pr, 900, WHITE, clamp(p))
        T(c, "MAÑANA · 20:00", W / 2, 650, 60, 800, WHITE, fi(t, ev[2] + 2.0)); T(c, "otra historia bajo el radar", W / 2, 715, 34, 600, GRAY, fi(t, ev[2] + 2.2))

SCENES = dict(hook=sc_hook, place=sc_place, l1899=sc_l1899, l1902=sc_l1902, split=sc_split, paradox=sc_paradox, halaib=sc_halaib,
              people=sc_people, kings=sc_kings, verdict=sc_verdict, sum=sc_sum, outro=sc_outro)

def sfx_for(sid, ev, sd):
    if sid == "hook": return [(0.15, "slam"), (1.5, "slam"), (2.6, "hit"), (ev[2] + 0.1, "stamp")]
    if sid == "place": return [(0.3, "whoosh"), (1.0, "riser"), (ev[1] + 0.2, "whoosh"), (ev[1] + 2.4, "stamp")]
    if sid == "l1899": return [(0.3, "slam"), (ev[0] + 0.8, "riser"), (ev[1] + 1.0, "hit"), (ev[2], "ping"), (ev[2] + 0.5, "ping")]
    if sid == "l1902": return [(0.3, "slam"), (ev[2] + 0.4, "whoosh"), (ev[2] + 0.3, "stamp"), (ev[3] + 0.4, "whoosh"), (ev[3] + 0.3, "stamp")]
    if sid == "split": return [(0.2, "slam"), (1.0, "hit"), (ev[1], "whoosh"), (ev[2], "ding"), (ev[3], "ding")]
    if sid == "paradox": return [(0.2, "slam"), (ev[1] + 0.8, "riser"), (ev[1] + 2.6, "slam"), (ev[2] + 0.4, "ping"), (ev[3], "whoosh"), (ev[3] + 3.4, "hit"), (ev[3] + 4.4, "stamp")]
    if sid == "halaib": return [(ev[1], "whoosh"), (ev[2], "ping"), (ev[3], "hit"), (ev[3] + 0.5, "stamp")]
    if sid == "people": return [(0.2, "slam"), (ev[1] + 0.5, "stamp"), (ev[2] + 0.4, "ping"), (ev[2] + 0.9, "ping"), (ev[2] + 1.4, "stamp"), (ev[3] + 0.3, "hit"), (ev[3] + 1.0, "hit")]
    if sid == "kings": return [(0.2, "slam"), (1.2, "slam"), (ev[1] + 0.1, "hit"), (ev[1] + 1.8, "whoosh"), (ev[2], "riser"), (ev[3] + 0.3, "whoosh"), (ev[3] + 3.0, "whoosh"), (ev[4] + 0.2, "whoosh"), (ev[4] + 2.5, "stamp")]
    if sid == "verdict": return [(0.2, "hit")] + [(ev[1] + 0.4 + i * 0.7, "slam") for i in range(4)] + [(ev[2], "hit"), (ev[3] + 0.4, "slam")]
    if sid == "sum": return [(0.2, "slam"), (ev[1], "ding"), (ev[2], "ding"), (ev[3], "hit")]
    if sid == "outro": return [(0.3, "slam"), (ev[1], "hit"), (ev[2] + 1.2, "slam")]
    return []
