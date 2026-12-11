# Source of truth for lesson content. Run: python3 lessons_src.py  -> data/lessons.json
# Then run build_audio.py to (re)generate audio and data/audio.json.
# Markup in text fields: {{text}} = Russian word (stress: apostrophe after vowel),
#   {{text|p}} = Russian word + play button, [[text]] = play button only. Learn audio uses Irina.
import json
L1 = dict(id=1, title="Where? В Москве' и на конце'рте", pattern="Prepositional case: в/на + -е", week="Week of Dec 7",
  blurb="Say where things are: в за'мке, на рабо'те, в Москве'.",
  tags=["Castlevania","Paramore","King of the Hill","Metroid"],
  external="https://claude.ai/artifact/MKtugNrBp3uNzkwxTCuGcn", doneDefault=True)

L2 = dict(id=2, title="У меня' есть: I have", pattern="Possession chunk: у + person + есть", week="Week of Dec 7",
 blurb="Say what you have: У меня' есть ко'шка. No case endings to learn, just seven chunks.",
 tags=["Metroid","King of the Hill","Taskmaster","Family"],
 hintLabel="Who",
 learn=[
"""<div class='card'><h2>“I have” has no verb</h2>
<p>Russian says <i>I have</i> as “<b>at me there is</b>”. You do not need to know why. Treat {{у меня'|p}} as one chunk meaning “I have”.</p>
<p class='big'>{{У меня' есть ко'шка.|p}}</p>
<p class='muted'>I have a cat. (Word for word: at me there is a cat.)</p></div>""",
"""<div class='card'><h2>The thing you have does not change</h2>
<p>After {{есть}} the thing stays in its dictionary form. Only the little chunk at the front changes with the person.</p>
<ul class='tight'>
<li>{{У меня' есть игра'.|p}} <span class='muted'>I have a game.</span></li>
<li>{{У нас есть игра'.|p}} <span class='muted'>We have a game.</span></li>
<li>{{У них есть игра'.|p}} <span class='muted'>They have a game.</span></li></ul>
<div class='note'>Callback to lesson 1: {{У меня' есть ба'бушка в Москве'.|p}} <span class='muted'>I have a grandma in Moscow.</span></div></div>""",
"""<div class='card'><h2>Questions and a trick</h2>
<p>For a question, keep the same words and raise your voice at the end.</p>
<ul class='tight'><li>{{У тебя' есть ко'шка?|p}} <span class='muted'>Do you have a cat?</span></li>
<li>{{Да, у меня' есть ко'шка.|p}} <span class='muted'>Yes, I have a cat.</span></li></ul>
<div class='note'>Notice {{у него'}} (he) and {{у неё}} (she). The <b>н</b> in {{него'}} is added after у. You will see that again in other phrases.</div></div>"""],
 wordsTitle="The seven chunks", wordsSub="Tap ▶ to hear each one. They are worth memorizing as they are.", wordCols=["Who","I/you/he… have"],
 words=[["я","у меня' есть","I have"],["ты","у тебя' есть","you have (a friend)"],["он","у него' есть","he has"],["она'","у неё есть","she has"],
        ["мы","у нас есть","we have"],["вы","у вас есть","you have (polite or plural)"],["они'","у них есть","they have"]],
 ex=[
 dict(k="pick",tag="🐈 Basics",s="___ есть ко'шка.",base="я (I)",a="У меня'",opts=["У меня'","У тебя'","У него'","У нас"],en="I have a cat.",why="{{у меня'}} means “I have”."),
 dict(k="pick",tag="🛢️ King of the Hill",s="___ есть пропа'н.",base="он (Hank)",a="У него'",opts=["У него'","У неё","У меня'","У вас"],en="He has propane.",why="He is {{у него'}}. Remember the extra н."),
 dict(k="pick",tag="🚀 Metroid",s="___ есть костю'м.",base="она' (Samus)",a="У неё",opts=["У неё","У него'","У нас","У них"],en="She has a suit.",why="She is {{у неё}}."),
 dict(k="pick",tag="🎸 Pop punk",s="___ есть биле'ты.",base="мы (we)",a="У нас",opts=["У нас","У них","У вас","У тебя'"],en="We have tickets.",why="We is {{у нас}}."),
 dict(k="pick",tag="👵 Family",s="___ есть ба'бушка в Москве'.",base="я (I)",a="У меня'",opts=["У меня'","У тебя'","У неё","У них"],en="I have a grandma in Moscow.",why="{{У меня'}} again, with в Москве' from lesson 1."),
 dict(k="pick",tag="💬 Chat",s="___ есть ко'шка?",base="ты (a friend)",a="У тебя'",opts=["У тебя'","У меня'","У него'","У нас"],en="Do you have a cat?",why="You (informal) is {{у тебя'}}."),
 dict(k="pick",tag="💬 Chat",s="___ есть вре'мя?",base="вы (polite)",a="У вас",opts=["У вас","У нас","У них","У неё"],en="Do you have time?",why="Polite or plural you is {{у вас}}."),
 dict(k="pick",tag="📺 Taskmaster",s="___ есть зада'ча.",base="они' (the contestants)",a="У них",opts=["У них","У нас","У него'","У тебя'"],en="They have a task.",why="They is {{у них}}."),
 dict(k="listen",tag="👂 Listening",q="Listen. Who has milk?",say="У нас есть молоко'.",a="у нас",opts=["у меня'","у нас","у них","у тебя'"],en="We have milk.",why="You heard {{у нас}}."),
 dict(k="listen",tag="👂 Listening",q="Listen. Who has a sword?",say="У него' есть меч.",a="у него'",opts=["у него'","у неё","у меня'","у вас"],en="He has a sword. (Alucard)",why="You heard {{у него'}}."),
 dict(k="type",tag="🎸 Pop punk",s="___ есть гита'ра.",base="я (I)",a="У меня'",en="I have a guitar.",why="{{У меня'}}."),
 dict(k="type",tag="🧛 Castlevania",s="___ есть брат.",base="он (Alucard)",a="У него'",en="He has a brother.",why="{{У него'}}, with the extra н."),
 dict(k="type",tag="🎮 Outer Worlds",s="___ есть игра'.",base="она' (she)",a="У неё",en="She has a game.",why="{{У неё}}. Typing е instead of ё is fine."),
 dict(k="type",tag="📺 Taskmaster",s="___ есть вопро'с?",base="вы (polite)",a="У вас",en="Do you have a question?",why="{{У вас}}.")
 ])

