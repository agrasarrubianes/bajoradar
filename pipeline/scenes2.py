import math
from engine import *

CITY = {"Pionyang": (125.75, 39.03), "Sinuiju": (124.40, 40.10), "Chongjin": (129.78, 41.80), "Wonsan": (127.45, 39.15),
        "Hyesan": (128.18, 41.40), "Hamhung": (127.54, 39.92), "Kaesong": (126.55, 37.97), "Dandong": (124.38, 40.12)}

def fade_in(t, t0, d=0.4): return clamp((t - t0) / d)
def fade_out(t, t1, d=0.4): return 1 - clamp((t - t1) / d)

def panels(c, t, ev, fns):
    """Cada frase -> un panel que entra/sale con fundido cruzado. fns[i](c, u, al)."""
    for i, fn in enumerate(fns):
        t0 = ev[i] - 0.05; t1 = (ev[i + 1] - 0.05) if i + 1 < len(ev) else 1e9
        if t < t0 or t > t1 + 0.4: continue
        al = fade_in(t, t0, 0.35) * (fade_out(t, t1, 0.35) if i + 1 < len(fns) else 1)
        fn(c, t - ev[i], al)

# ============ 1. GANCHO ============
def sc_hook(c, t, ev, sd, geo):
    radar(c, W / 2, 470, 640, t, 0.30, 0.10, TEAL)
    p = eio((t - (ev[1] - 0.1)) / 0.55)
    c.save()
    c.translate(W / 2, lerp(500, 205, p)); s = lerp(1.0, 0.46, p); c.scale(s, s); c.translate(-W / 2, -500)
    slam(c, "¿TE PUEDEN", W / 2, 330, 118, t, 0.15, 800, WHITE)
    slam(c, "EJECUTAR", W / 2, 500, 200, t, 0.95, 900, RED)
    slam(c, "POR VER UNA SERIE?", W / 2, 690, 112, t, 1.9, 800, WHITE)
    c.restore()
    a1 = fade_out(t, ev[2] - 0.15, 0.4)
    if a1 > 0:
        slam(c, "LO HABRÁS LEÍDO MIL VECES", W / 2, 560, 70, t, ev[1] + 0.25, 800, WHITE, "cc", 1.2) if a1 >= 1 else T(c, "LO HABRÁS LEÍDO MIL VECES", W / 2, 560, 70, 800, WHITE, a1)
        if t > ev[1] + 2.9: (slam(c, "Y LA RESPUESTA ES MÁS INCÓMODA", W / 2, 690, 70, t, ev[1] + 2.9, 900, RED, "cc", 1.2) if a1 >= 1 else T(c, "Y LA RESPUESTA ES MÁS INCÓMODA", W / 2, 690, 70, 900, RED, a1))
    fr = [0.28, 0.55, 0.80]
    data = [("DOCUMENTADO", TEAL, "consta en textos e informes", "check"), ("TESTIMONIO", AMBER, "relatos sin verificar", "quote"),
            ("EXAGERADO", RED, "lo que no se sostiene", "bang")]
    for i, (lab, col, sub, ic) in enumerate(data):
        t0 = ev[2] + fr[i] * sd[2]
        p = eb((t - t0) / 0.45)
        if t < t0: continue
        x = 135 + i * 570; y = 470 + (1 - p) * 70; al = clamp((t - t0) / 0.25)
        card(c, x, y, 520, 330, col, al)
        rgba(c, col, 0.18 * al); c.new_sub_path(); c.arc(x + 260, y + 120, 62, 0, 2 * math.pi); c.fill()
        {"check": icon_check, "quote": icon_quote, "bang": icon_bang}[ic](c, x + 260, y + 120, 1.6, col, al)
        T(c, lab, x + 260, y + 235, 42, 800, col, al); T(c, sub, x + 260, y + 285, 27, 500, GRAY, al)

