import math, json, os, pickle, random
import numpy as np, cv2
import cairocffi as cairo
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = int(os.environ.get('BR_W', 1920)), int(os.environ.get('BR_H', 1080)), 30
FP = "/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf"
BG = (0.043, 0.059, 0.078); RED = (0.93, 0.25, 0.30); WHITE = (0.96, 0.965, 0.975)
GRAY = (0.62, 0.67, 0.72); DIM = (0.115, 0.145, 0.185); TEAL = (0.18, 0.80, 0.72); AMBER = (1.0, 0.74, 0.12)
DARKRED = (0.45, 0.10, 0.14); LAND = (0.105, 0.135, 0.17)

def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def eo(x): x = clamp(x); return 1 - (1 - x) ** 3
def eio(x): x = clamp(x); return 3 * x * x - 2 * x ** 3
def eb(x):
    x = clamp(x); c1 = 1.70158; c3 = c1 + 1
    return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2
def lerp(a, b, x): return a + (b - a) * x

# ---------- texto (sprites con Pillow, composición con cairo) ----------
_SP = {}
def sp(text, size, weight=800, color=(1, 1, 1)):
    key = (text, size, weight, color)
    if key in _SP: return _SP[key]
    f = ImageFont.truetype(FP, size)
    try: f.set_variation_by_axes([weight])
    except Exception: pass
    l, t, r, b = f.getbbox(text); pad = 8
    w, h = r - l + 2 * pad, b - t + 2 * pad
    im = Image.new("L", (w, h), 0); ImageDraw.Draw(im).text((pad - l, pad - t), text, font=f, fill=255)
    a = np.asarray(im, dtype=np.float32) / 255
    buf = np.zeros((h, w, 4), np.uint8)
    buf[..., 0] = a * color[2] * 255; buf[..., 1] = a * color[1] * 255; buf[..., 2] = a * color[0] * 255; buf[..., 3] = a * 255
    data = bytearray(buf.tobytes())
    surf = cairo.ImageSurface.create_for_data(data, cairo.FORMAT_ARGB32, w, h, w * 4)
    _SP[key] = (surf, w, h, data); return _SP[key]

def put(c, s, x, y, al=1.0, sc=1.0, anc="cc", rot=0.0):
    if al <= 0.003: return
    surf, w, h, _ = s
    ax = {"l": 0, "c": -w / 2, "r": -w}[anc[0]]; ay = {"t": 0, "c": -h / 2, "b": -h}[anc[1]]
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(sc, sc)
    c.set_source_surface(surf, ax, ay); c.paint_with_alpha(al); c.restore()

def T(c, text, x, y, size, w=800, col=WHITE, al=1.0, sc=1.0, anc="cc", rot=0.0):
    if int(size) < 4 or al <= 0.003: return
    put(c, sp(text, size, w, col), x, y, al, sc, anc, rot)

def TL(c, lines, x, y, size, w=800, col=WHITE, al=1.0, lh=1.22, anc="cc"):
    for i, ln in enumerate(lines):
        T(c, ln, x, y + i * size * lh, size, w, col, al, 1.0, anc)

def slam(c, text, x, y, size, t, t0, w=900, col=WHITE, anc="cc", big=1.35):
    p = t - t0
    if p < 0: return
    T(c, text, x, y, size, w, col, clamp(p / 0.10), lerp(big, 1.0, eo(p / 0.22)), anc)

def rrect(c, x, y, w, h, r):
    r = min(r, w / 2, h / 2)
    c.new_sub_path(); c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 3 * math.pi / 2); c.close_path()

def rgba(c, col, a=1.0): c.set_source_rgba(col[0], col[1], col[2], a)

def card(c, x, y, w, h, col, al=1.0, fill=DIM, bar=10):
    rgba(c, fill, 0.96 * al); rrect(c, x, y, w, h, 22); c.fill()
    rgba(c, col, al); rrect(c, x, y, w, bar, bar / 2); c.fill()

def stamp(c, label, col, x, y, t, t0, size=40, rot=-0.05, fill=BG):
    p = t - t0
    if p < 0: return
    sc = lerp(1.9, 1.0, eo(p / 0.18)); al = clamp(p / 0.08)
    s = sp(label, size, 800, col); w, h = s[1] + 64, s[2] + 34
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(sc, sc)
    rgba(c, fill, 0.88 * al); rrect(c, -w / 2, -h / 2, w, h, 10); c.fill()
    rgba(c, col, al); c.set_line_width(5); rrect(c, -w / 2, -h / 2, w, h, 10); c.stroke()
    put(c, s, 0, 0, al); c.restore()

