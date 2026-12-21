#!/usr/bin/env python3
"""Kevin's Week of Dec 28 lessons. Run: python3 scripts/authoring/kevin_week_dec28.py, then scripts/build_audio.py."""
from common import *

# ---------------------------------------------------------------- 1. time
CH = ["час", "часа'", "часо'в"]
H1 = "Pick the word"
write("ru", "vo-skolko",
 title="Во ско'лько?: at what time", pattern="в + hour: в час, в два часа', в пять часо'в",
 blurb="Say when the show, the concert or the store opens. The word for hour changes with the number.",
 tags=["Taskmaster", "Castlevania", "Fallout", "Pop punk", "Groceries"], hintLabel="Time",
 learn=[
 card("Во ско'лько? means at what time?", """<p>To say <b>at</b> a time, use {{в}} plus the hour. The word {{час}} (hour) changes with the number, and you only need three shapes.</p>
<table><tr><th>Number</th><th>Word</th><th>Example</th></tr>
<tr><td>1</td><td>{{час}}</td><td>{{в час|p}}</td></tr>
<tr><td>2, 3, 4</td><td>{{часа'}}</td><td>{{в три часа'|p}}</td></tr>
<tr><td>5 and up</td><td>{{часо'в}}</td><td>{{в пять часо'в|p}}</td></tr></table>"""),
 card("Why three shapes?", """<p>Russian counts small numbers differently from big ones. After 2, 3 and 4 you get {{-а}}, like the {{два слона'}} you may remember. From 5 up it is {{часо'в}}.</p>
<p>You do not need the grammar name. Just match the number to the shape.</p>"""),
 card("Putting it in a sentence", """<ul class='tight'><li>{{«Таскма'стер» начина'ется в во'семь часо'в.|p}} <span class='muted'>Taskmaster starts at eight.</span></li>
<li>{{Конце'рт в три часа'.|p}} <span class='muted'>The concert is at three.</span></li>
<li>{{Встре'ча в час.|p}} <span class='muted'>The meeting is at one.</span></li></ul>
<div class='note'>11 and 12 are still big numbers: {{в оди'ннадцать часо'в}}, {{в двена'дцать часо'в}}.</div>""")],
 wordsTitle="At what time", wordsSub="Tap ▶ to hear the hour, then the phrase.", wordCols=["Hour","In a phrase"],
 words=[["час","Встре'ча в час","The meeting is at 1:00 · Basics"],
  ["два часа'","Фильм в два часа'","The film is at 2:00 · Disney"],
  ["три часа'","Игра' в три часа'","The game is at 3:00 · Castlevania"],
  ["четы'ре часа'","У'жин в четы'ре часа'","Dinner is at 4:00 · Groceries"],
  ["пять часо'в","Ста'рт в пять часо'в","The start is at 5:00"],
  ["шесть часо'в","«Fallout» в шесть часо'в","Fallout is at 6:00 · Fallout"],
  ["семь часо'в","Конце'рт в семь часо'в","The concert is at 7:00 · Pop punk"],
  ["во'семь часо'в","«Таскма'стер» в во'семь часо'в","Taskmaster is at 8:00 · Taskmaster"],
  ["де'сять часо'в","Магази'н закрыва'ется в де'сять часо'в","The store closes at 10:00 · Groceries"],
  ["оди'ннадцать часо'в","Дидже'й игра'ет в оди'ннадцать часо'в","The DJ plays at 11:00 · Synthwave"]],
 ex=[
 pick("📺 Taskmaster","«Таскма'стер» начина'ется в во'семь ___.","часо'в",CH,"Taskmaster starts at eight oclock.","{{во'семь}} is 5 or more, so {{часо'в}}.",H1),
 pick("🥚 Basics","Встре'ча в ___.","час",CH,"The meeting is at one oclock.","One oclock is just {{в час}}. No number needed.","Pick the word for 1:00"),
 pick("🧛 Castlevania","Игра' начина'ется в три ___.","часа'",CH,"The game starts at three oclock.","{{три}} is 2 to 4, so {{часа'}}.",H1),
 listen("👂 Listening","Listen. What did you hear?","Конце'рт в шесть часо'в.","Конце'рт в шесть часо'в.",["Конце'рт в шесть часо'в.","Конце'рт в три часа'.","Конце'рт в оди'н час.","Конце'рт в пять часо'в."],"The concert is at six oclock.","You heard {{шесть часо'в}}: 5 or more."),
 typ("🥘 Groceries","У'жин в четы'ре ___.","часа'","Dinner is at four oclock.","{{четы'ре}} is 2 to 4, so {{часа'}}.","Type the word"),
 pick("☢️ Fallout","Сериа'л «Fallout» начина'ется в шесть ___.","часо'в",CH,"The Fallout series starts at six oclock.","{{шесть}} is 5 or more, so {{часо'в}}.",H1),
 pick("🧞 Disney","Мультфи'льм начина'ется в два ___.","часа'",CH,"The cartoon starts at two oclock.","{{два}} is 2 to 4, so {{часа'}}.",H1),
 pick("🥋 King of the Hill","«Коро'ль холма'» начина'ется в ___.","час",CH,"King of the Hill starts at one oclock.","One oclock is {{в час}}.","Pick the word for 1:00"),
 typ("🧛 Castlevania","Игра' в де'сять ___.","часо'в","The game is at ten oclock.","{{де'сять}} is 5 or more, so {{часо'в}}.","Type the word"),
 pick("🚀 Outer Worlds","Стрим по «The Outer Worlds» в четы'ре ___.","часа'",CH,"The Outer Worlds stream is at four oclock.","{{четы'ре}} is 2 to 4, so {{часа'}}.",H1),
 listen("👂 Listening","Listen. What did you hear?","Фильм в два часа'.","Фильм в два часа'.",["Фильм в два часа'.","Фильм в пять часо'в.","Фильм в час.","Фильм в четы'ре часа'."],"The film is at two oclock.","You heard {{два часа'}}."),
 pick("🌃 Synthwave","Дидже'й игра'ет в оди'ннадцать ___.","часо'в",CH,"The DJ plays at eleven oclock.","{{оди'ннадцать}} is a big number, so {{часо'в}}.",H1),
 typ("🎸 Pop punk","Конце'рт Paramore в три ___.","часа'","The Paramore concert is at three oclock.","{{три}} is 2 to 4, so {{часа'}}.","Type the word"),
 pick("🥛 Groceries","Магази'н закрыва'ется в де'вять ___.","часо'в",CH,"The store closes at nine oclock.","{{де'вять}} is 5 or more, so {{часо'в}}.",H1),
 pick("🚆 Moscow","Электри'чка в Москву' отхо'дит в ___.","час",CH,"The commuter train to Moscow leaves at one oclock.","One oclock is {{в час}}.","Pick the word for 1:00"),
 ])

