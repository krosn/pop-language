#!/usr/bin/env python3
"""Generate audio for every lesson in data/lessons.json. Safe to re-run: existing clips are kept.
Needs: python venv with `piper-tts` and `numpy`, plus ffmpeg. Models come from GitHub releases (huggingface is blocked).
Usage: python build_audio.py   (run from this folder; models cached in $RU_MODELS or /tmp/ru-models)"""
import json, os, re, hashlib, unicodedata, subprocess, tarfile, urllib.request, wave, warnings
warnings.filterwarnings("ignore")
import numpy as np
from piper import PiperVoice
HERE = os.path.dirname(os.path.abspath(__file__))
MODELS = os.environ.get("RU_MODELS", "/tmp/ru-models"); os.makedirs(MODELS, exist_ok=True)
VOICES = ["denis", "dmitri", "ruslan", "irina"]   # rotation used for questions; learn cards always use irina
st = lambda s: unicodedata.normalize("NFC", s.replace("'", "́"))

def model(v):
    d = f"{MODELS}/vits-piper-ru_RU-{v}-medium"
    if not os.path.isdir(d):
        url = f"https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/vits-piper-ru_RU-{v}-medium.tar.bz2"
        tgz = f"{MODELS}/{v}.tar.bz2"; urllib.request.urlretrieve(url, tgz)
        tarfile.open(tgz).extractall(MODELS)
    return f"{d}/ru_RU-{v}-medium.onnx"

data = json.load(open(f"{HERE}/data/lessons.json"))
need = {}   # (voice, text) -> True
for L in data["lessons"]:
    if L.get("external"): continue
    texts = []
    for card in L["learn"]:
        texts += re.findall(r"\{\{(.+?)\|p\}\}", card) + re.findall(r"\[\[(.+?)\]\]", card)
    for b, p, _ in L["words"]: texts += [b, p]
    for t in texts: need[("irina", st(t))] = True
    for i, q in enumerate(L["ex"]):
        q.setdefault("voice", VOICES[(i + L["id"]) % 4])
        sent = q["say"] if q["k"] == "listen" else q["s"].replace("___", q["a"])
        need[(q["voice"], st(sent))] = True
json.dump(data, open(f"{HERE}/data/lessons.json", "w"), ensure_ascii=False, indent=1)

amap_path = f"{HERE}/data/audio.json"
amap = json.load(open(amap_path)) if os.path.exists(amap_path) else {}
os.makedirs(f"{HERE}/audio", exist_ok=True)
loaded = {}
for (v, t) in need:
    key = f"{v}|{t}"; name = hashlib.md5(key.encode()).hexdigest()[:12]; path = f"audio/{name}.mp3"
    if os.path.exists(f"{HERE}/{path}") and amap.get(key) == path: continue
    if v not in loaded: loaded[v] = PiperVoice.load(model(v))
    pv = loaded[v]; sr = pv.config.sample_rate
    x = np.concatenate([c.audio_int16_array for c in pv.synthesize(t)])
    pad = np.zeros(int(sr * 0.12), dtype=np.int16); x = np.concatenate([pad, x, pad])
    w = f"{HERE}/_tmp.wav"
    with wave.open(w, "wb") as f: f.setnchannels(1); f.setsampwidth(2); f.setframerate(sr); f.writeframes(x.tobytes())
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", w, "-codec:a", "libmp3lame", "-b:a", "48k", f"{HERE}/{path}"], check=True)
    os.remove(w); amap[key] = path
keep = {f"{v}|{t}" for v, t in need}
amap = {k: p for k, p in amap.items() if k in keep or True}   # keep old keys: earlier lessons stay playable
json.dump(amap, open(amap_path, "w"), ensure_ascii=False, indent=0)
print("clips:", len(amap))
