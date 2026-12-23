import math, random
from scenes_rk import *   # engine + primitivas (night, ground, pill, row, stamp, slam, card, src, E, fi...)

CODE = ["WRGOABABD", "MLIAOI", "WTBIMPANETP", "MLIABOAIAQC", "ITTMTSAMSTGAB"]

def moon(c, x, y, r, al=1.0):
    g = cairo.RadialGradient(x, y, r * 0.5, x, y, r * 3.2); g.add_color_stop_rgba(0, 0.9, 0.93, 1, 0.35 * al); g.add_color_stop_rgba(1, 0.9, 0.93, 1, 0); c.set_source(g); c.paint()
    rgba(c, (0.93, 0.95, 1.0), al); c.new_sub_path(); c.arc(x, y, r, 0, 6.2832); c.fill()

def lying(c, x, y, s=1.0, al=1.0):
    """Figura tumbada esquemática contra un muro (sin detalles)."""
    c.save(); c.translate(x, y); c.scale(s, s)
    rgba(c, (0.55, 0.55, 0.6), al); rrect(c, -130, -40, 190, 52, 20); c.fill()           # torso
    rgba(c, (0.22, 0.22, 0.28), al); rrect(c, 40, -34, 150, 40, 18); c.fill()            # piernas
    rgba(c, (0.8, 0.7, 0.6), al); c.new_sub_path(); c.arc(-160, -22, 30, 0, 6.2832); c.fill()  # cabeza
    c.restore()

def beachbg(c, t, warm=0.0):
    night(c, warm=warm); moon(c, 1560, 210, 60)
    sea(c, t, y0=700, al=0.9, amp=10); rgba(c, (0.35, 0.30, 0.22), 1); c.rectangle(0, 790, W, 300); c.fill()
    rgba(c, (0.22, 0.20, 0.18), 1); c.rectangle(0, 770, W, 22); c.fill()

def paper(c, x, y, w, h, al=1.0, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); rgba(c, PARCH, al); rrect(c, -w / 2, -h / 2, w, h, 6); c.fill(); c.restore()

# ------------------------------------------------------------- 1 hook
def sc_hook(c, t, ev, sd, geo=None):
    beachbg(c, t, 0.2)
    lying(c, 560, 770, 1.5, fi(t, 0.2))
    if t < E(ev, 1):
        slam(c, "SIN NOMBRE", 1260, 300, 110, t, 0.3, 900, WHITE)
        if t > E(ev, 0) + 2.0: pill(c, "SIN CARTERA · SIN DOCUMENTOS", 1260, 420, 40, AMBER, t, E(ev, 0) + 2.0)
        if t > E(ev, 0) + 4.0: pill(c, "ETIQUETAS DE LA ROPA: CORTADAS", 1260, 500, 40, RED, t, E(ev, 0) + 4.0)
    elif t < E(ev, 3):
        veil(c, 0.25); a = fi(t, E(ev, 1), 0.4)
        paper(c, 960, 380, 620, 170, a, -0.04); T(c, "TAMÁM SHUD", 960, 385, 66, 900, INK, a, 1.0, "cc", -0.04)
        pill(c, "BOLSILLO ESCONDIDO", 960, 520, 40, TEAL, t, E(ev, 1) + 0.8)
        if t > E(ev, 2): T(c, f"{int(count(t, E(ev, 2), 1.6, 0, 74))}", 960, 640, 170, 900, WHITE, fi(t, E(ev, 2), 0.2)); T(c, "AÑOS SIN NOMBRE", 960, 730, 44, 900, GRAY, fi(t, E(ev, 2) + 0.5))
    else:
        veil(c, 0.35)
        T(c, "2022", 960, 270, 190, 900, WHITE, fi(t, E(ev, 3), 0.3)); pill(c, "«LO HEMOS IDENTIFICADO»", 960, 400, 46, AMBER, t, E(ev, 3) + 0.4)
        stamp(c, "LA POLICÍA NO LO HA CONFIRMADO", RED, 960, 500, t, E(ev, 3) + 2.4, 42, -0.03)
        if t > E(ev, 4):
            for i, (lab, col) in enumerate([("DOCUMENTADO", TEAL), ("HIPÓTESIS", AMBER), ("CONTADO MAL", RED)]): pill(c, lab, 960, 620 + i * 80, 42, col, t, E(ev, 4) + 0.3 + i * 1.3)