def count(t, t0, dur, a, b): return lerp(a, b, eo((t - t0) / dur))

def src(c, text, t, t0, y=842):
    T(c, text, W / 2, y, 24, 500, (0.45, 0.5, 0.56), clamp((t - t0) / 0.5))

# ---------- fondo, radar ----------
_BGS = None
def bg_surface():
    global _BGS
    if _BGS is None:
        s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(s)
        g = cairo.RadialGradient(W / 2, H * 0.45, 80, W / 2, H * 0.5, 1250)
        g.add_color_stop_rgb(0, 0.085, 0.11, 0.145); g.add_color_stop_rgb(1, 0.02, 0.03, 0.04)
        c.set_source(g); c.paint()
        rgba(c, (1, 1, 1), 0.035)
        for gx in range(60, W, 60):
            for gy in range(60, H, 60): c.rectangle(gx, gy, 2, 2)
        c.fill(); _BGS = s
    return _BGS

def radar(c, cx, cy, R, t, al=1.0, speed=0.16, col=TEAL, blips=(), ticks=True):
    ang = (t * speed * 2 * math.pi) % (2 * math.pi)
    c.set_line_width(2)
    for k in (0.25, 0.5, 0.75, 1.0):
        rgba(c, col, 0.22 * al); c.new_sub_path(); c.arc(cx, cy, R * k, 0, 2 * math.pi); c.stroke()
    rgba(c, col, 0.12 * al)
    c.move_to(cx - R, cy); c.line_to(cx + R, cy); c.move_to(cx, cy - R); c.line_to(cx, cy + R); c.stroke()
    for i in range(36):
        a0 = ang - i * 0.035
        rgba(c, col, 0.17 * al * (1 - i / 36) ** 1.6)
        c.move_to(cx, cy); c.arc_negative(cx, cy, R, a0, a0 - 0.04); c.close_path(); c.fill()
    rgba(c, col, 0.9 * al); c.set_line_width(3)
    c.move_to(cx, cy); c.line_to(cx + R * math.cos(ang), cy + R * math.sin(ang)); c.stroke()
    for (bx, by, lab) in blips:
        ba = math.atan2(by - cy, bx - cx) % (2 * math.pi)
        age = ((ang - ba) % (2 * math.pi)) / (2 * math.pi)
        a = (1 - age) ** 2.2
        if a > 0.02:
            rgba(c, RED, 0.9 * a * al); c.new_sub_path(); c.arc(bx, by, 9 + 18 * age, 0, 2 * math.pi); c.fill()
            rgba(c, RED, 0.5 * a * al); c.set_line_width(3); c.new_sub_path(); c.arc(bx, by, 22 + 60 * age, 0, 2 * math.pi); c.stroke()
    return ang

# ---------- mapas ----------
def merc(lon, lat): return math.radians(lon), math.log(math.tan(math.pi / 4 + math.radians(lat) / 2))

class Geo:
    LEVELS = [0.004, 0.02, 0.08, 0.3]
    def __init__(self):
        cache = "geo/geo.pkl"
        if os.path.exists(cache): self.data = pickle.load(open(cache, "rb")); return
        from shapely.geometry import shape, box
        gj = json.load(open("geo/countries.geojson"))
        names = {"China", "North Korea", "South Korea", "Japan", "Russia", "Mongolia", "Taiwan"}
        clip = box(95, 18, 150, 62); self.data = {}
        for f in gj["features"]:
            n = f["properties"]["name"]
            if n not in names: continue
            g = shape(f["geometry"]).buffer(0).intersection(clip)
            lv = []
            for tol in self.LEVELS:
                gg = g.simplify(tol, preserve_topology=True); rings = []
                geoms = gg.geoms if hasattr(gg, "geoms") else [gg]
                for p in geoms:
                    polys = p.geoms if hasattr(p, "geoms") else [p]
                    for q in polys:
                        if q.is_empty or q.geom_type != "Polygon": continue
                        a = np.array(q.exterior.coords)
                        rings.append(np.stack([np.radians(a[:, 0]), np.log(np.tan(math.pi / 4 + np.radians(a[:, 1]) / 2))], 1))
                lv.append(rings)
            self.data[n] = lv
        pickle.dump(self.data, open(cache, "wb"))

def scr(cam, lon, lat):
    x, y = merc(lon, lat); cx, cy = merc(cam[0], cam[1]); Z = cam[2]
    return W / 2 + (x - cx) * Z, H / 2 - (y - cy) * Z

