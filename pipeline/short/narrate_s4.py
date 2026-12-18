import json, numpy as np, soundfile as sf, os
from kokoro_onnx import Kokoro
from script_s4 import SCENES
k = Kokoro("models/kokoro-fp32.onnx", "models/voices-v1.0.bin")
SR = 24000; LEAD = 0.1
os.makedirs("audio", exist_ok=True)
full, t, tl = [np.zeros(int(LEAD * SR), np.float32)], LEAD, []
for sc in SCENES:
    start, sents = t, []
    for i, s in enumerate(sc["sents"]):
        import re
        rng = np.random.default_rng(abs(hash(s)) % 9999)
        parts = [p for p in re.split(r"(?<=[,:;])\s+", s) if p]; xs = []
        for j, p in enumerate(parts):
            y, sr = k.create(p, voice="em_santa", speed=float(rng.uniform(0.98, 1.06)), lang="es"); y = y.astype(np.float32)
            n = int(0.012 * SR); y[:n] *= np.linspace(0, 1, n); y[-n:] *= np.linspace(1, 0, n)
            xs.append(y)
            if j < len(parts) - 1: xs.append(np.zeros(int(rng.uniform(0.10, 0.20) * SR), np.float32))
        x = np.concatenate(xs); dur = len(x) / SR
        pause = 0.35 if i == len(sc["sents"]) - 1 else 0.25
        full += [x.astype(np.float32), np.zeros(int(pause * SR), np.float32)]
        sents.append(dict(text=s, start=t, end=t + dur)); t += dur + pause; print(sc["id"], i, round(dur, 1), flush=True)
    tl.append(dict(id=sc["id"], start=start, end=t, sents=sents))
full.append(np.zeros(int(0.6 * SR), np.float32)); t += 0.6
sf.write("audio/narration_s4.wav", np.concatenate(full), SR)
json.dump(dict(total=t, scenes=tl), open("timeline_s4.json", "w"), ensure_ascii=False, indent=1); print("TOTAL", round(t, 1))
