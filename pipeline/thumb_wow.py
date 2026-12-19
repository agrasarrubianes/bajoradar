import cv2, numpy as np, cairocffi as cairo, math, random
from engine import *
def build(out, l1, l2, badge):
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(surf)
    g = cairo.LinearGradient(0, 0, W, H); g.add_color_stop_rgb(0, 0.02, 0.03, 0.10); g.add_color_stop_rgb(1, 0.05, 0.10, 0.22); c.set_source(g); c.paint()
    r = random.Random(2)
    for _ in range(140): rgba(c, (1, 1, 1), r.uniform(0.2, 0.8)); c.new_sub_path(); c.arc(r.uniform(0, W), r.uniform(0, H), r.uniform(1, 3), 0, 6.2832); c.fill()
    rg = cairo.RadialGradient(1430, 520, 40, 1430, 520, 700); rg.add_color_stop_rgba(0, 1.0, 0.72, 0.15, 0.6); rg.add_color_stop_rgba(1, 1.0, 0.72, 0.15, 0); c.set_source(rg); c.paint()
    # papel inclinado
    c.save(); c.translate(1420, 540); c.rotate(-0.10)
    rgba(c, (0, 0, 0), 0.5); rrect(c, -430 + 14, -330 + 18, 860, 660, 16); c.fill()
    rgba(c, (0.95, 0.92, 0.82), 1); rrect(c, -430, -330, 860, 660, 16); c.fill()
    rgba(c, (0.7, 0.85, 0.72), 0.6)
    for i in range(0, 8, 2): c.rectangle(-430, -300 + i * 80, 860, 80)
    c.fill()
    rr = random.Random(4)
    for i in range(8):
        if i == 4: continue
        T(c, " ".join(rr.choice("1112113") for _ in range(14)), 0, -260 + i * 80, 56, 700, (0.3, 0.3, 0.36), 0.75)
    T(c, "6EQUJ5", 0, 60, 190, 900, (0.1, 0.1, 0.2), 1)
    rgba(c, RED, 1); c.set_line_width(16); c.save(); c.translate(0, 60); c.scale(400, 105); c.new_sub_path(); c.arc(0, 0, 1, -2.4, 4.1); c.restore(); c.stroke()
    T(c, "Wow!", 150, -262, 190, 900, RED, 1, 1.0, "cc", -0.2)
    c.restore()
    def outl(text, x, y, size, col):
        for dx, dy in [(-9, 9), (9, 9), (0, 13), (-9, 0), (9, 0), (0, -7), (-9, -7), (9, -7)]: T(c, text, x + dx, y + dy, size, 900, (0, 0, 0), 1.0, 1.0, "lc")
        T(c, text, x, y, size, 900, col, 1.0, 1.0, "lc")
    outl("72", 60, 250, 330, WHITE); outl("SEGUNDOS", 60, 470, 150, (1.0, 0.82, 0.12))
    bw = sp(badge, 70, 900, (0.05, 0.06, 0.1)); rgba(c, (1.0, 0.82, 0.12), 1); rrect(c, 60, 590, bw[1] + 80, 130, 28); c.fill(); put(c, bw, 100, 655, 1, 1, "lc")
    surf.flush(); a = np.frombuffer(surf.get_data(), np.uint8).reshape(H, W, 4)[:, :, :3]
    im = cv2.resize(np.ascontiguousarray(a), (1280, 720), interpolation=cv2.INTER_AREA); cv2.imwrite(out, im)
    cv2.imwrite(out.replace(".png", "_movil.png"), cv2.resize(im, (320, 180), interpolation=cv2.INTER_AREA))
build("thumb_wow.png", "72", "SEGUNDOS", "SIN EXPLICACIÓN")
