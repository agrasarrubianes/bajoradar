import json, numpy as np, soundfile as sf, os, sys
from kokoro_onnx import Kokoro
from script3 import SCENES

k = Kokoro("models/kokoro-v1.0.int8.onnx", "models/voices-v1.0.bin")
voice = sys.argv[1] if len(sys.argv) > 1 else "em_alex"
speed = float(sys.argv[2]) if len(sys.argv) > 2 else 0.97
SR = 24000
LEAD = 0.9          # silencio inicial antes de la voz (sting)
os.makedirs("audio", exist_ok=True)
full, t, tl = [np.zeros(int(LEAD * SR), np.float32)], LEAD, []
for sc in SCENES:
    start, sents = t, []
    for i, s in enumerate(sc["sents"]):
        x, sr = k.create(s, voice=voice, speed=speed, lang="es")
        dur = len(x) / SR
        last = i == len(sc["sents"]) - 1
        pause = 0.75 if last else (0.65 if s.rstrip().endswith("?") else 0.38)
        full += [x.astype(np.float32), np.zeros(int(pause * SR), np.float32)]
        sents.append(dict(text=s, start=t, end=t + dur)); t += dur + pause
        print(sc["id"], i, round(dur, 1), flush=True)
    tl.append(dict(id=sc["id"], start=start, end=t, sents=sents))
tail = 1.6
full.append(np.zeros(int(tail * SR), np.float32)); t += tail
sf.write("audio/narration3.wav", np.concatenate(full), SR)
json.dump(dict(total=t, scenes=tl), open("timeline3.json", "w"), ensure_ascii=False, indent=1)
print("TOTAL", round(t, 1))