# ============ 2. LA LEY ============
def sc_law(c, t, ev, sd, geo):
    a0 = fade_out(t, ev[1] - 0.15, 0.4)
    if a0 > 0:
        slam(c, "EXISTE", W / 2, 330, 150, t, 0.2, 900, WHITE)
        slam(c, "UNA LEY", W / 2, 500, 190, t, 0.7, 900, RED)
        stamp(c, "DOCUMENTADO", TEAL, W / 2, 700, t, 1.7, 44)
        c.save()
        # velo de salida
        c.restore()
    if t >= ev[1] - 0.1:
        u = t - ev[1]; al = fade_in(t, ev[1] - 0.1, 0.4)
        slam(c, "4 DIC", 540, 300, 190, t, ev[1] + 0.2, 900, WHITE); slam(c, "2020", 540, 480, 190, t, ev[1] + 0.35, 900, RED)
        T(c, "PAÍS ENCERRADO POR LA COVID", 540, 635, 34, 700, GRAY, fade_in(t, ev[1] + 1.6))
        p = eio((t - ev[1] - 0.4) / 0.7)
        c.save(); c.translate(lerp(2100, 1330, p), 470); c.rotate(lerp(0.15, -0.025, p))
        rgba(c, (0.90, 0.91, 0.92), al); rrect(c, -330, -330, 660, 660, 14); c.fill()
        rgba(c, (0.1, 0.12, 0.15), al)
        T(c, "LEY CONTRA EL PENSAMIENTO", 0, -270, 34, 800, (0.1, 0.12, 0.15), al); T(c, "Y LA CULTURA REACCIONARIOS", 0, -228, 34, 800, (0.1, 0.12, 0.15), al)
        import random as R; rr = R.Random(3)
        for k in range(11):
            wprog = clamp((u - 1.0 - k * 0.35) / 0.5)
            wd = rr.randint(420, 600) * wprog; y = -165 + k * 38
            hot = k in (3, 4, 8)
            rgba(c, RED if hot else (0.62, 0.65, 0.7), al * (0.85 if hot else 0.8)); c.rectangle(-300, y, wd, 14); c.fill()
        c.restore()

# ============ 3. PENAS ============
def sc_penalties(c, t, ev, sd, geo):
    T(c, "SEGÚN AMNISTÍA INTERNACIONAL", W / 2, 120, 30, 700, GRAY, fade_in(t, 0.1))
    # fila A
    pa = eo((t - ev[0] - 0.9) / 1.3) if t > ev[0] else 0
    dimA = 1 - 0.65 * eio((t - ev[2]) / 0.5)
    T(c, "VER O POSEER", 240, 255, 44, 800, WHITE, fade_in(t, 0.2) * dimA, 1, "lc")
    rgba(c, DIM, 0.9); rrect(c, 240, 300, 1440, 120, 20); c.fill()
    rgba(c, AMBER, dimA); rrect(c, 240, 300, 1440 * 0.68 * pa, 120, 20); c.fill()
    if pa > 0.3: T(c, "5 – 15 AÑOS DE TRABAJOS FORZADOS", 280, 360, 40, 800, BG, clamp((pa - 0.3) * 3) * dimA, 1, "lc")
    # fila B
    if t > ev[1] - 0.1:
        pb = eo((t - ev[1] - 0.3) / 1.2); fl = clamp(1 - (t - ev[1] - 1.5) * 2.5) if t > ev[1] + 1.5 else 0
        T(c, "DISTRIBUIR GRANDES CANTIDADES / ORGANIZAR VISIONADOS", 240, 515, 38, 800, WHITE, fade_in(t, ev[1]), 1, "lc")
        rgba(c, DIM, 0.9); rrect(c, 240, 560, 1440, 120, 20); c.fill()
        rgba(c, RED); rrect(c, 240, 560, 1440 * pb, 120, 20); c.fill()
        if pb > 0.85: T(c, "PENA DE MUERTE", 960, 620, 64, 900, WHITE, clamp((pb - 0.85) * 7))
        if t > ev[1] + 1.3 and fl > 0: rgba(c, RED, 0.18 * fl); c.rectangle(0, 0, W, H); c.fill()
    if t > ev[2]:
        al = fade_in(t, ev[2], 0.4)
        T(c, "VER = CÁRCEL", 560, 780, 62, 900, AMBER, al); T(c, "DISTRIBUIR = PENA CAPITAL", 1330, 780, 62, 900, RED, fade_in(t, ev[2] + 1.8, 0.4))
    src(c, "Fuente: Amnistía Internacional (feb 2026); texto de la ley de 2020", t, 1.0, 850)