# ------------------------------------------------------------- 2 beach
def sc_beach(c, t, ev, sd, geo=None):
    beachbg(c, t, 0.1)
    lying(c, 700, 772, 1.7, 1.0)
    T(c, "1 DIC 1948 · 6:30", 960, 100, 70, 900, WHITE, fi(t, 0.1))
    if t > E(ev, 1): pill(c, "SOMERTON PARK · ADELAIDA · AUSTRALIA", 960, 190, 38, ICE, t, E(ev, 1) + 0.2)
    if t > E(ev, 2): pill(c, "VISTO LA NOCHE ANTES · TESTIGOS", 1380, 330, 34, AMBER, t, E(ev, 2) + 0.3)
    if t > E(ev, 3): T(c, "~2:00", 1380, 470, 120, 900, RED, fi(t, E(ev, 3), 0.3)); T(c, "HORA ESTIMADA DE MUERTE (CLELAND)", 1380, 560, 30, 800, WHITE, fi(t, E(ev, 3) + 0.4))
    if t > E(ev, 4): pill(c, "40–45 AÑOS · 1,80 M · EN FORMA", 1380, 640, 36, TEAL, t, E(ev, 4) + 0.2)
    src(c, "Wikipedia · Universidad de Adelaida (D. Abbott)", t, 1.0, 842)

# ------------------------------------------------------------- 3 pockets
def sc_pockets(c, t, ev, sd, geo=None):
    night(c, warm=0.1)
    T(c, "LO QUE LLEVABA ENCIMA", 960, 90, 62, 900, WHITE, fi(t, 0.1))
    if t > E(ev, 1):
        for i, lab in enumerate(["Billete de tren SIN USAR (Henley Beach)", "Billete de autobús", "Peine de aluminio (EE. UU.)"]): row(c, lab, 230, 190 + i * 98, 1000, TEAL, t, E(ev, 1) + 0.4 + i * 1.6, 34, "ok")
    if t > E(ev, 2):
        for i, lab in enumerate(["Chicles · cigarrillos · cerillas", "Medio cigarrillo sobre el cuello"]): row(c, lab, 230, 490 + i * 98, 1000, TEAL, t, E(ev, 2) + 0.3 + i * 1.8, 34, "ok")
    if t > E(ev, 3):
        for i, lab in enumerate(["SIN SOMBRERO", "SIN CARTERA", "SIN DOCUMENTOS"]): pill(c, lab, 1560, 250 + i * 85, 36, RED, t, E(ev, 3) + 0.2 + i * 0.7)
    if t > E(ev, 4): T(c, "0", 1560, 590, 220, 900, RED, fi(t, E(ev, 4), 0.2)); T(c, "ETIQUETAS EN LA ROPA", 1560, 700, 34, 900, WHITE, fi(t, E(ev, 4) + 0.3))
    if t > E(ev, 5): stamp(c, "HUELLAS Y DENTADURA: SIN COINCIDENCIAS", AMBER, 960, 790, t, E(ev, 5) + 0.2, 38, -0.02)
    src(c, "Wikipedia · Universidad de Adelaida", t, 1.0, 842)

# ------------------------------------------------------------- 4 autopsy
def sc_autopsy(c, t, ev, sd, geo=None):
    night(c, warm=0.0)
    T(c, "AUTOPSIA", 960, 90, 70, 900, WHITE, fi(t, 0.1))
    if t > E(ev, 1):
        row(c, "Órganos congestionados · bazo agrandado", 200, 190, 1000, AMBER, t, E(ev, 1) + 0.3, 34, "ok")
        row(c, "Última comida: un pastel de carne (3–4 h antes)", 200, 290, 1000, TEAL, t, E(ev, 1) + 2.5, 34, "ok")
    if t > E(ev, 2): pill(c, "DWYER: NO PUDO SER NATURAL", 960, 440, 40, ICE, t, E(ev, 2) + 0.2)
    if t > E(ev, 3): T(c, "0", 1540, 620, 260, 900, RED, fi(t, E(ev, 3), 0.2)); T(c, "VENENOS ENCONTRADOS", 1540, 740, 36, 900, WHITE, fi(t, E(ev, 3) + 0.3))
    if t > E(ev, 4): pill(c, "HICKS: ¿DIGITAL U OUABAÍNA?", 560, 600, 38, AMBER, t, E(ev, 4) + 0.3); pill(c, "HIPÓTESIS", 560, 690, 34, AMBER, t, E(ev, 4) + 1.4)
    if t > E(ev, 5): stamp(c, "POSIBILIDAD ≠ PRUEBA", WHITE, 960, 790, t, E(ev, 5) + 0.1, 46, -0.03)
    src(c, "Wikipedia · IEEE Spectrum", t, 1.0, 842)