# ---------------------------------------------------------------- 2. вы
H2 = "Pick the вы form"
write("ru", "vy-khotite",
 title="Вы игра'ете: the polite form", pattern="вы + -ете / -ите (ты -ешь / -ишь becomes вы -ете / -ите)",
 blurb="Talk to a relative, a shopkeeper or a group. Turn ты forms into вы forms with one new ending.",
 tags=["Metroid", "Taskmaster", "Pop punk", "Synthwave", "Groceries"], hintLabel="Verb",
 learn=[
 card("Ты and вы", """<p>Russian has two ways to say you. {{ты}} is for one friend or family member you know well. {{вы}} is for a group, and also for one person you should be polite to, like an older relative you have just met or a shopkeeper.</p>
<p>The ending of the verb changes with it. You already know {{ты -ешь}} and {{ты -ишь}}. For {{вы}}, swap the {{-ь}} part for {{-те}}.</p>"""),
 card("-ешь becomes -ете, -ишь becomes -ите", """<table><tr><th>ты</th><th>вы</th></tr>
<tr><td>{{ты игра'ешь}}</td><td>{{вы игра'ете|p}}</td></tr>
<tr><td>{{ты слу'шаешь}}</td><td>{{вы слу'шаете|p}}</td></tr>
<tr><td>{{ты смо'тришь}}</td><td>{{вы смо'трите|p}}</td></tr>
<tr><td>{{ты лю'бишь}}</td><td>{{вы лю'бите|p}}</td></tr></table>
<div class='note'>The stress stays on the same syllable as in the ты form.</div>"""),
 card("A few for a polite chat", """<ul class='tight'><li>{{Вы говори'те по-ру'сски?|p}} <span class='muted'>Do you speak Russian?</span></li>
<li>{{Вы зна'ете э'ту пе'сню?|p}} <span class='muted'>Do you know this song?</span></li></ul>
<p>Your relatives in Moscow may use {{вы}} with someone they just met, and {{ты}} with you.</p>""")],
 wordsTitle="Вы forms", wordsSub="Tap ▶ to hear the verb, then the phrase.", wordCols=["Verb","In a phrase"],
 words=[["игра'ть","Вы игра'ете в «Метро'ид»?","Do you play Metroid? · Metroid"],
  ["смотре'ть","Вы смо'трите «Таскма'стер»?","Do you watch Taskmaster? · Taskmaster"],
  ["слу'шать","Вы слу'шаете синтве'йв?","Do you listen to synthwave? · Synthwave"],
  ["люби'ть","Вы лю'бите Fall Out Boy?","Do you like Fall Out Boy? · Pop punk"],
  ["чита'ть","Вы чита'ете эти'кетку?","Do you read the label? · Groceries"],
  ["де'лать","Что вы де'лаете?","What are you doing? · Basics"],
  ["говори'ть","Вы говори'те по-ру'сски?","Do you speak Russian? · Basics"],
  ["знать","Вы зна'ете «Zombie»?","Do you know Zombie? · Grunge"],
  ["гото'вить","Вы гото'вите борщ?","Do you cook borscht? · Groceries"],
  ["покупа'ть","Вы покупа'ете ква'с?","Do you buy kvass? · Groceries"]],
 ex=[
 pick("🚀 Metroid","Вы ___ в «Метро'ид»?","игра'ете",["игра'ешь","игра'ете","игра'ю"],"Do you play Metroid?","{{вы}} gets {{-ете}} on this {{-ешь}} verb.",H2),
 pick("📺 Taskmaster","Вы ___ «Таскма'стер»?","смо'трите",["смо'тришь","смо'трите","смо'трят"],"Do you watch Taskmaster?","{{смо'тришь}} becomes {{смо'трите}}.",H2),
 pick("🌃 Synthwave","Вы ___ синтве'йв?","слу'шаете",["слу'шаешь","слу'шаете","слу'шаю"],"Do you listen to synthwave?","{{слу'шаешь}} becomes {{слу'шаете}}.",H2),
 pick("🎸 Pop punk","Вы ___ Fall Out Boy?","лю'бите",["лю'бишь","лю'бите","люблю'"],"Do you like Fall Out Boy?","{{лю'бишь}} becomes {{лю'бите}}.",H2),
 listen("👂 Listening","Listen. What did you hear?","Вы чита'ете ко'миксы?","Вы чита'ете ко'миксы?",["Вы чита'ете ко'миксы?","Ты чита'ешь ко'миксы?","Вы смо'трите ко'миксы?","Вы покупа'ете ко'миксы?"],"Do you read comics?","You heard {{вы чита'ете}}."),
 pick("📺 Taskmaster","Что вы ___ в «Таскма'стере»?","де'лаете",["де'лаешь","де'лаете","де'лают"],"What do you do in Taskmaster?","{{де'лаешь}} becomes {{де'лаете}}.",H2),
 typ("🇷🇺 Basics","Вы ___ по-ру'сски? (говори'ть)","говори'те","Do you speak Russian?","{{говори'ть}} gives {{ты говори'шь}} and {{вы говори'те}}.","Type the вы form"),
 pick("🥫 Groceries","Вы ___ эти'кетку?","чита'ете",["чита'ешь","чита'ете","чита'ют"],"Do you read the label?","{{чита'ешь}} becomes {{чита'ете}}.",H2),
 pick("🥘 Groceries","Вы ___ борщ?","гото'вите",["гото'вишь","гото'вите","гото'вят"],"Do you cook borscht?","{{гото'вишь}} becomes {{гото'вите}}.",H2),
 typ("🎸 Grunge","Вы ___ «Zombie»? (знать)","зна'ете","Do you know Zombie?","{{знать}} gives {{ты зна'ешь}} and {{вы зна'ете}}.","Type the вы form"),
 pick("🧛 Castlevania","Вы ___ Дра'кулу?","ви'дите",["ви'дишь","ви'дите","ви'дят"],"Do you see Dracula?","{{ви'дишь}} becomes {{ви'дите}}.",H2),
 pick("🥛 Groceries","Вы ___ ква'с?","покупа'ете",["покупа'ешь","покупа'ете","покупа'ют"],"Do you buy kvass?","{{покупа'ешь}} becomes {{покупа'ете}}.",H2),
 listen("👂 Listening","Listen. What did you hear?","Вы гото'вите борщ?","Вы гото'вите борщ?",["Вы гото'вите борщ?","Ты гото'вишь борщ?","Вы покупа'ете борщ?","Вы гото'вите суп?"],"Do you cook borscht?","You heard {{вы гото'вите}}."),
 typ("🌊 Basics","Вы ___ мо'ре? (люби'ть)","лю'бите","Do you love the sea?","{{люби'ть}} gives {{ты лю'бишь}} and {{вы лю'бите}}.","Type the вы form"),
 pick("🚀 Metroid","Вы ___ па'узу?","де'лаете",["де'лаешь","де'лаете","де'лают"],"Do you take a break?","{{де'лаешь}} becomes {{де'лаете}}.",H2),
 ])