# ============ 4. ENTRADA (mapa) ============
ROUTE = [(123.2, 40.95), (123.8, 40.45), (124.38, 40.12), (124.9, 39.62), (125.75, 39.03)]
def route_pt(u):
    pts = [scr((124.7, 40.0, 20000), *p) for p in ROUTE]  # se recalcula con cam en la escena
    return pts

def sc_entry(c, t, ev, sd, geo):
    cam0 = (126.0, 38.0, 3800); cam1 = (125.0, 39.85, 20000); cam2 = (126.2, 39.6, 9800)
    p1 = eio((t - ev[1] - 0.2) / 2.6); p2 = eio((t - ev[2] - 0.2) / 2.0)
    cam = cam_lerp(cam_lerp(cam0, cam1, p1), cam2, p2)
    draw_map(c, geo, cam, t, 0.8 if t < ev[2] else 1.0)
    if t < ev[1] + 1.5:
        for nm, (lo, la) in (("CHINA", (117.5, 38.8)), ("COREA DEL NORTE", (127.4, 40.3)), ("COREA DEL SUR", (128.0, 36.4)), ("JAPÓN", (136.0, 37.0))):
            x, y = scr(cam, lo, la); T(c, nm, x, y, 34, 800, GRAY if nm != "COREA DEL NORTE" else (1, 0.6, 0.6), fade_out(t, ev[1] + 0.3, 1.2) * fade_in(t, 0.3))
    T(c, "¿CÓMO ENTRA?", 120, 140, 54, 900, WHITE, fade_in(t, 0.2) * fade_out(t, ev[1], 0.5), 1, "lc")
    if t > ev[1] + 1.0:
        pts = [scr(cam, *p) for p in ROUTE]
        al = fade_in(t, ev[1] + 1.0, 0.6) * (1 - eio((t - ev[2] + 0.1) / 0.5))
        rgba(c, RED, 0.9 * al); c.set_line_width(6); c.set_dash([18, 14], -t * 60)
        c.move_to(*pts[0])
        for q in pts[1:]: c.line_to(*q)
        c.stroke(); c.set_dash([])
        u = eio((t - ev[1] - 1.6) / 4.2)
        seg = u * (len(pts) - 1); i = min(int(seg), len(pts) - 2); f = seg - i
        ux = lerp(pts[i][0], pts[i + 1][0], f); uy = lerp(pts[i][1], pts[i + 1][1], f)
        icon_usb(c, ux, uy - 30, 1.1, WHITE, al)
        bx, by = scr(cam, *CITY["Dandong"]); T(c, "FRONTERA CON CHINA", bx - 40, by - 18, 28, 800, WHITE, al, 1, "rc")
        px, py = scr(cam, *CITY["Pionyang"]); T(c, "PIONYANG", px - 34, py + 4, 28, 800, WHITE, al, 1, "rc")
        sx, sy = scr(cam, *CITY["Sinuiju"]); T(c, "SINUIJU", sx + 60, sy + 80, 26, 700, GRAY, al, 1, "lc")
        if t > ev[1] + 4.2 and t < ev[2] + 0.5: pass
        if u > 0.9: icon_laptop(c, px + 125, py - 50, 1.0, WHITE, clamp((u - 0.9) * 10) * al); T(c, "NOTETEL", px + 125, py + 15, 24, 800, AMBER, clamp((u - 0.9) * 10) * al)
        stamp(c, "TESTIMONIO", AMBER, W - 270, 130, t, ev[1] + 1.2, 34, 0.04)
    if t > ev[2] + 0.5:
        stamp(c, "FRONTERA CERRADA · 2020", RED, W / 2, 190, t, ev[2] + 0.6, 46, -0.03)
        T(c, "el flujo físico se frena", W / 2, 262, 34, 600, GRAY, fade_in(t, ev[2] + 1.2))

