import sys, json, subprocess, os
os.environ.setdefault("BR_W", "1080"); os.environ.setdefault("BR_H", "1920")
import numpy as np, cv2, cairocffi as cairo
from engine import *
from geo4 import Geo4
from scenes_s4 import SCENES
tl = json.load(open("timeline_s4.json")); TOTAL = tl["total"]; scn = tl["scenes"]
for i, s in enumerate(scn):
    s["t0"] = s["start"]; s["t1"] = scn[i + 1]["start"] if i + 1 < len(scn) else TOTAL
    s["ev"] = [x["start"] - s["start"] for x in s["sents"]]
    s["sd"] = [(s["sents"][j + 1]["start"] if j + 1 < len(s["sents"]) else s["t1"]) - s["sents"][j]["start"] for j in range(len(s["sents"]))]
geo = Geo4(); NOISE, VIG = post_assets()
def frame(fi):
    T_ = fi / FPS
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(surf)
    c.set_source_surface(bg_surface(), 0, 0); c.paint()
    s = next((x for x in scn if x["t0"] <= T_ < x["t1"]), scn[-1]); t = T_ - s["t0"]
    SCENES[s["id"]](c, t, s["ev"], s["sd"], geo)
    surf.flush(); arr = np.frombuffer(surf.get_data(), np.uint8).reshape(H, W, 4)
    out = cv2.add(arr, NOISE[fi % 6]); out = cv2.multiply(out, VIG, scale=1 / 255)
    fo_ = clamp((TOTAL - T_) / 0.5)
    if fo_ < 1: out = (out * fo_).astype(np.uint8)
    return np.ascontiguousarray(out)
if __name__ == "__main__":
    if sys.argv[1] == "still":
        os.makedirs("stills", exist_ok=True)
        for a in sys.argv[2:]: cv2.imwrite(f"stills/t{a}.png", frame(int(float(a) * FPS))[:, :, :3])
    else:
        f0, f1, out, ass = int(sys.argv[2]), int(sys.argv[3]), sys.argv[4], sys.argv[5]
        cmd = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr0", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-vf", f"ass={ass},format=yuv420p",
               "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", out]
        p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
        for fi in range(f0, f1): p.stdin.write(memoryview(frame(fi)))
        p.stdin.close(); print("rc", p.wait())
