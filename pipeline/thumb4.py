import cv2, numpy as np, cairocffi as cairo, math
from engine import *
from scenes4 import flag, river
surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(surf)
flag(c, "fr", 0, 0, W / 2, H, 1.0, 0); flag(c, "es", W / 2, 0, W / 2, H, 1.0, 0)
rgba(c, (0, 0, 0), 0.32); c.rectangle(0, 0, W, H); c.fill(); rgba(c, WHITE, 1); c.rectangle(W / 2 - 6, 0, 12, H); c.fill()
g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgba(0, 0, 0, 0, 0.0); g.add_color_stop_rgba(1, 0, 0, 0, 0.45); c.set_source(g); c.rectangle(0, 0, W, H); c.fill()
# río e isla centrales
c.save(); c.translate(960, 700); c.rotate(0.12); c.scale(150, 330); c.new_sub_path(); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
rgba(c, (0.06, 0.17, 0.27), 0.95); c.fill_preserve(); rgba(c, WHITE, 1); c.set_line_width(10); c.stroke()
c.save(); c.translate(960, 700); c.rotate(0.12); c.scale(70, 200); c.new_sub_path(); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
rgba(c, (0.55, 0.55, 0.5), 1); c.fill()
def outl(text, x, y, size, col):
    for dx, dy in [(-7, 7), (7, 7), (0, 10), (-7, 0), (7, 0), (0, -5)]: T(c, text, x + dx, y + dy, size, 900, (0, 0, 0), 1.0, 1.0, "cc")
    T(c, text, x, y, size, 900, col, 1.0, 1.0, "cc")
outl("ESTA ISLA CAMBIA", 960, 150, 150, WHITE)
outl("DE PAÍS", 960, 320, 190, AMBER)
outl("2 VECES AL AÑO", 960, 940, 120, WHITE)
stamp(c, "ESPAÑA · FRANCIA", RED, 960, 500, 9, 0, 56, -0.05, (0.04, 0.05, 0.07))
surf.flush(); a = np.frombuffer(surf.get_data(), np.uint8).reshape(H, W, 4)[:, :, :3]
cv2.imwrite("thumb.png", cv2.resize(np.ascontiguousarray(a), (1280, 720), interpolation=cv2.INTER_AREA))