# ------------------------------------------------------------- 5 names
def sc_names(c, t, ev, sd, geo=None):
    night(c, warm=0.1)
    T(c, "FALSOS NOMBRES", 960, 90, 70, 900, WHITE, fi(t, 0.1))
    if t > E(ev, 1): avatar(c, 380, 330, 80, "EJ", ICE, fi(t, E(ev, 1), 0.3), "E. C. JOHNSON", None); pill(c, "SE PRESENTÓ · ESTABA VIVO", 380, 520, 34, TEAL, t, E(ev, 1) + 1.5)
    if t > E(ev, 2): avatar(c, 920, 330, 80, "RW", ICE, fi(t, E(ev, 2), 0.3), "ROBERT WALSH · 63", None); pill(c, "UNA PERSONA SE RETRACTÓ", 920, 520, 34, RED, t, E(ev, 2) + 2.8)
    if t > E(ev, 3): T(c, "10 DIC", 1560, 300, 100, 900, AMBER, fi(t, E(ev, 3), 0.3)); T(c, "EMBALSAMADO", 1560, 390, 44, 900, WHITE, fi(t, E(ev, 3) + 0.2)); pill(c, "SIGUE SIN NOMBRE", 1560, 480, 40, RED, t, E(ev, 3) + 1.8)
    src(c, "Wikipedia", t, 1.0, 842)

