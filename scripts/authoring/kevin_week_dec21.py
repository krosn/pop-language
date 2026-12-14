#!/usr/bin/env python3
"""Kevin's "Week of Dec 21" collection (5 lessons). Run: python3 scripts/authoring/kevin_week_dec21.py, then scripts/build_audio.py."""
from common import *

# ------------------------------------------------------------ 1. one and two
O3 = ["оди'н", "одна'", "одно'"]
T2 = ["два", "две"]
write("ru", "odin-odna-dva",
 title="Оди'н, одна', одно': one and two", pattern="Оди'н / одна' / одно' and два / две",
 blurb="Count one and two with Hank Hill's pickup, a Nuka-Cola bottle and a Castlevania castle.",
 tags=["King of the Hill","Fallout","Castlevania","Pop punk","Disney"], hintLabel="Word",
 learn=[
 card("One has three forms", """<p>Numbers care about gender, just like {{мой / моя' / моё}}. The word for <b>one</b> matches the noun.</p>
<table><tr><th>Noun</th><th>One</th><th>Example</th></tr>
<tr><td>masculine</td><td>{{оди'н}}</td><td>{{оди'н пика'п|p}}</td></tr>
<tr><td>feminine</td><td>{{одна'}}</td><td>{{одна' гита'ра|p}}</td></tr>
<tr><td>neuter</td><td>{{одно'}}</td><td>{{одно' мо'ре|p}}</td></tr></table>"""),
 card("Two has only two forms", """<p><b>Two</b> splits only two ways: {{два}} for masculine and neuter, {{две}} for feminine.</p>
<ul class='tight'><li>{{два за'мка|p}} <span class='muted'>two castles (masculine)</span></li>
<li>{{два мо'ря|p}} <span class='muted'>two seas (neuter)</span></li>
<li>{{две гита'ры|p}} <span class='muted'>two guitars (feminine)</span></li></ul>"""),
 card("The noun changes after two", """<p>Notice that {{за'мок}} became {{за'мка}}, and {{гита'ра}} became {{гита'ры}}. After 2, 3 and 4 the noun looks like it does after {{нет}}. You do not need to build these yet. Just copy what you see in the examples.</p>
<div class='note'>Today the only job is picking the right word for one or two. Ask yourself: is the noun masculine, feminine or neuter?</div>""")],
 wordsTitle="One and two", wordsSub="Tap ▶ to hear both. Compare the number words in each row.", wordCols=["One","Two"],
 words=[["оди'н за'мок","два за'мка","castle · Castlevania"],["оди'н пика'п","два пика'па","pickup · King of the Hill"],
  ["оди'н альбо'м","два альбо'ма","album · Pop punk"],["одна' игра'","две игры'","game"],
  ["одна' пе'сня","две пе'сни","song · Synthwave"],["одна' гита'ра","две гита'ры","guitar · Paramore"],
  ["одна' буты'лка","две буты'лки","bottle · Fallout"],["одна' ко'шка","две ко'шки","cat · Disney"],
  ["одно' мо'ре","два мо'ря","sea · Disney"],["одно' яйцо'","два яйца'","egg · Groceries"]],
 ex=[
 pick("📺 King of the Hill","У Хэ'нка ___ пика'п.","оди'н",O3,"Hank has one pickup.","{{пика'п}} is masculine, so {{оди'н}}.","Pick the form of one"),
 pick("☢️ Fallout","На столе' ___ буты'лка «Ну'ка-Ко'ла».","одна'",O3,"There is one bottle of Nuka-Cola on the table.","{{буты'лка}} is feminine, so {{одна'}}.","Pick the form of one"),
 pick("🥚 Groceries","На ку'хне ___ яйцо'.","одно'",O3,"There is one egg in the kitchen.","{{яйцо'}} is neuter, so {{одно'}}.","Pick the form of one"),
 pick("🧛 Castlevania","На ка'рте ___ за'мка.","два",T2,"There are two castles on the map.","{{за'мок}} is masculine, so {{два}}. The noun becomes {{за'мка}} after two.","Pick the form of two"),
 pick("🎸 Pop punk","У Па'трика ___ гита'ры.","две",T2,"Patrick has two guitars.","{{гита'ра}} is feminine, so {{две}}: {{две гита'ры}}.","Pick the form of two"),
 listen("👂 Listening","Listen. What did you hear?","У меня' одна' гита'ра.","У меня' одна' гита'ра.",["У меня' одна' гита'ра.","У меня' оди'н пика'п.","У меня' одно' яйцо'.","У меня' две гита'ры."],"I have one guitar.","You heard {{одна'}} with {{гита'ра}}."),
 typ("🎸 Pop punk","У меня' ___ альбо'м.","оди'н","I have one album.","{{альбо'м}} is masculine, so {{оди'н}}.","Type the form of one"),
 pick("🧞 Disney","На ка'рте ___ мо'ре.","одно'",O3,"There is one sea on the map.","{{мо'ре}} is neuter, so {{одно'}}.","Pick the form of one"),
 pick("🌃 Synthwave","На ди'ске ___ пе'сни.","две",T2,"There are two songs on the disc.","{{пе'сня}} is feminine, so {{две}}: {{две пе'сни}}.","Pick the form of two"),
 typ("📺 King of the Hill","У Хэ'нка ___ пика'па.","два","Hank has two pickups.","{{пика'п}} is masculine, so {{два}}: {{два пика'па}}.","Type the form of two"),
 pick("🧞 Disney","У Мари' ___ ко'шка.","одна'",O3,"Marie has one cat.","{{ко'шка}} is feminine, so {{одна'}}.","Pick the form of one"),
 pick("🧛 Castlevania","В игре' ___ за'мок.","оди'н",O3,"There is one castle in the game.","{{за'мок}} is masculine, so {{оди'н}}.","Pick the form of one"),
 listen("👂 Listening","Listen. What did you hear?","У меня' две пе'сни.","У меня' две пе'сни.",["У меня' две пе'сни.","У меня' два за'мка.","У меня' одна' пе'сня.","У меня' одно' мо'ре."],"I have two songs.","You heard {{две}} with {{пе'сни}}."),
 typ("🎮 Games","У меня' ___ но'вая игра'.","одна'","I have one new game.","{{игра'}} is feminine, so {{одна'}}.","Type the form of one"),
 typ("🥚 Groceries","В холоди'льнике ___ яйцо'.","одно'","There is one egg in the fridge.","{{яйцо'}} is neuter, so {{одно'}}.","Type the form of one"),
 ])