# ============ 5. GRUPO 109 ============
def sc_g109(c, t, ev, sd, geo):
    cam = (127.1, 40.0, 9600 + 250 * t)
    draw_map(c, geo, cam, t, 0.7, dim=0.75)
    cx, cy = scr(cam, *CITY["Pionyang"])
    names = ["Sinuiju", "Chongjin", "Wonsan", "Hyesan", "Hamhung", "Kaesong", "Pionyang"]
    blips = [(*scr(cam, *CITY[n]), n) for n in names]
    radar(c, cx, cy, 640, t, fade_in(t, 0.2), 0.16, TEAL, blips)
    slam(c, "GRUPO 109", 170, 130, 84, t, 0.3, 900, WHITE, "lc")
    T(c, "unidad de inspección", 175, 200, 32, 600, GRAY, fade_in(t, 1.0), 1, "lc")
    if t > ev[1]:
        for k, lab in enumerate(["BOLSOS", "TELÉFONOS", "VIVIENDAS"]):
            t0 = ev[1] + 0.4 + k * 0.7
            if t > t0: card(c, 120, 330 + k * 120, 360, 96, RED, clamp((t - t0) / 0.3)); T(c, lab, 300, 385 + k * 120, 36, 800, WHITE, clamp((t - t0) / 0.3))
        stamp(c, "SIN ORDEN JUDICIAL", RED, 300, 720, t, ev[1] + 2.9, 30, -0.03)
    if t > ev[2]:
        al = fade_in(t, ev[2], 0.4)
        rgba(c, BG, 0.78 * al); rrect(c, 1030, 720, 790, 190, 22); c.fill()
        for k in range(25):
            on = (t - ev[2] - 0.6 - k * 0.1) > 0 and k < 15
            rgba(c, RED if on else (0.3, 0.35, 0.4), al); c.new_sub_path(); c.arc(1085 + k * 29, 770, 10, 0, 2 * math.pi); c.fill()
        n = int(clamp((t - ev[2] - 0.6) / 0.1, 0, 15))
        T(c, f"{n} de 25 entrevistas", 1425, 842, 40, 800, WHITE, al)
    stamp(c, "TESTIMONIO", AMBER, W - 270, 90, t, 0.8, 32, 0.04)

# ============ 6. SOBORNOS ============
def sc_bribes(c, t, ev, sd, geo):
    slam(c, "EL CASTIGO NO ES IGUAL PARA TODOS", W / 2, 130, 58, t, 0.2, 900, WHITE)
    stamp(c, "TESTIMONIO", AMBER, W - 270, 215, t, 0.9, 30, 0.04)
    if t > ev[1] - 0.1:
        al = fade_in(t, ev[1], 0.4)
        icon_house(c, 360, 420, 1.6, WHITE, al)
        v = count(t, ev[1] + 0.5, 2.2, 0, 1)
        T(c, f"${int(5000 + 0 * v):,}".replace(",", ".") + " – " + f"${int(lerp(5000, 10000, v)):,}".replace(",", "."), 1130, 400, 96, 900, RED, al)
        T(c, "para evitar el campo de trabajo", 1130, 480, 38, 600, GRAY, al)
        T(c, "familias que venden su casa", 360, 570, 30, 700, GRAY, al)
        rgba(c, RED, 0.9 * al * clamp((t - ev[1] - 2.6) / 0.4)); c.set_line_width(9)
        c.move_to(190, 345); c.line_to(530, 505); c.stroke()
    if t > ev[2]:
        p = eb((t - ev[2]) / 0.5)
        card(c, 160, 610 + (1 - p) * 60, 790, 240, TEAL, fade_in(t, ev[2], 0.3))
        T(c, "CON CONEXIONES", 555, 660 + (1 - p) * 60, 34, 800, TEAL, fade_in(t, ev[2], 0.3))
        T(c, "3 veces viendo series", 555, 735 + (1 - p) * 60, 50, 800, WHITE, fade_in(t, ev[2], 0.3)); T(c, "→ sin castigo", 555, 800 + (1 - p) * 60, 50, 900, TEAL, fade_in(t, ev[2] + 0.5, 0.3))
    if t > ev[3]:
        p = eb((t - ev[3]) / 0.5)
        card(c, 970, 610 + (1 - p) * 60, 790, 240, RED, fade_in(t, ev[3], 0.3))
        T(c, "SIN DINERO", 1365, 660 + (1 - p) * 60, 34, 800, RED, fade_in(t, ev[3], 0.3))
        T(c, "3 amigas", 1365, 735 + (1 - p) * 60, 50, 800, WHITE, fade_in(t, ev[3], 0.3)); T(c, "→ años en un campo", 1365, 800 + (1 - p) * 60, 50, 900, RED, fade_in(t, ev[3] + 0.5, 0.3))

