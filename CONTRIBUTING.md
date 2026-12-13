# Contributing

Everything you need to work on the content or the code of pop-language: how the repo is laid out, how to write a lesson, how to generate its audio, and the standard for good examples. For setting up a profile in your own fork, see the [README](README.md). An agent can do much of this for you with the [fork skill](.claude/skills/pop-language-fork/SKILL.md).

Before you commit, run:

```
python3 scripts/validate.py     # must print OK
```

## How the repo is laid out

```
site/                         everything that gets deployed (serve this folder)
  index.html, css/, js/       the app
  content/
    languages.json            per-language settings: voices, typing hint, TTS models
    profiles/
      index.json              list of profile ids (this drives the dropdown)
      <id>.json               one file per profile, points at lessons
    lessons/<lang>/<slug>/    one folder per lesson, shared by any profile
      lesson.json             the lesson text and questions
      audio.json              maps "voice|sentence" to a clip in the shared audio store
    audio/<lang>/<voice>/     the shared audio store: one mp3 per language, voice and sentence
scripts/
  build_audio.py              generates the mp3s with Piper voices
  validate.py                 checks profiles, lessons and audio before you commit
  authoring/                  Python helpers used to write lessons (optional)
  legacy/                     the original scripts from before this repo existed
vercel.json                   serves site/ as a static site
docs/screenshots/             images used by the README
.claude/skills/               an agent skill for forking and scheduling (see the README)
CONTRIBUTING.md, LICENSE, README.md
```

Lessons live under `content/lessons/<language>/` and are **shared**: two profiles in the same language can point at the same lesson folder, so you only write (and record) a lesson once.

## Write a lesson

A lesson is one `lesson.json` in `site/content/lessons/<language>/<slug>/`. Copy an existing lesson to start. Use the profile's information (interests, use cases, level) to make fun or interesting phrases, and do not be afraid to branch out into related topics, such as similar bands or shows. Use specifics whenever you can: if someone likes trucks, a Ford F-150 is better than just "truck" for American English, and the equivalent popular model is better in any other culture. See "Make the examples specific" below for more.

The fields:

| Field | What it is |
| --- | --- |
| `id`, `language` | the folder name, and the language code |
| `title`, `pattern`, `blurb`, `tags` | what shows on the landing page |
| `learn` | 3 or 4 short HTML cards that teach the pattern |
| `wordsTitle`, `wordsSub`, `wordCols`, `words` | a table of 8 to 10 rows: `[word, phrase, English]` |
| `ex` | the practice questions (see below) |

Text markup inside cards and explanations: `{{word}}` shows a target-language word, `{{word|p}}` adds a play button, `[[word]]` is a play button only.

Russian uses an apostrophe right **after** the stressed vowel (`замо'к`), which becomes an accent mark on screen. Never use an apostrophe in English text, because it would be read as a stress mark.

Question kinds in `ex`:

- `pick` choose from `opts`. Use `___` in `s` for the blank, `a` is the answer, `base` is the small hint line.
- `type` type the answer (stress marks, and ё/е are forgiving for Russian).
- `listen` plays `say`, and the learner picks from `opts` what they heard (`q` is the prompt).

Lessons are grouped on a profile page by **collection**: add the lesson ref to an entry in the profile's `collections` (`{ "title": "...", "lessons": [...] }`). A collection is not always a week. A weekly run names it "Week of <date>", and a themed request gets a themed title such as "Stress, endings and this". Always give the collection a title.

**Mix up the question order.** If a lesson teaches several scenarios (for example a case that ends in -ы in one situation and -и in another, or a regular ending plus exceptions), do not group questions with the same scenario back to back. Interleave them so the learner cannot guess from the last answer and has to tell the situations apart. Aim for no two neighbouring questions with the same scenario, and never more than two in a row.

Every question also needs `tag` (the interest label with an emoji), `en` (translation), and `why` (the explanation shown after answering).

The scripts in `scripts/authoring/` show a handy way to write lessons in Python and dump them to JSON, but writing the JSON directly works fine.

## Make the examples specific

**Use only the interests of the profile you are writing for.** A lesson for one profile must not borrow interests from another profile (for example, no Scooby-Doo in Kevin's lessons because Brian likes it). Read the profile's own `interests` list and branch out to *similar* things, never to another profile's list. A lesson shared by several profiles must fit every one of them, or it should be written separately.

Good lessons feel like they were written for the person, not for the topic. When you author for a profile, do not keep repeating the literal interest word. Name specific, culturally fitting things instead:

- **Brands and products**, not "a vacuum cleaner": the Soviet Raketa, Electrolux, Dyson.
- **Models and titles**, not "an electric car" or "a song": Tesla Model 3, Polestar 2, Volvo EX30, "Papaoutai", "Lyubimka".
- **Characters, places and foods** from the culture of the language: the Rocinante, the TARDIS, Drottningholm, kvass, semla, Ahlgrens bilar.
- Spread them across the lesson, so each question hits a different corner of the profile's interests, and reuse a few across lessons so they become familiar.
- Use the tag on each question (the emoji label) to name the specific interest it draws on.
- Check names, genders and stress marks. A fake or misspelled brand is worse than a generic word.

Kevin's lessons 1 and 2 (`prepositional-where`, `u-menya-est`) and the Brian lessons are good models to copy.

## Generate the audio

Audio comes from the free [Piper](https://github.com/rhasspy/piper) text-to-speech voices. You need Python, `ffmpeg`, and:

```
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
.venv/bin/python scripts/build_audio.py                 # every lesson
.venv/bin/python scripts/build_audio.py sv/en-ett       # one lesson
```

The script downloads the voice models it needs (from the sherpa-onnx GitHub releases) into `/tmp/pop-models`, assigns a voice to each question that has none, writes each lesson's `audio.json`, and saves the mp3s in the shared store `site/content/audio/<lang>/<voice>/`. A clip is named by a hash of its language, voice and sentence, so a phrase used in several lessons or profiles is recorded once and reused, and a clip that already exists is never made again. Run with `--prune` to delete clips no lesson uses any more. Commit the generated files.
