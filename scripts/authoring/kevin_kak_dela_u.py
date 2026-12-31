#!/usr/bin/env python3
"""Kevin's Как дела' у...? lesson. Run: python3 scripts/authoring/kevin_kak_dela_u.py, then scripts/build_audio.py."""
from common import *

H = "Pick the right ending"
write("ru", "kak-dela-u",
 title="Как дела' у...?",
 pattern="Как дела' у + person (the person takes the -а / -ы / -и ending)",
 blurb="Ask how your dad, mom or a friend is doing. Why it is not just как дела' ваш оте'ц.",
 tags=["King of the Hill", "Castlevania", "Fallout", "Family", "Basics"], hintLabel="Ending after у",
 learn=[
 card("Дела' means things", """<p>{{Как дела'?|p}} is not <i>how do you do</i> with a verb. {{дела'}} is a noun: <b>things</b> or <b>affairs</b>. So it is really <i>How are things?</i></p>
<p>To say whose things, Russian does not put the person next to it. It uses {{у}} (at, with) and the person goes after it.</p>
<p class='big'>{{Как дела' у ва'шего отца'?|p}}</p>
<p class='muted'>How are things with your father? Not {{как дела' ваш оте'ц}}: that would be <i>how things your father</i>, with nothing joining the two.</p>"""),
 card("The person changes after у", """<p>You already know this from {{у меня' есть}}: {{я}} became {{меня'}} after {{у}}. Every person changes after {{у}}, and the endings are the ones you met in {{брат па'пы}}.</p>
<table><tr><th>Person</th><th></th><th>After у</th></tr>
<tr><td>{{Хэнк}}</td><td class='arrow'>→</td><td>{{у Хэ'нк}}<span class='end'>а</span> [[у Хэ'нка]]</td></tr>
<tr><td>{{ма'ма}}</td><td class='arrow'>→</td><td>{{у ма'м}}<span class='end'>ы</span> [[у ма'мы]]</td></tr>
<tr><td>{{ба'бушка}}</td><td class='arrow'>→</td><td>{{у ба'бушк}}<span class='end'>и</span> [[у ба'бушки]]</td></tr>
<tr><td>{{оте'ц}}</td><td class='arrow'>→</td><td>{{у отц}}<span class='end'>а'</span> [[у отца']]</td></tr>
<tr><td>{{Пе'гги}}</td><td class='arrow'>→</td><td>{{у Пе'гги}} <span class='muted'>(no change)</span> [[у Пе'гги]]</td></tr></table>
<div class='note'>Words like {{ваш}} change too: {{ваш}} becomes {{ва'шего}}, {{твой}} becomes {{твоего'}}. The г sounds like <i>v</i>: <i>va-she-vo</i>.</div>"""),
 card("Pronouns and answers", """<ul class='tight'><li>{{Как у тебя' дела'?|p}} <span class='muted'>How are you doing?</span></li>
<li>{{Как у вас дела'?|p}} <span class='muted'>How are you doing? (polite)</span></li>
<li>{{Как у него' дела'?|p}} <span class='muted'>How is he doing?</span></li></ul>
<p>Answers: {{Отли'чно.|p}} {{Хорошо'.|p}} {{Норма'льно.|p}} {{Непло'хо.|p}} {{Пло'хо.|p}}</p>
<div class='note'>After {{у}}, he is {{него'}}, not {{его'}}. If you keep the person as the subject, you can also say {{Как ваш оте'ц?}}, which is just <i>How is your father?</i></div>""")],
 wordsTitle="How are things", wordsSub="Tap ▶ to hear the question and the reply.", wordCols=["Question","Reply"],
 words=[["Как дела' у Хэ'нка?","Хорошо', он гото'вит ба'рбекю","How is Hank? Good, he is grilling · King of the Hill"],
  ["Как дела' у Пе'гги?","Отли'чно, она' игра'ет в ска'брл","How is Peggy? Great, she is playing Scrabble · King of the Hill"],
  ["Как дела' у Бо'бби?","Норма'льно","How is Bobby? Fine · King of the Hill"],
  ["Как дела' у Алька'рда?","Непло'хо, он чита'ет","How is Alucard? Not bad, he is reading · Castlevania"],
  ["Как дела' у Лю'си?","Хорошо', она' иска'ла отца'","How is Lucy? Good, she was looking for her father · Fallout"],
  ["Как дела' у ма'мы?","Отли'чно, спаси'бо","How is Mom? Great, thanks · Family"],
  ["Как дела' у ба'бушки?","Норма'льно","How is Grandma? Fine · Family"],
  ["Как дела' у ва'шего отца'?","Пло'хо, он бо'лен","How is your father? Badly, he is sick · Family"],
  ["Как у тебя' дела'?","Непло'хо, а у тебя'?","How are you? Not bad, and you? · Basics"],
  ["Как у вас дела'?","Спаси'бо, хорошо'","How are you? (polite) Thanks, good · Basics"]],
 ex=[
 pick("🍺 King of the Hill","Как дела' у ___?","Хэ'нка",["Хэ'нк","Хэ'нка","Хэ'нку"],"How is Hank doing?","A man ending in a consonant adds {{а}}: {{у Хэ'нка}}.",H),
 pick("🇷🇺 Basics","Как у ___ дела'?","тебя'",["ты","тебе'","тебя'"],"How are you doing?","After {{у}}, {{ты}} becomes {{тебя'}}, like {{у меня'}}.","Pick the right word"),
 pick("👪 Family","Как дела' у ___?","ма'мы",["ма'ма","ма'мы","ма'му"],"How is Mom doing?","{{ма'ма}} drops -а and adds {{ы}}.",H),
 listen("👂 Listening","Listen. What did you hear?","Как дела' у ба'бушки?","Как дела' у ба'бушки?",["Как дела' у ба'бушки?","Как дела' у ма'мы?","Как дела' у Пе'гги?","Как дела' у отца'?"],"How is Grandma doing?","You heard {{ба'бушки}}: -ка becomes {{ки}}."),
 pick("🍺 King of the Hill","Как дела' у ___?","Пе'гги",["Пе'гги","Пе'ггу","Пе'ггы"],"How is Peggy doing?","Names ending in {{-и}} never change, so {{у Пе'гги}}.",H),
 typ("👪 Family","Как дела' у ва'шего ___?","отца'","How is your father doing?","{{оте'ц}} loses its е and adds {{а'}}: {{отца'}}.","Type the word"),
 pick("🧛 Castlevania","Как дела' у ___?","Алька'рда",["Алька'рд","Алька'рда","Алька'рду"],"How is Alucard doing?","A name ending in a consonant adds {{а}}.",H),
 pick("🇷🇺 Basics","Как у ___ дела'?","него'",["его'","ему'","него'"],"How is he doing?","After a preposition like {{у}}, {{его'}} gets an {{н}}: {{у него'}}.","Pick the right word"),
 pick("👪 Family","Как дела' у твоего' ___?","бра'та",["брат","бра'та","бра'ту"],"How is your brother doing?","{{твой}} became {{твоего'}} and the man adds {{а}}.",H),
 pick("🍺 King of the Hill","Как дела' у ___?","Бо'бби",["Бо'бби","Бо'бба","Бо'ббю"],"How is Bobby doing?","Names ending in {{-и}} do not change.",H),
 listen("👂 Listening","Listen. What did you hear?","Как у вас дела'?","Как у вас дела'?",["Как у вас дела'?","Как у тебя' дела'?","Как у него' дела'?","Как у нас дела'?"],"How are you doing? (polite)","You heard {{вас}}, the polite you."),
 pick("👪 Family","Как дела' у подру'___?","подру'ги",["подру'га","подру'ги","подру'гу"],"How is your friend doing?","{{подру'га}} ends in -га, so it becomes {{ги}}.",H),
 typ("🍺 King of the Hill","Как дела' у Да'___?","Да'йла","How is Dale doing?","A name ending in a consonant adds {{а}}: {{Да'йла}}.","Type the word"),
 pick("☢️ Fallout","Как дела' у ___? Хорошо', она' иска'ла отца'.","Лю'си",["Лю'си","Лю'се","Лю'ся"],"How is Lucy doing?","{{Лю'си}} ends in -и and does not change.",H),
 pick("💬 Reply","Как дела' у ма'мы? — ___, спаси'бо.","Отли'чно",["Отли'чно","Отли'чный","Отли'чная"],"How is Mom? Great, thanks.","After a question about things, answer with a short word ending in -о.","Pick the reply"),
 typ("👪 Family","Как дела' у ба'бушк_?","ба'бушки","How is Grandma doing?","-ка becomes {{ки}}.","Type the word"),
 ])
