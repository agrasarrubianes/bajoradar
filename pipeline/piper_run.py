import json, re, numpy as np, onnxruntime as ort, soundfile as sf, espeakng_loader
from phonemizer.backend.espeak.wrapper import EspeakWrapper
from phonemizer.backend import EspeakBackend
EspeakWrapper.set_data_path(espeakng_loader.get_data_path()); EspeakWrapper.set_library(espeakng_loader.get_library_path())
class Piper:
    def __init__(self, d, name, lang):
        self.j = json.load(open(f"{d}/{name}.onnx.json")); self.sess = ort.InferenceSession(f"{d}/{name}.onnx", providers=["CPUExecutionProvider"])
        self.m = self.j["phoneme_id_map"]; self.sr = self.j["audio"]["sample_rate"]; self.be = EspeakBackend(lang, preserve_punctuation=True, with_stress=True)
        self.multi = self.j.get("num_speakers", 1) > 1
    def say(self, text, sid=0, ns=0.667, nw=0.8, ls=1.0):
        ph = self.be.phonemize([text], strip=True)[0]
        ids = [self.m["^"][0], 0]
        for p in ph:
            if p in self.m: ids += self.m[p] + [0]
        ids += self.m["$"]
        feeds = {"input": np.array([ids], np.int64), "input_lengths": np.array([len(ids)], np.int64), "scales": np.array([ns, ls, nw], np.float32)}
        if self.multi: feeds["sid"] = np.array([sid], np.int64)
        return self.sess.run(None, feeds)[0].squeeze().astype(np.float32)
if __name__ == "__main__":
    TXT = ["Esta isla mide menos de una hectárea, y cambia de país dos veces al año.",
           "En diciembre de 2026 es francesa. El uno de febrero de 2027 pasará a ser española.",
           "Nadie vive en ella, y nadie puede visitarla. ¿Por qué existe?"]
    for name, d, mdl, lang, sid in [("piper_claude_MX", "vits-piper-es_MX-claude-high", "es_MX-claude-high", "es-419", 0),
                                    ("piper_davefx_ES", "vits-piper-es_ES-davefx-medium", "es_ES-davefx-medium", "es", 0),
                                    ("piper_sharvard_ES", "vits-piper-es_ES-sharvard-medium", "es_ES-sharvard-medium", "es", 0)]:
        try:
            p = Piper(d, mdl, lang); out = []
            for s in TXT: out += [p.say(s, sid), np.zeros(int(0.35 * p.sr), np.float32)]
            y = np.concatenate(out); sf.write(f"{name}.wav", y, p.sr); print(name, p.sr, round(len(y) / p.sr, 1), "s")
        except Exception as e: print(name, "ERR", e)
