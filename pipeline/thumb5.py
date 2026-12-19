import cv2, numpy as np, cairocffi as cairo, math, sys
from engine import *
ES_RED=(0.80,0.08,0.13); ES_YEL=(1.0,0.78,0.05); FR_BLU=(0.0,0.25,0.72); FR_RED=(0.93,0.16,0.22); WH=(0.98,0.98,0.98)
def build(out, l1, l2, badge, flagmode="split"):
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(surf)
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, 0.02, 0.05, 0.12); g.add_color_stop_rgb(0.6, 0.03, 0.14, 0.24); g.add_color_stop_rgb(1, 0.02, 0.28, 0.33)
    c.set_source(g); c.paint()
    # resplandor cálido detrás de la bandera
    rg = cairo.RadialGradient(1600, 330, 40, 1600, 360, 720); rg.add_color_stop_rgba(0, 1.0, 0.62, 0.15, 0.55); rg.add_color_stop_rgba(1, 1.0, 0.62, 0.15, 0)
    c.set_source(rg); c.paint()
    # agua e isla
    c.save(); c.translate(1385, 800); c.scale(520, 120); c.new_sub_path(); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
    rgba(c, (0.05, 0.45, 0.55), 0.85); c.fill()
    for k in range(3):
        c.save(); c.translate(1385, 800); c.scale(520 + 90 * k, 120 + 24 * k); c.new_sub_path(); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
        rgba(c, (0.6, 0.95, 1.0), 0.35 - 0.1 * k); c.set_line_width(5); c.stroke()
    c.save(); c.translate(1385, 775); c.scale(210, 62); c.new_sub_path(); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
    rgba(c, (0.92, 0.78, 0.45), 1); c.fill_preserve(); rgba(c, WH, 1); c.set_line_width(7); c.stroke()
    c.save(); c.translate(1385, 765); c.scale(150, 36); c.new_sub_path(); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
    rgba(c, (0.35, 0.62, 0.30), 1); c.fill()
    # mástil
    rgba(c, (0.95, 0.95, 0.97), 1); c.set_line_width(12); c.set_line_cap(cairo.LINE_CAP_ROUND); c.move_to(1385, 770); c.line_to(1385, 120); c.stroke()
    # bandera híbrida ondulante (mitad España, mitad Francia)
    x0, y0, w, h = 1391, 140, 450, 330; n = 64
    for i in range(n):
        u = i / n; dy = math.sin(u * 5.2 + 0.6) * 22 * u; xx = x0 + u * w; sw = w / n + 1.5
        if u < 0.5:
            rgba(c, ES_RED); c.rectangle(xx, y0 + dy, sw, h * 0.25); c.fill()
            rgba(c, ES_YEL); c.rectangle(xx, y0 + dy + h * 0.25, sw, h * 0.5); c.fill()
            rgba(c, ES_RED); c.rectangle(xx, y0 + dy + h * 0.75, sw, h * 0.25); c.fill()
        else:
            v = (u - 0.5) * 2
            rgba(c, FR_BLU if v < 1 / 3 else (WH if v < 2 / 3 else FR_RED)); c.rectangle(xx, y0 + dy, sw, h); c.fill()
        # sombra suave de pliegues
        rgba(c, (0, 0, 0), 0.10 + 0.10 * math.sin(u * 5.2 + 0.6 + 1.5)); c.rectangle(xx, y0 + dy, sw, h); c.fill()
    # línea de unión
    ux = x0 + w * 0.5; dy = math.sin(0.5 * 5.2 + 0.6) * 22 * 0.5
    rgba(c, (0, 0, 0), 0.55); c.set_line_width(6); c.move_to(ux, y0 + dy); c.line_to(ux, y0 + dy + h); c.stroke()
    # texto con contorno grueso
    def outl(text, x, y, size, col):
        for dx, dy_ in [(-9, 9), (9, 9), (0, 13), (-9, 0), (9, 0), (0, -7), (-9, -7), (9, -7)]: T(c, text, x + dx, y + dy_, size, 900, (0, 0, 0), 1.0, 1.0, "lc")
        T(c, text, x, y, size, 900, col, 1.0, 1.0, "lc")
    outl(l1, 70, 215, 172, WH); outl(l2, 70, 410, 172, (1.0, 0.82, 0.12))
    # insignia
    bw = sp(badge, 84, 900, (0.05, 0.06, 0.1))
    rgba(c, (1.0, 0.82, 0.12), 1); rrect(c, 70, 600, bw[1] + 90, 150, 30); c.fill()
    put(c, bw, 70 + 45, 600 + 75, 1.0, 1.0, "lc")
    surf.flush(); a = np.frombuffer(surf.get_data(), np.uint8).reshape(H, W, 4)[:, :, :3]
    im = cv2.resize(np.ascontiguousarray(a), (1280, 720), interpolation=cv2.INTER_AREA); cv2.imwrite(out, im)
    cv2.imwrite(out.replace(".png", "_movil.png"), cv2.resize(im, (320, 180), interpolation=cv2.INTER_AREA))
build("thumb5.png", "UNA ISLA", "DOS PAÍSES", "CADA 6 MESES")
