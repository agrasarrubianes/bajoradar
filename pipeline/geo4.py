import math, os, pickle, json
import numpy as np
from engine import *

NAMES = ["Spain", "France", "Portugal", "Andorra"]
LEVELS = [0.004, 0.02, 0.08, 0.3]
ESP = (0.98, 0.74, 0.12); FRA = (0.30, 0.55, 0.96)
ISL = (-1.788, 43.340)   # isla de los Faisanes (aprox.)
def mix(a, b, u): return tuple(lerp(a[i], b[i], clamp(u)) for i in range(3))

class Geo4:
    def __init__(self):
        cache = "geo/geo4.pkl"
        if os.path.exists(cache): self.data = pickle.load(open(cache, "rb")); return
        from shapely.geometry import shape, box
        gj = json.load(open("geo/countries.geojson")); clip = box(-12, 34, 10, 52); self.data = {}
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

def draw_map4(c, geo, cam, t=0.0, fills=None, dim=1.0, grid=True):
    cx, cy = merc(cam[0], cam[1]); Z = cam[2]; lvl = 0
    for i, tol in enumerate(LEVELS):
        if tol * 0.01745 * Z <= 1.6: lvl = i
    if grid:
        rgba(c, (0.6, 0.75, 0.9), 0.05 * dim); c.set_line_width(1)
        step = 0.1 if Z > 40000 else (0.5 if Z > 12000 else 2)
        v = -12.0
        while v < 10:
            x = W / 2 + (math.radians(v) - cx) * Z
            if -5 < x < W + 5: c.move_to(x, 0); c.line_to(x, H)
            v += step
        v = 34.0
        while v < 52:
            y = H / 2 - (merc(0, v)[1] - cy) * Z
            if -5 < y < H + 5: c.move_to(0, y); c.line_to(W, y)
            v += step
        c.stroke()
    off = np.array([cx, cy]); mul = np.array([Z, -Z]); ctr = np.array([W / 2, H / 2])
    for n in NAMES:
        col = (fills or {}).get(n, LAND)
        for ring in geo.data[n][lvl]:
            pts = (ring - off) * mul + ctr
            if pts[:, 0].max() < -80 or pts[:, 0].min() > W + 80 or pts[:, 1].max() < -80 or pts[:, 1].min() > H + 80: continue
            c.move_to(*pts[0])
            for p in pts[1:]: c.line_to(p[0], p[1])
            c.close_path(); rgba(c, col, dim); c.fill_preserve()
            rgba(c, (0.7, 0.78, 0.86), 0.45 * dim); c.set_line_width(1.8); c.stroke()
