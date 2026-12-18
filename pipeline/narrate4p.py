import json, numpy as np, soundfile as sf, os, sys
from scipy.signal import resample_poly
from piper_run import Piper
sys.path.insert(0, ".")
modname = sys.argv[1] if len(sys.argv) > 1 else "script4"
tag = sys.argv[2] if len(sys.argv) > 2 else "4"
SCENES = __import__(modname).SCENES
p = Piper("vits-piper-es_ES-davefx-medium", "es_ES-davefx-medium", "es")
SR = 24000; LEAD = float(sys.argv[3]) if len(sys.argv) > 3 else 0.9; TAIL = float(sys.argv[4]) if len(sys.argv) > 4 else 1.6
os.makedirs("audio", exist_ok=True)
full, t, tl = [np.zeros(int(LEAD * SR), np.float32)], LEAD, []
for sc in SCENES:
    start, sents = t, []
    for i, s in enumerate(sc["sents"]):
        rng = np.random.default_rng(abs(hash(s)) % 9999)
        y = p.say(s, 0, ns=0.667, nw=0.8, ls=float(rng.uniform(0.98, 1.06)))
        y = resample_poly(y, SR, p.sr).astype(np.float32)
        n = int(0.012 * SR); y[:n] *= np.linspace(0, 1, n); y[-n:] *= np.linspace(1, 0, n)
        dur = len(y) / SR; last = i == len(sc["sents"]) - 1
        pause = (0.75 if last else (0.65 if s.rstrip().endswith("?") else 0.38)) if tag == "4" else (0.35 if last else 0.25)
        full += [y, np.zeros(int(pause * SR), np.float32)]
        sents.append(dict(text=s, start=t, end=t + dur)); t += dur + pause; print(sc["id"], i, round(dur, 1), flush=True)
    tl.append(dict(id=sc["id"], start=start, end=t, sents=sents))
full.append(np.zeros(int(TAIL * SR), np.float32)); t += TAIL
out = "audio/narration4.wav" if tag == "4" else "audio/narration_s4.wav"
sf.write(out, np.concatenate(full), SR)
json.dump(dict(total=t, scenes=tl), open("timeline4.json" if tag == "4" else "timeline_s4.json", "w"), ensure_ascii=False, indent=1)
print("TOTAL", round(t, 1))
