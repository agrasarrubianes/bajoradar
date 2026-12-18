import sys, json, subprocess, math
import numpy as np, cv2, cairocffi as cairo
from engine import *
from scenes4 import SCENES

tl = json.load(open("timeline4.json")); TOTAL = tl["total"]; scn = tl["scenes"]
for i, s in enumerate(scn):
    s["t0"] = s["start"]; s["t1"] = scn[i + 1]["start"] if i + 1 < len(scn) else TOTAL
    s["ev"] = [x["start"] - s["start"] for x in s["sents"]]
    s["sd"] = [(s["sents"][j + 1]["start"] if j + 1 < len(s["sents"]) else s["t1"]) - s["sents"][j]["start"] for j in range(len(s["sents"]))]
LEAD = 0.9
from geo4 import Geo4
geo = Geo4(); NOISE, VIG = post_assets()

def frame(fi):
    T_ = fi / FPS
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(surf)
    c.set_source_surface(bg_surface(), 0, 0); c.paint()
    flash = 0.0
    if T_ < LEAD:
        u = T_ / LEAD
        radar(c, W / 2, H / 2 - 20, 300 + 60 * u, T_ + 0.4, eo(u * 2), 0.5, TEAL)
        T(c, "BAJO RADAR", W / 2, H / 2 - 20, 92, 900, WHITE, clamp(u * 2.5) * (1 - clamp((u - 0.75) * 4)))
    else:
        s = next((x for x in scn if x["t0"] <= T_ < x["t1"]), scn[-1])
        t = T_ - s["t0"]
        SCENES[s["id"]](c, t, s["ev"], s["sd"], geo)
        flash = clamp(1 - t / 0.16) * 0.12
    # fundido final y de entrada
    fo = clamp((TOTAL - T_) / 1.3)
    surf.flush()
    arr = np.frombuffer(surf.get_data(), np.uint8).reshape(H, W, 4)
    out = cv2.add(arr, NOISE[fi % 6]); out = cv2.multiply(out, VIG, scale=1 / 255)
    if flash > 0: out = cv2.add(out, (int(255 * flash),) * 4)
    if fo < 1: out = (out * fo).astype(np.uint8)
    return np.ascontiguousarray(out)

def run_chunk(f0, f1, outfile, ass):
    cmd = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr0", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
           "-vf", f"ass={ass},format=yuv420p", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", outfile + ".part.mp4"]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for fi in range(f0, f1):
        p.stdin.write(memoryview(frame(fi)))
        if (fi - f0) % 300 == 0: print("frame", fi, "/", f1, flush=True)
    p.stdin.close(); rc = p.wait()
    if rc != 0: raise SystemExit("ffmpeg fallo")
    import os; os.rename(outfile + ".part.mp4", outfile); print("OK", outfile)

if __name__ == "__main__":
    if sys.argv[1] == "still":
        import os; os.makedirs("stills", exist_ok=True)
        for a in sys.argv[2:]:
            T_ = float(a); fi = int(T_ * FPS); cv2.imwrite(f"stills/t{a}.png", frame(fi)[:, :, :3])
    elif sys.argv[1] == "chunk":
        run_chunk(int(sys.argv[2]), int(sys.argv[3]), sys.argv[4], sys.argv[5])
