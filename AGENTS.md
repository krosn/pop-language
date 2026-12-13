# Agent guide for pop-language

Read [CONTRIBUTING.md](CONTRIBUTING.md) first. It covers the repo layout, the lesson format, the audio build and the "Make the examples specific" standard. For forking, hosting and weekly schedules, see [.claude/skills/pop-language-fork/SKILL.md](.claude/skills/pop-language-fork/SKILL.md).

Key rules:

1. **One profile's interests only.** A lesson written for one profile uses only that profile's own `interests` (plus similar things). Never borrow from another profile's list (for example, no Scooby-Doo in Kevin's lessons, because it is Brian's interest). A lesson shared by several profiles must fit all of them.
2. **Be specific.** Name real brands, models, titles, characters, songs and foods that fit the profile, not bare topic words. Check names, genders and stress marks.
3. **One small pattern per lesson.** 3 or 4 short learn cards, 8 to 10 word rows, 14 to 16 questions. Keep stress marks (an apostrophe after the stressed vowel for Russian). Never use an apostrophe in English text.
4. **Interleave scenarios in the quiz.** When a pattern has several scenarios (-ы vs -и, regular vs exception), never group same-scenario questions together. Mix the order so answers cannot be guessed from the previous one.
5. **Name every collection.** Profiles group lessons in `collections` (`{ "title": "...", "lessons": [...] }`). A collection is a weekly batch ("Week of Dec 21") or a themed set ("Stress, endings and this"), not always a week.
6. **Generate audio and validate.** Run `scripts/build_audio.py` for new lessons, then `python3 scripts/validate.py` (must print OK) before every commit. Commit the generated mp3s and `audio.json` files.
7. **Do not touch other profiles** unless asked. Push to `main`; Vercel deploys automatically.