# ------------------------------------------------------------ 2. days of the week
write("ru", "dni-nedeli",
 title="В пя'тницу: on a day", pattern="в + day of the week (в пя'тницу, во вто'рник)",
 blurb="Say what you do on Friday, Saturday and the rest. Concerts, game releases and movie nights included.",
 tags=["Taskmaster","Pop punk","Synthwave","Expedition 33","Family"], hintLabel="Word",
 learn=[
 card("The seven days", """<p>Days are not capitalized in Russian. Learn the loud syllable of each one.</p>
<ul class='tight'><li>{{понеде'льник|p}} · {{вто'рник|p}} · {{среда'|p}} · {{четве'рг|p}}</li>
<li>{{пя'тница|p}} · {{суббо'та|p}} · {{воскресе'нье|p}}</li></ul>"""),
 card("On a day: в + day", """<p>To say <b>on</b> a day, put {{в}} before it. Masculine days and {{воскресе'нье}} do not change at all.</p>
<ul class='tight'><li>{{в понеде'льник|p}} <span class='muted'>on Monday</span></li>
<li>{{в четве'рг|p}} <span class='muted'>on Thursday</span></li>
<li>{{в воскресе'нье|p}} <span class='muted'>on Sunday</span></li>
<li>{{во вто'рник|p}} <span class='muted'>on Tuesday, with {{во}} because {{в вт}} is hard to say</span></li></ul>"""),
 card("Feminine days: -а becomes -у", """<p>You already know this from {{Я люблю' му'зыку}}: feminine {{-а}} becomes {{-у}}.</p>
<ul class='tight'><li>{{в пя'тницу|p}} <span class='muted'>on Friday</span></li>
<li>{{в суббо'ту|p}} <span class='muted'>on Saturday</span></li>
<li>{{в сре'ду|p}} <span class='muted'>on Wednesday</span></li></ul>
<div class='note'>Watch {{среда'}}: the loud syllable jumps to the front, {{в сре'ду}}, like {{вода'}} and {{во'ду}}.</div>""")],
 wordsTitle="Days and on a day", wordsSub="Tap ▶ to hear the day, then the way to say on that day.", wordCols=["Day","On that day"],
 words=[["понеде'льник","в понеде'льник","Monday"],["вто'рник","во вто'рник","Tuesday"],["среда'","в сре'ду","Wednesday · jumps"],
  ["четве'рг","в четве'рг","Thursday"],["пя'тница","в пя'тницу","Friday"],["суббо'та","в суббо'ту","Saturday"],
  ["воскресе'нье","в воскресе'нье","Sunday"],["сего'дня","сего'дня","today · no в"],["за'втра","за'втра","tomorrow · no в"],["вчера'","вчера'","yesterday · no в"]],
 ex=[
 pick("📺 Taskmaster","Мы смо'трим «Таскма'стер» ___.","в понеде'льник",["в понеде'льник","в понеде'льника","в понеде'льнике"],"We watch Taskmaster on Monday.","Masculine days stay as they are: {{в понеде'льник}}.","Pick how to say on the day"),
 pick("🎸 Pop punk","У меня' конце'рт ___.","в пя'тницу",["в пя'тницу","в пя'тница","в пя'тнице"],"I have a concert on Friday.","{{пя'тница}} is feminine: {{-а}} becomes {{-у}}, so {{в пя'тницу}}.","Pick how to say on the day"),
 pick("👪 Family","Я до'ма ___.","в воскресе'нье",["в воскресе'нье","в воскресе'нью","в воскресе'нья"],"I am home on Sunday.","{{воскресе'нье}} stays the same after {{в}}.","Pick how to say on the day"),
 pick("🎮 Expedition 33","Но'вая игра' выхо'дит ___.","в сре'ду",["в сре'ду","в среда'","в среду'"],"The new game comes out on Wednesday.","{{среда'}} becomes {{сре'ду}}, and the loud syllable jumps to the front.","Pick how to say on the day"),
 pick("🌃 Synthwave","Я слу'шаю му'зыку ___.","во вто'рник",["во вто'рник","в вто'рник","во вто'рника"],"I listen to music on Tuesday.","Use {{во}} before {{вто'рник}}, because {{в вт}} is hard to say.","Pick how to say on the day"),
 listen("👂 Listening","Listen. What did you hear?","В понеде'льник мы игра'ем.","В понеде'льник мы игра'ем.",["В понеде'льник мы игра'ем.","В пя'тницу мы игра'ем.","В сре'ду мы игра'ем.","В воскресе'нье мы игра'ем."],"On Monday we play.","You heard {{В понеде'льник}}."),
 typ("🎬 Movies","Мы идём в кино' ___.","в пя'тницу","We are going to the movies on Friday.","{{пя'тница}} becomes {{пя'тницу}}.","пя'тница"),
 pick("🎸 Pop punk","Но'вый альбо'м выхо'дит ___.","в четве'рг",["в четве'рг","в четве'рга","в четве'рге"],"The new album comes out on Thursday.","{{четве'рг}} is masculine and does not change.","Pick how to say on the day"),
 listen("👂 Listening","Listen. What did you hear?","Во вто'рник мы смо'трим «Таскма'стер».","Во вто'рник мы смо'трим «Таскма'стер».",["Во вто'рник мы смо'трим «Таскма'стер».","В четве'рг мы смо'трим «Таскма'стер».","В суббо'ту мы смо'трим «Таскма'стер».","В сре'ду мы смо'трим «Таскма'стер»."],"On Tuesday we watch Taskmaster.","You heard {{Во вто'рник}}."),
 typ("👪 Family","Мы до'ма ___.","в сре'ду","We are home on Wednesday.","{{среда'}} becomes {{сре'ду}}. The loud syllable jumps to the front.","среда'"),
 typ("👪 Family","Я отдыха'ю ___.","в воскресе'нье","I rest on Sunday.","{{воскресе'нье}} stays the same.","воскресе'нье"),
 pick("🎸 Pop punk","Мы идём на конце'рт ___.","в суббо'ту",["в суббо'ту","в суббо'та","в суббо'те"],"We are going to a concert on Saturday.","{{суббо'та}} becomes {{суббо'ту}}.","Pick how to say on the day"),
 pick("🌃 Synthwave","У нас репети'ция ___.","во вто'рник",["во вто'рник","в вто'рник","во вто'рнику"],"We have a rehearsal on Tuesday.","{{во вто'рник}}, with {{во}}.","Pick how to say on the day"),
 typ("🎮 Games","Мы игра'ем ___.","в суббо'ту","We play on Saturday.","{{суббо'та}} becomes {{суббо'ту}}.","суббо'та"),
 pick("📚 Basics","У меня' экза'мен ___.","в понеде'льник",["в понеде'льник","в понеде'льника","в понеде'льнике"],"I have an exam on Monday.","Masculine days stay the same.","Pick how to say on the day"),
 ])