# ------------------------------------------------------------- 6 suitcase
def suitcase(c, x, y, s=1.0, al=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    rgba(c, (0.45, 0.28, 0.14), al); rrect(c, -160, -110, 320, 220, 18); c.fill()
    rgba(c, (0.25, 0.15, 0.08), al); c.set_line_width(8); rrect(c, -160, -110, 320, 220, 18); c.stroke()
    c.rectangle(-60, -140, 120, 34); c.stroke(); rgba(c, (0.8, 0.7, 0.3), al); c.rectangle(-18, -18, 36, 24); c.fill()
    c.restore()
def sc_suitcase(c, t, ev, sd, geo=None):
    night(c, warm=0.1)
    T(c, "LA MALETA · ENERO 1949", 960, 90, 62, 900, WHITE, fi(t, 0.1))
    suitcase(c, 380, 450, 1.6, fi(t, 0.3))
    if t > E(ev, 1):
        for i, lab in enumerate(["Ropa · tijeras afiladas", "Cuchillo de mesa recortado", "Pincel de estarcir", "Destornillador de electricista"]): row(c, lab, 760, 200 + i * 95, 1000, TEAL, t, E(ev, 1) + 0.4 + i * 1.6, 32, "ok")
    if t > E(ev, 2): pill(c, "HILO NARANJA = REPARACIÓN DEL BOLSILLO", 1260, 640, 34, AMBER, t, E(ev, 2) + 0.2)
    if t > E(ev, 3): pill(c, "«KEANE» · «KEAN» · SIN PISTA", 1260, 720, 38, RED, t, E(ev, 3) + 0.3)
    if t > E(ev, 4): stamp(c, "TAMBIÉN SIN ETIQUETAS", WHITE, 380, 700, t, E(ev, 4) + 0.2, 40, -0.04)
    src(c, "Wikipedia", t, 1.0, 842)

# ------------------------------------------------------------- 7 inquest
def sc_inquest(c, t, ev, sd, geo=None):
    night(c, warm=0.0)
    T(c, "JUNIO 1949 · LA INVESTIGACIÓN JUDICIAL", 960, 100, 56, 900, WHITE, fi(t, 0.1))
    if t > E(ev, 1):
        row(c, "Cleland: envenenamiento probable, no accidental", 250, 220, 1400, AMBER, t, E(ev, 1) + 0.3, 34, "ok")
        row(c, "¿Se lo administró él mismo? No puede decirlo", 250, 330, 1400, RED, t, E(ev, 1) + 3.0, 34, "x")
    if t > E(ev, 2): T(c, "?", 960, 600, 260, 900, GRAY, fi(t, E(ev, 2), 0.4)); pill(c, "CASO ABIERTO · SIN CAUSA CLARA", 960, 740, 40, AMBER, t, E(ev, 2) + 0.4)
    if t > E(ev, 3): slam(c, "UN DETALLE EN EL PANTALÓN", 960, 820, 62, t, E(ev, 3) + 0.1, 900, WHITE)
    src(c, "Wikipedia", t, 1.0, 880)

# ------------------------------------------------------------- 8 tamam
def sc_tamam(c, t, ev, sd, geo=None):
    night(c, warm=0.2)
    paper(c, 560, 330, 560, 240, fi(t, 0.2), -0.05)
    if t > E(ev, 1): T(c, "TAMÁM SHUD", 560, 335, 60, 900, INK, fi(t, E(ev, 1), 0.3), 1.0, "cc", -0.05)
    if t > E(ev, 0): pill(c, "BOLSILLO ESCONDIDO DEL PANTALÓN", 560, 520, 34, TEAL, t, E(ev, 0) + 0.3)
    if t > E(ev, 2): pill(c, "ARRANCADO DEL «RUBAIYAT» DE OMAR JAYYAM", 560, 600, 32, AMBER, t, E(ev, 2) + 0.2)
    if t > E(ev, 3):
        a = fi(t, E(ev, 3), 0.3); card(c, 1020, 190, 760, 330, TEAL, a)
        T(c, "«EL FINAL AMARGO»", 1400, 270, 44, 900, GRAY, a); xmark(c, 1400, 270, 0, t, 9999)
        rgba(c, RED, a); c.set_line_width(8); c.move_to(1210, 270); c.line_to(1590, 270); c.stroke()
        T(c, "TAMÁM = FIN", 1400, 360, 50, 900, WHITE, fi(t, E(ev, 3) + 1.2)); T(c, "«ACABÓ» · «ESTÁ TERMINADO»", 1400, 440, 36, 900, TEAL, fi(t, E(ev, 3) + 2.4))
    if t > E(ev, 4): pill(c, "FECHA: ABRIL O JUNIO 1949 · LAS FUENTES DISCREPAN", 960, 730, 34, RED, t, E(ev, 4) + 0.3)
    if t > E(ev, 5): pill(c, "APELACIÓN PÚBLICA PARA HALLAR EL LIBRO", 960, 800, 34, ICE, t, E(ev, 5) + 0.2)
    src(c, "Mental Floss · Universidad de Adelaida · Wikipedia", t, 1.0, 880)

# ------------------------------------------------------------- 9 book
def sc_book(c, t, ev, sd, geo=None):
    night(c, warm=0.15)
    T(c, "22 JULIO 1949 · APARECE EL LIBRO", 960, 90, 56, 900, WHITE, fi(t, 0.1))
    a = fi(t, 0.4)
    rgba(c, (0.35, 0.12, 0.10), a); rrect(c, 280, 180, 520, 640, 14); c.fill()
    rgba(c, (0.95, 0.85, 0.45), a); c.set_line_width(5); rrect(c, 310, 210, 460, 580, 8); c.stroke(); T(c, "RUBAIYAT", 540, 420, 62, 900, (0.95, 0.85, 0.45), a); T(c, "OMAR JAYYAM", 540, 500, 34, 800, (0.95, 0.85, 0.45), a)
    if t > E(ev, 1): pill(c, "EDICIÓN DE 1941 · CHRISTCHURCH (N. ZELANDA)", 1300, 220, 32, AMBER, t, E(ev, 1) + 0.2)
    if t > E(ev, 2):
        b = fi(t, E(ev, 2), 0.3); paper(c, 1300, 400, 360, 160, b, 0.05); T(c, "TAMÁM SHUD", 1300, 405, 36, 900, INK, b, 1.0, "cc", 0.05); pill(c, "¡ENCAJA EXACTAMENTE!", 1300, 520, 40, TEAL, t, E(ev, 2) + 0.6)
    if t > E(ev, 3): pill(c, "CONTRACUBIERTA: UN Nº DE TELÉFONO", 1300, 620, 32, ICE, t, E(ev, 3) + 0.2); pill(c, "+ 5 LÍNEAS DE LETRAS EN MAYÚSCULA", 1300, 700, 32, AMBER, t, E(ev, 3) + 1.4)
    src(c, "Wikipedia", t, 1.0, 880)

# ------------------------------------------------------------- 10 code
def sc_code(c, t, ev, sd, geo=None):
    night(c, warm=0.1)
    T(c, "EL CÓDIGO", 960, 90, 80, 900, WHITE, fi(t, 0.1))
    paper(c, 700, 440, 900, 520, fi(t, 0.3), 0.0)
    for i, ln in enumerate(CODE):
        a = fi(t, 0.8 + i * 0.5, 0.3); T(c, ln, 700, 260 + i * 90, 64, 800, INK, a * (0.4 if i == 1 and t > E(ev, 1) + 2 else 1.0))
    if t > E(ev, 1):
        a = fi(t, E(ev, 1), 0.3); rgba(c, RED, 0.8 * a); c.set_line_width(7); c.move_to(520, 350); c.line_to(880, 350); c.stroke()
        pill(c, "TRANSCRIPCIÓN HABITUAL · LETRAS DUDOSAS", 700, 760, 30, AMBER, t, E(ev, 1) + 0.3)
    if t > E(ev, 2): pill(c, "1978 · CRIPTÓGRAFOS: «DEMASIADO CORTO»", 1530, 280, 26, ICE, t, E(ev, 2) + 0.3)
    if t > E(ev, 3): pill(c, "¿INICIALES DE UN VERSO?", 1530, 400, 34, AMBER, t, E(ev, 3) + 0.2); pill(c, "SIN CONFIRMAR", 1530, 480, 34, RED, t, E(ev, 3) + 1.4)
    if t > E(ev, 4): pill(c, "ABBOTT: ¿NOTA PRIVADA, NO ESPIONAJE?", 1530, 600, 26, TEAL, t, E(ev, 4) + 0.2)
    if t > E(ev, 5): stamp(c, "SIN DESCIFRAR", RED, 1530, 740, t, E(ev, 5) + 0.2, 44, -0.04)
    src(c, "Wikipedia · Mental Floss · Univ. de Adelaida", t, 1.0, 880)

# ------------------------------------------------------------- 11 jestyn
def sc_jestyn(c, t, ev, sd, geo=None):
    night(c, warm=0.1)
    T(c, "EL NÚMERO DE TELÉFONO", 960, 90, 64, 900, WHITE, fi(t, 0.1))
    if t > E(ev, 0): avatar(c, 420, 330, 80, "JT", ICE, fi(t, E(ev, 0), 0.3), "JESSICA «JESTYN» THOMSON", None)
    if t > E(ev, 1): pill(c, "NO RECONOCIÓ EL BUSTO DE YESO", 1400, 250, 36, AMBER, t, E(ev, 1) + 0.3); pill(c, "PIDIÓ QUE SU NOMBRE NO CONSTARA", 1400, 330, 32, ICE, t, E(ev, 1) + 1.8)
    if t > E(ev, 2): avatar(c, 1450, 520, 60, "AB", ICE, fi(t, E(ev, 2), 0.3), "ALF BOXALL · SÍDNEY", None); pill(c, "SU EJEMPLAR, INTACTO", 1450, 660, 34, TEAL, t, E(ev, 2) + 1.4)
    if t > E(ev, 3): stamp(c, "NO ES SOSPECHOSA DE NADA DOCUMENTADO", TEAL, 520, 640, t, E(ev, 3) + 0.2, 30, -0.03)
    if t > E(ev, 4): pill(c, "ESPIONAJE · ROMANCE = ESPECULACIÓN", 520, 730, 34, RED, t, E(ev, 4) + 0.3)
    src(c, "Wikipedia · Mental Floss · Univ. de Adelaida", t, 1.0, 880)

# ------------------------------------------------------------- 12 myths
def sc_myths(c, t, ev, sd, geo=None):
    night(c, warm=0.0)
    T(c, "LO QUE SE HA CONTADO MAL", 960, 80, 62, 900, RED, fi(t, 0.1))
    pairs = [("«Billete usado»", "Sin usar"), ("«Jestyn lo identificó»", "Dijo que no podía saberlo"), ("«Aspecto de Europa del Este»", "Cleland: «un británico»"),
             ("«ADN imposible»", "Puede sobrevivir en dientes, huesos, pelo"), ("«Una tumba solo suya»", "Tres cuerpos apilados")]
    for i, (a_, b_) in enumerate(pairs):
        st = E(ev, i + 1)
        if t > st:
            al = fi(t, st, 0.3); y = 180 + i * 128
            rgba(c, DIM, al); rrect(c, 140, y, 1640, 104, 18); c.fill()
            T(c, a_, 480, y + 52, 32, 800, GRAY, al); rgba(c, RED, al); c.set_line_width(5); c.move_to(300, y + 52); c.line_to(660, y + 52); c.stroke()
            T(c, "→", 800, y + 52, 40, 900, WHITE, al); T(c, b_, 1270, y + 52, 32, 900, TEAL, al)
    src(c, "Wiki de D. Abbott (Univ. de Adelaida): hechos mal contados", t, 1.0, 880)

# ------------------------------------------------------------- 13 exhume
def sc_exhume(c, t, ev, sd, geo=None):
    night(c, warm=0.0); ground(c, 860)
    T(c, "BUSCANDO ADN", 960, 100, 72, 900, WHITE, fi(t, 0.1))
    items = [(0.0, "OCT 2019", "SE AUTORIZA", AMBER), (0.5, "MAY 2021", "EXHUMACIÓN", TEAL), (1.0, "2012–2022", "PELOS DE LA MÁSCARA", ICE)]
    if t > E(ev, 0) - 0.5: timeline(c, 430, 380, 1540, items, t, E(ev, 0) + 0.2)
    if t > E(ev, 1): pill(c, "RESTOS EN ESTADO «RAZONABLE»", 960, 660, 38, TEAL, t, E(ev, 1) + 1.0)
    if t > E(ev, 2): pill(c, "MÁSCARA DE YESO · 6 MESES DESPUÉS DE LA MUERTE", 960, 760, 36, AMBER, t, E(ev, 2) + 0.2)
    src(c, "Wikipedia · IEEE Spectrum", t, 1.0, 880)

# ------------------------------------------------------------- 14 dna
def sc_dna2(c, t, ev, sd, geo=None):
    night(c, warm=0.1)
    for i in range(30):
        x = 100 + i * 24; ph = i * 0.5 + t * 1.6; y1 = 190 + 70 * math.sin(ph); y2 = 190 - 70 * math.sin(ph)
        rgba(c, TEAL, 0.25 + 0.3 * abs(math.cos(ph))); c.set_line_width(4); c.move_to(x, y1); c.line_to(x, y2); c.stroke()
        rgba(c, AMBER, 0.9); c.new_sub_path(); c.arc(x, y1, 6, 0, 6.2832); c.fill(); rgba(c, ICE, 0.9); c.new_sub_path(); c.arc(x, y2, 6, 0, 6.2832); c.fill()
    T(c, "EL ADN DE UN PELO", 1360, 190, 60, 900, WHITE, fi(t, 0.2))
    if t > E(ev, 1): pill(c, "2012 · J. EDSON EXTRAE ADN", 960, 340, 36, ICE, t, E(ev, 1) + 0.1) if False else pill(c, "2012 · J. EDSON EXTRAE ADN", 960, 330, 36, ICE, t, E(ev, 0) + 0.3)
    if t > E(ev, 1): pill(c, "2018 · LINAJE MATERNO H4a1a1a", 960, 410, 36, AMBER, t, E(ev, 1) + 0.3)
    if t > E(ev, 2):
        T(c, "50.000", 520, 560, 130, 900, RED, fi(t, E(ev, 2), 0.3)); T(c, "MARCADORES · POCOS", 520, 650, 34, 800, WHITE, fi(t, E(ev, 2) + 0.3)); T(c, "(HACEN FALTA 500.000+)", 520, 700, 28, 800, GRAY, fi(t, E(ev, 2) + 0.6))
    if t > E(ev, 3): T(c, f"{int(count(t, E(ev, 3), 1.6, 50000, 2000000)):,}".replace(",", "."), 1360, 560, 110, 900, TEAL, fi(t, E(ev, 3), 0.3)); T(c, "UN PELO SIN RAÍZ · ASTREA FORENSICS", 1360, 650, 30, 800, WHITE, fi(t, E(ev, 3) + 0.4))
    if t > E(ev, 4): pill(c, "GEDMATCH · PRIMO LEJANO EN VICTORIA · ÁRBOL DE +4.000", 960, 770, 34, AMBER, t, E(ev, 4) + 0.2)
    if t > E(ev, 5): pill(c, "ABBOTT: «COMO UN SUDOKU DE 4.000 ELEMENTOS»", 960, 835, 30, ICE, t, E(ev, 5) + 0.2)
    src(c, "IEEE Spectrum · UPI", t, 1.0, 900)

# ------------------------------------------------------------- 15 webb
def sc_webb(c, t, ev, sd, geo=None):
    night(c, warm=0.1)
    T(c, "26 JUL 2022 · UN NOMBRE", 960, 90, 62, 900, WHITE, fi(t, 0.1))
    a = fi(t, E(ev, 0), 0.4); card(c, 140, 170, 780, 520, AMBER, a)
    T(c, "CARL «CHARLES» WEBB", 530, 250, 44, 900, AMBER, a);
    if t > E(ev, 1):
        for i, lab in enumerate(["Nacido: 16 nov 1905 · Footscray (Melbourne)", "El menor de seis hermanos", "Ingeniero eléctrico · instrumentos"]): T(c, lab, 530, 340 + i * 70, 28, 800, WHITE, a * fi(t, E(ev, 1) + 0.3 + i * 1.4, 0.3))
    if t > E(ev, 2): T(c, "Separado de su esposa desde 1947 · sin hijos", 530, 580, 27, 800, GRAY, fi(t, E(ev, 2), 0.3)); T(c, "(según Abbott)", 530, 620, 24, 700, GRAY, fi(t, E(ev, 2) + 0.4))
    if t > E(ev, 3): T(c, "99,9 %", 1420, 280, 150, 900, TEAL, fi(t, E(ev, 3), 0.3)); T(c, "CONFIANZA SEGÚN ABBOTT", 1420, 380, 32, 900, WHITE, fi(t, E(ev, 3) + 0.3))
    if t > E(ev, 4): pill(c, "POLICÍA: «CAUTELOSAMENTE OPTIMISTA»", 1420, 480, 30, AMBER, t, E(ev, 4) + 0.2); pill(c, "FORENSIC SCIENCE SA: SIN CONFIRMAR", 1420, 550, 30, RED, t, E(ev, 4) + 1.8)
    if t > E(ev, 5): pill(c, "NINGÚN PARIENTE VIVO LO RECORDABA", 1420, 640, 30, ICE, t, E(ev, 5) + 0.2)
    if t > E(ev, 6): stamp(c, "SIN VERIFICACIÓN OFICIAL EN LO QUE HE PODIDO COMPROBAR", RED, 960, 800, t, E(ev, 6) + 0.2, 32, -0.02)
    src(c, "InDaily · UPI · IEEE Spectrum · Wikipedia", t, 1.0, 880)

# ------------------------------------------------------------- 16 unknown
def sc_unknown(c, t, ev, sd, geo=None):
    night(c, warm=0.2)
    slam(c, "¿Y AHORA?", 960, 130, 100, t, 0.1, 900, WHITE)
    labs = ["¿CÓMO MURIÓ?", "¿QUÉ DICE EL CÓDIGO?", "¿POR QUÉ CORTÓ LAS ETIQUETAS?", "¿UNA SOLA HISTORIA O VARIAS?", "EL LIBRO ORIGINAL SE PERDIÓ (AÑOS 50)"]
    for i, lab in enumerate(labs):
        st = E(ev, min(i, len(ev) - 1)) if i < 4 else E(ev, 3) + 2.5
        if i == 1: st = E(ev, 1) + 0.0
        if i == 2: st = E(ev, 1) + 2.0
        if i == 3: st = E(ev, 2) + 0.2
        row(c, lab, 300, 250 + i * 115, 1320, RED if i < 4 else AMBER, t, st + 0.2, 36, "x")
    src(c, "Wikipedia · IEEE Spectrum · Wiki de D. Abbott", t, 1.0, 880)

# ------------------------------------------------------------- 17 theories
def sc_theories(c, t, ev, sd, geo=None):
    night(c, warm=0.1)
    T(c, "TRES EXPLICACIONES · NINGUNA PROBADA", 960, 90, 54, 900, WHITE, fi(t, 0.1))
    cols = [("SUICIDIO", AMBER, ["«Acabó» en un bolsillo", "Sin veneno detectado"], 1), ("ESPIONAJE", RED, ["Guerra Fría · código", "Sin ningún documento"], 2), ("ENFERMEDAD", TEAL, ["Bazo ×3 (Abbott)", "Sin veneno detectado"], 3)]
    for i, (ti, col, items, idx) in enumerate(cols):
        x = 340 + i * 620; a = fi(t, E(ev, idx) + 0.1, 0.4)
        if a <= 0: continue
        card(c, x - 280, 170, 560, 480, col, a); T(c, ti, x, 260, 56, 900, col, a)
        for k, it in enumerate(items): T(c, it, x, 380 + k * 90, 32, 700, WHITE, a * fi(t, E(ev, idx) + 0.6 + k * 1.2, 0.3))
    if t > E(ev, 4): pill(c, "HIPÓTESIS DE ABBOTT: BUSCABA A SU ESPOSA EN ADELAIDA", 960, 760, 34, ICE, t, E(ev, 4) + 0.2)
    src(c, "Mental Floss · UPI · Wikipedia", t, 1.0, 880)

# ------------------------------------------------------------- 18 facts
def sc_facts2(c, t, ev, sd, geo=None):
    night(c, warm=0.1); ground(c, 890)
    cols = [("DOCUMENTADO", TEAL, ["Cuerpo y objetos", "Etiquetas cortadas", "Papel Tamám Shud", "Libro y teléfono"], 0, icon_check),
            ("HIPÓTESIS", AMBER, ["¿Era Carl Webb?", "ADN del equipo de Abbott", "Sin verificación oficial", ""], 1, icon_bang),
            ("ESPECULACIÓN", RED, ["Espionaje", "Romance secreto", "Finales «cerrados»", ""], 2, icon_quote)]
    for i, (ti, col, items, idx, ic) in enumerate(cols):
        x = 340 + i * 620; a = fi(t, E(ev, idx) + 0.1, 0.4)
        if a <= 0: continue
        card(c, x - 280, 130, 560, 640, col, a); ic(c, x, 230, 1.5, col, a); T(c, ti, x, 340, 52, 900, col, a)
        for k, it in enumerate(items): T(c, it, x, 440 + k * 70, 34, 700, WHITE, a * fi(t, E(ev, idx) + 0.5 + k * 0.7, 0.3))

# ------------------------------------------------------------- 19 outro
def sc_outro2(c, t, ev, sd, geo=None):
    beachbg(c, t, 0.2)
    radar(c, 960, 360, 300, t + 5, 0.7, 0.12, TEAL)
    T(c, "BAJO RADAR", 960, 360, 100, 900, WHITE, fi(t, 0.2))
    T(c, "1948 · UN HOMBRE · UN PAPEL · 78 AÑOS DE PREGUNTAS", 960, 560, 34, 800, ICE, fi(t, 0.8))
    if t > E(ev, 1): pill(c, "SUSCRÍBETE A BAJO RADAR", 960, 630, 46, AMBER, t, E(ev, 1) + 0.2)
    if t > E(ev, 2): pill(c, "¿SUICIDIO · ESPIONAJE · ENFERMEDAD? · COMENTA", 960, 730, 34, WHITE, t, E(ev, 2) + 0.2)
    if t > E(ev, 3): pill(c, "MAÑANA 20:00", 960, 825, 44, TEAL, t, E(ev, 3) + 0.2)

SCENES = dict(hook=sc_hook, beach=sc_beach, pockets=sc_pockets, autopsy=sc_autopsy, names=sc_names, suitcase=sc_suitcase, inquest=sc_inquest, tamam=sc_tamam,
              book=sc_book, code=sc_code, jestyn=sc_jestyn, myths=sc_myths, exhume=sc_exhume, dna=sc_dna2, webb=sc_webb, unknown=sc_unknown,
              theories=sc_theories, facts=sc_facts2, outro=sc_outro2)

def sfx_for(sid, ev, sd):
    out = [(0.0, "hit")]
    for i in range(1, len(ev)): out.append((ev[i] - 0.05, "ping" if i % 2 else "whoosh"))
    if sid in ("hook", "webb", "unknown", "tamam", "facts"): out.append((ev[-1] + 0.1, "stamp"))
    return out
