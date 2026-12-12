<p align="center"><img src="site/icons/icon-192.png" width="96" alt="Pop Language logo"></p>

<h1 align="center">Pop Language</h1>

Short, interactive language lessons built around your own pop-culture interests. Each lesson teaches **one small pattern** and takes about ten minutes. Pick a profile (who you are, what language, what you are into) and the examples follow: Soviet vacuum cleaners and the TARDIS for one learner, Marabou chocolate and ABBA for another.

**Try it: https://pop-language.krosn.dev**

There are no accounts, nothing on the page is editable, and progress is saved only in your own browser. The site is plain static files with no build step.

## What it is like to use

<table align="center">
<tr>
<td align="center" valign="top" width="25%"><img src="docs/screenshots/01-profile-and-lessons.png" alt="The profile picker and the profile card on the main page"><br><sub>Pick a profile</sub></td>
<td align="center" valign="top" width="25%"><img src="docs/screenshots/02-learn-card.png" alt="A lesson's first card, with a play button next to each phrase"><br><sub>Learn one pattern</sub></td>
<td align="center" valign="top" width="25%"><img src="docs/screenshots/03-question.png" alt="A fill-in-the-blank question with a voice badge and an interest tag"><br><sub>Answer a question</sub></td>
<td align="center" valign="top" width="25%"><img src="docs/screenshots/04-feedback.png" alt="Feedback after a correct answer, with the sentence, a play button and a short explanation"><br><sub>Get feedback</sub></td>
</tr>
</table>

1. **Choose a profile** from the dropdown at the top. Each profile has its own language, level, interests and lessons, and its own progress.
2. **Open a lesson.** It starts with three or four short cards that teach one pattern, with a ▶ button beside every phrase so you can hear it. Then a table of about ten words and phrases, each with audio.
3. **Practice.** Sixteen or so quick questions: pick the right word, listen and choose what you heard, or type the answer. Each question has a tag for the interest it draws on and a small badge for the voice you will hear. After you answer, the page shows the whole sentence, reads it aloud, translates it and explains the rule in a line or two. Everything you miss comes back at the end until you get it.
4. **See your results.** The score counts first tries, and the lesson is ticked off on the main page. You can turn on **Slow audio** at the top of any lesson.

It works on phones and desktops, in light and dark mode. Nothing is sent anywhere: no sign-in, no tracking. If you clear your browser data, you lose your checkmarks.

## Profiles

A profile is a combination of:

- **Interests** (the pop culture the examples lean on)
- **A language** and optionally a dialect
- **A skill level**
- **Use cases** (talking with family, ordering food, watching movies…)

The dropdown on the main page switches between them. Today there are three: Kevin 🇷🇺, Brian 🇷🇺 and Brian 🇸🇪. Lessons are shared, so two profiles in the same language can use the same lesson.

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
     "collections": [
       { "title": "Starter set", "lessons": ["es/greetings", "es/ordering-tacos"] }
     ]
   }
   ```

   Each entry in `lessons` is `<language>/<lesson-folder>`. `collections` groups lessons on the page under a title. A collection is not necessarily a week: it can be a weekly batch ("Week of Dec 7") or a themed set ("Stress & endings"). Give every collection a clear title.
3. Add your id to `site/content/profiles/index.json`. It shows up in the dropdown.
4. If your language is new, add it to `site/content/languages.json`. Copy an existing entry and set the voices, the `typeHint`, and the Piper model names (see the list of voices at https://github.com/k2-fsa/sherpa-onnx/releases/tag/tts-models, names look like `vits-piper-sv_SE-nst-medium`).
5. Write your lessons and generate their audio (see [CONTRIBUTING.md](CONTRIBUTING.md)), or point at lessons that already exist for your language.
6. Preview locally, then deploy your fork anywhere that serves static files (Vercel, GitHub Pages, Netlify). On Vercel, import the repo and leave everything at its defaults, since `vercel.json` already sets the output folder to `site`.

**A note on privacy:** the interests, level and use cases in a profile are shown on the page and live in the repo, so anyone with access to your site or repo can read them. Only put in what you are happy to share.

## Let an agent do it

If you use Claude Code (or another agent that reads skills), the repo includes [`.claude/skills/pop-language-fork/SKILL.md`](.claude/skills/pop-language-fork/SKILL.md). It walks an agent through forking this repo, creating a profile from your details, hosting the site, and scheduling an agent to add new lessons every week.

## Contributing

How the repo is laid out, how to write a lesson, how to generate audio, and what makes a good example are all in [CONTRIBUTING.md](CONTRIBUTING.md). Run `python3 scripts/validate.py` before you commit.

## License

The code and lesson text are released under the [MIT License](LICENSE).

## Credits and notes

- Voices: [Piper](https://github.com/rhasspy/piper) (Irina, Denis, Dmitri and Ruslan for Russian; Lisa and Nst for Swedish). The voice models have their own licenses, so check them before reusing the generated audio elsewhere.
- Fonts: PT Sans and PT Serif from Google Fonts.
- Brand, product and show names in the lessons belong to their owners and are used only to make the examples relevant.
