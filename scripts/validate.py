#!/usr/bin/env python3
"""Check the content before committing: every JSON parses, every profile lesson ref exists,
every lesson has the required fields and every question has the audio it needs.
Usage: python3 scripts/validate.py     (exit code 1 if anything is wrong)"""
import json, os, re, sys
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "site", "content")
bad = []
def load(p):
    try: return json.load(open(p))
    except Exception as e: bad.append(f"{p}: {e}"); return None
langs = load(f"{ROOT}/languages.json") or {}
ids = load(f"{ROOT}/profiles/index.json") or []
refs_used = set()
for pid in ids:
    p = load(f"{ROOT}/profiles/{pid}.json")
    if not p: continue
    for k in ("id","name","flag","language","dialect","level","useCases","interests","collections"):
        if k not in p: bad.append(f"profile {pid}: missing {k}")
    if p.get("language") not in langs: bad.append(f"profile {pid}: language {p.get('language')} not in languages.json")
    for w in p.get("collections", []):
        for r in w["lessons"]:
            refs_used.add(r)
            if not os.path.exists(f"{ROOT}/lessons/{r}/lesson.json"): bad.append(f"profile {pid}: lesson {r} not found")
for lang in os.listdir(f"{ROOT}/lessons") if os.path.isdir(f"{ROOT}/lessons") else []:
    for slug in os.listdir(f"{ROOT}/lessons/{lang}"):
        d = f"{ROOT}/lessons/{lang}/{slug}"; L = load(f"{d}/lesson.json")
        if not L: continue
        for k in ("id","language","title","pattern","blurb","tags","learn","wordsTitle","wordsSub","wordCols","words","ex"):
            if k not in L: bad.append(f"{lang}/{slug}: missing {k}")
        if L.get("id") != slug or L.get("language") != lang: bad.append(f"{lang}/{slug}: id/language do not match the folder")
        if f"{lang}/{slug}" not in refs_used: print(f"note: {lang}/{slug} is not used by any profile")
        amap = load(f"{d}/audio.json") or {}
        cfg = langs.get(lang, {}); dv = cfg.get("defaultVoice")
        st = (lambda s: s.replace("'", "́")) if cfg.get("stress") else (lambda s: s)
        need = []
        for c in L.get("learn", []): need += [(dv, t) for t in re.findall(r"\{\{(.+?)\|p\}\}", c) + re.findall(r"\[\[(.+?)\]\]", c)]
        for row in L.get("words", []): need += [(dv, row[0]), (dv, row[1])]
        for i, q in enumerate(L.get("ex", [])):
            if q.get("k") not in ("pick","type","listen"): bad.append(f"{lang}/{slug} q{i+1}: bad kind")
            if q.get("k") in ("pick","listen") and q.get("a") not in q.get("opts", []): bad.append(f"{lang}/{slug} q{i+1}: answer not in opts")
            for k in ("tag","en","why","a"):
                if k not in q: bad.append(f"{lang}/{slug} q{i+1}: missing {k}")
            if "'" in re.sub(r"\{\{.*?\}\}", "", q.get("en","")): bad.append(f"{lang}/{slug} q{i+1}: apostrophe in English text")
            sent = q.get("say") or q.get("s","").replace("___", q.get("a",""))
            need.append((q.get("voice"), sent))
        import unicodedata
        for v, t in need:
            key = f"{v}|{unicodedata.normalize('NFC', st(t))}"
            if v is None: bad.append(f"{lang}/{slug}: a question has no voice yet (run scripts/build_audio.py)"); break
            f = amap.get(key)
            if not f or not os.path.exists(f"{ROOT}/{f}"): bad.append(f"{lang}/{slug}: missing audio for {key[:60]}")
print("OK" if not bad else "\n".join(bad[:40]) + f"\n{len(bad)} problem(s)")
sys.exit(1 if bad else 0)
