#!/usr/bin/env python3
"""Generate lesson audio with Piper voices. Safe to re-run: existing clips are kept.

Usage (from the repo root):
  python scripts/build_audio.py                  # every lesson
  python scripts/build_audio.py ru/past-tense    # just one (lang/slug)
  python scripts/build_audio.py --prune          # also delete clips no lesson uses any more

Needs: a Python venv with `piper-tts` and `numpy`, plus ffmpeg on PATH.
Voice models are downloaded from the sherpa-onnx GitHub releases into $POP_MODELS (default /tmp/pop-models).
For each lesson it fills in a missing `voice` on every exercise (rotating the language's questionVoices),
then writes content/lessons/<lang>/<slug>/audio.json.
Clips live in ONE shared store per language and voice: content/audio/<lang>/<voice>/<hash>.mp3, where the hash is
of (language, voice, normalized text). A phrase that appears in several lessons or profiles is recorded once and
reused, and a clip that already exists is never synthesized again.
Learn cards and the word table always use the language's defaultVoice."""
import json, os, re, sys, glob, hashlib, unicodedata, subprocess, tarfile, urllib.request, wave, warnings, zlib
warnings.filterwarnings("ignore")
import numpy as np
from piper import PiperVoice

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "site", "content")
MODELS = os.environ.get("POP_MODELS", "/tmp/pop-models"); os.makedirs(MODELS, exist_ok=True)
LANGS = json.load(open(f"{ROOT}/languages.json"))
_loaded = {}

def voice(lang, v):
    key = (lang, v)
    if key not in _loaded:
        name = LANGS[lang]["piper"][v]; d = f"{MODELS}/vits-piper-{name}"
        if not os.path.isdir(d):
            tgz = f"{MODELS}/{name}.tar.bz2"
            urllib.request.urlretrieve(f"https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/vits-piper-{name}.tar.bz2", tgz)
            tarfile.open(tgz).extractall(MODELS)
        _loaded[key] = PiperVoice.load(f"{d}/{name}.onnx")
    return _loaded[key]

def build(ref):
    lang, slug = ref.split("/"); cfg = LANGS[lang]
    st = (lambda s: unicodedata.normalize("NFC", s.replace("'", "́"))) if cfg["stress"] else (lambda s: unicodedata.normalize("NFC", s))
    d = f"{ROOT}/lessons/{lang}/{slug}"; lp = f"{d}/lesson.json"; L = json.load(open(lp))
    dv, qv = cfg["defaultVoice"], cfg["questionVoices"]
    need = []
    texts = []
    for c in L["learn"]:
        texts += re.findall(r"\{\{(.+?)\|p\}\}", c) + re.findall(r"\[\[(.+?)\]\]", c)
    for b, p, _ in L["words"]: texts += [b, p]
    need += [(dv, st(t)) for t in texts]
    off = zlib.crc32(slug.encode())
    for i, q in enumerate(L["ex"]):
        q.setdefault("voice", qv[(i + off) % len(qv)])
        sent = q["say"] if q.get("say") else q["s"].replace("___", q["a"])
        need.append((q["voice"], st(sent)))
    json.dump(L, open(lp, "w"), ensure_ascii=False, indent=1); open(lp, "a").write("\n")
    ap = f"{d}/audio.json"; amap = {}; made = 0
    for v, t in dict.fromkeys(need):
        key = f"{v}|{t}"; path = f"audio/{lang}/{v}/{hashlib.md5(f'{lang}|{key}'.encode()).hexdigest()[:12]}.mp3"
        out = f"{ROOT}/{path}"
        if os.path.exists(out): amap[key] = path; continue
        os.makedirs(os.path.dirname(out), exist_ok=True)
        pv = voice(lang, v); sr = pv.config.sample_rate
        x = np.concatenate([c.audio_int16_array for c in pv.synthesize(t)])
        pad = np.zeros(int(sr * 0.12), dtype=np.int16); x = np.concatenate([pad, x, pad])
        w = f"{ROOT}/_tmp.wav"
        with wave.open(w, "wb") as f: f.setnchannels(1); f.setsampwidth(2); f.setframerate(sr); f.writeframes(x.tobytes())
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", w, "-codec:a", "libmp3lame", "-b:a", "48k", out], check=True)
        os.remove(w); amap[key] = path; made += 1
    json.dump(amap, open(ap, "w"), ensure_ascii=False, indent=1); open(ap, "a").write("\n")
    print(f"{ref}: {len(amap)} clips ({made} new)")

def prune():
    """Delete clips in the shared store that no lesson's audio.json points to."""
    used = set()
    for ap in glob.glob(f"{ROOT}/lessons/*/*/audio.json"): used |= set(json.load(open(ap)).values())
    gone = 0
    for f in glob.glob(f"{ROOT}/audio/*/*/*.mp3"):
        if os.path.relpath(f, ROOT).replace(os.sep, "/") not in used: os.remove(f); gone += 1
    print(f"pruned {gone} unused clips")

if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    refs = args or sorted(f"{l}/{s}" for l in LANGS if os.path.isdir(f"{ROOT}/lessons/{l}") for s in os.listdir(f"{ROOT}/lessons/{l}") if os.path.exists(f"{ROOT}/lessons/{l}/{s}/lesson.json"))
    for r in refs: build(r)
    if "--prune" in sys.argv: prune()