# ============ 7. EJECUCIONES (testimonios) ============
def sc_exec(c, t, ev, sd, geo):
    cam = (126.9, 40.2, 8800 + 180 * t)
    draw_map(c, geo, cam, t, 0.9, dim=0.8)
    rgba(c, BG, 0.45); c.rectangle(0, 0, W, H); c.fill()
    slam(c, "TESTIMONIOS", 150, 130, 76, t, 0.2, 900, WHITE, "lc")
    stamp(c, "NO VERIFICADOS", AMBER, 440, 215, t, 1.0, 32, -0.03)
    if t > ev[1] - 0.2:
        x, y = scr(cam, *CITY["Sinuiju"]); al = fade_in(t, ev[1], 0.4) * (1 - 0.7 * eio((t - ev[2]) / 0.5))
        pulse(c, x, y, t, RED, al, 12)
        card(c, x + 70, y - 20, 560, 150, RED, al)
        T(c, "SINUIJU · 2017-2018", x + 350, y + 25, 34, 800, WHITE, al); T(c, "ejecución pública descrita", x + 350, y + 70, 28, 500, GRAY, al); T(c, "decenas de miles de espectadores", x + 350, y + 105, 28, 500, GRAY, al)
    if t > ev[2] - 0.1:
        al = fade_in(t, ev[2], 0.4) * (1 - 0.6 * eio((t - ev[3]) / 0.5))
        card(c, 1130, 560, 640, 190, AMBER, al)
        T(c, "ESCOLARES DE 16-17 AÑOS", 1450, 615, 36, 800, AMBER, al); T(c, "llevados a presenciar ejecuciones", 1450, 668, 30, 600, WHITE, al); T(c, "según otra persona entrevistada", 1450, 708, 26, 500, GRAY, al)
    if t > ev[3] + 0.3:
        rgba(c, BG, 0.6 * fade_in(t, ev[3] + 0.3, 0.5)); c.rectangle(0, 0, W, H); c.fill()
        stamp(c, "NO VERIFICABLE DE FORMA INDEPENDIENTE", AMBER, W / 2, 470, t, ev[3] + 0.9, 52, -0.025)
        T(c, "Amnistía Internacional", W / 2, 560, 34, 600, GRAY, fade_in(t, ev[3] + 1.6))

# ============ 8. ONU ============
def sc_un(c, t, ev, sd, geo):
    def p0(c, u, al):
        T(c, "INFORME DE LA ONU · SEPTIEMBRE 2025", W / 2, 190, 40, 800, RED, al)
        n = int(count(t, ev[0] + 0.5, 2.0, 0, 300))
        T(c, f"≈{n}", W / 2, 430, 250, 900, WHITE, al); T(c, "entrevistas a personas que salieron del país", W / 2, 600, 46, 600, GRAY, al)
        T(c, "Oficina de Derechos Humanos", W / 2, 700, 34, 600, GRAY, al)
    def p1(c, u, al):
        TL(c, ["EJECUCIONES POR", "DISTRIBUIR SERIES Y", "PELÍCULAS EXTRANJERAS"], W / 2, 330, 84, 900, WHITE, al, 1.2)
        stamp(c, "CONCLUSIÓN DEL INFORME", TEAL, W / 2, 780, t, ev[1] + 0.8, 36, -0.02)
    def p2(c, u, al):
        T(c, "DISTRIBUIR", 560, 380, 104, 900, RED, al); T(c, "a cierto nivel", 560, 480, 42, 600, GRAY, al)
        T(c, "≠", W / 2, 400, 150, 900, WHITE, al); T(c, "VER", 1360, 380, 104, 900, AMBER, al); T(c, "simplemente", 1360, 480, 42, 600, GRAY, al)
        T(c, "según el portavoz de la ONU", W / 2, 590, 34, 600, GRAY, fade_in(t, ev[2] + 0.5) * al)
        stamp(c, "COREA DEL NORTE RECHAZÓ EL INFORME", AMBER, W / 2, 760, t, ev[2] + 0.6 * sd[2], 38, -0.02)
    panels(c, t, ev, [p0, p1, p2])
    src(c, "Fuente: OHCHR (ONU), 12 sep 2025, vía Reuters y Al Jazeera", t, 1.0, 880)

