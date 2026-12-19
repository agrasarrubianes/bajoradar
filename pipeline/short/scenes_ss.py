import os, math, random
os.environ.setdefault("BR_W", "1080"); os.environ.setdefault("BR_H", "1920")
from engine import *
CX = W / 2
def fi(t, t0, d=0.3): return clamp((t - t0) / d)
def fo(t, t1, d=0.3): return 1 - clamp((t - t1) / d)
def veil(c, a): rgba(c, BG, a); c.rectangle(0, 0, W, H); c.fill()
def Tf(c, text, x, y, size, maxw=980, w=900, col=WHITE, al=1.0, sc=1.0):
    s = sp(text, int(size), w, col)
    if s[1] > maxw: size = size * maxw / s[1]
    T(c, text, x, y, size, w, col, al, sc)
def slamf(c, text, x, y, size, t, t0, maxw=980, w=900, col=WHITE):
    p = t - t0
    if p < 0: return
    s = sp(text, int(size), w, col)
    if s[1] > maxw: size = size * maxw / s[1]
    T(c, text, x, y, size, w, col, clamp(p / 0.08), lerp(1.3, 1.0, eo(p / 0.2)))
def pillf(c, text, x, y, size, col, t, t0, maxw=980):
    p = t - t0
    if p < 0: return
    s = sp(text, int(size), 800, col)
    if s[1] + 54 > maxw: size = size * (maxw - 54) / s[1]; s = sp(text, int(size), 800, col)
    w, h = s[1] + 54, s[2] + 26; al = clamp(p / 0.2); k = lerp(0.85, 1, eo(p / 0.3))
    c.save(); c.translate(x, y); c.scale(k, k)
    rgba(c, DIM, 0.95 * al); rrect(c, -w / 2, -h / 2, w, h, 18); c.fill()
    rgba(c, col, al); c.set_line_width(3); rrect(c, -w / 2, -h / 2, w, h, 18); c.stroke()
    put(c, s, 0, 0, al); c.restore()
_ST = None
def stars(c, t, al=1.0, drift=0.0):
    global _ST
    if _ST is None:
        r = random.Random(3); _ST = [(r.random(), r.random(), r.random() * 1.8 + 0.6, r.random() * 6.28) for _ in range(120)]
    for (x, y, s, ph) in _ST:
        rgba(c, (1, 1, 1), (0.35 + 0.35 * math.sin(t * 1.7 + ph)) * al); c.new_sub_path(); c.arc(c, 0, 0, 0, 0) if False else c.arc((x * W + drift) % W, y * 1300, s, 0, 6.2832); c.fill()
VIO = (0.62, 0.45, 0.95); CREAM = (0.93, 0.90, 0.80); SKY = (0.45, 0.72, 1.0)

# ============================ SHORT A: Wow!
def A_hook(c, t, ev, sd, geo=None):
    stars(c, t, 0.7, t * 6); radar(c, CX, 620, 480, t + 3, 0.9, 0.14, TEAL)
    T(c, f"{int(count(t, 0, 1.2, 0, 72))}", CX, 540, 420, 900, WHITE, fi(t, 0, 0.1))
    slamf(c, "SEGUNDOS", CX, 800, 120, t, 0.35, 980, 900, AMBER)
    slamf(c, "NUNCA MÁS", CX, 1000, 110, t, 1.8, 980, 900, RED)
def A_tele(c, t, ev, sd, geo=None):
    stars(c, t, 0.8, 0)
    gy = 1000; rgba(c, (0.16, 0.20, 0.17), 1); c.rectangle(0, gy, W, 250); c.fill()
    rgba(c, (0.78, 0.82, 0.88), 1); c.move_to(120, gy); c.line_to(80, gy - 330); c.line_to(150, gy - 340); c.line_to(200, gy); c.close_path(); c.fill()
    c.save(); c.translate(700, gy + 60); c.scale(330, 340); c.new_sub_path(); c.arc(0, 0, 1, math.pi * 1.1, math.pi * 1.9); c.restore()
    rgba(c, (0.78, 0.82, 0.88), 1); c.set_line_width(22); c.stroke()
    rgba(c, AMBER, 1); c.rectangle(680, gy - 230, 40, 56); c.fill()
    for k in range(5):
        ph = ((t * 0.6) + k / 5) % 1.0; rgba(c, TEAL, 0.6 * (1 - ph)); c.set_line_width(5); c.new_sub_path(); c.arc(110, 330, 70 + ph * 800, 0.1, 1.4); c.stroke()
    slamf(c, "OHIO · 1977", CX, 200, 130, t, 0.1)
    pillf(c, "SEÑAL DE RADIO", CX, 340, 64, TEAL, t, 1.2)
    pillf(c, "BIG EAR · 15 AGO", CX, 440, 56, AMBER, t, 2.4)
