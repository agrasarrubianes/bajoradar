import json, numpy as np, soundfile as sf, os, sys
from kokoro_onnx import Kokoro
from script4 import SCENES

k = Kokoro("models/kokoro-fp32.onnx", "models/voices-v1.0.bin")
voice = sys.argv[1] if len(sys.argv) > 1 else "em_santa"
speed = float(sys.argv[2]) if len(sys.argv) > 2 else 0.97
SR = 24000
LEAD = 0.9          # silencio inicial antes de la voz (sting)
os.makedirs("audio", exist_ok=True)
full, t, tl = [np.zeros(int(LEAD * SR), np.float32)], LEAD, []
for sc in SCENES:
    start, sents = t, []
    for i, s in enumerate(sc["sents"]):
        import re
        rng = np.random.default_rng(abs(hash(s)) % 9999)
        parts = [p for p in re.split(r"(?<=[,:;])\s+", s) if p]; xs = []
        for j, p in enumerate(parts):
            y, sr = k.create(p, voice=voice, speed=float(rng.uniform(speed - 0.03, speed + 0.05)), lang="es"); y = y.astype(np.float32)
            n = int(0.012 * SR); y[:n] *= np.linspace(0, 1, n); y[-n:] *= np.linspace(1, 0, n); xs.append(y)
            if j < len(parts) - 1: xs.append(np.zeros(int(rng.uniform(0.10, 0.20) * SR), np.float32))
        x = np.concatenate(xs)
        dur = len(x) / SR
        last = i == len(sc["sents"]) - 1
        pause = 0.75 if last else (0.65 if s.rstrip().endswith("?") else 0.38)
        full += [x.astype(np.float32), np.zeros(int(pause * SR), np.float32)]
        sents.append(dict(text=s, start=t, end=t + dur)); t += dur + pause
        print(sc["id"], i, round(dur, 1), flush=True)
    tl.append(dict(id=sc["id"], start=start, end=t, sents=sents))
tail = 1.6
full.append(np.zeros(int(tail * SR), np.float32)); t += tail
sf.write("audio/narration4.wav", np.concatenate(full), SR)
json.dump(dict(total=t, scenes=tl), open("timeline4.json", "w"), ensure_ascii=False, indent=1)
print("TOTAL", round(t, 1))