def cam_lerp(a, b, p): return (lerp(a[0], b[0], p), lerp(a[1], b[1], p), math.exp(lerp(math.log(a[2]), math.log(b[2]), p)))

FILL = {"China": LAND, "Russia": LAND, "Mongolia": LAND, "Japan": LAND, "Taiwan": LAND, "South Korea": (0.14, 0.18, 0.23), "North Korea": (0.33, 0.09, 0.12)}

def draw_map(c, geo, cam, t=0.0, nk_glow=1.0, fills=None, grid=True, dim=1.0):
    cx, cy = merc(cam[0], cam[1]); Z = cam[2]
    lvl = 0
    for i, tol in enumerate(Geo.LEVELS):
        if tol * 0.01745 * Z <= 1.4: lvl = i
    if grid:
        rgba(c, (0.6, 0.75, 0.9), 0.05 * dim); c.set_line_width(1)
        for lon in range(90, 160, 2):
            x = W / 2 + (math.radians(lon) - cx) * Z
            if -5 < x < W + 5: c.move_to(x, 0); c.line_to(x, H)
        for lat in range(10, 70, 2):
            y = H / 2 - (merc(0, lat)[1] - cy) * Z
            if -5 < y < H + 5: c.move_to(0, y); c.line_to(W, y)
        c.stroke()
    order = ["Russia", "Mongolia", "China", "Taiwan", "Japan", "South Korea", "North Korea"]
    off = np.array([cx, cy]); mul = np.array([Z, -Z]); ctr = np.array([W / 2, H / 2])
    for n in order:
        col = (fills or {}).get(n, FILL[n])
        for ring in geo.data[n][lvl]:
            pts = (ring - off) * mul + ctr
            if pts[:, 0].max() < -80 or pts[:, 0].min() > W + 80 or pts[:, 1].max() < -80 or pts[:, 1].min() > H + 80: continue
            c.move_to(*pts[0])
            for p in pts[1:]: c.line_to(p[0], p[1])
            c.close_path()
            rgba(c, col, dim); c.fill_preserve()
            if n == "North Korea" and nk_glow > 0:
                pul = 0.5 + 0.5 * math.sin(t * 2.2)
                rgba(c, RED, (0.10 + 0.07 * pul) * nk_glow); c.set_line_width(16); c.stroke_preserve()
                rgba(c, RED, (0.28 + 0.15 * pul) * nk_glow); c.set_line_width(6); c.stroke_preserve()
                rgba(c, (1, 0.55, 0.55), 0.85 * nk_glow); c.set_line_width(2); c.stroke()
            else:
                rgba(c, (0.45, 0.55, 0.65), 0.55 * dim); c.set_line_width(1.5); c.stroke()

def pulse(c, x, y, t, col=RED, al=1.0, r=14):
    rgba(c, col, al); c.new_sub_path(); c.arc(x, y, r, 0, 2 * math.pi); c.fill()
    for k in range(2):
        ph = (t * 0.9 + k * 0.5) % 1.0
        rgba(c, col, 0.6 * (1 - ph) * al); c.set_line_width(3); c.new_sub_path(); c.arc(x, y, r + ph * 70, 0, 2 * math.pi); c.stroke()

# ---------- iconos ----------
def icon_usb(c, x, y, s=1.0, col=WHITE, al=1.0):
    rgba(c, col, al); rrect(c, x - 10 * s, y - 24 * s, 90 * s, 48 * s, 10 * s); c.fill()
    rgba(c, (0.75, 0.78, 0.82), al); c.rectangle(x - 46 * s, y - 16 * s, 40 * s, 32 * s); c.fill()
    rgba(c, BG, al); c.rectangle(x - 38 * s, y - 8 * s, 8 * s, 6 * s); c.rectangle(x - 38 * s, y + 3 * s, 8 * s, 6 * s); c.fill()
    rgba(c, RED, al); c.new_sub_path(); c.arc(x + 62 * s, y, 7 * s, 0, 2 * math.pi); c.fill()

def icon_house(c, x, y, s=1.0, col=WHITE, al=1.0):
    rgba(c, col, al); c.move_to(x - 70 * s, y); c.line_to(x, y - 60 * s); c.line_to(x + 70 * s, y); c.close_path(); c.fill()
    c.rectangle(x - 52 * s, y, 104 * s, 62 * s); c.fill()
    rgba(c, BG, al); c.rectangle(x - 13 * s, y + 20 * s, 26 * s, 42 * s); c.fill()