L3 = dict(id=3, title="Я люблю' му'зыку: the thing I love", pattern="Accusative: -а → -у, -я → -ю", week="Week of Dec 7",
 blurb="Say what you love, want, buy and see. Only words ending in -а/-я change.",
 tags=["Synthwave","Fallout","Disney","Groceries"],
 hintLabel="Dictionary form",
 learn=[
"""<div class='card'><h2>What I love, want, buy and see</h2>
<p>When something is the <i>thing</i> in the sentence, a word ending in <b>-а</b> changes it to <b>-у</b>, and a word ending in <b>-я</b> changes it to <b>-ю</b>.</p>
<p class='big'>{{Я слу'шаю му'зыку.|p}}</p>
<p class='muted'>I listen to music. Dictionary form: {{му'зыка}}.</p></div>""",
"""<div class='card'><h2>How the ending changes</h2>
<table><tr><th>Ending</th><th>Dictionary</th><th></th><th>The thing</th></tr>
<tr><td>-а</td><td>{{му'зыка}}</td><td class='arrow'>→</td><td>{{му'зык}}<span class='end'>у</span> [[му'зыку]]</td></tr>
<tr><td>-я</td><td>{{пусты'ня}}</td><td class='arrow'>→</td><td>{{пусты'н}}<span class='end'>ю</span> [[пусты'ню]]</td></tr>
<tr><td>-а, stress at end</td><td>{{игра'}}</td><td class='arrow'>→</td><td>{{игр}}<span class='end'>у'</span> [[игру']]</td></tr>
<tr><td>-а, stress jumps</td><td>{{вода'}}</td><td class='arrow'>→</td><td>{{во'д}}<span class='end'>у</span> [[во'ду]]</td></tr></table>
<div class='note'>Stress can move, as in {{вода' → во'ду}} and {{зима' → зи'му}}. Trust the stress marks.</div></div>""",
"""<div class='card'><h2>What does <u>not</u> change</h2>
<p>Words that end in a consonant (masculine) or in -о/-е (neuter) stay exactly the same here.</p>
<ul class='tight'>
<li>{{Я люблю' сыр.|p}} <span class='muted'>I love cheese.</span></li>
<li>{{Я смотрю' сериа'л.|p}} <span class='muted'>I watch a series.</span></li>
<li>{{Я ви'жу молоко'.|p}} <span class='muted'>I see milk.</span></li></ul>
<div class='note'>People who end in -а change too: {{Я ви'жу ба'бушку.|p}} <span class='muted'>I see grandma.</span></div></div>""",
"""<div class='card'><h2>Six verbs to know</h2>
<table><tr><th>Verb</th><th>Meaning</th></tr>
<tr><td>{{люблю'|p}}</td><td>I love</td></tr><tr><td>{{хочу'|p}}</td><td>I want</td></tr>
<tr><td>{{слу'шаю|p}}</td><td>I listen to</td></tr><tr><td>{{покупа'ю|p}}</td><td>I buy</td></tr>
<tr><td>{{смотрю'|p}}</td><td>I watch</td></tr><tr><td>{{ви'жу|p}}</td><td>I see</td></tr></table></div>"""],
 wordsTitle="Hear the pattern", wordsSub="Tap ▶ next to a word, then the phrase.", wordCols=["Word","With a verb"],
 words=[["му'зыка","слу'шаю му'зыку","music · synthwave"],["игра'","люблю' игру'","game · Outer Worlds"],["вода'","покупа'ю во'ду","water · groceries"],
        ["колбаса'","хочу' колбасу'","sausage · groceries"],["пла'нета","ви'жу пла'нету","planet · Metroid"],["зима'","люблю' зи'му","winter · Frozen"],
        ["переда'ча","смотрю' переда'чу","show · Taskmaster"],["ко'шка","хочу' ко'шку","cat"]],
 ex=[
 dict(k="pick",tag="🌃 Synthwave",s="Я слу'шаю ___.",base="му'зыка",a="му'зыку",opts=["му'зыка","му'зыку","му'зыки","му'зыке"],en="I listen to music.",why="-а becomes <b>-у</b>: {{му'зыка → му'зыку}}."),
 dict(k="pick",tag="🚀 Outer Worlds",s="Я люблю' ___.",base="игра'",a="игру'",opts=["игра'","игру'","игры'","игре'"],en="I love the game.",why="-а becomes <b>-у</b>: {{игра' → игру'}}."),
 dict(k="pick",tag="🛒 Groceries",s="Я покупа'ю ___.",base="вода'",a="во'ду",opts=["вода'","во'ду","воды'","воде'"],en="I buy water.",why="-а becomes <b>-у</b> and the stress jumps back: {{во'ду}}."),
 dict(k="pick",tag="🪐 Metroid",s="Са'мус ви'дит ___.",base="пла'нета",a="пла'нету",opts=["пла'нета","пла'нету","пла'неты","пла'нете"],en="Samus sees the planet.",why="{{пла'нета → пла'нету}}."),
 dict(k="pick",tag="❄️ Disney",s="Э'льза лю'бит ___.",base="зима'",a="зи'му",opts=["зима'","зи'му","зимы'","зиме'"],en="Elsa loves winter.",why="-а becomes <b>-у</b> and the stress moves: {{зима' → зи'му}}."),
 dict(k="pick",tag="☢️ Fallout",s="Курье'р ви'дит ___.",base="пусты'ня",a="пусты'ню",opts=["пусты'ня","пусты'ню","пусты'ни","пусты'не"],en="The Courier sees the wasteland (desert).",why="-я becomes <b>-ю</b>: {{пусты'ня → пусты'ню}}."),
 dict(k="pick",tag="🧀 Groceries",s="Я люблю' ___.",base="сыр",a="сыр",opts=["сыр","сы'ра","сы'ру","сы'ре"],en="I love cheese.",why="Masculine words that end in a consonant do <b>not</b> change here."),
 dict(k="pick",tag="🧛 Castlevania Nocturne",s="Я смотрю' ___.",base="сериа'л",a="сериа'л",opts=["сериа'л","сериа'ла","сериа'лу","сериа'ле"],en="I watch the series.",why="No change for a masculine consonant word."),
 dict(k="pick",tag="🥛 Groceries",s="Я ви'жу ___.",base="молоко'",a="молоко'",opts=["молоко'","молока'","молоку'","молоке'"],en="I see milk.",why="Neuter words (-о, -е) do not change here either."),
 dict(k="listen",tag="👂 Listening",q="Listen. What does Elsa love?",say="Э'льза лю'бит зи'му.",a="зи'му",opts=["зи'му","зима'","зимы'","зиме'"],en="Elsa loves winter.",why="You heard {{зи'му}}."),
 dict(k="listen",tag="👂 Listening",q="Listen. What am I buying?",say="Я покупа'ю во'ду.",a="во'ду",opts=["во'ду","вода'","воды'","воде'"],en="I buy water.",why="You heard {{во'ду}}, with stress on the first syllable."),
 dict(k="type",tag="🐈 Basics",s="Я хочу' ___.",base="ко'шка",a="ко'шку",en="I want a cat.",why="-а becomes <b>-у</b>: {{ко'шку}}."),
 dict(k="type",tag="📺 Taskmaster",s="Я смотрю' ___.",base="переда'ча",a="переда'чу",en="I watch the show.",why="{{переда'ча → переда'чу}}."),
 dict(k="type",tag="🛒 Groceries",s="Я покупа'ю ___.",base="колбаса'",a="колбасу'",en="I buy sausage.",why="Stress stays at the end: {{колбасу'}}."),
 dict(k="type",tag="👵 Family",s="Я ви'жу ___.",base="ба'бушка",a="ба'бушку",en="I see grandma.",why="People ending in -а change too: {{ба'бушку}}."),
 dict(k="type",tag="🍗 Groceries",s="Я люблю' ___.",base="ку'рица",a="ку'рицу",en="I love chicken.",why="{{ку'рица → ку'рицу}}.")
 ])