def A_bars(c, t, ev, sd, geo=None):
    stars(c, t, 0.4, 0)
    slamf(c, "×30", CX, 330, 380, t, 0.1, 900, 900, WHITE)
    rgba(c, GRAY, 1); c.rectangle(200, 1010, 200, 36); c.fill(); T(c, "RUIDO", 300, 1085, 44, 700, GRAY)
    h = 620 * eo((t - 0.5) / 1.4); rgba(c, AMBER, 1); c.rectangle(680, 1046 - h, 200, h); c.fill(); T(c, "SEÑAL", 780, 1085, 44, 700, AMBER)
    pillf(c, "1420 MHz · LÍNEA DEL HIDRÓGENO", CX, 600, 52, TEAL, t, 1.6)
def A_print(c, t, ev, sd, geo=None):
    stars(c, t, 0.3, 0); veil(c, 0.3)
    x0, y0, w, h = 60, 330, 960, 520
    rgba(c, CREAM, 1); rrect(c, x0, y0, w, h, 12); c.fill()
    rgba(c, (0.78, 0.86, 0.78), 0.55)
    for i in range(0, 7, 2): c.rectangle(x0, y0 + 30 + i * 70, w, 70)
    c.fill()
    r = random.Random(11)
    for i in range(7):
        if i == 3: T(c, "6  E  Q  U  J  5", CX, y0 + 65 + i * 70, 86, 900, (0.12, 0.12, 0.2), 1)
        else: T(c, "  ".join(r.choice("1112113") for _ in range(16)), CX, y0 + 65 + i * 70, 40, 700, (0.24, 0.24, 0.3), 0.7)
    if t > 0.6:
        a0 = -2.2; rgba(c, RED, 0.95); c.set_line_width(10); c.save(); c.translate(CX, y0 + 65 + 3 * 70); c.scale(430, 64); c.new_sub_path(); c.arc(0, 0, 1, a0, a0 + 6.6 * eo((t - 0.6) / 0.9)); c.restore(); c.stroke()
    if t > 1.8: T(c, "Wow!", 800, 270, 190, 900, RED, clamp((t - 1.8) / 0.2), lerp(1.4, 1, eo((t - 1.8) / 0.3)), "cc", -0.2)
    stamp(c, "RECREACIÓN ILUSTRATIVA", GRAY, CX, 930, t, 0.5, 28, 0.01)
def A_ques(c, t, ev, sd, geo=None):
    stars(c, t, 0.5, t * 4); veil(c, 0.2)
    if t < ev[1] - 0.1:
        a = fo(t, ev[1] - 0.2)
        T(c, "49 AÑOS", CX, 330, 200, 900, WHITE, a * fi(t, 0, 0.2))
        for i, (lab, col) in enumerate([("COMETAS", SKY), ("INTERFERENCIAS", AMBER), ("NUBE DE HIDRÓGENO", VIO)]):
            y = 620 + i * 170; al = fi(t, 1.0 + i * 0.9, 0.3) * a
            card(c, 100, y - 60, 880, 120, col, al, DIM, 8); T(c, lab, CX, y + 4, 54, 900, WHITE, al)
        stamp(c, "NINGUNA CONFIRMADA", RED, CX, 1180, t, 4.8, 46, -0.03)
    else:
        u = t - ev[1]
        slamf(c, "¿CUÁL ES", CX, 380, 150, t, ev[1] + 0.1, 980, 900, WHITE)
        slamf(c, "LA MÁS RECIENTE?", CX, 560, 130, t, ev[1] + 0.5, 980, 900, AMBER)
        pillf(c, "RESPUESTA EN EL VÍDEO COMPLETO", CX, 820, 52, TEAL, t, ev[1] + 1.8)
        pillf(c, "@bajoradar_es", CX, 960, 56, WHITE, t, ev[1] + 2.4)