# ------------------------------------------------------------ 3. I / you / he verbs
write("ru", "ty-chitaesh",
 title="Я чита'ю, ты чита'ешь: I, you, he", pattern="Present tense -ать verbs: я -ю, ты -ешь, он -ет",
 blurb="Say what you, a friend and Belle do. Reading, playing, listening and thinking with Patrick Stump and Hank Hill.",
 tags=["Pop punk","King of the Hill","Disney","Synthwave","Basics"], hintLabel="Verb",
 learn=[
 card("Three endings for most verbs", """<p>Many common verbs end in {{-ать}}. Take off {{-ть}} and add one of three endings.</p>
<table><tr><th>Who</th><th>Ending</th><th>Example</th></tr>
<tr><td>я <span class='muted'>I</span></td><td>{{-ю}}</td><td>{{Я чита'ю.|p}}</td></tr>
<tr><td>ты <span class='muted'>you</span></td><td>{{-ешь}}</td><td>{{Ты чита'ешь.|p}}</td></tr>
<tr><td>он, она' <span class='muted'>he, she</span></td><td>{{-ет}}</td><td>{{Он чита'ет.|p}}</td></tr></table>"""),
 card("The loud syllable stays put", """<p>Good news: the stress does not move. If the verb is loud on {{ду'}}, it stays loud there in all three forms.</p>
<ul class='tight'><li>{{ду'мать|p}} → {{ду'маю|p}} · {{ду'маешь|p}} · {{ду'мает|p}}</li>
<li>{{игра'ть|p}} → {{игра'ю|p}} · {{игра'ешь|p}} · {{игра'ет|p}}</li></ul>"""),
 card("Real sentences", """<ul class='tight'><li>{{Я слу'шаю му'зыку.|p}} <span class='muted'>I listen to music.</span></li>
<li>{{Что ты де'лаешь?|p}} <span class='muted'>What are you doing?</span></li>
<li>{{Бе'лль чита'ет кни'гу.|p}} <span class='muted'>Belle reads a book.</span></li></ul>
<div class='note'>You will often hear {{Что ты де'лаешь?}} on the phone from relatives. Now you can answer: {{Я чита'ю.}}</div>""")],
 wordsTitle="Ten verbs", wordsSub="Tap ▶ to hear the verb, then I, you and he.", wordCols=["Verb","я · ты · он"],
 words=[["игра'ть","игра'ю · игра'ешь · игра'ет","to play"],["слу'шать","слу'шаю · слу'шаешь · слу'шает","to listen"],["чита'ть","чита'ю · чита'ешь · чита'ет","to read"],
  ["зна'ть","зна'ю · зна'ешь · зна'ет","to know"],["ду'мать","ду'маю · ду'маешь · ду'мает","to think"],["де'лать","де'лаю · де'лаешь · де'лает","to do, make"],
  ["гуля'ть","гуля'ю · гуля'ешь · гуля'ет","to walk"],["отдыха'ть","отдыха'ю · отдыха'ешь · отдыха'ет","to rest"],
  ["за'втракать","за'втракаю · за'втракаешь · за'втракает","to have breakfast"],["ужи'нать","ужи'наю · ужи'наешь · ужи'нает","to have dinner"]],
 ex=[
 pick("🌃 Synthwave","Я ___ му'зыку.","слу'шаю",["слу'шаю","слу'шаешь","слу'шает"],"I listen to music.","{{Я}} goes with {{-ю}}: {{слу'шаю}}.","Pick the ending"),
 pick("🎸 Pop punk","Ты ___ э'ту пе'сню?","зна'ешь",["зна'ю","зна'ешь","зна'ет"],"Do you know this song?","{{Ты}} goes with {{-ешь}}: {{зна'ешь}}.","Pick the ending"),
 pick("📺 King of the Hill","Хэнк ___ в гараже'.","отдыха'ет",["отдыха'ю","отдыха'ешь","отдыха'ет"],"Hank rests in the garage.","{{Хэнк}} is he, so {{-ет}}: {{отдыха'ет}}.","Pick the ending"),
 pick("🍽️ Groceries","Я ___ ме'ню.","чита'ю",["чита'ю","чита'ешь","чита'ет"],"I read the menu.","{{Я}} goes with {{-ю}}.","Pick the ending"),
 pick("🧠 Basics","Что ты ___?","ду'маешь",["ду'маю","ду'маешь","ду'мает"],"What do you think?","{{ты}} goes with {{-ешь}}.","Pick the ending"),
 listen("👂 Listening","Listen. What did you hear?","Я зна'ю э'ту пе'сню.","Я зна'ю э'ту пе'сню.",["Я зна'ю э'ту пе'сню.","Ты зна'ешь э'ту пе'сню.","Он зна'ет э'ту пе'сню.","Она' зна'ет э'ту пе'сню."],"I know this song.","You heard {{Я зна'ю}}."),
 pick("🧞 Disney","Бе'лль ___ кни'гу.","чита'ет",["чита'ю","чита'ешь","чита'ет"],"Belle reads a book.","{{Бе'лль}} is she, so {{-ет}}.","Pick the ending"),
 typ("🎸 Pop punk","игра'ть: я ___ на гита'ре.","игра'ю","I play the guitar.","{{я}} goes with {{-ю}}: {{игра'ю}}.","игра'ть"),
 pick("🎸 Fall Out Boy","Пэ'трик Стамп ___ на гита'ре.","игра'ет",["игра'ю","игра'ешь","игра'ет"],"Patrick Stump plays the guitar.","{{Пэ'трик}} is he, so {{-ет}}.","Pick the ending"),
 pick("🍳 Groceries","Где ты ___?","за'втракаешь",["за'втракаю","за'втракаешь","за'втракает"],"Where do you have breakfast?","{{ты}} goes with {{-ешь}}.","Pick the ending"),
 listen("👂 Listening","Listen. What did you hear?","Он игра'ет на гита'ре.","Он игра'ет на гита'ре.",["Он игра'ет на гита'ре.","Я игра'ю на гита'ре.","Ты игра'ешь на гита'ре.","Она' игра'ет на гита'ре."],"He plays the guitar.","You heard {{Он игра'ет}}."),
 typ("🧞 Disney","чита'ть: ты ___ э'ту кни'гу?","чита'ешь","Are you reading this book?","{{ты}} goes with {{-ешь}}.","чита'ть"),
 pick("🧠 Basics","Я не ___.","зна'ю",["зна'ю","зна'ешь","зна'ет"],"I do not know.","{{я}} goes with {{-ю}}: {{Я не зна'ю.}}","Pick the ending"),
 typ("🌃 Synthwave","ду'мать: он ___ о му'зыке.","ду'мает","He thinks about music.","{{он}} goes with {{-ет}}: {{ду'мает}}.","ду'мать"),
 pick("🧞 Disney","Она' ___ в па'рке.","гуля'ет",["гуля'ю","гуля'ешь","гуля'ет"],"She walks in the park.","{{она'}} goes with {{-ет}}.","Pick the ending"),
 ])