L4 = dict(id=4, title="Ко'шки и биле'ты: many of them", pattern="Plural: add -ы or -и", week="Week of Dec 7",
 blurb="Turn one into many: биле'т → биле'ты, ко'шка → ко'шки. One spelling rule covers the -и.",
 tags=["Castlevania","Metroid","Pop punk","Moscow"],
 hintLabel="One",
 learn=[
"""<div class='card'><h2>From one to many</h2>
<p>Most Russian words make a plural by adding <b>-ы</b> or <b>-и</b> to the end. Nothing else changes.</p>
<p class='big'>{{У нас есть биле'ты.|p}}</p>
<p class='muted'>We have tickets. One ticket is {{биле'т}}.</p></div>""",
"""<div class='card'><h2>How the ending changes</h2>
<table><tr><th>One ends in</th><th>One</th><th></th><th>Many</th></tr>
<tr><td>a consonant</td><td>{{биле'т}}</td><td class='arrow'>→</td><td>{{биле'т}}<span class='end'>ы</span> [[биле'ты]]</td></tr>
<tr><td>-а</td><td>{{маши'на}}</td><td class='arrow'>→</td><td>{{маши'н}}<span class='end'>ы</span> [[маши'ны]]</td></tr>
<tr><td>-я</td><td>{{ба'шня}}</td><td class='arrow'>→</td><td>{{ба'шн}}<span class='end'>и</span> [[ба'шни]]</td></tr>
<tr><td>-ия</td><td>{{ста'нция}}</td><td class='arrow'>→</td><td>{{ста'нци}}<span class='end'>и</span> [[ста'нции]]</td></tr></table></div>""",
"""<div class='card'><h2>One spelling rule: и after к г х ж ч ш щ</h2>
<p>Russian does not write <b>ы</b> after those letters. It writes <b>и</b> instead. So you just apply the same idea with a different last letter.</p>
<ul class='tight'><li>{{ко'шка → ко'шки|p}} <span class='muted'>cats</span></li>
<li>{{кни'га → кни'ги|p}} <span class='muted'>books</span></li>
<li>{{зада'ча → зада'чи|p}} <span class='muted'>tasks</span></li></ul>
<div class='note'>A few words move their stress in the plural. When that happens, the stress mark tells you.</div></div>""",
"""<div class='card'><h2>Plurals in sentences</h2>
<p>Plurals fit right into patterns you know.</p>
<ul class='tight'><li>{{В Москве' есть магази'ны.|p}} <span class='muted'>There are stores in Moscow.</span></li>
<li>{{У меня' есть кни'ги.|p}} <span class='muted'>I have books.</span></li></ul></div>"""],
 wordsTitle="Hear the pattern", wordsSub="Tap ▶ next to the one, then the many.", wordCols=["One","Many"],
 words=[["ко'шка","ко'шки","cat"],["биле'т","биле'ты","ticket · concert"],["маши'на","маши'ны","car · synthwave"],["кни'га","кни'ги","book"],
        ["ба'шня","ба'шни","tower · Castlevania"],["зада'ча","зада'чи","task · Taskmaster"],["ста'нция","ста'нции","station · Moscow metro"],["принце'сса","принце'ссы","princess · Disney"]],
 ex=[
 dict(k="pick",tag="🎸 Pop punk",s="У нас есть ___.",base="биле'т",a="биле'ты",opts=["биле'ты","биле'та","биле'ту","биле'те"],en="We have tickets.",why="Consonant + <b>ы</b>: {{биле'т → биле'ты}}."),
 dict(k="pick",tag="🐈 Basics",s="У неё есть ___.",base="ко'шка",a="ко'шки",opts=["ко'шки","ко'шку","ко'шке","ко'шка"],en="She has cats.",why="-а becomes <b>-и</b> after к: {{ко'шка → ко'шки}}."),
 dict(k="pick",tag="🪐 Metroid",s="В игре' есть ___.",base="пла'нета",a="пла'неты",opts=["пла'неты","пла'нету","пла'нете","пла'нета"],en="There are planets in the game.",why="-а becomes <b>-ы</b>: {{пла'нета → пла'неты}}."),
 dict(k="pick",tag="🛒 Moscow",s="В Москве' есть ___.",base="магази'н",a="магази'ны",opts=["магази'ны","магази'на","магази'ну","магази'не"],en="There are stores in Moscow.",why="Consonant + <b>ы</b>: {{магази'ны}}."),
 dict(k="pick",tag="❄️ Disney",s="В ска'зке есть ___.",base="принце'сса",a="принце'ссы",opts=["принце'ссы","принце'ссу","принце'ссе","принце'сса"],en="There are princesses in the fairy tale.",why="-а becomes <b>-ы</b>: {{принце'сса → принце'ссы}}."),
 dict(k="pick",tag="🍗 Groceries",s="На фе'рме есть ___.",base="ку'рица",a="ку'рицы",opts=["ку'рицы","ку'рицу","ку'рице","ку'рица"],en="There are chickens on the farm.",why="-а becomes <b>-ы</b>: {{ку'рицы}}. Notice на фе'рме from lesson 1."),
 dict(k="pick",tag="📺 Taskmaster",s="У них есть ___.",base="зада'ча",a="зада'чи",opts=["зада'чи","зада'чу","зада'че","зада'ча"],en="They have tasks.",why="After <b>ч</b> we write <b>и</b>: {{зада'чи}}."),
 dict(k="pick",tag="🌃 Synthwave",s="Я слу'шаю ___.",base="пе'сня",a="пе'сни",opts=["пе'сни","пе'сню","пе'сне","пе'сня"],en="I listen to songs.",why="-я becomes <b>-и</b>: {{пе'сня → пе'сни}}."),
 dict(k="listen",tag="👂 Listening",q="Listen. What do they have?",say="У них есть ко'шки.",a="ко'шки",opts=["ко'шки","ко'шка","ко'шку","ко'шке"],en="They have cats.",why="You heard {{ко'шки}}, many cats."),
 dict(k="listen",tag="👂 Listening",q="Listen. What is in Moscow?",say="В Москве' есть магази'ны.",a="магази'ны",opts=["магази'ны","магази'н","магази'на","магази'не"],en="There are stores in Moscow.",why="You heard {{магази'ны}}."),
 dict(k="type",tag="🎸 Pop punk",s="У меня' есть ___.",base="гита'ра",a="гита'ры",en="I have guitars.",why="-а becomes <b>-ы</b>: {{гита'ры}}."),
 dict(k="type",tag="🧛 Castlevania",s="В за'мке есть ___.",base="ба'шня",a="ба'шни",en="There are towers in the castle.",why="-я becomes <b>-и</b>: {{ба'шни}}."),
 dict(k="type",tag="🛒 Groceries",s="В магази'не есть ___.",base="конфе'та",a="конфе'ты",en="There is candy in the store. (many candies)",why="-а becomes <b>-ы</b>: {{конфе'ты}}."),
 dict(k="type",tag="👵 Family",s="У них есть ___.",base="ба'бушка",a="ба'бушки",en="They have grandmas.",why="After к we write <b>и</b>: {{ба'бушки}}."),
 dict(k="type",tag="🚇 Moscow",s="В Москве' есть ___.",base="ста'нция",a="ста'нции",en="There are stations in Moscow.",why="-ия becomes <b>-ии</b>: {{ста'нции}}.")
 ])

