import math, os, pickle, json
import numpy as np
from engine import *

NAMES = ["Egypt", "Sudan", "Libya", "Chad", "Eritrea", "Saudi Arabia", "Ethiopia", "South Sudan", "Israel", "Jordan", "Niger", "Central African Republic"]
LEVELS = [0.006, 0.03, 0.1, 0.35]
EGY = (0.95, 0.70, 0.18); SUD = (0.18, 0.80, 0.72)
BASE = {n: LAND for n in NAMES}
BIR = [(33.18, 22.0), (34.07, 22.0), (33.97, 21.78), (33.50, 21.60)]
HAL = [(36.88, 22.0), (36.55, 22.6), (35.65, 23.13), (34.90, 23.0), (34.30, 22.55), (34.07, 22.0)]
CITY = {"El Cairo": (31.24, 30.04), "Jartum": (32.53, 15.50), "Asuán": (32.90, 24.09), "Halaib": (36.65, 22.20)}

class Geo3:
    def __init__(self):
        cache = "geo/geo3.pkl"
        if os.path.exists(cache): self.data = pickle.load(open(cache, "rb")); return
        from shapely.geometry import shape, box
        gj = json.load(open("geo/countries.geojson")); clip = box(18, 3, 48, 36); self.data = {}
        for f in gj["features"]:
            n = f["properties"]["name"]
            if n not in NAMES: continue
            g = shape(f["geometry"]).buffer(0).intersection(clip); lv = []
            for tol in LEVELS:
                gg = g.simplify(tol, preserve_topology=True); rings = []
                geoms = gg.geoms if hasattr(gg, "geoms") else [gg]
                for p in geoms:
                    for q in (p.geoms if hasattr(p, "geoms") else [p]):
                        if q.is_empty or q.geom_type != "Polygon": continue
                        a = np.array(q.exterior.coords)
                        rings.append(np.stack([np.radians(a[:, 0]), np.log(np.tan(math.pi / 4 + np.radians(a[:, 1]) / 2))], 1))
                lv.append(rings)
            self.data[n] = lv
        pickle.dump(self.data, open(cache, "wb"))

def sx(cam, lon, lat): return scr(cam, lon, lat)

def draw_map3(c, geo, cam, t=0.0, fills=None, dim=1.0, grid=True, hl=None):
    cx, cy = merc(cam[0], cam[1]); Z = cam[2]; lvl = 0
    for i, tol in enumerate(LEVELS):
        if tol * 0.01745 * Z <= 1.6: lvl = i
    if grid:
        rgba(c, (0.6, 0.75, 0.9), 0.05 * dim); c.set_line_width(1)
        step = 1 if Z > 20000 else 2
        for lon in range(10, 60, step):
            x = W / 2 + (math.radians(lon) - cx) * Z
            if -5 < x < W + 5: c.move_to(x, 0); c.line_to(x, H)
        for lat in range(0, 45, step):
            y = H / 2 - (merc(0, lat)[1] - cy) * Z
            if -5 < y < H + 5: c.move_to(0, y); c.line_to(W, y)
        c.stroke()
    off = np.array([cx, cy]); mul = np.array([Z, -Z]); ctr = np.array([W / 2, H / 2])
    for n in NAMES:
        col = (fills or {}).get(n, BASE[n])
        for ring in geo.data[n][lvl]:
            pts = (ring - off) * mul + ctr
            if pts[:, 0].max() < -80 or pts[:, 0].min() > W + 80 or pts[:, 1].max() < -80 or pts[:, 1].min() > H + 80: continue
            c.move_to(*pts[0])
            for p in pts[1:]: c.line_to(p[0], p[1])
            c.close_path(); rgba(c, col, dim); c.fill_preserve()
            ed = (0.55, 0.65, 0.75) if n not in ("Egypt", "Sudan") else (0.8, 0.85, 0.9)
            rgba(c, ed, (0.5 if n in ("Egypt", "Sudan") else 0.35) * dim); c.set_line_width(1.6); c.stroke()

