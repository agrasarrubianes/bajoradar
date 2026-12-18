import json, numpy as np, soundfile as sf, subprocess
from scipy.signal import butter, lfilter
import os; os.environ.setdefault("BR_W","1080"); os.environ.setdefault("BR_H","1920")
from scenes_s4 import sfx_for
SR = 44100
tl = json.load(open("timeline_s4.json")); TOTAL = tl["total"]; N = int((TOTAL + 1) * SR)
rng = np.random.default_rng(11)

def lp(x, f, o=2): b, a = butter(o, f / (SR / 2), "low"); return lfilter(b, a, x)
def hp(x, f, o=2): b, a = butter(o, f / (SR / 2), "high"); return lfilter(b, a, x)
def bp(x, f0, f1): b, a = butter(2, [f0 / (SR / 2), f1 / (SR / 2)], "band"); return lfilter(b, a, x)
def tt(d): return np.arange(int(d * SR)) / SR

def hit(d=0.9, f0=120, f1=34, amp=1.0):
    t = tt(d); ph = 2 * np.pi * np.cumsum(f1 + (f0 - f1) * np.exp(-t * 9)) / SR
    return amp * (np.sin(ph) * np.exp(-t * 4.5) + 0.5 * lp(rng.standard_normal(len(t)), 400) * np.exp(-t * 14))
def slam(): return hit(0.45, 170, 50, 0.8) + 0.25 * hp(rng.standard_normal(int(0.05 * SR)), 2000).repeat(1)[:0].sum() if False else hit(0.45, 170, 50, 0.8)
def stamp():
    t = tt(0.35); return 0.9 * np.sin(2 * np.pi * 85 * t) * np.exp(-t * 16) + 0.35 * hp(rng.standard_normal(len(t)), 1800) * np.exp(-t * 60)
def whoosh(d=0.7):
    t = tt(d); n = rng.standard_normal(len(t)); env = np.sin(np.pi * np.clip(t / d, 0, 1)) ** 2
    return 0.5 * env * bp(n, 400, 3500)
def riser(d=1.3):
    t = tt(d); n = lp(rng.standard_normal(len(t)), 2500); env = (t / d) ** 2
    return 0.45 * env * n + 0.25 * env * np.sin(2 * np.pi * np.cumsum(180 + 700 * (t / d) ** 2) / SR)
def ding(): t = tt(0.7); return 0.28 * (np.sin(2 * np.pi * 880 * t) + 0.5 * np.sin(2 * np.pi * 1320 * t)) * np.exp(-t * 7)
def ping(): t = tt(0.4); return 0.35 * np.sin(2 * np.pi * 1500 * t) * np.exp(-t * 12)
K = dict(hit=lambda: hit(), slam=slam, stamp=stamp, whoosh=whoosh, riser=riser, ding=ding, ping=ping)

sfx = np.zeros(N)
def add(buf, x, at):
    i = int(at * SR)
    if i < 0 or i >= len(buf): return
    j = min(len(buf), i + len(x)); buf[i:j] += x[:j - i]
add(sfx, hit(), 0.0)
for sc in tl["scenes"]:
    ev = [x["start"] - sc["start"] for x in sc["sents"]]
    sd = [(sc["sents"][j + 1]["start"] if j + 1 < len(sc["sents"]) else sc["end"]) - sc["sents"][j]["start"] for j in range(len(sc["sents"]))]
    for off, kind in sfx_for(sc["id"], ev, sd): add(sfx, K[kind](), sc["start"] + off)
sfx *= 0.55

# colchón: drone grave y tenso
t = np.arange(N) / SR
drone = sum(a * np.sin(2 * np.pi * f * t + p) for f, a, p in [(55, .5, 0), (55.4, .35, 1), (82.4, .22, 2), (110, .16, 3), (130.8, .08, 4)])
drone *= 0.75 + 0.25 * np.sin(2 * np.pi * 0.07 * t)
drone += 0.25 * lp(rng.standard_normal(N), 160, 2) + 0.05 * lp(hp(rng.standard_normal(N), 3000), 7000)
drone *= np.clip(t / 3, 0, 1) * np.clip((TOTAL + 0.5 - t) / 3, 0, 1)
drone *= 0.22
sf.write("audio/sfx_s4.wav", np.stack([sfx, sfx], 1).astype(np.float32), SR)
sf.write("audio/drone_s4.wav", np.stack([drone, drone], 1).astype(np.float32), SR)
fc = ("[0:a]aresample=44100,highpass=f=70,equalizer=f=170:t=q:w=1:g=2.5,equalizer=f=2800:t=q:w=1.5:g=1.2,equalizer=f=6500:t=q:w=1.2:g=-3,lowpass=f=9500,"
      "acompressor=threshold=0.1:ratio=2.2:attack=15:release=200:makeup=2,apad[nv];"
      "[nv]asplit=2[nk][nm];[1:a]volume=0.6[dr];[dr][nk]sidechaincompress=threshold=0.02:ratio=9:attack=30:release=500[dd];"
      "[2:a]volume=0.75[sx];[nm][dd][sx]amix=inputs=3:duration=first:normalize=0:weights='1 1 1',loudnorm=I=-15:TP=-1.5:LRA=9[o]")
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", "audio/narration_s4.wav", "-i", "audio/drone_s4.wav", "-i", "audio/sfx_s4.wav",
                "-filter_complex", fc, "-map", "[o]", "-t", str(TOTAL), "-ar", "44100", "-c:a", "aac", "-b:a", "192k", "audio/mix_s4.m4a"], check=True)
print("audio ok")
