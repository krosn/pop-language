# Pop Language

Short, interactive language lessons built around your own pop-culture interests. Each lesson teaches **one small pattern**, with audio, word tables, and about 16 practice questions (choose, listen, type). Questions you miss come back at the end.

**Try it: https://pop-language.krosn.dev**

There are no accounts and nothing on the page is editable. Progress is saved in your own browser, separately for each profile. The site is plain static files, so there is no build step to serve it.

## Profiles

A profile is a combination of:

- **Interests** (the pop culture the examples lean on)
- **A language** and optionally a dialect
- **A skill level**
- **Use cases** (talking with family, ordering food, watching movies…)

The dropdown on the main page switches between them. Today there are three: Kevin 🇷🇺, Brian 🇷🇺 and Brian 🇸🇪.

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
  authoring/                  Python helpers used to write lessons (optional)
  legacy/                     the original scripts from before this repo existed
vercel.json                   serves site/ as a static site
```

Lessons live under `content/lessons/<language>/` and are **shared**: two profiles in the same language can point at the same lesson folder, so you only write (and record) a lesson once.

## Run it locally

```
python3 -m http.server -d site 8000
```

Then open http://localhost:8000. (Opening `index.html` directly will not work because the browser blocks loading the JSON files.)

## Add your own profile (in a fork)

1. Fork this repo.
2. Create `site/content/profiles/<your-id>.json`, for example `alex-es.json`:

   ```json
   {
     "id": "alex-es",
     "name": "Alex",
     "flag": "🇪🇸",
     "language": "es",
     "dialect": "Mexican Spanish",
     "level": "Beginner. About one year of Duolingo.",
     "useCases": ["Talking with family", "Ordering food", "Watching movies"],
     "interests": ["Studio Ghibli", "Zelda", "Taylor Swift"],
     "intro": "One short sentence shown on the profile card.",
     "weeks": [
       { "label": "Starter set", "lessons": ["es/greetings", "es/ordering-tacos"] }
     ]
   }
   ```

   Each entry in `lessons` is `<language>/<lesson-folder>`. `weeks` is just a way to group lessons on the page.
3. Add your id to `site/content/profiles/index.json`. It shows up in the dropdown.
4. If your language is new, add it to `site/content/languages.json`. Copy an existing entry and set the voices, the `typeHint`, and the Piper model names (see the list of voices at https://github.com/k2-fsa/sherpa-onnx/releases/tag/tts-models, names look like `vits-piper-sv_SE-nst-medium`).
5. Write your lessons (below), or point at lessons that already exist for your language.
6. Preview locally, then deploy your fork anywhere that serves static files (Vercel, GitHub Pages, Netlify). On Vercel, import the repo and leave everything at its defaults, since `vercel.json` already sets the output folder to `site`.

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

Every question also needs `tag` (the interest label with an emoji), `en` (translation), and `why` (the explanation shown after answering).

The scripts in `scripts/authoring/` show a handy way to write lessons in Python and dump them to JSON, but writing the JSON directly works fine.

## Make the examples specific

Good lessons feel like they were written for the person, not for the topic. When you author for a profile, do not keep repeating the literal interest word. Name specific, culturally fitting things instead:

- **Brands and products**, not "a vacuum cleaner": the Soviet Raketa, Electrolux, Dyson.
- **Models and titles**, not "an electric car" or "a song": Tesla Model 3, Polestar 2, Volvo EX30, "Papaoutai", "Lyubimka".
- **Characters, places and foods** from the culture of the language: the Rocinante, the TARDIS, Drottningholm, kvass, semla, Ahlgrens bilar.
- Spread them across the lesson, so each question hits a different corner of the profile's interests, and reuse a few across lessons so they become familiar.
- Use the tag on each question (the emoji label) to name the specific interest it draws on.
- Check names, genders and stress marks. A fake or misspelled brand is worse than a generic word.

Kevin's lessons 1 and 2 (`prepositional-where`, `u-menya-est`) and the Brian lessons are good models to copy.

## Let an agent do it

If you use Claude Code (or another agent that reads skills), the repo includes `.claude/skills/pop-language-fork/SKILL.md`. It walks an agent through forking this repo, creating a profile from your details, hosting the site, and scheduling an agent to add new lessons every week. Run `python3 scripts/validate.py` any time to check that profiles, lessons and audio all line up.

## Generate the audio

Audio comes from the free [Piper](https://github.com/rhasspy/piper) text-to-speech voices. You need Python, `ffmpeg`, and:

```
python3 -m venv .venv && .venv/bin/pip install piper-tts numpy
.venv/bin/python scripts/build_audio.py                 # every lesson
.venv/bin/python scripts/build_audio.py sv/en-ett       # one lesson
```

The script downloads the voice models it needs (from the sherpa-onnx GitHub releases) into `/tmp/pop-models`, assigns a voice to each question that has none, and writes each lesson's `audio.json`, and saves the mp3s in the shared store `site/content/audio/<lang>/<voice>/`. A clip is named by a hash of its language, voice and sentence, so a phrase used in several lessons or profiles is recorded once and reused, and a clip that already exists is never made again. Run with `--prune` to delete clips no lesson uses any more. Commit the generated files.

## Credits and notes

- Voices: Piper (Irina, Denis, Dmitri and Ruslan for Russian; Lisa and Nst for Swedish).
- Fonts: PT Sans and PT Serif from Google Fonts.