# ------------------------------------------------------------ 4. where vs where to
write("ru", "gde-kuda",
 title="Москве' или Москву'?: where or where to", pattern="Где? в + -е  vs  Куда? в + -у",
 blurb="Be in a place or go to a place. Pyaterochka, Disneyland and Castlevania's castle show the difference.",
 tags=["Castlevania","Disney","Groceries","Synthwave","Moscow"], hintLabel="Place",
 learn=[
 card("Be there or go there", """<p>Two questions, two endings. {{Где?|p}} asks where something <b>is</b>. {{Куда'?|p}} asks where you are <b>going</b>.</p>
<ul class='tight'><li>{{Моя' ба'бушка в Москве'.|p}} <span class='muted'>My grandma is in Moscow.</span></li>
<li>{{Я е'ду в Москву'.|p}} <span class='muted'>I am going to Moscow.</span></li></ul>
<p>You know the first one already: {{в}} + {{-е}} from lesson 1.</p>"""),
 card("Going: feminine -а becomes -у", """<p>For <b>going</b>, a feminine noun ending in {{-а}} changes to {{-у}}, the same -а → -у as {{Я люблю' му'зыку}}.</p>
<table><tr><th>Where? (-е)</th><th>Where to? (-у)</th></tr>
<tr><td>{{в шко'ле|p}}</td><td>{{в шко'лу|p}}</td></tr>
<tr><td>{{в «Пятёрочке»|p}}</td><td>{{в «Пятёрочку»|p}}</td></tr>
<tr><td>{{в библиоте'ке|p}}</td><td>{{в библиоте'ку|p}}</td></tr></table>"""),
 card("Going: everything else stays", """<p>Masculine and neuter places do not change at all when you go. Only the question tells you which you mean.</p>
<table><tr><th>Where? (-е)</th><th>Where to? (no change)</th></tr>
<tr><td>{{в за'мке|p}}</td><td>{{в за'мок|p}}</td></tr>
<tr><td>{{в Диснейле'нде|p}}</td><td>{{в Диснейле'нд|p}}</td></tr></table>
<div class='note'>{{кино'}} and {{метро'}} never change, so {{в кино'}} means both.</div>""")],
 wordsTitle="Places", wordsSub="Tap ▶ to hear where something is, then where you go.", wordCols=["Где? (-е)","Куда'? (-у or same)"],
 words=[["в Москве'","в Москву'","Moscow"],["в кварти'ре","в кварти'ру","apartment"],["в «Пятёрочке»","в «Пятёрочку»","grocery chain"],
  ["в библиоте'ке","в библиоте'ку","library · Disney"],["в шко'ле","в шко'лу","school"],["в «Ма'гните»","в «Ма'гнит»","grocery chain · same"],
  ["в за'мке","в за'мок","castle · Castlevania · same"],["в Диснейле'нде","в Диснейле'нд","Disneyland · same"],
  ["в клу'бе","в клуб","club · Synthwave · same"],["в кино'","в кино'","cinema · same"]],
 ex=[
 pick("🏠 Moscow","Моя' ба'бушка в ___.","Москве'",["Москве'","Москву'","Москва'"],"My grandma is in Moscow.","She is there, so {{-е}}: {{в Москве'}}.","Where? (be there)"),
 pick("🏠 Moscow","Мы е'дем в ___.","Москву'",["Москву'","Москве'","Москва'"],"We are going to Moscow.","Going to a feminine place: {{-а}} becomes {{-у}}.","Where to? (go there)"),
 pick("🥔 Groceries","Я иду' в ___.","«Ма'гнит»",["«Ма'гнит»","«Ма'гните»","«Ма'гниту»"],"I am going to Magnit.","Masculine places do not change when you go.","Where to? (go there)"),
 pick("🧛 Castlevania","Дра'кула в ___.","за'мке",["за'мке","за'мок","за'мку"],"Dracula is in the castle.","He is there, so {{-е}}: {{в за'мке}}.","Where? (be there)"),
 pick("🧞 Disney","Бе'лль идёт в ___.","библиоте'ку",["библиоте'ку","библиоте'ке","библиоте'ка"],"Belle is going to the library.","She is going, so {{-а}} becomes {{-у}}.","Where to? (go there)"),
 pick("🧞 Disney","Мы е'дем в ___.","Диснейле'нд",["Диснейле'нд","Диснейле'нде","Диснейле'нду"],"We are going to Disneyland.","Masculine place, going: no change.","Where to? (go there)"),
 pick("🧞 Disney","Ми'кки Маус в ___.","Диснейле'нде",["Диснейле'нде","Диснейле'нд","Диснейле'нду"],"Mickey Mouse is in Disneyland.","He is there, so {{-е}}.","Where? (be there)"),
 listen("👂 Listening","Listen. What did you hear?","Мы идём в «Пятёрочку».","Мы идём в «Пятёрочку».",["Мы идём в «Пятёрочку».","Ма'ма в «Пятёрочке».","Мы идём в «Ма'гнит».","Мы идём в шко'лу."],"We are going to Pyaterochka.","You heard {{«Пятёрочку»}}, with -у."),
 pick("🥔 Groceries","Ма'ма в ___.","«Пятёрочке»",["«Пятёрочке»","«Пятёрочку»","«Пятёрочка»"],"Mom is in Pyaterochka.","She is there, so {{-е}}.","Where? (be there)"),
 pick("🧛 Castlevania","Ри'хтер идёт в ___.","за'мок",["за'мок","за'мке","за'мку"],"Richter is going into the castle.","Going to a masculine place: no change.","Where to? (go there)"),
 typ("🏠 Basics","Мы е'дем в ___.","кварти'ру","We are driving to the apartment.","Going to a feminine place: {{кварти'ра}} becomes {{кварти'ру}}.","кварти'ра"),
 pick("🌃 Synthwave","Музыка'нт в ___.","клу'бе",["клу'бе","клуб","клу'бу"],"The musician is in the club.","He is there, so {{-е}}.","Where? (be there)"),
 pick("🌃 Synthwave","Я иду' в ___.","клуб",["клуб","клу'бе","клу'бу"],"I am going to the club.","Going to a masculine place: no change.","Where to? (go there)"),
 listen("👂 Listening","Listen. What did you hear?","Ба'бушка в Москве'.","Ба'бушка в Москве'.",["Ба'бушка в Москве'.","Ба'бушка е'дет в Москву'.","Ба'бушка в шко'ле.","Ба'бушка идёт в шко'лу."],"Grandma is in Moscow.","You heard {{в Москве'}}, with -е."),
 pick("📚 Basics","Я иду' в ___.","шко'лу",["шко'лу","шко'ле","шко'ла"],"I am going to school.","Going to a feminine place: {{-а}} becomes {{-у}}.","Where to? (go there)"),
 ])