# ============ 9. POLÉMICA ============
def sc_debate(c, t, ev, sd, geo):
    def p0(c, u, al):
        T(c, "¿TE MATAN", W / 2, 360, 150, 900, WHITE, al, eo(u / 0.4) * 0.2 + 0.8); T(c, "POR VER?", W / 2, 540, 190, 900, RED, al, eo((u - 0.4) / 0.4) * 0.2 + 0.8)
        T(c, "la polémica", W / 2, 700, 44, 600, GRAY, fade_in(t, ev[0] + 2.0) * al)
    def p1(c, u, al):
        card(c, 300, 270, 1320, 380, AMBER, al)
        T(c, "MARTIN WEISER", W / 2, 360, 84, 900, WHITE, al); T(c, "THE DIPLOMAT · DICIEMBRE 2024", W / 2, 440, 34, 700, AMBER, al)
        T(c, "sostiene que “te matan por ver” no está respaldado", W / 2, 540, 44, 600, WHITE, al)
        stamp(c, "ANÁLISIS CRÍTICO", AMBER, W / 2, 760, t, ev[1] + 1.2, 34, -0.02)
    def p2(c, u, al):
        rgba(c, RED, 0.18 * al); c.new_sub_path(); c.arc(560, 440, 170, 0, 2 * math.pi); c.fill()
        T(c, "1", 560, 440, 330, 900, RED, al)
        TL(c, ["ejecución por VER contenido", "surcoreano identificada", "por una ONG surcoreana"], 1240, 340, 48, 800, WHITE, al, 1.25)
        T(c, "vídeos para adultos, en grupo", 1240, 560, 38, 600, AMBER, fade_in(t, ev[2] + 1.6) * al)
    def p3(c, u, al):
        T(c, "EL VÍDEO ALTERADO", W / 2, 230, 60, 900, WHITE, al)
        T(c, "CASTIGO:", 470, 440, 66, 800, GRAY, al); T(c, "VER", 800, 440, 90, 900, AMBER, al)
        T(c, "+ COMPARTIR", 1300, 440, 90, 900, RED, al)
        k = eo((u - 1.6) / 0.5)
        if k > 0:
            rgba(c, WHITE, al); c.set_line_width(10); c.move_to(950, 440); c.line_to(950 + 700 * k, 440); c.stroke()
        T(c, "omitió el cargo de compartir", W / 2, 600, 44, 700, WHITE, fade_in(t, ev[3] + 2.4) * al)
        T(c, "según Weiser · testimonio sobre una ejecución de 2022", W / 2, 668, 28, 500, GRAY, fade_in(t, ev[3] + 2.6) * al)
    def p4(c, u, al):
        card(c, 300, 300, 1320, 340, RED, al)
        T(c, "LA OTRA PARTE", W / 2, 370, 44, 800, RED, al)
        TL(c, ["pueden ocurrir ejecuciones", "fuera de la ley escrita"], W / 2, 450, 68, 900, WHITE, al, 1.15)
        T(c, "por órdenes directas del líder", W / 2, 590, 36, 600, GRAY, al)
        stamp(c, "CONTROVERTIDO", RED, W / 2, 770, t, ev[4] + 1.0, 42, -0.02)
    panels(c, t, ev, [p0, p1, p2, p3, p4])

