import cv2, numpy as np, cairocffi as cairo, math, random
from engine import *
from scenes_dya import tent, person
surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(surf)
g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, 0.01, 0.03, 0.09); g.add_color_stop_rgb(1, 0.08, 0.13, 0.24); c.set_source(g); c.paint()
r = random.Random(5)
for _ in range(120): rgba(c, (1, 1, 1), r.uniform(0.2, 0.8)); c.new_sub_path(); c.arc(r.uniform(0, W), r.uniform(0, H * 0.7), r.uniform(1, 3), 0, 6.2832); c.fill()
# resplandor cálido detrás de la tienda
rg = cairo.RadialGradient(1390, 560, 40, 1390, 560, 760); rg.add_color_stop_rgba(0, 1.0, 0.62, 0.18, 0.75); rg.add_color_stop_rgba(1, 1.0, 0.62, 0.18, 0); c.set_source(rg); c.paint()
# nieve
rgba(c, (0.85, 0.9, 0.98), 1); c.move_to(700, 930); c.curve_to(1000, 800, 1500, 860, W, 780); c.line_to(W, H); c.line_to(700, H); c.close_path(); c.fill()
for _ in range(90): rgba(c, (1, 1, 1), r.uniform(0.3, 0.9)); c.new_sub_path(); c.arc(r.uniform(0, W), r.uniform(0, H), r.uniform(2, 5), 0, 6.2832); c.fill()
tent(c, 1400, 860, 3.6, 1.0, cut=0.0)
# rasgón irregular
pts=[(1180,640),(1250,610),(1300,660),(1380,620),(1440,690),(1520,650),(1600,720),(1700,690)]
rgba(c,(1,0.9,0.55),0.9); c.set_line_width(26); c.set_line_join(cairo.LINE_JOIN_ROUND); c.move_to(*pts[0])
for p in pts[1:]: c.line_to(*p)
c.stroke()
rgba(c,(0.02,0.02,0.04),1); c.set_line_width(14); c.move_to(*pts[0])
for p in pts[1:]: c.line_to(*p)
c.stroke()
def outl(text, x, y, size, col):
    for dx, dy in [(-9, 9), (9, 9), (0, 13), (-9, 0), (9, 0), (0, -7), (-9, -7), (9, -7)]: T(c, text, x + dx, y + dy, size, 900, (0, 0, 0), 1.0, 1.0, "lc")
    T(c, text, x, y, size, 900, col, 1.0, 1.0, "lc")
outl("HUYERON", 60, 190, 215, WHITE); outl("DE NOCHE", 60, 400, 175, (1.0, 0.82, 0.12))
bw = sp("-25 °C · 1959", 80, 900, (0.05, 0.06, 0.1)); rgba(c, (1.0, 0.82, 0.12), 1); rrect(c, 60, 510, bw[1] + 80, 140, 28); c.fill(); put(c, bw, 100, 580, 1, 1, "lc")
outl("DIÁTLOV", 60, 790, 190, ICE if False else (0.62, 0.82, 1.0))
surf.flush(); a = np.frombuffer(surf.get_data(), np.uint8).reshape(H, W, 4)[:, :, :3]
im = cv2.resize(np.ascontiguousarray(a), (1280, 720), interpolation=cv2.INTER_AREA); cv2.imwrite("thumb_dya.png", im)
cv2.imwrite("thumb_dya_movil.png", cv2.resize(im, (320, 180), interpolation=cv2.INTER_AREA))
