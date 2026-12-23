#!/usr/bin/env python3
"""Kevin's nouns after 2, 3, 4 lesson. Run: python3 scripts/authoring/kevin_two_to_four.py, then scripts/build_audio.py."""
from common import *

H = "Pick the right noun"
write("ru", "dva-stola",
 title="Два стола', две кни'ги: nouns after 2, 3, 4", pattern="2, 3, 4 + noun is not the plural (стол, два стола', столы')",
 blurb="After two, three and four the noun takes a special form. Count Hank Hill's pickups, Nuka-Cola bottles and Castlevania castles.",
 tags=["King of the Hill", "Fallout", "Castlevania", "Pop punk", "Basics"], hintLabel="Noun",
 learn=[
 card("It is not the plural", """<p>After {{два}}, {{две}}, {{три}} and {{четы'ре}} the noun is <b>not</b> the plural you know. It takes the same form you saw after {{нет}}.</p>
<table><tr><th>One</th><th>2, 3, 4</th><th>Plain plural</th></tr>
<tr><td>{{стол}}</td><td>{{два стола'|p}}</td><td>{{столы'|p}}</td></tr>
<tr><td>{{кот}}</td><td>{{три кота'|p}}</td><td>{{коты'|p}}</td></tr></table>
<div class='note'>Use the plural for plain "tables" and "cats". Use the 2, 3, 4 form only right after the number.</div>"""),
 card("Three simple changes", """<p>Look at the ending of the one-thing word.</p>
<table><tr><th>Gender</th><th>One</th><th>2, 3, 4</th></tr>
<tr><td>masculine: add {{-а}}</td><td>{{пика'п}}</td><td>{{два пика'па|p}}</td></tr>
<tr><td>feminine: {{-а}} becomes {{-ы}}</td><td>{{гита'ра}}</td><td>{{две гита'ры|p}}</td></tr>
<tr><td>neuter: {{-о}} becomes {{-а}}</td><td>{{окно'}}</td><td>{{три окна'|p}}</td></tr></table>
<p>Remember {{два}} and {{оди'н}} from before: {{два}} for masculine and neuter, {{две}} for feminine.</p>"""),
 card("Small tweaks", """<ul class='tight'><li>After {{к, г, х, ш, ж, ч, щ}} write {{-и}}, not {{-ы}}: {{две кни'ги|p}}, {{две буты'лки|p}}.</li>
<li>{{-я}} becomes {{-и}}: {{две пе'сни|p}}, {{две неде'ли|p}}. And neuter {{-е}} becomes {{-я}}: {{два мо'ря|p}}.</li></ul>
<div class='note'>That is why feminine words like {{кни'ги}} look plural after {{две}}. They are the same shape by coincidence. Masculine words like {{стола'}} show the difference.</div>""")],
 wordsTitle="Two, three, four", wordsSub="Tap ▶ to hear the one-thing word and the 2 to 4 form.", wordCols=["One","2, 3, 4"],
 words=[["за'мок","два за'мка","castle · Castlevania"],
  ["пика'п","два пика'па","pickup · King of the Hill"],
  ["альбо'м","три альбо'ма","album · Pop punk"],
  ["кот","три кота'","cat"],
  ["гита'ра","две гита'ры","guitar · Paramore"],
  ["буты'лка","три буты'лки","bottle · Fallout"],
  ["кассе'та","три кассе'ты","cassette · 80s pop"],
  ["пе'сня","две пе'сни","song · Synthwave"],
  ["окно'","два окна'","window"],
  ["мо'ре","четы'ре мо'ря","sea · Disney"]],
 ex=[
 pick("🧛 Castlevania","В за'мке два ___.","вампи'ра",["вампи'ра","вампи'ры","вампи'р"],"There are two vampires in the castle.","Masculine after {{два}}: add {{-а}}.",H),
 pick("🎸 Pop punk","У меня' две ___.","гита'ры",["гита'ры","гита'ра","гита'р"],"I have two guitars.","Feminine after {{две}}: {{-а}} becomes {{-ы}}.",H),
 pick("🍎 Groceries","Мне ну'жно два ___.","я'блока",["я'блока","я'блоки","я'блоко"],"I need two apples.","Neuter {{-о}} becomes {{-а}} after {{два}}.",H),
 pick("🚙 King of the Hill","У Хэ'нка два ___.","пика'па",["пика'па","пика'пы","пика'п"],"Hank has two pickups.","Masculine: add {{-а}}.",H),
 pick("☢️ Fallout","У меня' три ___ «Nuka-Cola».","буты'лки",["буты'лки","буты'лка","буты'лок"],"I have three bottles of Nuka-Cola.","{{-ка}} becomes {{-ки}}, with {{-и}} after {{к}}.",H),
 listen("👂 Listening","Listen. What did you hear?","Мне ну'жно два хле'ба.","Мне ну'жно два хле'ба.",["Мне ну'жно два хле'ба.","Мне ну'жно оди'н хлеб.","Мне ну'жно две бу'лки.","Мне ну'жно два сыра'."],"I need two loaves of bread.","You heard {{два хле'ба}}."),
 typ("🌃 Synthwave","В плейли'сте две ___.","пе'сни","There are two songs in the playlist.","{{-я}} becomes {{-и}}: {{пе'сни}}.","Type the noun"),
 pick("🇷🇺 Basics","Тут два ___.","стола'",["стола'","столы'","стол"],"There are two tables here.","Right after {{два}} use {{стола'}}, not the plain plural {{столы'}}.",H),
 pick("🐱 Basics","У нас три ___.","кота'",["кота'","коты'","кот"],"We have three cats.","After {{три}}: {{кота'}}, not {{коты'}}.",H),
 pick("🌊 Disney","Я ви'жу два ___.","мо'ря",["мо'ря","мо'ре","моря'"],"I see two seas.","Neuter {{-е}} becomes {{-я}}: {{мо'ря}}.",H),
 pick("📖 Basics","На по'лке две ___.","кни'ги",["кни'ги","кни'га","книг"],"There are two books on the shelf.","{{-а}} becomes {{-и}} after {{г}}.",H),
 typ("🎤 Pop punk","У меня' три ___.","альбо'ма","I have three albums.","Masculine: {{альбо'м}} becomes {{альбо'ма}}.","Type the noun"),
 pick("🎧 80s pop","У па'пы три ___.","кассе'ты",["кассе'ты","кассе'та","кассе'т"],"Dad has three cassettes.","Feminine: {{-а}} becomes {{-ы}}.",H),
 listen("👂 Listening","Listen. What did you hear?","У нас два кота'.","У нас два кота'.",["У нас два кота'.","У нас два коты'.","У нас две ко'шки.","У нас оди'н кот."],"We have two cats.","You heard {{два кота'}}."),
 pick("🧀 Groceries","Два ___, пожа'луйста.","сы'ра",["сы'ра","сыры'","сыр"],"Two cheeses, please.","After {{два}}: {{сы'ра}}, not the plural {{сыры'}}.",H),
 pick("🇷🇺 Basics","Я здесь уже' две ___.","неде'ли",["неде'ли","неде'ля","неде'ль"],"I have been here two weeks already.","{{-я}} becomes {{-и}}: {{две неде'ли}}.",H),
 ])
