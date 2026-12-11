#!/usr/bin/env python3
"""One-off migration (already run): split the original single-page lessons app into
content/lessons/<lang>/<slug>/{lesson.json,audio.json,audio/*.mp3}.
Kept for provenance only. Inputs: the old app folder (data/lessons.json, data/audio.json, audio/)
and the old lesson-1 page (prepositional-where.html)."""
import json, os, re, shutil, subprocess, sys, unicodedata
OLD = sys.argv[1]            # old app folder
OLD1 = sys.argv[2]           # old lesson 1 html
OLD1_AUDIO = sys.argv[3]     # old lesson 1 audio folder
OUT = sys.argv[4]            # site/content/lessons/ru
SLUGS = {1:"prepositional-where",2:"u-menya-est",3:"accusative-u",4:"plural-y-i",5:"khochu-lyublyu-mogu",
         6:"possessives",7:"past-tense",8:"adjectives",9:"question-words",10:"ne-negation"}
st = lambda s: unicodedata.normalize("NFC", s.replace("'", "́"))

def need(L):
    """(voice,text) pairs a lesson needs; mirrors scripts/build_audio.py"""
    out = []
    texts = []
    for c in L["learn"]:
        texts += re.findall(r"\{\{(.+?)\|p\}\}", c) + re.findall(r"\[\[(.+?)\]\]", c)
    for b, p, _ in L["words"]: texts += [b, p]
    out += [("irina", st(t)) for t in texts]
    for q in L["ex"]:
        sent = q["say"] if q["k"] == "listen" else q["s"].replace("___", q["a"])
        out.append((q.get("voice", "irina"), st(sent)))
    return out

def write(L, amap_old, folder_old):
    d = f"{OUT}/{L['id']}"; os.makedirs(f"{d}/audio", exist_ok=True)
    amap = {}
    for v, t in need(L):
        k = f"{v}|{t}"
        src = amap_old.get(k)
        if src and os.path.exists(f"{folder_old}/{src}"):
            fn = os.path.basename(src); shutil.copy(f"{folder_old}/{src}", f"{d}/audio/{fn}"); amap[k] = f"audio/{fn}"
    json.dump(L, open(f"{d}/lesson.json", "w"), ensure_ascii=False, indent=1)
    json.dump(amap, open(f"{d}/audio.json", "w"), ensure_ascii=False, indent=1)

# lessons 2..10
data = json.load(open(f"{OLD}/data/lessons.json"))["lessons"]
amap_old = json.load(open(f"{OLD}/data/audio.json"))
for L in data:
    if L.get("external"): continue
    L = dict(L); n = L.pop("id"); L.pop("week", None); L.pop("doneDefault", None)
    L = dict(id=SLUGS[n], language="ru", **L); write(L, amap_old, OLD)

# lesson 1 (older single-file page, converted to the same format)
src = open(OLD1).read()
js = src[src.index("const st ="):src.index("/* ============================ engine")]
open("/tmp/l1.js", "w").write(js + "\nprocess.stdout.write(JSON.stringify(LESSON));")
L1 = json.loads(subprocess.check_output(["node", "/tmp/l1.js"]))
def conv(h):
    h = re.sub(r'<span class="ru">(.*?)</span>', r'{{\1}}', h)
    h = re.sub(r'<button class="play" data-say="(.*?)" aria-label="Listen"></button>', r'[[\1]]', h)
    return h.replace("&quot;", '"')
ex = []
for q in L1["ex"]:
    q = dict(q); q["why"] = conv(q["why"]); q["voice"] = "irina"
    if q["k"] == "prep": q["k"] = "pick"
    ex.append(q)
words = L1["words"]
lesson1 = dict(id=SLUGS[1], language="ru", title=L1["meta"]["title"], pattern="Prepositional case: в/на + -е",
  blurb="Say where things are: в за́мке, на рабо́те, в Москве́.", tags=["Castlevania","Paramore","King of the Hill","Metroid"],
  hintLabel="Dictionary form", learn=[conv(c) for c in L1["learn"]], wordsTitle=L1["wordsTitle"], wordsSub=L1["wordsSub"],
  wordCols=["Word","In / at"], words=words, ex=ex)
m = re.search(r"const AUDIO = /\*A\*/(\{.*?\})/\*B\*/", src, re.S)
a1 = {("irina|" + k): v for k, v in json.loads(m.group(1)).items()}
write(lesson1, a1, OLD1_AUDIO)
print("done")