# ---------------------------------------------------------------- 3. нужен
NZ = ["ну'жен", "нужна'", "ну'жно", "нужны'"]
H3 = "Pick the form"
write("ru", "mne-nuzhen",
 title="Мне ну'жен стимпа'к: I need", pattern="Мне ну'жен / нужна' / ну'жно / нужны' (matches the thing you need)",
 blurb="Say what you need, from a Stimpak to a bucket. One short word that matches the thing.",
 tags=["Fallout", "Castlevania", "Metroid", "Taskmaster", "Groceries"], hintLabel="Thing",
 learn=[
 card("Мне ну'жен... means I need...", """<p>To say <b>I need</b>, use {{мне}} (to me) plus a word that matches the thing you need. Just learn {{мне}} as a block for now.</p>
<table><tr><th>Thing is</th><th>Say</th><th>Example</th></tr>
<tr><td>masculine</td><td>{{ну'жен}}</td><td>{{Мне ну'жен щит.|p}}</td></tr>
<tr><td>feminine</td><td>{{нужна'}}</td><td>{{Мне нужна' ка'рта.|p}}</td></tr>
<tr><td>neuter</td><td>{{ну'жно}}</td><td>{{Мне ну'жно ведро'.|p}}</td></tr>
<tr><td>plural</td><td>{{нужны'}}</td><td>{{Мне нужны' кры'шки.|p}}</td></tr></table>"""),
 card("The thing stays as you know it", """<p>Notice the thing is in its normal dictionary form: {{щит}}, {{ка'рта}}, {{кры'шки}}. No new endings to learn here, only the little word before it changes.</p>
<div class='note'>Stress moves: {{ну'жен}}, {{ну'жно}} on the first syllable, but {{нужна'}} and {{нужны'}} on the last.</div>"""),
 card("Try it with a friend", """<ul class='tight'><li>{{Тебе' ну'жен стимпа'к?|p}} <span class='muted'>Do you need a Stimpak?</span></li>
<li>{{Мне ну'жно молоко'.|p}} <span class='muted'>I need milk.</span></li></ul>
<p>{{тебе'}} means to you, for a friend. Same word after it.</p>""")],
 wordsTitle="What I need", wordsSub="Tap ▶ to hear the form, then the phrase.", wordCols=["Form","In a phrase"],
 words=[["ну'жен","Мне ну'жен стимпа'к","I need a Stimpak · Fallout"],
  ["ну'жен","Мне ну'жен щит","I need a shield · Castlevania"],
  ["нужна'","Мне нужна' ка'рта","I need a map · Outer Worlds"],
  ["нужна'","Мне нужна' ла'мпа","I need a lamp · Disney"],
  ["ну'жно","Мне ну'жно молоко'","I need milk · Groceries"],
  ["ну'жно","Мне ну'жно ведро'","I need a bucket · Taskmaster"],
  ["ну'жно","Мне ну'жно ору'жие","I need a weapon · Fallout"],
  ["нужны'","Мне нужны' кры'шки","I need bottle caps · Fallout"],
  ["нужны'","Мне нужны' ра'кеты","I need missiles · Metroid"],
  ["нужны'","Мне нужны' джи'нсы","I need jeans · Grunge"]],
 ex=[
 pick("☢️ Fallout","Мне ___ стимпа'к.","ну'жен",NZ,"I need a Stimpak.","{{стимпа'к}} is masculine, so {{ну'жен}}.",H3),
 pick("🚀 Outer Worlds","Мне ___ ка'рта.","нужна'",NZ,"I need a map.","{{ка'рта}} is feminine, so {{нужна'}}.",H3),
 pick("🥛 Groceries","Мне ___ молоко'.","ну'жно",NZ,"I need milk.","{{молоко'}} is neuter, so {{ну'жно}}.",H3),
 pick("☢️ Fallout","Мне ___ кры'шки.","нужны'",NZ,"I need bottle caps.","{{кры'шки}} is plural, so {{нужны'}}.",H3),
 listen("👂 Listening","Listen. What did you hear?","Мне нужна' ла'мпа.","Мне нужна' ла'мпа.",["Мне нужна' ла'мпа.","Мне ну'жен ла'мпа.","Мне нужны' ла'мпы.","Мне ну'жно ла'мпа."],"I need a lamp.","You heard {{нужна'}} with the feminine {{ла'мпа}}."),
 typ("🧛 Castlevania","Мне ___ щит.","ну'жен","I need a shield.","{{щит}} is masculine, so {{ну'жен}}.","Type the form"),
 pick("🚀 Metroid","Мне ___ ра'кеты.","нужны'",NZ,"I need missiles.","{{ра'кеты}} is plural, so {{нужны'}}.",H3),
 pick("🥤 Fallout","Мне ___ «Ну'ка-Ко'ла».","нужна'",NZ,"I need a Nuka-Cola.","{{ко'ла}} is feminine, so {{нужна'}}.",H3),
 pick("📺 Taskmaster","Мне ___ ведро'.","ну'жно",NZ,"I need a bucket.","{{ведро'}} is neuter, so {{ну'жно}}.",H3),
 typ("🍎 Groceries","Мне ___ я'блоки.","нужны'","I need apples.","{{я'блоки}} is plural, so {{нужны'}}.","Type the form"),
 pick("🚀 Outer Worlds","Мне ___ ко'рабль.","ну'жен",NZ,"I need a ship.","{{ко'рабль}} is masculine, so {{ну'жен}}.",H3),
 listen("👂 Listening","Listen. What did you hear?","Мне ну'жно ведро'.","Мне ну'жно ведро'.",["Мне ну'жно ведро'.","Мне нужна' ведро'.","Мне ну'жен ведро'.","Мне нужны' вёдра."],"I need a bucket.","You heard {{ну'жно}} with the neuter {{ведро'}}."),
 typ("🎸 Pop punk","Мне ___ гита'ра.","нужна'","I need a guitar.","{{гита'ра}} is feminine, so {{нужна'}}.","Type the form"),
 pick("☢️ Fallout","Мне ___ ору'жие.","ну'жно",NZ,"I need a weapon.","{{ору'жие}} is neuter, so {{ну'жно}}.",H3),
 pick("🎤 Grunge","Мне ___ джи'нсы.","нужны'",NZ,"I need jeans.","{{джи'нсы}} is plural, so {{нужны'}}.",H3),
 ])