def poly(c, cam, pts, col, fa=0.5, sa=1.0, lw=4, dash=None, t=0.0):
    P = [scr(cam, *p) for p in pts]
    c.move_to(*P[0])
    for q in P[1:]: c.line_to(*q)
    c.close_path()
    if fa > 0: rgba(c, col, fa); c.fill_preserve()
    if sa > 0:
        rgba(c, col, sa); c.set_line_width(lw)
        if dash: c.set_dash(dash, -t * 40)
        c.stroke(); c.set_dash([])
    else: c.new_path()

def hline(c, cam, lat, prog, col, lw=5, dash=None, t=0.0, lon0=18, lon1=48):
    x0, y = scr(cam, lon0, lat); x1, _ = scr(cam, lon1, lat)
    rgba(c, col, 1.0); c.set_line_width(lw)
    if dash: c.set_dash(dash, -t * 50)
    c.move_to(x0, y); c.line_to(x0 + (x1 - x0) * prog, y); c.stroke(); c.set_dash([])
    return x0 + (x1 - x0) * prog, y

def mlab(c, cam, lon, lat, text, size, col=WHITE, al=1.0, w=800, dx=0, dy=0, anc="cc"):
    x, y = scr(cam, lon, lat); T(c, text, x + dx, y + dy, size, w, col, al, 1.0, anc)

def mix(a, b, u): return tuple(lerp(a[i], b[i], clamp(u)) for i in range(3))

# ---- iconos nuevos ----
def icon_flag(c, x, y, s, col, al=1.0, t=0.0, pole=True):
    rgba(c, (0.85, 0.87, 0.9), al); c.set_line_width(5 * s); c.move_to(x, y + 70 * s); c.line_to(x, y - 70 * s); c.stroke()
    n = 14; top = []; bot = []
    for i in range(n + 1):
        u = i / n; w = math.sin(t * 5 - u * 4) * 5 * s * u
        top.append((x + u * 130 * s, y - 70 * s + w)); bot.append((x + u * 130 * s, y - 2 * s + w))
    rgba(c, col, al); c.move_to(*top[0])
    for p in top[1:]: c.line_to(*p)
    for p in reversed(bot): c.line_to(*p)
    c.close_path(); c.fill()

def icon_crown(c, x, y, s, col, al=1.0):
    rgba(c, col, al)
    pts = [(-40, 22), (-46, -22), (-22, -2), (0, -34), (22, -2), (46, -22), (40, 22)]
    c.move_to(x + pts[0][0] * s, y + pts[0][1] * s)
    for px, py in pts[1:]: c.line_to(x + px * s, y + py * s)
    c.close_path(); c.fill()

def icon_derrick(c, x, y, s, col, al=1.0):
    rgba(c, col, al); c.set_line_width(5 * s)
    c.move_to(x - 36 * s, y + 50 * s); c.line_to(x, y - 50 * s); c.line_to(x + 36 * s, y + 50 * s); c.stroke()
    c.move_to(x - 22 * s, y + 10 * s); c.line_to(x + 22 * s, y + 10 * s); c.stroke()
    c.move_to(x - 28 * s, y + 30 * s); c.line_to(x + 28 * s, y + 30 * s); c.stroke()
    c.rectangle(x - 46 * s, y + 52 * s, 92 * s, 10 * s); c.fill()

def icon_person(c, x, y, s, col, al=1.0):
    rgba(c, col, al); c.new_sub_path(); c.arc(x, y - 22 * s, 11 * s, 0, 2 * math.pi); c.fill()
    rrect(c, x - 13 * s, y - 8 * s, 26 * s, 38 * s, 10 * s); c.fill()

def icon_x(c, x, y, s, col, al=1.0):
    rgba(c, col, al); c.set_line_width(12 * s); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(x - 30 * s, y - 30 * s); c.line_to(x + 30 * s, y + 30 * s); c.move_to(x + 30 * s, y - 30 * s); c.line_to(x - 30 * s, y + 30 * s); c.stroke()

def star(c, x, y, r, col, al=1.0):
    rgba(c, col, al)
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5; rr = r if i % 2 == 0 else r * 0.45
        (c.move_to if i == 0 else c.line_to)(x + rr * math.cos(a), y + rr * math.sin(a))
    c.close_path(); c.fill()