SA = dict(hook=A_hook, tele=A_tele, bars=A_bars, print=A_print, ques=A_ques)

# ============================ SHORT B: Taured
INK = (0.2, 0.2, 0.25)
def B_hook(c, t, ev, sd, geo=None):
    stars(c, t, 0.3, 0); veil(c, 0.1)
    k = lerp(0.9, 1.0, eo(t / 0.8))
    c.save(); c.translate(CX, 640); c.scale(k, k)
    rgba(c, (0.12, 0.2, 0.38), 1); rrect(c, -330, -430, 660, 860, 26); c.fill()
    rgba(c, AMBER, 1); c.set_line_width(5); rrect(c, -300, -400, 600, 800, 16); c.stroke()
    c.new_sub_path(); c.arc(0, -180, 110, 0, 6.2832); c.stroke()
    T(c, "PASAPORTE", 0, -330, 56, 900, AMBER)
    T(c, "¿?", 0, -180, 120, 900, AMBER)
    T(c, "PAÍS: ???", 0, 40, 60, 800, WHITE, fi(t, 1.2))
    for i in range(3): rgba(c, WHITE, 0.25); c.rectangle(-220, 160 + i * 60, 440 - i * 90, 16); c.fill()
    c.restore()
    slamf(c, "TOKIO", CX, 130, 130, t, 0.1, 900, 900, WHITE)
    stamp(c, "PAÍS INEXISTENTE", RED, CX, 1150, t, 2.4, 56, -0.05)
def B_legend(c, t, ev, sd, geo=None):
    stars(c, t, 0.3, 0); veil(c, 0.2)
    slamf(c, "LA LEYENDA", CX, 200, 140, t, 0.1, 900, 900, VIO)
    pillf(c, "“TAURED”", CX, 420, 100, WHITE, t, 0.8)
    pillf(c, "TOKIO · 1954", CX, 600, 80, AMBER, t, 2.0)
    pillf(c, "HABITACIÓN VIGILADA", CX, 760, 66, WHITE, t, 3.8)
    if t > 5.2:
        a = fi(t, 5.2, 0.5); rgba(c, (1, 1, 1), 0.1 * a); rrect(c, 140, 880, 800, 240, 20); c.fill()
        T(c, "DESAPARECIÓ", CX, 1000, 100, 900, WHITE, a * (0.35 + 0.65 * (1 if int(t * 6) % 2 else 0.4)))
def B_nolog(c, t, ev, sd, geo=None):
    stars(c, t, 0.3, 0); veil(c, 0.2)
    slamf(c, "INTERNET", CX, 190, 140, t, 0.1, 900, 900, WHITE)
    pillf(c, "HISTORIA MUY REPETIDA", CX, 360, 64, AMBER, t, 0.9)
    for i in range(3):
        y = 560 + i * 170; a = fi(t, 2.6 + i * 0.5, 0.3)
        card(c, 120, y - 65, 840, 130, GRAY, a, DIM, 8); T(c, ["Prensa de 1954", "Archivo de aduanas", "Registro oficial"][i], CX, y, 54, 800, WHITE, a)
        if t > 3.4 + i * 0.5: stamp(c, "NADA", RED, 820, y + 70, t, 3.4 + i * 0.5, 36, -0.08)
    stamp(c, "SIN REGISTRO DE 1954", RED, CX, 1170, t, 5.2, 60, -0.03)
def B_docs(c, t, ev, sd, geo=None):
    stars(c, t, 0.3, 0); veil(c, 0.2)
    slamf(c, "1960", CX, 210, 300, t, 0.1, 900, 900, TEAL)
    pillf(c, "LO DOCUMENTADO", CX, 410, 64, TEAL, t, 0.8)
    for i, (lab, d) in enumerate([("Parlamento británico", "debate · julio"), ("Prensa japonesa", "agosto")]):
        y = 620 + i * 230; a = fi(t, 2.0 + i * 1.8, 0.3)
        rgba(c, CREAM, a); rrect(c, 100, y - 90, 880, 190, 14); c.fill()
        T(c, lab, CX, y - 25, 58, 900, INK, a); T(c, d, CX, y + 50, 42, 700, (0.4, 0.4, 0.45), a)
    pillf(c, "PROCESADO EN TOKIO · PASAPORTE FALSO", CX, 1110, 46, AMBER, t, 6.2)
