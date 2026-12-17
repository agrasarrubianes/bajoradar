import cv2, numpy as np, cairocffi as cairo
from engine import *
from geo3 import *
geo = Geo3()
surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(surf)
g = cairo.LinearGradient(0, 0, W, 0); g.add_color_stop_rgb(0, 0.03, 0.035, 0.05); g.add_color_stop_rgb(1, 0.30, 0.07, 0.09)
c.set_source(g); c.paint()
cam = (32.55, 22.05, 32000)
draw_map3(c, geo, cam, 0, {"Egypt": (0.23, 0.17, 0.12), "Sudan": (0.12, 0.20, 0.20)}, 1.0, grid=True)
poly(c, cam, BIR, WHITE, 0.6, 1, 8); poly(c, cam, HAL, AMBER, 0.3, 0.9, 5)
x, y = scr(cam, 33.62, 21.80); pulse(c, x, y, 0.3, RED, 1.0, 16)
g2 = cairo.LinearGradient(760, 0, 1250, 0); g2.add_color_stop_rgba(0, 0.03, 0.035, 0.05, 0.96); g2.add_color_stop_rgba(1, 0.03, 0.035, 0.05, 0)
c.set_source(g2); c.rectangle(0, 0, 1300, H); c.fill()
def outl(text, x, y, size, col):
    for dx, dy in [(-6, 6), (6, 6), (0, 9), (-6, 0), (6, 0)]: T(c, text, x + dx, y + dy, size, 900, (0, 0, 0), 1.0, 1.0, "lc")
    T(c, text, x, y, size, 900, col, 1.0, 1.0, "lc")
outl("NINGÚN", 90, 200, 230, WHITE); outl("PAÍS LO", 90, 420, 230, WHITE); outl("QUIERE", 90, 640, 230, RED)
stamp(c, "SIN DUEÑO · 2.060 km²", AMBER, 560, 900, 9, 0, 62, -0.05)
T(c, "BIR TAWIL", 1640, 960, 62, 900, (0.85, 0.86, 0.88), 1.0, 1.0, "cc")
surf.flush(); a = np.frombuffer(surf.get_data(), np.uint8).reshape(H, W, 4)[:, :, :3]
cv2.imwrite("thumb.png", cv2.resize(np.ascontiguousarray(a), (1280, 720), interpolation=cv2.INTER_AREA))