L5 = dict(id=5, title="Я хочу' слу'шать: I want to…", pattern="хочу' / люблю' / могу' + verb", week="Week of Dec 7",
 blurb="Say what you want, love or can do. The second verb stays in its dictionary form.",
 tags=["Synthwave","Castlevania","Groceries","Family"],
 hintLabel="Meaning",
 learn=[
"""<div class='card'><h2>Want, love, can: then a verb</h2>
<p>After {{хочу'}} (I want), {{люблю'}} (I love) or {{могу'}} (I can), the next verb stays in its dictionary form. That form usually ends in <b>-ть</b>.</p>
<p class='big'>{{Я хочу' слу'шать му'зыку.|p}}</p>
<p class='muted'>I want to listen to music.</p></div>""",
"""<div class='card'><h2>Three starters</h2>
<table><tr><th>Starter</th><th>Meaning</th><th>Example</th></tr>
<tr><td>{{хочу'|p}}</td><td>I want</td><td>{{Я хочу' смотре'ть сериа'л.|p}}</td></tr>
<tr><td>{{люблю'|p}}</td><td>I love, I like</td><td>{{Я люблю' чита'ть кни'ги.|p}}</td></tr>
<tr><td>{{могу'|p}}</td><td>I can</td><td>{{Я могу' говори'ть по-ру'сски.|p}}</td></tr></table></div>""",
"""<div class='card'><h2>The verbs you can plug in</h2>
<ul class='tight'><li>{{слу'шать|p}} <span class='muted'>to listen to</span></li><li>{{смотре'ть|p}} <span class='muted'>to watch</span></li>
<li>{{игра'ть|p}} <span class='muted'>to play</span></li><li>{{чита'ть|p}} <span class='muted'>to read</span></li>
<li>{{говори'ть|p}} <span class='muted'>to speak</span></li><li>{{пить|p}} <span class='muted'>to drink</span></li>
<li>{{купи'ть|p}} <span class='muted'>to buy</span></li></ul></div>""",
"""<div class='card'><h2>Mix it with lesson 3</h2>
<p>The thing you do it to still takes the ending you learned: -а becomes -у.</p>
<ul class='tight'><li>{{Я хочу' слу'шать му'зыку.|p}}</li><li>{{Я хочу' пить во'ду.|p}}</li><li>{{Я люблю' чита'ть кни'ги.|p}}</li></ul></div>"""],
 wordsTitle="Hear the pattern", wordsSub="Tap ▶ next to the verb, then a full phrase.", wordCols=["Verb","In a phrase"],
 words=[["слу'шать","хочу' слу'шать му'зыку","listen to · synthwave"],["смотре'ть","хочу' смотре'ть сериа'л","watch · Castlevania Nocturne"],
        ["игра'ть","люблю' игра'ть","play · games"],["чита'ть","люблю' чита'ть кни'ги","read"],["говори'ть","могу' говори'ть по-ру'сски","speak · family"],
        ["пить","хочу' пить во'ду","drink"],["купи'ть","хочу' купи'ть молоко'","buy · groceries"]],
 ex=[
 dict(k="pick",tag="🌃 Synthwave",s="Я хочу' ___ му'зыку.",base="listen to",a="слу'шать",opts=["слу'шать","слу'шаю","слу'шает","слу'шаем"],en="I want to listen to music.",why="After хочу' the verb stays as {{слу'шать}}."),
 dict(k="pick",tag="🎮 Games",s="Я люблю' ___.",base="play",a="игра'ть",opts=["игра'ть","игра'ю","игра'ет","игра'ем"],en="I love to play.",why="After люблю' we use {{игра'ть}}."),
 dict(k="pick",tag="🧛 Castlevania Nocturne",s="Я хочу' ___ сериа'л.",base="watch",a="смотре'ть",opts=["смотре'ть","смотрю'","смо'трит","смо'трим"],en="I want to watch the series.",why="The dictionary form is {{смотре'ть}}."),
 dict(k="pick",tag="👵 Family",s="Я могу' ___ по-ру'сски.",base="speak",a="говори'ть",opts=["говори'ть","говорю'","говори'т","говори'м"],en="I can speak Russian.",why="After могу' use {{говори'ть}}."),
 dict(k="pick",tag="🥛 Groceries",s="Я хочу' ___ молоко'.",base="buy",a="купи'ть",opts=["купи'ть","куплю'","ку'пит","ку'пим"],en="I want to buy milk.",why="The dictionary form is {{купи'ть}}."),
 dict(k="pick",tag="📚 Reading",s="Я люблю' ___ кни'ги.",base="read",a="чита'ть",opts=["чита'ть","чита'ю","чита'ет","чита'ем"],en="I love to read books.",why="{{чита'ть}} after люблю'."),
 dict(k="pick",tag="🛒 Groceries",s="Я хочу' ___ во'ду.",base="drink",a="пить",opts=["пить","пью","пьёт","пьём"],en="I want to drink water.",why="{{пить}} is the dictionary form."),
 dict(k="listen",tag="👂 Listening",q="Listen. What do I want?",say="Я хочу' смотре'ть сериа'л.",a="смотре'ть сериа'л",opts=["смотре'ть сериа'л","слу'шать му'зыку","чита'ть кни'ги","пить во'ду"],en="I want to watch a series.",why="You heard {{хочу' смотре'ть}}."),
 dict(k="listen",tag="👂 Listening",q="Listen. What can I do?",say="Я могу' говори'ть по-ру'сски.",a="говори'ть по-ру'сски",opts=["говори'ть по-ру'сски","чита'ть кни'ги","пить во'ду","смотре'ть сериа'л"],en="I can speak Russian.",why="You heard {{могу' говори'ть}}."),
 dict(k="type",tag="🌃 Synthwave",s="Я ___ слу'шать му'зыку.",base="want",a="хочу'",en="I want to listen to music.",why="{{хочу'}} means I want."),
 dict(k="type",tag="🎮 Games",s="Я ___ игра'ть.",base="love",a="люблю'",en="I love to play.",why="{{люблю'}} means I love."),
 dict(k="type",tag="👵 Family",s="Я ___ говори'ть по-ру'сски.",base="can",a="могу'",en="I can speak Russian.",why="{{могу'}} means I can."),
 dict(k="type",tag="🛒 Groceries",s="Я хочу' ___ во'ду.",base="drink",a="пить",en="I want to drink water.",why="{{пить}}."),
 dict(k="type",tag="📚 Reading",s="Я люблю' ___ кни'ги.",base="read",a="чита'ть",en="I love to read books.",why="{{чита'ть}}.")
 ])