# ============ 10. VEREDICTO ============
def sc_verdict(c, t, ev, sd, geo):
    slam(c, "¿QUÉ SABEMOS?", W / 2, 150, 96, t, 0.2, 900, WHITE)
    data = [("DOCUMENTADO", TEAL, ["la ley existe", "ver series = años de", "trabajos forzados"], "check"),
            ("TESTIMONIO", AMBER, ["sobornos, registros", "y ejecuciones públicas", "sin verificar"], "quote"),
            ("SIN PROBAR", RED, ["ejecutado SOLO por", "ver una serie"], "bang")]
    for i, (lab, col, lines, ic) in enumerate(data):
        t0 = ev[i + 1]
        if t < t0: continue
        p = eb((t - t0) / 0.5); al = fade_in(t, t0, 0.25); x = 125 + i * 580; y = 300 + (1 - p) * 70
        card(c, x, y, 540, 520, col, al)
        rgba(c, col, 0.18 * al); c.new_sub_path(); c.arc(x + 270, y + 120, 66, 0, 2 * math.pi); c.fill()
        {"check": icon_check, "quote": icon_quote, "bang": icon_bang}[ic](c, x + 270, y + 120, 1.7, col, al)
        T(c, lab, x + 270, y + 245, 46, 800, col, al)
        TL(c, lines, x + 270, y + 320, 38, 600, WHITE, al, 1.3)

# ============ 11. POR QUÉ LE TEME ============
def sc_why(c, t, ev, sd, geo):
    if t < ev[2] + 1.0 or True:
        a = fade_out(t, ev[3] - 0.1, 0.5)
        T(c, "¿POR QUÉ LE TEME A UNA SERIE?", W / 2, 135, 66, 900, WHITE, fade_in(t, 0.2) * a)
        if t > ev[1]:
            icons = [(icon_house, "las casas"), (icon_bowl, "la comida"), (icon_shirt, "la ropa"), (icon_speech, "cómo hablan")]
            for i, (fn, lab) in enumerate(icons):
                t0 = ev[1] + 0.8 + i * 0.9
                if t > t0:
                    al = fade_in(t, t0, 0.3) * a; x = 280 + i * 450
                    rgba(c, DIM, al); rrect(c, x - 150, 290, 300, 300, 28); c.fill()
                    fn(c, x, 420, 1.5, WHITE, al); T(c, lab, x, 545, 38, 800, GRAY, al)
        if t > ev[2]:
            al = fade_in(t, ev[2], 0.4) * a
            T(c, "COMPARACIÓN  >  DISCURSO OFICIAL", W / 2, 720, 58, 900, RED, al)
    if t > ev[3] - 0.1:
        al = fade_in(t, ev[3], 0.5)
        T(c, "OTRAS DOS LEYES", W / 2, 150, 70, 900, WHITE, al); T(c, "juventud y lenguaje", W / 2, 220, 38, 600, GRAY, al)
        items = [("2020", "CULTURA REACCIONARIA", RED), ("2021", "EDUCACIÓN DE LA JUVENTUD", AMBER), ("2023", "LENGUAJE CULTURAL DE PIONYANG", AMBER)]
        rgba(c, DIM, al); c.rectangle(300, 520, 1320 * eo((t - ev[3] - 0.3) / 1.2), 8); c.fill()
        for i, (yr, lab, col) in enumerate(items):
            t0 = ev[3] + 0.5 + i * 1.0
            if t < t0: continue
            p = eb((t - t0) / 0.5); a2 = fade_in(t, t0, 0.3); x = 360 + i * 600
            rgba(c, col, a2); c.new_sub_path(); c.arc(x, 524, 20, 0, 2 * math.pi); c.fill()
            T(c, yr, x, 450 - (1 - p) * 30, 80, 900, WHITE, a2); T(c, lab, x, 615, 26, 800, col, a2)
        src(c, "Fuente: Daily NK (fechas según su recopilación)", t, ev[3] + 1.0, 800)