# ------------------------------------------------------------ 5. directions
D3 = ["нале'во", "напра'во", "пря'мо"]
write("ru", "nalevo-napravo",
 title="Нале'во, напра'во, пря'мо: directions", pattern="Иди' нале'во / напра'во / пря'мо",
 blurb="Left, right, straight, back. Tell Samus where to go and find your way to the nearest Pyaterochka.",
 tags=["Metroid","Castlevania","Fallout","Moscow","Groceries"], hintLabel="Word",
 learn=[
 card("Three ways to go", """<p>Directions are single words with no endings to worry about. Put {{Иди'}} (go) in front.</p>
<ul class='tight'><li>{{Иди' нале'во.|p}} <span class='muted'>Go left.</span></li>
<li>{{Иди' напра'во.|p}} <span class='muted'>Go right.</span></li>
<li>{{Иди' пря'мо.|p}} <span class='muted'>Go straight.</span></li></ul>"""),
 card("Ты or вы", """<p>With a friend, use {{Иди'}}. With an adult you do not know well, or with more than one person, use {{Иди'те}}.</p>
<ul class='tight'><li>{{Иди' нале'во, Са'мус!|p}} <span class='muted'>to a friend</span></li>
<li>{{Иди'те нале'во.|p}} <span class='muted'>polite, or to a group</span></li></ul>
<div class='note'>You will hear {{Иди'те пря'мо}} when you ask a stranger in Moscow for help.</div>"""),
 card("Near, far, back, up, down", """<ul class='tight'><li>{{Магази'н бли'зко.|p}} <span class='muted'>The store is close.</span></li>
<li>{{Метро' далеко'.|p}} <span class='muted'>The metro is far.</span></li>
<li>{{Иди' наза'д.|p}} <span class='muted'>Go back.</span></li>
<li>{{Иди' вверх.|p}} · {{Иди' вниз.|p}} <span class='muted'>Go up, go down.</span></li></ul>""")],
 wordsTitle="Direction words", wordsSub="Tap ▶ to hear each word and a short sentence.", wordCols=["Word","Example"],
 words=[["нале'во","Иди' нале'во.","left · Metroid"],["напра'во","Иди' напра'во.","right"],["пря'мо","Иди' пря'мо.","straight"],
  ["наза'д","Иди' наза'д.","back"],["вверх","Иди' вверх.","up · Castlevania"],["вниз","Иди' вниз.","down"],
  ["бли'зко","Магази'н бли'зко.","close"],["далеко'","Метро' далеко'.","far"],["здесь","Я здесь.","here"],["там","Убе'жище там.","there · Fallout"]],
 ex=[
 pick("🪐 Metroid","Са'мус, иди' ___!","нале'во",D3,"Samus, go left!","{{нале'во}} means to the left.","Samus, go LEFT"),
 pick("🧛 Castlevania","Иди' ___, и ты в за'мке.","пря'мо",D3,"Go straight and you are in the castle.","{{пря'мо}} means straight ahead.","Go STRAIGHT and you are in the castle"),
 pick("🪐 Metroid","Иди' ___: там ко'мната сохране'ния.","напра'во",D3,"Go right: the save room is there.","{{напра'во}} means to the right.","Go RIGHT: the save room is there"),
 listen("👂 Listening","Listen. Where do I go?","Иди' нале'во.","Иди' нале'во.",["Иди' нале'во.","Иди' напра'во.","Иди' пря'мо.","Иди' наза'д."],"Go left.","You heard {{нале'во}}."),
 pick("☢️ Fallout","Убе'жище ___.","далеко'",["далеко'","бли'зко","здесь"],"The vault is far.","{{далеко'}} means far.","The vault is FAR"),
 pick("🧛 Castlevania","Бельмо'нт, ___!","наза'д",["наза'д","пря'мо","там"],"Belmont, back!","{{наза'д}} means back.","Belmont, BACK!"),
 typ("🪐 Metroid","RIGHT: Иди' ___!","напра'во","Go right!","{{напра'во}} means to the right.","Type the direction"),
 pick("🥔 Groceries","«Пятёрочка» о'чень ___.","бли'зко",["бли'зко","далеко'","нале'во"],"The Pyaterochka is very close.","{{бли'зко}} means close.","The Pyaterochka is very CLOSE"),
 listen("👂 Listening","Listen. Where do I go?","Иди' пря'мо.","Иди' пря'мо.",["Иди' пря'мо.","Иди' нале'во.","Иди' напра'во.","Иди' наза'д."],"Go straight.","You heard {{пря'мо}}."),
 pick("🚀 Outer Worlds","Капита'н, иди' ___!","нале'во",D3,"Captain, go left!","{{нале'во}} means to the left.","Captain, go LEFT"),
 typ("🧛 Castlevania","STRAIGHT: Иди' ___!","пря'мо","Go straight!","{{пря'мо}} means straight ahead.","Type the direction"),
 typ("🚇 Moscow","FAR: Метро' ___.","далеко'","The metro is far.","{{далеко'}} means far.","Type the direction"),
 pick("☢️ Fallout","Иди' ___: там убе'жище.","напра'во",D3,"Go right: the vault is there.","{{напра'во}} means to the right.","Go RIGHT: the vault is there"),
 pick("🧛 Castlevania","Иди' ___!","вверх",["вверх","вниз","наза'д"],"Go up!","{{вверх}} means up.","Go UP"),
 listen("👂 Listening","Listen. Where is the store?","Магази'н бли'зко.","Магази'н бли'зко.",["Магази'н бли'зко.","Магази'н далеко'.","Магази'н там.","Магази'н здесь."],"The store is close.","You heard {{бли'зко}}."),
 ])
