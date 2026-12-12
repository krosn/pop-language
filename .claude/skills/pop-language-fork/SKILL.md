---
name: pop-language-fork
description: Fork pop-language for a person, create their profile (interests, language, level, use cases), host it, and schedule an agent to add new lessons every week. Use when asked to set up their own pop-language site or its weekly lessons.
---

# Set up your own pop-language and keep it growing

This walks an agent through four jobs: fork the repo, create a profile from a person's details, host the site, and schedule weekly lesson generation. Read `README.md` first, then `CONTRIBUTING.md` for the repo layout, the lesson format, the audio build and the "Make the examples specific" standard. Reuse them rather than inventing your own.

## 0. Ask the person (only what you need)

Collect, in one short message if possible:

- **Who and where:** their name, and a 2-letter-ish language code plus dialect (for example `ru` Moscow standard, `sv` Standard Swedish, `es` Mexican Spanish).
- **Level:** where they are now (for example "Duolingo section 2, cases feel overwhelming").
- **Use cases:** talking with family, ordering food, watching shows, travel, and so on.
- **Interests:** shows, games, music, brands, hobbies. Specific names, not categories. Before they answer, tell them plainly: the interests, level and use cases go on the profile card and into the repo, so anyone with access to the site or repo can read them. Ask them to be mindful and leave out anything sensitive (health, family details, location, finances, anything they would not want public).
- **Pace and time zone** for the schedule (default: five lessons a week).
- **Hosting:** Vercel, GitHub Pages or Netlify, and which account.

Do not copy what they say anywhere outside their own fork.

## 1. Fork and clone

```
gh repo fork krosn/pop-language --clone --default-branch-only
cd pop-language
```

If the session cannot fork (no GitHub access), tell the person to connect GitHub or fork in the browser, and continue once the fork exists. Work on `main` of their fork, or on a branch if they want a pull request.

## 2. Create the profile

1. Copy `site/content/profiles/kevin-ru.json` to `site/content/profiles/<person>-<lang>.json` and fill in every field (`id`, `name`, `flag`, `language`, `dialect`, `level`, `useCases`, `interests`, `intro`, `collections`). Start with an empty `"collections": []`, or the first lessons once they exist.
2. Add the id to `site/content/profiles/index.json`.
3. If the language is new, add it to `site/content/languages.json`: `name`, `tts` (BCP-47), `defaultVoice`, `voices` (id to display name), `questionVoices`, `typeHint`, `stress` (true only if you use apostrophe stress marks like Russian), and `piper` (voice id to Piper model name). Find Piper voices at https://github.com/k2-fsa/sherpa-onnx/releases/tag/tts-models (names like `vits-piper-es_MX-claude-high`). Pick at least two voices if the language has them.
4. Optional: delete the other people's profiles and lessons from the fork, or keep them as examples. Leave `scripts/` alone.

## 3. Write the first lessons

Write five lessons for the new profile, following the "Write a lesson" and "Make the examples specific" sections of `CONTRIBUTING.md`:

- One tiny pattern per lesson, matched to their level, using their interests. Real brands, models, songs, characters and foods from that culture, accurate names, and correct gender and spelling. Branch into similar bands, shows and games.
- 3 or 4 learn cards, 8 to 10 word rows, 14 to 16 questions (pick, listen, type). Each question has `tag`, `en` and `why`. Missed questions return automatically, so no extra work.
- Save each as `site/content/lessons/<lang>/<slug>/lesson.json`. You can write JSON directly, or use the helpers in `scripts/authoring/common.py` (see `brian_ru.py` and `brian_sv.py` for full examples).
- Never use an apostrophe in English text, because the apostrophe is the stress marker. Check that every `a` is in `opts` for pick and listen questions.
- Add the lesson refs (`<lang>/<slug>`) to a collection in the profile's `collections`, as `{ "title": "<collection title>", "lessons": [...] }`. A collection is a titled group, not necessarily a week: weekly runs use a title like "Week of <date>", and a themed request gets its own title (for example "Stress & endings"). Always name the collection.

## 4. Generate audio and check

```
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt     # ffmpeg must be on PATH
.venv/bin/python scripts/build_audio.py <lang>/<slug> ...           # or no args for everything
python3 scripts/validate.py                                         # must print OK
python3 -m http.server -d site 8000                                 # open http://localhost:8000
```

The audio script downloads voice models from GitHub releases, assigns a voice to each question, writes each lesson's `audio.json`, and saves clips in the shared store `site/content/audio/<lang>/<voice>/` (a phrase used twice is made once). It skips clips that already exist. If the network blocks the download, ask the person for an allowed route. Do not substitute browser text-to-speech, because it is unreliable.

Play at least one lesson to the results screen in a browser (or a headless browser script) before pushing. Fix anything that looks wrong, such as a missing play button or a question that cannot be answered.

## 5. Host it

The site is plain static files in `site/`, so any static host works.

- **Vercel:** import the fork. `vercel.json` already sets the output folder to `site`, so keep the defaults. Connect the Vercel GitHub app to the fork so pushes redeploy. Custom domain: add it in Project, Settings, Domains and create the DNS record Vercel shows. For Cloudflare DNS use DNS only (grey cloud).
- **GitHub Pages:** publish the `site/` folder (for example with a Pages workflow that uploads `site`).
- **Netlify:** set the publish directory to `site`, with no build command.

Ask before spending money or changing DNS. Put the live URL near the top of the fork's README.

## 6. Schedule weekly lessons

Create a recurring scheduled task with whatever scheduling tool the environment has (for example a Claude Code scheduled task or routine, cron, or a CI schedule), weekly at a time the person chose, in their time zone. Each run needs a fresh, self-contained prompt, since it will not remember this conversation. Use this prompt, filling in the placeholders:

> Add FIVE new one-pattern lessons to the pop-language fork `<owner>/pop-language` for the profile `<profile-id>`. First read `README.md`, `CONTRIBUTING.md` and `.claude/skills/pop-language-fork/SKILL.md` in the repo and follow them. Read `site/content/profiles/<profile-id>.json` for the person's interests, language, level and use cases, and list the existing lessons so you do not repeat a pattern. Pick five small new patterns (use only this profile's own interests, never another profile's), each one step beyond the last in difficulty, using specific, culturally fitting names (brands, models, songs, characters, foods) from their interests and similar things. Write each as `site/content/lessons/<lang>/<slug>/lesson.json`, add them to a new `collections` entry whose `title` is "Week of <date>" (weekly run) or the theme the person asked for, run `scripts/build_audio.py` for the new lessons (it reuses clips already in `site/content/audio/` and only makes new ones), run `scripts/validate.py` (must print OK), play one lesson in a browser if you can, then commit and push to `main`. Report the five lesson titles and the commit link. If something fails, fix it or say clearly what failed. Do not touch other profiles.

Requirements for the scheduled run: it needs write access to the fork (push), Python with `piper-tts`, `numpy` and `ffmpeg`, and network access to github.com (for voice models and the push). Tell the person if any of that is missing, and which setting to change. Keep the run small: five lessons, no refactors.

After creating the schedule, tell the person when the first run happens. Do a dry run if they want to see one early.

## 7. Report back

Give the person: the live URL, the profile id, the list of lessons written, the schedule (day, time, time zone) and anything they must still do (DNS record, hosting approval, token). Keep it short.

## Rules of thumb

- Specific beats generic, always. See `CONTRIBUTING.md` for the standard.
- Keep each lesson to one pattern and about 10 minutes.
- Never commit secrets, tokens or `.env` files. Do not commit `.venv/`.
- Do not edit another person's profile in a shared repo without being asked.