W="Week of Dec 14"
L6 = dict(id=6, title="Мой брат, моя' сестра': my", pattern="Possessives: мой / моя' / моё", week=W,
 blurb="Say my brother, my sister, my milk. The word for my follows the noun.",
 tags=["Castlevania","Pop punk","Family","Disney"], hintLabel="Word",
 learn=[
"""<div class='card'><h2>“My” has three forms</h2>
<p>The word for <i>my</i> matches the noun that follows. Masculine nouns take {{мой}}, feminine take {{моя'}}, neuter take {{моё}}.</p>
<ul class='tight'><li>{{Э'то мой брат.|p}} <span class='muted'>This is my brother.</span></li>
<li>{{Э'то моя' сестра'.|p}} <span class='muted'>This is my sister.</span></li>
<li>{{Э'то моё молоко'.|p}} <span class='muted'>This is my milk.</span></li></ul></div>""",
"""<div class='card'><h2>Read the gender off the ending</h2>
<table><tr><th>Noun ends in</th><th>Gender</th><th>My</th></tr>
<tr><td>a consonant</td><td>masculine</td><td>{{мой за'мок|p}}</td></tr>
<tr><td>-а or -я</td><td>feminine</td><td>{{моя' игра'|p}}</td></tr>
<tr><td>-о or -е</td><td>neuter</td><td>{{моё мо'ре|p}}</td></tr></table></div>""",
"""<div class='card'><h2>A family exception</h2>
<p>Some words for men end in -а, but they are still masculine. The best known is {{па'па}}, dad.</p>
<p class='big'>{{Э'то мой па'па.|p}}</p>
<p class='muted'>This is my dad. Use мой, because dad is a man.</p></div>"""],
 wordsTitle="Hear the pattern", wordsSub="Tap ▶ next to the word, then with my.", wordCols=["Word","With my"],
 words=[["брат","мой брат","brother"],["сестра'","моя' сестра'","sister"],["друг","мой друг","friend"],["ба'бушка","моя' ба'бушка","grandma"],
        ["за'мок","мой за'мок","castle · Castlevania"],["игра'","моя' игра'","game"],["молоко'","моё молоко'","milk"],["мо'ре","моё мо'ре","sea · Disney"]],
 ex=[
 dict(k="pick",tag="👪 Family",s="Э'то ___ брат.",base="брат",a="мой",opts=["мой","моя'","моё"],en="This is my brother.",why="A masculine word takes {{мой}}."),
 dict(k="pick",tag="👪 Family",s="Э'то ___ сестра'.",base="сестра'",a="моя'",opts=["мой","моя'","моё"],en="This is my sister.",why="A feminine word (-а) takes {{моя'}}."),
 dict(k="pick",tag="🧛 Castlevania",s="Э'то ___ за'мок.",base="за'мок",a="мой",opts=["мой","моя'","моё"],en="This is my castle.",why="{{за'мок}} ends in a consonant, so {{мой}}."),
 dict(k="pick",tag="🚀 Outer Worlds",s="Э'то ___ игра'.",base="игра'",a="моя'",opts=["мой","моя'","моё"],en="This is my game.",why="{{игра'}} ends in -а, so {{моя'}}."),
 dict(k="pick",tag="🎸 Pop punk",s="Э'то ___ гита'ра.",base="гита'ра",a="моя'",opts=["мой","моя'","моё"],en="This is my guitar.",why="-а means feminine: {{моя'}}."),
 dict(k="pick",tag="🥛 Groceries",s="Э'то ___ молоко'.",base="молоко'",a="моё",opts=["мой","моя'","моё"],en="This is my milk.",why="-о means neuter: {{моё}}."),
 dict(k="pick",tag="👵 Family",s="Э'то ___ ба'бушка.",base="ба'бушка",a="моя'",opts=["мой","моя'","моё"],en="This is my grandma.",why="{{ба'бушка}} is feminine: {{моя'}}."),
 dict(k="pick",tag="👪 Family",s="Э'то ___ па'па.",base="па'па",a="мой",opts=["мой","моя'","моё"],en="This is my dad.",why="Exception: {{па'па}} ends in -а but is a man, so {{мой}}."),
 dict(k="pick",tag="🧜 Disney",s="Э'то ___ мо'ре.",base="мо'ре",a="моё",opts=["мой","моя'","моё"],en="This is my sea.",why="-е means neuter: {{моё}}."),
 dict(k="listen",tag="👂 Listening",q="Listen. Who is it?",say="Э'то моя' сестра'.",a="моя' сестра'",opts=["мой брат","моя' сестра'","моя' ба'бушка","мой па'па"],en="This is my sister.",why="You heard {{моя' сестра'}}."),
 dict(k="listen",tag="👂 Listening",q="Listen. What is it?",say="Э'то мой друг.",a="мой друг",opts=["мой друг","моя' ко'шка","моё молоко'","мой за'мок"],en="This is my friend.",why="You heard {{мой друг}}."),
 dict(k="type",tag="👪 Family",s="Э'то ___ друг.",base="друг",a="мой",en="This is my friend.",why="{{мой}} for a masculine word."),
 dict(k="type",tag="🐈 Basics",s="Э'то ___ ко'шка.",base="ко'шка",a="моя'",en="This is my cat.",why="{{моя'}} for a feminine word."),
 dict(k="type",tag="🪐 Metroid",s="Э'то ___ пла'нета.",base="пла'нета",a="моя'",en="This is my planet.",why="{{моя'}}."),
 dict(k="type",tag="🏙️ Basics",s="Э'то ___ ме'сто.",base="ме'сто",a="моё",en="This is my place.",why="{{моё}} for a neuter word.")
 ])

