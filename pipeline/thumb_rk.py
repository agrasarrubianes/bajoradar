import cv2, numpy as np, cairocffi as cairo, math, random
from engine import *
from scenes_rk import post, tree
surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(surf)
g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, 0.01, 0.03, 0.08); g.add_color_stop_rgb(0.7, 0.08, 0.12, 0.18); g.add_color_stop_rgb(1, 0.02, 0.05, 0.05); c.set_source(g); c.paint()
r = random.Random(2)
for _ in range(90): rgba(c, (1, 1, 1), r.uniform(0.2, 0.7)); c.new_sub_path(); c.arc(r.uniform(0, W), r.uniform(0, H * 0.5), r.uniform(1, 3), 0, 6.2832); c.fill()
rg = cairo.RadialGradient(1500, 520, 40, 1500, 520, 820); rg.add_color_stop_rgba(0, 1.0, 0.62, 0.18, 0.85); rg.add_color_stop_rgba(1, 1.0, 0.62, 0.18, 0); c.set_source(rg); c.paint()
rgba(c, (0.04, 0.08, 0.06), 1); c.move_to(0, H)
for x in range(0, W + 40, 40): c.line_to(x, 900 + 10 * math.sin(x / 200.0))
c.line_to(W, H); c.close_path(); c.fill()
post(c, 1500, 960, 760, 300, 1.0, "CROATOAN", 1.0, 78, glow=1.0)
def outl(text, x, y, size, col):
    for dx, dy in [(-9, 9), (9, 9), (0, 13), (-9, 0), (9, 0), (0, -7), (-9, -7), (9, -7)]: T(c, text, x + dx, y + dy, size, 900, (0, 0, 0), 1.0, 1.0, "lc")
    T(c, text, x, y, size, 900, col, 1.0, 1.0, "lc")
outl("UNA SOLA", 50, 190, 190, WHITE); outl("PALABRA", 50, 420, 210, (1.0, 0.82, 0.12))
bw = sp("115 COLONOS · 1590", 62, 900, (0.05, 0.06, 0.1)); rgba(c, (1.0, 0.82, 0.12), 1); rrect(c, 50, 540, bw[1] + 70, 120, 26); c.fill(); put(c, bw, 85, 602, 1, 1, "lc")
outl("ROANOKE", 50, 800, 150, (0.62, 0.9, 1.0))
surf.flush(); a = np.frombuffer(surf.get_data(), np.uint8).reshape(H, W, 4)[:, :, :3]
im = cv2.resize(np.ascontiguousarray(a), (1280, 720), interpolation=cv2.INTER_AREA); cv2.imwrite("thumb_rk.png", im)
cv2.imwrite("thumb_rk_movil.png", cv2.resize(im, (320, 180), interpolation=cv2.INTER_AREA))