def icon_laptop(c, x, y, s=1.0, col=WHITE, al=1.0):
    rgba(c, col, al); rrect(c, x - 50 * s, y - 36 * s, 100 * s, 66 * s, 8 * s); c.fill()
    rgba(c, BG, al); rrect(c, x - 43 * s, y - 30 * s, 86 * s, 54 * s, 4 * s); c.fill()
    rgba(c, RED, al); c.move_to(x - 9 * s, y - 16 * s); c.line_to(x - 9 * s, y + 10 * s); c.line_to(x + 14 * s, y - 3 * s); c.close_path(); c.fill()
    rgba(c, col, al); rrect(c, x - 64 * s, y + 32 * s, 128 * s, 9 * s, 4 * s); c.fill()

def icon_bowl(c, x, y, s=1.0, col=WHITE, al=1.0):
    rgba(c, col, al); c.new_sub_path(); c.arc(x, y - 10 * s, 52 * s, 0, math.pi); c.close_path(); c.fill()
    rrect(c, x - 30 * s, y + 38 * s, 60 * s, 8 * s, 4 * s); c.fill()
    rgba(c, col, al * 0.8); c.set_line_width(4 * s)
    for k in (-20, 0, 20):
        c.move_to(x + k * s, y - 22 * s); c.curve_to(x + (k + 8) * s, y - 38 * s, x + (k - 8) * s, y - 48 * s, x + k * s, y - 62 * s)
    c.stroke()

def icon_shirt(c, x, y, s=1.0, col=WHITE, al=1.0):
    rgba(c, col, al)
    pts = [(-30, -48), (-62, -30), (-48, -6), (-30, -14), (-30, 48), (30, 48), (30, -14), (48, -6), (62, -30), (30, -48), (12, -38), (-12, -38)]
    c.move_to(x + pts[0][0] * s, y + pts[0][1] * s)
    for px, py in pts[1:]: c.line_to(x + px * s, y + py * s)
    c.close_path(); c.fill()

def icon_speech(c, x, y, s=1.0, col=WHITE, al=1.0):
    rgba(c, col, al); rrect(c, x - 62 * s, y - 44 * s, 124 * s, 80 * s, 22 * s); c.fill()
    c.move_to(x - 20 * s, y + 30 * s); c.line_to(x - 36 * s, y + 58 * s); c.line_to(x + 4 * s, y + 32 * s); c.close_path(); c.fill()
    rgba(c, BG, al)
    for k in (-26, 0, 26): c.new_sub_path(); c.arc(x + k * s, y - 4 * s, 8 * s, 0, 2 * math.pi); c.fill()

def icon_check(c, x, y, s, col, al=1.0):
    rgba(c, col, al); c.set_line_width(9 * s); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    c.move_to(x - 22 * s, y + 2 * s); c.line_to(x - 6 * s, y + 18 * s); c.line_to(x + 24 * s, y - 16 * s); c.stroke()

def icon_bang(c, x, y, s, col, al=1.0):
    rgba(c, col, al); rrect(c, x - 6 * s, y - 24 * s, 12 * s, 30 * s, 5 * s); c.fill()
    c.new_sub_path(); c.arc(x, y + 18 * s, 7 * s, 0, 2 * math.pi); c.fill()

def icon_quote(c, x, y, s, col, al=1.0):
    for dx in (-12, 12):
        rgba(c, col, al); c.new_sub_path(); c.arc(x + dx * s, y - 4 * s, 9 * s, 0, 2 * math.pi); c.fill()
        c.move_to(x + (dx - 9) * s, y - 4 * s); c.line_to(x + (dx + 7) * s, y + 20 * s); c.line_to(x + (dx + 9) * s, y - 4 * s); c.close_path(); c.fill()

# ---------- postproceso ----------
_NOISE = None; _VIG = None
def post_assets():
    global _NOISE, _VIG
    if _NOISE is None:
        rng = np.random.default_rng(7)
        _NOISE = [rng.integers(0, 13, (H, W, 1), dtype=np.uint8).repeat(4, 2) for _ in range(6)]
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        d = np.sqrt(((xx - W / 2) / (W * 0.62)) ** 2 + ((yy - H / 2) / (H * 0.66)) ** 2)
        v = np.clip(1.08 - 0.55 * d ** 2.2, 0.45, 1.0)
        _VIG = (v * 255).astype(np.uint8)[:, :, None].repeat(4, 2)
    return _NOISE, _VIG