L7 = dict(id=7, title="Я смотре'л, я смотре'ла: did", pattern="Past tense: -л / -ла / -ли", week=W,
 blurb="Say what you did yesterday. Drop -ть, add -л, -ла or -ли.",
 tags=["Taskmaster","Fallout","Synthwave","Family"], hintLabel="Hint",
 learn=[
"""<div class='card'><h2>Past tense in one move</h2>
<p>Take the dictionary form, drop <b>-ть</b>, and add <b>-л</b>. That is the past tense.</p>
<p class='big'>{{Вчера' я чита'л кни'гу.|p}}</p>
<p class='muted'>Yesterday I read a book. {{вчера'}} means yesterday. Dictionary form: {{чита'ть}}.</p></div>""",
"""<div class='card'><h2>The ending shows who</h2>
<table><tr><th>Who</th><th>Ending</th><th>Example</th></tr>
<tr><td>a man (я, ты, он)</td><td class='end'>-л</td><td>{{он смотре'л|p}}</td></tr>
<tr><td>a woman (я, ты, она')</td><td class='end'>-ла</td><td>{{она' смотре'ла|p}}</td></tr>
<tr><td>we, you all, they</td><td class='end'>-ли</td><td>{{они' смотре'ли|p}}</td></tr></table>
<div class='note'>Notice that я does not change the verb by itself. A man says {{я смотре'л}}, a woman says {{я смотре'ла}}.</div></div>""",
"""<div class='card'><h2>Same pattern, more verbs</h2>
<ul class='tight'><li>{{Вчера' мы слу'шали му'зыку.|p}} <span class='muted'>Yesterday we listened to music.</span></li>
<li>{{Вчера' она' игра'ла.|p}} <span class='muted'>Yesterday she played.</span></li>
<li>{{Вчера' они' говори'ли по-ру'сски.|p}} <span class='muted'>Yesterday they spoke Russian.</span></li></ul></div>"""],
 wordsTitle="Hear the pattern", wordsSub="Tap ▶ next to the verb, then the past form.", wordCols=["Verb","Past"],
 words=[["чита'ть","он чита'л","read"],["смотре'ть","она' смотре'ла","watch · Taskmaster"],["слу'шать","мы слу'шали","listen to · synthwave"],["игра'ть","он игра'л","play"],
        ["де'лать","она' де'лала","do, make"],["говори'ть","они' говори'ли","speak"],["вчера'","вчера' я игра'л","yesterday"]],
 ex=[
 dict(k="pick",tag="📺 Taskmaster",s="Вчера' я ___ переда'чу.",base="смотре'ть · я (a man)",a="смотре'л",opts=["смотре'л","смотре'ла","смотре'ли","смотре'ть"],en="Yesterday I watched the show.",why="A man adds <b>-л</b>: {{смотре'л}}."),
 dict(k="pick",tag="🌃 Synthwave",s="Вчера' она' ___ му'зыку.",base="слу'шать · она'",a="слу'шала",opts=["слу'шала","слу'шал","слу'шали","слу'шать"],en="Yesterday she listened to music.",why="A woman adds <b>-ла</b>: {{слу'шала}}."),
 dict(k="pick",tag="🚀 Outer Worlds",s="Вчера' мы ___ в игру'.",base="игра'ть · мы",a="игра'ли",opts=["игра'ли","игра'л","игра'ла","игра'ть"],en="Yesterday we played the game.",why="We takes <b>-ли</b>: {{игра'ли}}."),
 dict(k="pick",tag="☢️ Fallout",s="Курье'р ___ по-ру'сски.",base="говори'ть · он",a="говори'л",opts=["говори'л","говори'ла","говори'ли","говори'ть"],en="The Courier spoke Russian.",why="A man: {{говори'л}}."),
 dict(k="pick",tag="👵 Family",s="Ба'бушка ___ по-ру'сски.",base="говори'ть · она'",a="говори'ла",opts=["говори'ла","говори'л","говори'ли","говори'ть"],en="Grandma spoke Russian.",why="Grandma is a she: {{говори'ла}}."),
 dict(k="pick",tag="🌃 Synthwave",s="Они' ___ пе'сни.",base="слу'шать · они'",a="слу'шали",opts=["слу'шали","слу'шал","слу'шала","слу'шать"],en="They listened to songs.",why="They takes <b>-ли</b>: {{слу'шали}}."),
 dict(k="pick",tag="📚 Reading",s="Вчера' я ___ кни'гу.",base="чита'ть · я (a woman)",a="чита'ла",opts=["чита'ла","чита'л","чита'ли","чита'ть"],en="Yesterday I read a book. (said by a woman)",why="A woman says {{чита'ла}}."),
 dict(k="pick",tag="🛢️ King of the Hill",s="Ха'нк ___ кни'гу.",base="чита'ть · он",a="чита'л",opts=["чита'л","чита'ла","чита'ли","чита'ть"],en="Hank read the book.",why="Hank is a man: {{чита'л}}."),
 dict(k="listen",tag="👂 Listening",q="Listen. Who watched the series?",say="Вчера' она' смотре'ла сериа'л.",a="она'",opts=["она'","он","мы","они'"],en="Yesterday she watched the series.",why="You heard {{смотре'ла}}, with -ла, so a woman."),
 dict(k="listen",tag="👂 Listening",q="Listen. Who listened to music?",say="Вчера' мы слу'шали му'зыку.",a="мы",opts=["мы","он","она'","я"],en="Yesterday we listened to music.",why="You heard {{слу'шали}}, with -ли, so we."),
 dict(k="type",tag="🧛 Castlevania Nocturne",s="Вчера' я ___ сериа'л.",base="смотре'ть · я (a woman)",a="смотре'ла",en="Yesterday I watched the series. (said by a woman)",why="{{смотре'ла}}."),
 dict(k="type",tag="🌃 Synthwave",s="Вчера' он ___ му'зыку.",base="слу'шать · он",a="слу'шал",en="Yesterday he listened to music.",why="{{слу'шал}}."),
 dict(k="type",tag="👪 Family",s="Вчера' они' ___ по-ру'сски.",base="говори'ть · они'",a="говори'ли",en="Yesterday they spoke Russian.",why="{{говори'ли}}."),
 dict(k="type",tag="🎮 Games",s="Вчера' она' ___.",base="игра'ть · она'",a="игра'ла",en="Yesterday she played.",why="{{игра'ла}}."),
 dict(k="type",tag="📚 Reading",s="Вчера' мы ___ кни'гу.",base="чита'ть · мы",a="чита'ли",en="Yesterday we read a book.",why="{{чита'ли}}.")
 ])

L8 = dict(id=8, title="Ста'рый за'мок, но'вая игра': describing", pattern="Adjectives match the noun: -ый / -ая / -ое", week=W,
 blurb="Describe things: old castle, new game, red planet. The ending follows the noun.",
 tags=["Castlevania","Metroid","Pop punk","Disney"], hintLabel="Meaning",
 learn=[
"""<div class='card'><h2>Describing words copy the noun</h2>
<p>An adjective changes its ending to match the gender of the noun, just like мой, моя', моё.</p>
<ul class='tight'><li>{{ста'рый за'мок|p}} <span class='muted'>an old castle (masculine, -ый)</span></li>
<li>{{но'вая игра'|p}} <span class='muted'>a new game (feminine, -ая)</span></li>
<li>{{но'вое ме'сто|p}} <span class='muted'>a new place (neuter, -ое)</span></li></ul></div>""",
"""<div class='card'><h2>Four adjectives, three endings</h2>
<table><tr><th>Meaning</th><th>Masculine</th><th>Feminine</th><th>Neuter</th></tr>
<tr><td>old</td><td>{{ста'рый}} [[ста'рый]]</td><td>{{ста'рая}} [[ста'рая]]</td><td>{{ста'рое}} [[ста'рое]]</td></tr>
<tr><td>new</td><td>{{но'вый}} [[но'вый]]</td><td>{{но'вая}} [[но'вая]]</td><td>{{но'вое}} [[но'вое]]</td></tr>
<tr><td>red</td><td>{{кра'сный}} [[кра'сный]]</td><td>{{кра'сная}} [[кра'сная]]</td><td>{{кра'сное}} [[кра'сное]]</td></tr>
<tr><td>interesting</td><td>{{интере'сный}} [[интере'сный]]</td><td>{{интере'сная}} [[интере'сная]]</td><td>{{интере'сное}} [[интере'сное]]</td></tr></table></div>""",
"""<div class='card'><h2>Put it together with lesson 6</h2>
<ul class='tight'><li>{{Э'то мой ста'рый за'мок.|p}} <span class='muted'>This is my old castle.</span></li>
<li>{{Э'то моя' но'вая игра'.|p}} <span class='muted'>This is my new game.</span></li></ul>
<div class='note'>Find the noun ending first, pick the gender, and the adjective and мой/моя'/моё all follow.</div></div>"""],
 wordsTitle="Hear the pattern", wordsSub="Tap ▶ next to the noun, then with an adjective.", wordCols=["Noun","With an adjective"],
 words=[["за'мок","ста'рый за'мок","old castle · Castlevania"],["игра'","но'вая игра'","new game"],["пла'нета","кра'сная пла'нета","red planet · Metroid"],
        ["сериа'л","интере'сный сериа'л","interesting series"],["мо'ре","кра'сное мо'ре","Red Sea"],["ба'шня","ста'рая ба'шня","old tower"],
        ["гита'ра","но'вая гита'ра","new guitar · pop punk"],["ме'сто","но'вое ме'сто","new place"]],
 ex=[
 dict(k="pick",tag="🧛 Castlevania",s="Э'то ___ за'мок.",base="old",a="ста'рый",opts=["ста'рый","ста'рая","ста'рое"],en="This is an old castle.",why="{{за'мок}} is masculine: {{ста'рый}}."),
 dict(k="pick",tag="🎮 Games",s="Э'то ___ игра'.",base="new",a="но'вая",opts=["но'вый","но'вая","но'вое"],en="This is a new game.",why="{{игра'}} is feminine: {{но'вая}}."),
 dict(k="pick",tag="🪐 Metroid",s="Э'то ___ пла'нета.",base="red",a="кра'сная",opts=["кра'сный","кра'сная","кра'сное"],en="This is a red planet.",why="{{пла'нета}} is feminine: {{кра'сная}}."),
 dict(k="pick",tag="📺 Castlevania Nocturne",s="Э'то ___ сериа'л.",base="interesting",a="интере'сный",opts=["интере'сный","интере'сная","интере'сное"],en="This is an interesting series.",why="{{сериа'л}} is masculine: {{интере'сный}}."),
 dict(k="pick",tag="🧜 Disney",s="Э'то ___ мо'ре.",base="red",a="кра'сное",opts=["кра'сный","кра'сная","кра'сное"],en="This is the Red Sea.",why="{{мо'ре}} is neuter: {{кра'сное}}."),
 dict(k="pick",tag="🧛 Castlevania",s="Э'то ___ ба'шня.",base="old",a="ста'рая",opts=["ста'рый","ста'рая","ста'рое"],en="This is an old tower.",why="{{ба'шня}} ends in -я, so feminine: {{ста'рая}}."),
 dict(k="pick",tag="🏙️ Basics",s="Э'то ___ ме'сто.",base="new",a="но'вое",opts=["но'вый","но'вая","но'вое"],en="This is a new place.",why="{{ме'сто}} is neuter: {{но'вое}}."),
 dict(k="pick",tag="🎸 Pop punk",s="Э'то ___ гита'ра.",base="new",a="но'вая",opts=["но'вый","но'вая","но'вое"],en="This is a new guitar.",why="{{гита'ра}} is feminine: {{но'вая}}."),
 dict(k="listen",tag="👂 Listening",q="Listen. What is it?",say="Э'то но'вая гита'ра.",a="но'вая гита'ра",opts=["но'вая гита'ра","ста'рый за'мок","кра'сная пла'нета","интере'сный сериа'л"],en="This is a new guitar.",why="You heard {{но'вая гита'ра}}."),
 dict(k="listen",tag="👂 Listening",q="Listen. What is it?",say="Э'то ста'рая ба'шня.",a="ста'рая ба'шня",opts=["ста'рая ба'шня","но'вое ме'сто","кра'сное мо'ре","ста'рый за'мок"],en="This is an old tower.",why="You heard {{ста'рая ба'шня}}."),
 dict(k="type",tag="🏰 Castlevania",s="Э'то ___ за'мок.",base="new",a="но'вый",en="This is a new castle.",why="Masculine: {{но'вый}}."),
 dict(k="type",tag="🎮 Games",s="Э'то ___ игра'.",base="interesting",a="интере'сная",en="This is an interesting game.",why="Feminine: {{интере'сная}}."),
 dict(k="type",tag="🏙️ Basics",s="Э'то ___ ме'сто.",base="interesting",a="интере'сное",en="This is an interesting place.",why="Neuter: {{интере'сное}}."),
 dict(k="type",tag="🪐 Metroid",s="Э'то ___ пла'нета.",base="old",a="ста'рая",en="This is an old planet.",why="Feminine: {{ста'рая}}."),
 dict(k="type",tag="🧛 Castlevania",s="Э'то ___ ба'шня.",base="red",a="кра'сная",en="This is a red tower.",why="Feminine: {{кра'сная}}.")
 ])