# ---------------------------------------------------------------- 4. imperative
write("ru", "imperative",
 title="Пры'гай!: giving commands", pattern="Commands: -ай (for -ать verbs) or -и, and add -те for вы",
 blurb="Shout the commands you hear in games: jump, shoot, look, listen. Two endings and a polite -те.",
 tags=["Castlevania", "Fallout", "Taskmaster", "Pop punk", "Groceries"], hintLabel="Verb",
 learn=[
 card("Two ways to build a command", """<p>To tell a friend to do something, take the verb and use one of two endings.</p>
<table><tr><th>Verb</th><th>Command</th></tr>
<tr><td>{{пры'гать}} (-ать)</td><td>{{пры'гай!|p}}</td></tr>
<tr><td>{{стреля'ть}} (-ать)</td><td>{{стреля'й!|p}}</td></tr>
<tr><td>{{смотре'ть}} (-еть)</td><td>{{смотри'!|p}}</td></tr>
<tr><td>{{говори'ть}} (-ить)</td><td>{{говори'!|p}}</td></tr></table>
<p>Most {{-ать}} verbs get {{-й}}. Verbs that end in {{-ить}} or {{-еть}} get {{-и}}.</p>"""),
 card("Add -те for вы", """<p>For a group, or someone you must be polite to, add {{-те}}.</p>
<ul class='tight'><li>{{пры'гай}} → {{пры'гайте|p}}</li>
<li>{{смотри'}} → {{смотри'те|p}}</li></ul>
<div class='note'>Same thing you saw with {{вы}}: the ending on top plus {{-те}}.</div>"""),
 card("Command words you will hear", """<ul class='tight'><li>{{Слу'шай!|p}} <span class='muted'>Listen!</span></li>
<li>{{Ду'май!|p}} <span class='muted'>Think!</span></li>
<li>{{Повтори', пожа'луйста.|p}} <span class='muted'>Repeat, please.</span></li></ul>""")],
 wordsTitle="Commands", wordsSub="Tap ▶ to hear the command, then the phrase.", wordCols=["Command","In a phrase"],
 words=[["пры'гай","Пры'гай на пла'тформу!","Jump onto the platform! · Castlevania"],
  ["стреля'й","Стреля'й в зо'мби!","Shoot the zombie! · Fallout"],
  ["смотри'","Смотри', там Дра'кула!","Look, there is Dracula! · Castlevania"],
  ["ду'май","Ду'май бы'стро!","Think fast! · Taskmaster"],
  ["слу'шай","Слу'шай Paramore!","Listen to Paramore! · Pop punk"],
  ["купи'","Купи' хлеб!","Buy bread! · Groceries"],
  ["включи'","Включи' синтве'йв!","Turn on synthwave! · Synthwave"],
  ["повтори'","Повтори', пожа'луйста!","Repeat, please! · Basics"],
  ["игра'йте","Игра'йте в игру'!","Play the game! (you all) · Basics"],
  ["смотри'те","Смотри'те «Таскма'стер»!","Watch Taskmaster! (you all) · Taskmaster"]],
 ex=[
 pick("🧛 Castlevania","___ на пла'тформу!","пры'гай",["пры'гай","пры'ги","пры'гайте"],"Jump onto the platform!","{{пры'гать}} ends in {{-ать}}, so the command is {{пры'гай}}.","Pick the command"),
 pick("🧛 Castlevania","___, там Дра'кула!","смотри'",["смотри'","смо'трай","смотри'те"],"Look, there is Dracula!","{{смотре'ть}} ends in {{-еть}}, so {{смотри'}}.","Pick the command"),
 pick("☢️ Fallout","___ в зо'мби!","стреля'й",["стреля'й","стреля'и","стреля'йте"],"Shoot the zombie!","{{стреля'ть}} ends in {{-ать}}, so {{стреля'й}}.","Pick the command"),
 pick("🥖 Groceries","___ хлеб! (купи'ть)","купи'",["купи'","купа'й","купи'те"],"Buy bread!","{{купи'ть}} ends in {{-ить}}, so {{купи'}}.","Pick the command"),
 listen("👂 Listening","Listen. What did you hear?","Слу'шайте, э'то синтве'йв!","Слу'шайте, э'то синтве'йв!",["Слу'шайте, э'то синтве'йв!","Слу'шай, э'то синтве'йв!","Смотри'те, э'то синтве'йв!","Смотри', э'то синтве'йв!"],"Listen, this is synthwave!","You heard {{слу'шайте}}: {{слу'шай}} plus {{-те}}."),
 typ("🎸 Pop punk","___ Paramore! (слу'шать)","слу'шай","Listen to Paramore!","{{слу'шать}} ends in {{-ать}}, so {{слу'шай}}.","Type the command"),
 pick("🇷🇺 Basics","___, пожа'луйста! (повтори'ть)","повтори'",["повтори'","повторя'й","повтори'те"],"Repeat, please!","{{повтори'ть}} ends in {{-ить}}, so {{повтори'}}.","Pick the command"),
 pick("🎮 Games","Друзья', ___ в игру'! (игра'ть)","игра'йте",["игра'й","игра'йте","игра'и"],"Friends, play the game!","For a group, {{игра'й}} plus {{-те}} gives {{игра'йте}}.","Pick the command"),
 pick("🌃 Synthwave","___ синтве'йв! (включи'ть)","включи'",["включи'","включа'й","включи'те"],"Turn on synthwave!","{{включи'ть}} ends in {{-ить}}, so {{включи'}}.","Pick the command"),
 typ("☢️ Fallout","___ две'рь! (открыва'ть)","открыва'й","Open the door!","{{открыва'ть}} ends in {{-ать}}, so {{открыва'й}}.","Type the command"),
 pick("📺 Taskmaster","Друзья', ___ «Таскма'стер»! (смотре'ть)","смотри'те",["смотри'","смотри'те","смо'трите"],"Friends, watch Taskmaster!","{{смотри'}} plus {{-те}} gives {{смотри'те}}.","Pick the command"),
 pick("📺 Taskmaster","___ бы'стро! (ду'мать)","ду'май",["ду'май","ду'мать","ду'мает"],"Think fast!","{{ду'мать}} ends in {{-ать}}, so {{ду'май}}.","Pick the command"),
 listen("👂 Listening","Listen. What did you hear?","Говори' ме'дленно!","Говори' ме'дленно!",["Говори' ме'дленно!","Говори'те ме'дленно!","Слу'шай ме'дленно!","Смотри' ме'дленно!"],"Speak slowly!","You heard {{говори'}}: {{говори'ть}} ends in {{-ить}}."),
 typ("📖 Basics","___ ме'дленно! (чита'ть)","чита'й","Read slowly!","{{чита'ть}} ends in {{-ать}}, so {{чита'й}}.","Type the command"),
 typ("👵 Family","___ у ба'бушки! (спроси'ть)","спроси'","Ask grandma!","{{спроси'ть}} ends in {{-ить}}, so {{спроси'}}.","Type the command"),
 ])