# ============ 12. CIERRE ============
def sc_outro(c, t, ev, sd, geo):
    radar(c, W / 2, 450, 560, t, 0.55, 0.14, TEAL)
    a = fade_out(t, ev[1] - 0.1, 0.5)
    T(c, "NO SOLO SE PROHÍBEN", W / 2, 400, 78, 900, WHITE, fade_in(t, 0.3) * a); T(c, "LAS SERIES", W / 2, 505, 130, 900, RED, fade_in(t, 0.9) * a)
    if t > ev[1] - 0.1:
        a1 = fade_in(t, ev[1], 0.4) * fade_out(t, ev[2] - 0.1, 0.5)
        TL(c, ["EL CASTIGO DEPENDE", "DEL DINERO"], W / 2, 330, 100, 900, WHITE, a1, 1.15)
        T(c, "y el precio más alto no se puede comprobar", W / 2, 640, 42, 600, GRAY, fade_in(t, ev[1] + 6.0) * a1)
    if t > ev[2] - 0.1:
        al = fade_in(t, ev[2], 0.4)
        T(c, "BAJO RADAR", W / 2, 300, 120, 900, WHITE, al)
        p = eb((t - ev[2] - 1.2) / 0.5); pr = 1 - 0.07 * math.sin(clamp((t - ev[2] - 3.0) * 3, 0, 3.14))
        if t > ev[2] + 1.0:
            rgba(c, RED, clamp(p)); rrect(c, W / 2 - 250 * pr, 480 - 55 * pr, 500 * pr, 110 * pr, 55 * pr); c.fill()
            T(c, "SUSCRÍBETE", W / 2, 480, 56 * pr, 900, WHITE, clamp(p))
        T(c, "MAÑANA · 20:00", W / 2, 650, 60, 800, WHITE, fade_in(t, ev[2] + 2.0)); T(c, "otra historia bajo el radar", W / 2, 715, 34, 600, GRAY, fade_in(t, ev[2] + 2.2))

SCENES = dict(hook=sc_hook, law=sc_law, penalties=sc_penalties, entry=sc_entry, g109=sc_g109, bribes=sc_bribes, exec=sc_exec,
              un=sc_un, debate=sc_debate, verdict=sc_verdict, why=sc_why, outro=sc_outro)

# efectos de sonido: (offset_desde_inicio_de_escena_o_frase, tipo)
def sfx_for(sid, ev, sd):
    if sid == "hook": return [(0.15, "slam"), (0.95, "slam"), (1.9, "hit"), (ev[2] + 0.28 * sd[2], "ding"), (ev[2] + 0.55 * sd[2], "ding"), (ev[2] + 0.80 * sd[2], "ding")]
    if sid == "law": return [(0.2, "slam"), (0.7, "hit"), (1.7, "stamp"), (ev[1] + 0.2, "slam"), (ev[1] + 0.4, "whoosh")]
    if sid == "penalties": return [(ev[0] + 0.9, "whoosh"), (ev[1] + 0.3, "riser"), (ev[1] + 1.5, "hit"), (ev[2] + 1.8, "slam")]
    if sid == "entry": return [(ev[1] + 0.2, "whoosh"), (ev[1] + 1.2, "stamp"), (ev[2] + 0.6, "hit")]
    if sid == "g109": return [(0.3, "slam"), (ev[1] + 0.4, "ping"), (ev[1] + 1.1, "ping"), (ev[1] + 1.8, "ping"), (ev[1] + 2.9, "stamp")]
    if sid == "bribes": return [(0.2, "slam"), (ev[1] + 0.5, "riser"), (ev[2], "whoosh"), (ev[3], "whoosh")]
    if sid == "exec": return [(0.2, "slam"), (ev[1], "ping"), (ev[2], "ping"), (ev[3] + 0.9, "hit")]
    if sid == "un": return [(ev[0] + 0.5, "riser"), (ev[1] + 0.8, "stamp"), (ev[2], "whoosh"), (ev[2] + 0.6 * sd[2], "stamp")]
    if sid == "debate": return [(0.1, "hit"), (ev[1] + 1.2, "stamp"), (ev[2], "slam"), (ev[3] + 1.6, "whoosh"), (ev[4] + 1.0, "stamp")]
    if sid == "verdict": return [(0.2, "slam"), (ev[1], "ding"), (ev[2], "ding"), (ev[3], "hit")]
    if sid == "why": return [(ev[1] + 0.8 + i * 0.9, "ding") for i in range(4)] + [(ev[3], "whoosh")]
    if sid == "outro": return [(0.3, "slam"), (ev[1], "hit"), (ev[2] + 1.2, "slam")]
    return []
