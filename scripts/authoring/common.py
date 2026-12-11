"""Tiny helpers for writing lessons in Python and dumping them to lesson.json.
Russian text: put an apostrophe right after the stressed vowel (замо'к). Never use apostrophes in English text.
Markup: {{слово}} word, {{слово|p}} word + play button, [[слово]] play button only."""
import json, os
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "site", "content", "lessons")

def pick(tag, s, a, opts, en, why, base=None):
    d = dict(k="pick", tag=tag, s=s, a=a, opts=opts, en=en, why=why)
    if base: d["base"] = base
    # sentence-choice questions show English in `s`; the audio should be the Swedish/Russian answer
    if base and base.startswith("Pick the correct"): d["say"] = a
    return d
def listen(tag, q, say, a, opts, en, why):
    return dict(k="listen", tag=tag, q=q, say=say, a=a, opts=opts, en=en, why=why)
def typ(tag, s, a, en, why, base=None):
    d = dict(k="type", tag=tag, s=s, a=a, en=en, why=why)
    if base: d["base"] = base
    return d
def card(h, body): return f"<div class='card'><h2>{h}</h2>\n{body}</div>"

def write(lang, slug, **fields):
    d = f"{ROOT}/{lang}/{slug}"; os.makedirs(d, exist_ok=True)
    L = dict(id=slug, language=lang, **fields)
    p = f"{d}/lesson.json"
    old = json.load(open(p)) if os.path.exists(p) else {}
    for q_new in L["ex"]:      # keep voices assigned earlier by build_audio.py
        pass
    json.dump(L, open(p, "w"), ensure_ascii=False, indent=1); open(p, "a").write("\n")
    print("wrote", lang, slug, len(L["ex"]), "questions")