L9 = dict(id=9, title="Где? Кто? Что?: asking", pattern="Question words go first", week=W,
 blurb="Ask where, who, what, when and how. Put the question word first and keep the rest.",
 tags=["Castlevania","Metroid","Pop punk","Family"], hintLabel="Meaning",
 learn=[
"""<div class='card'><h2>Question word first</h2>
<p>To ask a question, put a question word at the start. The rest of the sentence stays as you would say it.</p>
<ul class='tight'><li>{{Где биле'ты?|p}} <span class='muted'>Where are the tickets?</span></li>
<li>{{Кто э'то?|p}} <span class='muted'>Who is this?</span></li>
<li>{{Что э'то?|p}} <span class='muted'>What is this?</span></li></ul></div>""",
"""<div class='card'><h2>Five question words</h2>
<table><tr><th>Word</th><th>Meaning</th><th>Example</th></tr>
<tr><td>{{где|p}}</td><td>where</td><td>{{Где Са'мус?|p}}</td></tr>
<tr><td>{{кто|p}}</td><td>who</td><td>{{Кто э'то?|p}}</td></tr>
<tr><td>{{что|p}}</td><td>what</td><td>{{Что э'то?|p}}</td></tr>
<tr><td>{{когда'|p}}</td><td>when</td><td>{{Когда' конце'рт?|p}}</td></tr>
<tr><td>{{как|p}}</td><td>how</td><td>{{Как дела'?|p}}</td></tr></table></div>""",
"""<div class='card'><h2>Кто or что?</h2>
<p>Use {{кто}} for people <b>and animals</b>, and {{что}} for things.</p>
<ul class='tight'><li>{{Кто э'то? Э'то ба'бушка.|p}}</li><li>{{Кто э'то? Э'то ко'шка.|p}} <span class='muted'>a cat counts as a who</span></li>
<li>{{Что э'то? Э'то за'мок.|p}}</li></ul></div>"""],
 wordsTitle="Hear the pattern", wordsSub="Tap ▶ next to the word, then a question.", wordCols=["Question word","In a question"],
 words=[["где","Где биле'ты?","where"],["кто","Кто э'то?","who"],["что","Что э'то?","what"],["когда'","Когда' конце'рт?","when"],["как","Как дела'?","how"],["сего'дня","конце'рт сего'дня","today"]],
 ex=[
 dict(k="pick",tag="🧛 Castlevania",s="___ э'то? Э'то Дра'кула.",base="who",a="Кто",opts=["Кто","Что","Где","Когда'"],en="Who is this? This is Dracula.",why="Dracula is a person: {{кто}}."),
 dict(k="pick",tag="🧛 Castlevania",s="___ э'то? Э'то за'мок.",base="what",a="Что",opts=["Кто","Что","Где","Как"],en="What is this? This is a castle.",why="A castle is a thing: {{что}}."),
 dict(k="pick",tag="🎸 Pop punk",s="___ биле'ты? У меня'.",base="where",a="Где",opts=["Где","Кто","Что","Когда'"],en="Where are the tickets? I have them.",why="{{где}} asks where."),
 dict(k="pick",tag="🎸 Pop punk",s="___ конце'рт? Сего'дня.",base="when",a="Когда'",opts=["Когда'","Где","Кто","Как"],en="When is the concert? Today.",why="{{когда'}} asks when."),
 dict(k="pick",tag="💬 Chat",s="___ дела'? Хорошо'.",base="how",a="Как",opts=["Как","Где","Что","Кто"],en="How are you? Good.",why="{{Как дела'?}} is the everyday way to ask how things are."),
 dict(k="pick",tag="🪐 Metroid",s="___ Са'мус? На пла'нете.",base="where",a="Где",opts=["Где","Кто","Что","Когда'"],en="Where is Samus? On the planet.",why="The answer is a place, so {{где}}."),
 dict(k="pick",tag="🐈 Basics",s="___ э'то? Э'то ко'шка.",base="who or what?",a="Кто",opts=["Кто","Что","Где","Когда'"],en="Who is this? This is a cat.",why="Animals count as {{кто}}."),
 dict(k="pick",tag="🥛 Groceries",s="___ э'то? Э'то молоко'.",base="who or what?",a="Что",opts=["Кто","Что","Где","Как"],en="What is this? This is milk.",why="Milk is a thing: {{что}}."),
 dict(k="listen",tag="👂 Listening",q="Listen. What is being asked?",say="Где ба'бушка?",a="Where is grandma?",opts=["Where is grandma?","Who is grandma?","When is grandma?","How is grandma?"],en="Where is grandma?",why="You heard {{где}}, where."),
 dict(k="listen",tag="👂 Listening",q="Listen. What is being asked?",say="Когда' конце'рт?",a="When is the concert?",opts=["When is the concert?","Where is the concert?","What is the concert?","Who is the concert?"],en="When is the concert?",why="You heard {{когда'}}, when."),
 dict(k="type",tag="🛢️ King of the Hill",s="___ э'то? Э'то Ха'нк.",base="who",a="Кто",en="Who is this? This is Hank.",why="{{Кто}} for a person."),
 dict(k="type",tag="🪐 Metroid",s="___ э'то? Э'то пла'нета.",base="what",a="Что",en="What is this? This is a planet.",why="{{Что}} for a thing."),
 dict(k="type",tag="👪 Family",s="___ ты? В Москве'.",base="where",a="Где",en="Where are you? In Moscow.",why="{{Где}} asks for a place. Remember в Москве' from lesson 1."),
 dict(k="type",tag="💬 Chat",s="___ дела'? Хорошо'.",base="how",a="Как",en="How are you? Good.",why="{{Как дела'?}}")
 ])