def B_fin(c, t, ev, sd, geo=None):
    stars(c, t, 0.3, 0); veil(c, 0.2)
    if t < ev[1] - 0.1:
        slamf(c, "NO DESAPARECIÓ", CX, 260, 120, t, 0.1, 980, 900, WHITE)
        stamp(c, "PROCESADO", AMBER, CX, 520, t, 1.4, 90, -0.04)
        pillf(c, "DETALLES AÑADIDOS DESPUÉS", CX, 760, 56, VIO, t, 3.8)
        pillf(c, "MAPA · HABITACIÓN · DESAPARICIÓN", CX, 900, 46, GRAY, t, 5.0)
    else:
        slamf(c, "UNA LEYENDA", CX, 440, 150, t, ev[1] + 0.1, 980, 900, WHITE)
        slamf(c, "NO UN MISTERIO", CX, 640, 120, t, ev[1] + 0.6, 980, 900, AMBER)
        pillf(c, "@bajoradar_es · MAÑANA 20:00", CX, 900, 52, TEAL, t, ev[1] + 1.4)
SB = dict(hook=B_hook, legend=B_legend, nolog=B_nolog, docs=B_docs, fin=B_fin)

# ============================ SHORT C: Tunguska
def forest(c, t, grow, cx=CX, cy=640, R=430):
    r = random.Random(8)
    for i in range(160):
        a = r.uniform(0, 6.2832); d = r.uniform(30, R) * grow
        x, y = cx + d * math.cos(a), cy + d * math.sin(a) * 0.9
        L = 36; rgba(c, (0.45, 0.30, 0.18) if d < R * 0.9 * grow else (0.2, 0.5, 0.25), 0.9)
        c.set_line_width(7); c.move_to(x, y); c.line_to(x + L * math.cos(a), y + L * math.sin(a)); c.stroke()
def C_hook(c, t, ev, sd, geo=None):
    stars(c, t, 0.5, 0)
    slamf(c, "30 JUNIO 1908", CX, 170, 110, t, 0.1, 980, 900, WHITE)
    u = clamp(t / 2.4)
    x, y = lerp(950, 560, u), lerp(260, 800, u)
    for i in range(30):
        k = i / 30; rgba(c, AMBER, 0.5 * (1 - k)); c.new_sub_path(); c.arc(x + k * 330, y - k * 480, 26 * (1 - k) + 4, 0, 6.2832); c.fill()
    rgba(c, (0.15, 0.25, 0.18), 1); c.rectangle(0, 920, W, 400); c.fill()
    if t > 2.4:
        p = (t - 2.4)
        g = cairo.RadialGradient(560, 800, 5, 560, 800, 120 + p * 520); g.add_color_stop_rgba(0, 1, 0.9, 0.5, 0.9 * max(0, 1 - p / 1.5)); g.add_color_stop_rgba(1, 1, 0.5, 0.1, 0)
        c.set_source(g); c.paint()
    slamf(c, "SIN CRÁTER", CX, 1130, 130, t, 3.2, 980, 900, RED)
    pillf(c, "SIBERIA", CX, 290, 60, AMBER, t, 0.8)
def C_energy(c, t, ev, sd, geo=None):
    stars(c, t, 0.3, 0); veil(c, 0.2)
    T(c, f"{int(count(t, 0.2, 1.6, 0, 185))}", CX, 520, 440, 900, AMBER, fi(t, 0.1, 0.2))
    slamf(c, "BOMBAS DE HIROSHIMA", CX, 800, 90, t, 1.2, 980, 900, WHITE)
    pillf(c, "ENERGÍA ESTIMADA", CX, 960, 56, TEAL, t, 2.2)
def C_trees(c, t, ev, sd, geo=None):
    stars(c, t, 0.3, 0); veil(c, 0.25)
    forest(c, t, eo(t / 2.5))
    T(c, f"{int(count(t, 0.3, 2.0, 0, 80))} M", CX, 230, 200, 900, WHITE, fi(t, 0.1, 0.2))
    T(c, "ÁRBOLES DERRIBADOS", CX, 370, 70, 900, GREEN if False else TEAL, fi(t, 0.6))
    pillf(c, "SE OYÓ A 1.000 KM", CX, 1140, 60, AMBER, t, 4.0)
    pillf(c, "SISMÓGRAFOS EN INGLATERRA", CX, 1250, 50, WHITE, t, 5.4)