# ---------------------------------------------------------------- 5. adverbs
H5 = "Adjective or adverb?"
write("ru", "khorosho-adverbs",
 title="Хорошо': how you do it", pattern="Adjective -ый / -ой → adverb -о (хоро'ший → хорошо', бы'стрый → бы'стро)",
 blurb="Say how someone plays, sings or fights. Swap the adjective ending for -о and tell the two apart.",
 tags=["Metroid", "Castlevania", "Pop punk", "Disney", "Synthwave"], hintLabel="Word",
 learn=[
 card("Adjective says what, adverb says how", """<p>An adjective describes a thing: {{бы'стрый игро'к}} (a fast player). An adverb describes an action: {{бы'стро игра'ет}} (plays fast).</p>
<p>The adverb is easy: drop the adjective ending and add {{-о}}.</p>
<table><tr><th>Adjective</th><th>Adverb</th></tr>
<tr><td>{{бы'стрый}}</td><td>{{бы'стро|p}}</td></tr>
<tr><td>{{ме'дленный}}</td><td>{{ме'дленно|p}}</td></tr>
<tr><td>{{краси'вый}}</td><td>{{краси'во|p}}</td></tr>
<tr><td>{{гро'мкий}}</td><td>{{гро'мко|p}}</td></tr></table>"""),
 card("Two irregular friends", """<p>Two very common ones shift their shape a bit:</p>
<ul class='tight'><li>{{хоро'ший}} → {{хорошо'|p}} <span class='muted'>good, well</span></li>
<li>{{плохо'й}} → {{пло'хо|p}} <span class='muted'>bad, badly</span></li></ul>
<div class='note'>The adverb never changes for gender or number. {{хорошо'}} is the same for everyone.</div>"""),
 card("Which one do I need?", """<p>Ask yourself: is the word describing a <b>thing</b> or an <b>action</b>?</p>
<ul class='tight'><li>{{Э'то хоро'шая игра'.|p}} <span class='muted'>This is a good game (thing).</span></li>
<li>{{Он хорошо' игра'ет.|p}} <span class='muted'>He plays well (action).</span></li></ul>""")],
 wordsTitle="How you do it", wordsSub="Tap ▶ to hear the adverb, then the phrase.", wordCols=["Adverb","In a phrase"],
 words=[["хорошо'","Ариэ'ль хорошо' поёт","Ariel sings well · Disney"],
  ["пло'хо","Он пло'хо игра'ет","He plays badly · Basics"],
  ["бы'стро","Са'мус бы'стро бе'гает","Samus runs fast · Metroid"],
  ["ме'дленно","Он ме'дленно говори'т","He speaks slowly · Basics"],
  ["гро'мко","Панк-рок игра'ют гро'мко","Punk rock is played loud · Pop punk"],
  ["ти'хо","Дидже' игра'ет ти'хо","The DJ plays quietly · Synthwave"],
  ["краси'во","Алука'рд краси'во дерётся","Alucard fights beautifully · Castlevania"],
  ["интере'сно","Э'то интере'сно","This is interesting · Basics"],
  ["ве'село","В «Таскма'стере» всем ве'село","Everyone has fun in Taskmaster · Taskmaster"],
  ["споко'йно","Споко'йно, э'то про'сто игра'","Calm down, it is just a game · Basics"]],
 ex=[
 pick("🚀 Metroid","Са'мус ___ бе'гает.","бы'стро",["бы'стрый","бы'стро","бы'страя"],"Samus runs fast.","{{бе'гает}} is an action, so the adverb {{бы'стро}}.",H5),
 pick("☢️ Fallout","У меня' ___ ра'дио.","хоро'шее",["хорошо'","хоро'шее","хоро'ший"],"I have a good radio.","{{ра'дио}} is a thing, so the adjective {{хоро'шее}} (neuter).",H5),
 pick("🎸 Pop punk","Панк-рок игра'ют ___.","гро'мко",["гро'мкий","гро'мкая","гро'мко"],"Punk rock is played loud.","{{игра'ют}} is an action, so the adverb {{гро'мко}}.",H5),
 typ("🧛 Castlevania","Э'то ___ игра'. (интере'сный)","интере'сная","This is an interesting game.","{{игра'}} is a thing and feminine, so {{интере'сная}}.","Type the adjective"),
 listen("👂 Listening","Listen. What did you hear?","Он хорошо' игра'ет.","Он хорошо' игра'ет.",["Он хорошо' игра'ет.","Он хоро'ший игро'к.","Он пло'хо игра'ет.","Он бы'стро игра'ет."],"He plays well.","You heard the adverb {{хорошо'}}."),
 typ("🧞 Disney","Ариэ'ль ___ поёт. (хоро'ший)","хорошо'","Ariel sings well.","{{поёт}} is an action, so the adverb {{хорошо'}}.","Type the adverb"),
 pick("🧛 Castlevania","У Алука'рда ___ меч.","краси'вый",["краси'вый","краси'во","краси'вая"],"Alucard has a beautiful sword.","{{меч}} is a masculine thing, so the adjective {{краси'вый}}.",H5),
 pick("🌃 Synthwave","Дидже' игра'ет ___.","ти'хо",["ти'хий","ти'хая","ти'хо"],"The DJ plays quietly.","{{игра'ет}} is an action, so the adverb {{ти'хо}}.",H5),
 pick("🌃 Synthwave","Э'то ___ «Феррари».","бы'стрый",["бы'стро","бы'стрый","бы'страя"],"This is a fast Ferrari.","{{Феррари}} is a masculine thing, so {{бы'стрый}}.",H5),
 typ("🎮 Games","Она' ___ игра'ет. (плохо'й)","пло'хо","She plays badly.","{{игра'ет}} is an action, so the adverb {{пло'хо}}.","Type the adverb"),
 pick("📺 Taskmaster","Э'то ___ шоу.","весёлое",["ве'село","весёлое","весёлый"],"This is a fun show.","{{шоу}} is a thing (neuter), so {{весёлое}}.",H5),
 pick("🇷🇺 Basics","Он ___ говори'т по-ру'сски.","ме'дленно",["ме'дленный","ме'дленно","ме'дленная"],"He speaks Russian slowly.","{{говори'т}} is an action, so the adverb {{ме'дленно}}.",H5),
 listen("👂 Listening","Listen. What did you hear?","Э'то краси'вая пе'сня.","Э'то краси'вая пе'сня.",["Э'то краси'вая пе'сня.","Она' краси'во поёт.","Э'то краси'вый го'род.","Э'то краси'вое мо'ре."],"This is a beautiful song.","You heard the adjective {{краси'вая}} with the feminine {{пе'сня}}."),
 pick("🎤 80s pop","Пе'сня «Take On Me» звучи'т ___.","хорошо'",["хоро'шая","хорошо'","хоро'ший"],"Take On Me sounds good.","{{звучи'т}} is an action, so the adverb {{хорошо'}}.",H5),
 pick("🎮 Games","Он ___ игро'к.","хоро'ший",["хорошо'","хоро'ший","хоро'шая"],"He is a good player.","{{игро'к}} is a masculine thing, so {{хоро'ший}}.",H5),
 ])
