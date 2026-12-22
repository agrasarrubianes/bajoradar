import json, re
tl = json.load(open("timeline_s4.json"))
def ts(t): t = max(0, t); return f"{int(t//3600)}:{int(t%3600//60):02d}:{t%60:05.2f}"
def chunks(s, mx=26):
    out, cur = [], []
    for w in s.split():
        if cur and len(" ".join(cur + [w])) > 28: out.append(" ".join(cur)); cur = []
        cur.append(w)
        if len(" ".join(cur)) >= mx or (len(" ".join(cur)) >= 14 and re.search(r"[,.:;?!]$", w)): out.append(" ".join(cur)); cur = []
    if cur: out.append(" ".join(cur))
    if len(out) > 1 and len(out[-1].split()) <= 1: out[-2] += " " + out[-1]; out.pop()
    return out
H = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Default,Liberation Sans,76,&H00FFFFFF,&H00FFFFFF,&H8C000000,&H00000000,1,0,0,0,100,100,0,0,3,14,0,2,60,60,470,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
ev = []
for sc in tl["scenes"]:
    for s in sc["sents"]:
        parts = chunks(s["text"]); tot = sum(len(p) for p in parts); t = s["start"]
        for p in parts:
            d = (s["end"] - s["start"]) * len(p) / tot; ev.append(f"Dialogue: 0,{ts(t)},{ts(t+d-0.03)},Default,,0,0,0,,{p}"); t += d
open("sub_s4.ass", "w").write(H + "\n".join(ev) + "\n")