def C_nocrater(c, t, ev, sd, geo=None):
    stars(c, t, 0.4, 0); veil(c, 0.15)
    slamf(c, "¿POR QUÉ NO HAY CRÁTER?", CX, 190, 90, t, 0.1, 980, 900, AMBER)
    rgba(c, (0.15, 0.25, 0.18), 1); c.rectangle(0, 1000, W, 300); c.fill()
    u = clamp((t - 1.5) / 2.2)
    x, y = lerp(900, 560, u), lerp(380, 640, u)
    if u < 1:
        for i in range(24):
            k = i / 24; rgba(c, AMBER, 0.5 * (1 - k)); c.new_sub_path(); c.arc(x + k * 220, y - k * 150, 22 * (1 - k) + 4, 0, 6.2832); c.fill()
        rgba(c, WHITE, 1); c.new_sub_path(); c.arc(x, y, 18, 0, 6.2832); c.fill()
    else:
        p = t - 3.7; g = cairo.RadialGradient(560, 640, 5, 560, 640, 80 + p * 300); g.add_color_stop_rgba(0, 1, 0.9, 0.5, 0.9 * max(0, 1 - p / 1.5)); g.add_color_stop_rgba(1, 1, 0.5, 0.1, 0)
        c.set_source(g); c.paint()
        # onda hacia el suelo
        rgba(c, AMBER, 0.6 * max(0, 1 - p / 2)); c.set_line_width(6); c.new_sub_path(); c.arc(560, 640, 60 + p * 320, 0.2, 2.9); c.stroke()
        pillf(c, "ESTALLÓ EN EL AIRE", CX, 860, 60, WHITE, t, 3.9)
    pillf(c, "ASTEROIDE · LO MÁS ACEPTADO", CX, 1130, 50, TEAL, t, 5.6)
def C_comet(c, t, ev, sd, geo=None):
    stars(c, t, 0.8, t * 8); veil(c, 0.1)
    u = (t * 0.2) % 1.4 - 0.2; hx, hy = lerp(-100, 1200, u), lerp(900, 350, u)
    for i in range(40):
        k = i / 40; rgba(c, SKY, 0.45 * (1 - k) ** 1.5); c.new_sub_path(); c.arc(hx - k * 380, hy + k * 150 + math.sin(i + t * 3) * 6, 30 * (1 - k) + 3, 0, 6.2832); c.fill()
    rgba(c, WHITE, 1); c.new_sub_path(); c.arc(hx, hy, 20, 0, 6.2832); c.fill()
    slamf(c, "HIPÓTESIS DE 1930", CX, 200, 100, t, 0.1, 980, 900, WHITE)
    pillf(c, "UN PEQUEÑO COMETA", CX, 1000, 70, SKY, t, 1.0)
    stamp(c, "NADIE LO SABE CON CERTEZA", AMBER, CX, 1150, t, 4.4, 40, -0.03)
def C_end(c, t, ev, sd, geo=None):
    stars(c, t, 0.6, t * 5); veil(c, 0.1)
    radar(c, CX, 620, 430, t + 5, 0.7, 0.12, TEAL)
    slamf(c, "NO ES QUÉ PASÓ", CX, 440, 100, t, 0.1, 980, 900, WHITE)
    slamf(c, "ES QUÉ ERA", CX, 600, 130, t, 1.4, 980, 900, AMBER)
    slamf(c, "EXACTAMENTE", CX, 760, 110, t, 1.9, 980, 900, AMBER)
    pillf(c, "@bajoradar_es · MAÑANA 20:00", CX, 1000, 52, TEAL, t, 2.8)
SC = dict(hook=C_hook, energy=C_energy, trees=C_trees, nocrater=C_nocrater, comet=C_comet, end=C_end)

_W = os.environ.get("SHORT", "A")
SCENES = {"A": SA, "B": SB, "C": SC}[_W]
def sfx_for(sid, ev, sd):
    out = [(0.0, "hit")]
    for i in range(1, len(ev)): out.append((ev[i] - 0.05, "whoosh"))
    out += [(1.0, "ping"), (2.4, "ping")]
    return out
