import json, re, textwrap
FPS = 30
tl = json.load(open("timeline3.json"))

def ts_ass(t):
    t = max(0, t); h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f"{h}:{m:02d}:{s:05.2f}"
def ts_srt(t):
    ms = int(round(t * 1000)); h, ms = divmod(ms, 3600000); m, ms = divmod(ms, 60000); s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"

def chunks(sentence, maxchars=64):
    words = sentence.split(); out, cur = [], []
    for w in words:
        cur.append(w); txt = " ".join(cur)
        if len(txt) >= maxchars or (len(txt) >= 34 and re.search(r"[,.:;?!]$", w)):
            out.append(txt); cur = []
    if cur: out.append(" ".join(cur))
    if len(out) > 1 and len(out[-1].split()) <= 2: out[-2] += " " + out[-1]; out.pop()
    return out

def two_lines(txt, maxline=40):
    if len(txt) <= maxline: return txt
    words = txt.split(); best, bi = 10**9, 1
    for i in range(1, len(words)):
        a, b = " ".join(words[:i]), " ".join(words[i:])
        sc = abs(len(a) - len(b)) + (60 if max(len(a), len(b)) > maxline + 6 else 0)
        if sc < best: best, bi = sc, i
    return " ".join(words[:bi]) + "\\N" + " ".join(words[bi:])

CUES = []
for sc in tl["scenes"]:
    for s in sc["sents"]:
        parts = chunks(s["text"]); tot = sum(len(p) for p in parts); t = s["start"]
        for p in parts:
            d = (s["end"] - s["start"]) * len(p) / tot
            CUES.append((t, t + d - 0.03, p)); t += d

HEADER = """[Script Info]
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Default,Liberation Sans,54,&H00FFFFFF,&H00FFFFFF,&H8C000000,&H00000000,1,0,0,0,100,100,0,0,3,12,0,2,120,120,48,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""

def write_ass(path, f0=0):
    off = f0 / FPS
    ev = [f"Dialogue: 0,{ts_ass(a - off)},{ts_ass(b - off)},Default,,0,0,0,,{two_lines(p)}" for a, b, p in CUES if b > off]
    open(path, "w").write(HEADER + "\n".join(ev) + "\n")

def write_srt(path):
    out = []
    for i, (a, b, p) in enumerate(CUES, 1):
        out.append(f"{i}\n{ts_srt(a)} --> {ts_srt(b)}\n{two_lines(p).replace(chr(92) + 'N', chr(10))}\n")
    open(path, "w").write("\n".join(out))