L10 = dict(id=10, title="Я не хочу': saying no", pattern="не goes right before the word", week=W,
 blurb="Say what you do not want, love or can do. Put не before the verb.",
 tags=["Groceries","Castlevania","Fallout","Synthwave"], hintLabel="Task",
 learn=[
"""<div class='card'><h2>Not: не</h2>
<p>To say <i>not</i>, put {{не}} right before the word you are negating. Nothing else changes.</p>
<p class='big'>{{Я не хочу' пить во'ду.|p}}</p>
<p class='muted'>I do not want to drink water.</p></div>""",
"""<div class='card'><h2>Yes and no, and more examples</h2>
<table><tr><th>Positive</th><th>Negative</th></tr>
<tr><td>{{Я хочу'.}}</td><td>{{Я не хочу'.|p}}</td></tr>
<tr><td>{{Я люблю' ры'бу.}}</td><td>{{Я не люблю' ры'бу.|p}}</td></tr>
<tr><td>{{Я могу'.}}</td><td>{{Я не могу'.|p}}</td></tr>
<tr><td>{{Я смотрю' сериа'л.}}</td><td>{{Я не смотрю' сериа'л.|p}}</td></tr></table>
<p>{{Да}} is yes. {{Нет}} is no. {{Да|p}} {{Нет|p}}</p></div>""",
"""<div class='card'><h2>не before a noun</h2>
<p>The same word works before a noun to say “this is not a …”.</p>
<ul class='tight'><li>{{Э'то не ко'шка.|p}} <span class='muted'>This is not a cat.</span></li>
<li>{{Э'то не за'мок.|p}} <span class='muted'>This is not a castle.</span></li></ul>
<div class='note'>{{не}} and {{нет}} look alike but do different jobs. {{нет}} is the answer “no”. {{не}} goes inside the sentence.</div></div>"""],
 wordsTitle="Hear the pattern", wordsSub="Tap ▶ next to the positive, then the negative.", wordCols=["Positive","Negative"],
 words=[["хочу'","не хочу'","I want · I do not want"],["люблю'","не люблю'","I love · I do not love"],["могу'","не могу'","I can · I cannot"],
        ["смотрю'","не смотрю'","I watch · I do not watch"],["слу'шаю","не слу'шаю","I listen · I do not listen"],["да","нет","yes · no"]],
 ex=[
 dict(k="pick",tag="🥤 Groceries",s="Я не хочу' пить во'ду.",base="Pick the English meaning",a="I do not want to drink water.",opts=["I want to drink water.","I do not want to drink water.","I cannot drink water.","I do not love water."],en="I do not want to drink water.",why="{{не хочу'}} means I do not want."),
 dict(k="pick",tag="🐟 Groceries",s="Я не люблю' ры'бу.",base="Pick the English meaning",a="I do not like fish.",opts=["I like fish.","I do not like fish.","I do not want fish.","I see fish."],en="I do not like fish.",why="{{не люблю'}} means I do not love or like."),
 dict(k="pick",tag="👵 Family",s="Я не могу' говори'ть по-ру'сски.",base="Pick the English meaning",a="I cannot speak Russian.",opts=["I can speak Russian.","I cannot speak Russian.","I want to speak Russian.","I love Russian."],en="I cannot speak Russian.",why="{{не могу'}} means I cannot."),
 dict(k="pick",tag="🐈 Basics",s="Э'то не ко'шка.",base="Pick the English meaning",a="This is not a cat.",opts=["This is a cat.","This is not a cat.","This is not a game.","I have a cat."],en="This is not a cat.",why="{{не}} before the noun: not a cat."),
 dict(k="pick",tag="🧛 Castlevania Nocturne",s="Я не смотрю' сериа'л.",base="Pick the English meaning",a="I am not watching the series.",opts=["I am watching the series.","I am not watching the series.","I do not want the series.","I am not listening to the series."],en="I am not watching the series.",why="{{не смотрю'}}: I do not watch."),
 dict(k="pick",tag="🌃 Synthwave",s="Я ___ слу'шаю му'зыку.",base="I do not listen",a="не",opts=["не","нет","да"],en="I do not listen to music.",why="{{не}} goes right before the verb. {{нет}} is the answer no."),
 dict(k="pick",tag="🧛 Castlevania",s="Э'то ___ за'мок.",base="This is not",a="не",opts=["не","нет","да"],en="This is not a castle.",why="{{не}} before the noun."),
 dict(k="pick",tag="🥤 Groceries",s="Я ___ хочу' пить.",base="I do not want",a="не",opts=["не","нет","да"],en="I do not want to drink.",why="{{не хочу'}}."),
 dict(k="listen",tag="👂 Listening",q="Listen. Do I want water?",say="Я не хочу' пить во'ду.",a="No, I do not want water.",opts=["Yes, I want water.","No, I do not want water.","I can drink water.","I love water."],en="I do not want to drink water.",why="You heard {{не хочу'}}."),
 dict(k="listen",tag="👂 Listening",q="Listen. Is it a castle?",say="Э'то не за'мок.",a="No, it is not a castle.",opts=["Yes, it is a castle.","No, it is not a castle.","I want a castle.","I have a castle."],en="This is not a castle.",why="You heard {{не за'мок}}."),
 dict(k="type",tag="☢️ Fallout",s="___, я не хочу'.",base="no",a="Нет",en="No, I do not want to.",why="{{Нет}} is the answer no."),
 dict(k="type",tag="🐈 Basics",s="___, у меня' есть ко'шка.",base="yes",a="Да",en="Yes, I have a cat.",why="{{Да}} is yes. Callback to lesson 2."),
 dict(k="type",tag="🧛 Castlevania Nocturne",s="Я ___ хочу' смотре'ть сериа'л.",base="not",a="не",en="I do not want to watch the series.",why="{{не}} before the verb."),
 dict(k="type",tag="📚 Reading",s="Я ___ могу' чита'ть.",base="not",a="не",en="I cannot read.",why="{{не могу'}}."),
 dict(k="type",tag="🐈 Basics",s="Э'то ___ ко'шка.",base="not",a="не",en="This is not a cat.",why="{{не}} before the noun.")
 ])

json.dump(dict(lessons=[L1,L2,L3,L4,L5,L6,L7,L8,L9,L10]), open("data/lessons.json","w"), ensure_ascii=False, indent=1)
print("wrote", 10, "lessons")
