#!/usr/bin/env python3
"""Brian's Russian starter lessons (5). Run: python3 scripts/authoring/brian_ru.py, then scripts/build_audio.py.
Examples lean on specific, culturally fitting references (brands, models, songs, characters), not the literal topic word."""
from common import *

# ---------------------------------------------------------------- 1. мне нравится
write("ru", "mne-nravitsya",
 title="Мне нра'вится: I like it", pattern="Liking: мне нра'вится / нра'вятся",
 blurb="Say what you like with one chunk: Мне нра'вится «Любимка». Soviet design, Niletto, Stromae, the TARDIS and more.",
 tags=["Soviet design","Niletto","Stromae","Doctor Who","Tesla"], hintLabel="Hint",
 learn=[
 card("“To like” works backwards", """<p>Russian does not say <i>I like borscht</i>. It says “<b>borscht is pleasing to me</b>”. Treat {{мне нра'вится|p}} as one chunk meaning “I like”.</p>
<p class='big'>{{Мне нра'вится «Любимка».|p}}</p>
<p class='muted'>I like “Lyubimka” (the Niletto hit). Word for word: to-me is-pleasing “Lyubimka”.</p>
<div class='note'>The thing you like stays in its dictionary form. Only the little word for the person changes.</div>"""),
 card("The person word", """<ul class='tight'>
<li>{{Мне нра'вится пылесо'с «Раке'та».|p}} <span class='muted'>I like the Raketa vacuum cleaner (a Soviet classic).</span></li>
<li>{{Тебе' нра'вится «Папаута'й».|p}} <span class='muted'>You like “Papaoutai” (Stromae).</span></li>
<li>{{Ему' нра'вится «Покинула чат».|p}} <span class='muted'>He likes “Pokinula chat” (Klava Koka).</span></li>
<li>{{Ей нра'вится Та'рдис.|p}} <span class='muted'>She likes the TARDIS.</span></li>
<li>{{Нам нра'вится Эйфелева ба'шня.|p}} <span class='muted'>We like the Eiffel Tower.</span></li>
<li>{{Им нра'вится шокола'д «Алёнка».|p}} <span class='muted'>They like Alyonka chocolate.</span></li></ul>"""),
 card("One thing or many", """<p>If the thing you like is plural, or you name two things, the verb changes from {{нра'вится}} to {{нра'вятся}}. To say you do not like it, put {{не}} in front.</p>
<ul class='tight'>
<li>{{Мне нра'вятся Те'сла и Ни'ссан Лист.|p}} <span class='muted'>I like the Tesla and the Nissan Leaf.</span></li>
<li>{{Мне не нра'вится ква'с.|p}} <span class='muted'>I do not like kvass.</span></li></ul>""")],
 wordsTitle="The person words", wordsSub="Tap ▶ to hear each one. Memorize them as pairs.", wordCols=["Who","Likes it"],
 words=[["я","мне нра'вится","I like"],["ты","тебе' нра'вится","you like"],["он","ему' нра'вится","he likes"],
  ["она'","ей нра'вится","she likes"],["мы","нам нра'вится","we like"],["они'","им нра'вится","they like"],
  ["«Раке'та»","мне нра'вится «Раке'та»","I like the Raketa vacuum cleaner"],["«Любимка»","ему' нра'вится «Любимка»","he likes Lyubimka (Niletto)"],
  ["Та'рдис","ей нра'вится Та'рдис","she likes the TARDIS"],["пельме'ни","им нра'вятся пельме'ни","they like pelmeni"]],
 ex=[
 pick("🍫 Russian sweets","___ нра'вится шокола'д «Алёнка».","Мне",["Мне","Я","Меня'","Мой"],"I like Alyonka chocolate.","{{Мне}} means “to me”. Do not use {{я}} here.",base="to me"),
 pick("🎤 Niletto","___ нра'вится «Любимка».","Ему'",["Ему'","Он","Его'","Им"],"He likes “Lyubimka”.","{{Ему'}} means “to him”.",base="to him"),
 pick("🎤 Stromae","___ нра'вится «Папаута'й».","Тебе'",["Тебе'","Ты","Тебя'","Твой"],"You like “Papaoutai”.","{{Тебе'}} means “to you”.",base="to you"),
 pick("🔌 Soviet vacuum cleaners","Мне нра'вится пылесо'с ___.","«Раке'та»",["«Раке'та»","«Раке'ту»","«Раке'ты»","«Раке'те»"],"I like the Raketa vacuum cleaner.","The thing you like stays in its dictionary form: {{«Раке'та»}}.",base="Raketa"),
 pick("🍎 Apple","Ему' ___ макбу'ки.","нра'вятся",["нра'вится","нра'вятся"],"He likes MacBooks.","{{макбу'ки}} is plural, so {{нра'вятся}}.",base="like (many)"),
 pick("⚡ Electric cars","Нам ___ Те'сла и Ни'ссан Лист.","нра'вятся",["нра'вится","нра'вятся"],"We like the Tesla and the Nissan Leaf.","Two things, so {{нра'вятся}}.",base="like (many)"),
 pick("🌌 Doctor Who","Ей ___ Та'рдис.","нра'вится",["нра'вится","нра'вятся"],"She likes the TARDIS.","One thing, so {{нра'вится}}.",base="like (one thing)"),
 pick("☢️ Atomic Heart","___ нра'вится «Ато'мное се'рдце».","Им",["Им","Они'","Их","Ему'"],"They like Atomic Heart.","{{Им}} means “to them”.",base="to them"),
 listen("👂 Listening","Listen. What does the speaker like?","Мне нра'вится сериа'л «Черно'быль».","A series",["A series","Soup","A song","A car"],"I like the series “Chernobyl”.","You heard {{сериа'л}}, a TV series."),
 listen("👂 Listening","Listen. Who likes the Tesla and the Moskvich?","Ему' нра'вятся «Те'сла» и «Моски'вич».","He does",["He does","I do","She does","We do"],"He likes the Tesla and the Moskvich.","{{Ему'}} is “to him”, and {{нра'вятся}} goes with two things."),
 listen("👂 Listening","Listen. Is it about one thing or many?","Тебе' нра'вятся пирожки'?","Many things",["Many things","One thing"],"Do you like pirozhki?","{{нра'вятся}} tells you the thing is plural."),
 typ("🐟 Russian food","Мне ___ селёдка под шу'бой.","нра'вится","I like herring under a fur coat.","{{нра'вится}} for one thing. (It is a layered salad, and a New Year classic.)",base="like (one thing)"),
 typ("🎤 Klava Koka","___ нра'вится Кла'ва Ко'ка.","Ей","She likes Klava Koka.","{{Ей}} means “to her”.",base="to her"),
 typ("🥟 Russian food","Им ___ пельме'ни.","нра'вятся","They like pelmeni.","{{пельме'ни}} is plural, so {{нра'вятся}}.",base="like (many)"),
 typ("🥤 Soviet drinks","Мне не ___ ква'с.","нра'вится","I do not like kvass.","{{не}} goes in front of the verb.",base="like (one thing)"),
 typ("🗼 French culture","___ нра'вится Эйфелева ба'шня?","Тебе'","Do you like the Eiffel Tower?","{{Тебе'}} means “to you”.",base="to you")])

# ---------------------------------------------------------------- 2. нет + genitive
write("ru", "net-genitive",
 title="Нет, нет, нет: there is no…", pattern="Genitive after нет: -а / -ы",
 blurb="Say what is missing: У меня' нет «Те'триса». The word after нет changes its ending.",
 tags=["Soviet tech","Electric cars","Scooby-Doo","The Expanse"], hintLabel="Dictionary form",
 learn=[
 card("Нет means “there is no”", """<p>After {{нет}} the thing you are missing takes a new ending. Linguists call this the genitive case. You can call it “the missing form”.</p>
<p class='big'>{{У меня' нет пылесо'са «Раке'та».|p}}</p>
<p class='muted'>I do not have a Raketa vacuum cleaner. (Compare {{У меня' есть пылесо'с.}} I have a vacuum cleaner.)</p>"""),
 card("Masculine words: add -а", """<table><tr><th>Dictionary</th><th></th><th>After нет</th></tr>
<tr><td>{{компью'тер}}</td><td class='arrow'>→</td><td>{{компью'тер}}<span class='end'>а</span> [[нет компью'тера]]</td></tr>
<tr><td>{{«Те'трис»}}</td><td class='arrow'>→</td><td>{{«Те'трис}}<span class='end'>а</span>{{»}} [[нет «Те'триса»]]</td></tr>
<tr><td>{{ква'с}}</td><td class='arrow'>→</td><td>{{ква'с}}<span class='end'>а</span> [[нет ква'са]]</td></tr>
<tr><td>{{электромоби'ль}}</td><td class='arrow'>→</td><td>{{электромоби'л}}<span class='end'>я</span> [[нет электромоби'ля]]</td></tr></table>
<div class='note'>Words ending in -й or -ь swap that ending for <b>-я</b>. (Tetris is a Soviet invention, by the way.)</div>"""),
 card("Feminine words: -а becomes -ы", """<table><tr><th>Dictionary</th><th></th><th>After нет</th></tr>
<tr><td>{{вода'}}</td><td class='arrow'>→</td><td>{{вод}}<span class='end'>ы'</span> [[нет воды']]</td></tr>
<tr><td>{{«Раке'та»}}</td><td class='arrow'>→</td><td>{{«Раке'т}}<span class='end'>ы</span>{{»}} [[нет «Раке'ты»]]</td></tr>
<tr><td>{{селёдка}}</td><td class='arrow'>→</td><td>{{селёдк}}<span class='end'>и</span> [[нет селёдки]]</td></tr>
<tr><td>{{ба'шня}}</td><td class='arrow'>→</td><td>{{ба'шн}}<span class='end'>и</span> [[нет ба'шни]]</td></tr></table>
<div class='note'>After к, г, х, ж, ч, ш, щ the ending is <b>-и</b> instead of -ы, and -я becomes <b>-и</b> too. Watch the stress marks.</div>""")],
 wordsTitle="Things that might be missing", wordsSub="Tap ▶ for each one. Hear the new ending.", wordCols=["Dictionary","After нет"],
 words=[["пылесо'с","нет пылесо'са","no vacuum cleaner"],["компью'тер","нет компью'тера","no computer"],["«Те'трис»","нет «Те'триса»","no Tetris"],
  ["электромоби'ль","нет электромоби'ля","no electric car"],["ква'с","нет ква'са","no kvass"],["борщ","нет борща'","no borscht"],
  ["«Раке'та»","нет «Раке'ты»","no Raketa"],["селёдка","нет селёдки","no herring"],["ба'шня","нет ба'шни","no tower"],["вода'","нет воды'","no water"]],
 ex=[
 pick("🔌 Soviet vacuum cleaners","У меня' нет ___ «Раке'та».","пылесо'са",["пылесо'с","пылесо'са","пылесо'се","пылесо'су"],"I do not have a Raketa vacuum cleaner.","Masculine consonant: add {{-а}}.",base="пылесо'с"),
 pick("⚡ Electric cars","В гараже' нет ___ «Те'сла».","электромоби'ля",["электромоби'ль","электромоби'ля","электромоби'ле","электромоби'лю"],"There is no Tesla electric car in the garage.","{{-ь}} becomes {{-я}}. And {{в гараже'}} is lesson 1.",base="электромоби'ль"),
 pick("🍎 Apple","У нас нет ___ «Макинтош».","компью'тера",["компью'тер","компью'тера","компью'тере","компью'теру"],"We do not have a Macintosh computer.","{{компью'тер → компью'тера}}.",base="компью'тер"),
 pick("🕹️ Soviet tech","На диске нет ___.","«Те'триса»",["«Те'трис»","«Те'триса»","«Те'трисе»","«Те'трису»"],"There is no Tetris on the disc.","{{«Те'трис» → «Те'триса»}}.",base="«Те'трис»"),
 pick("🐟 Russian food","На столе' нет ___.","селёдки",["селёдка","селёдки","селёдке","селёдку"],"There is no herring on the table.","{{-ка}} becomes {{-ки}}.",base="селёдка"),
 pick("🐶 Scooby-Doo","У Шэ'гги нет ___.","маши'ны",["маши'на","маши'ны","маши'не","маши'ну"],"Shaggy has no car.","Feminine {{-а}} becomes {{-ы}}: {{маши'на → маши'ны}}.",base="маши'на"),
 pick("🚀 The Expanse","На «Росина'нте» нет ___.","воды'",["вода'","воды'","воде'","во'ду"],"There is no water on the Rocinante.","{{вода' → воды'}}. And {{на «Росина'нте»}} is lesson 1 again.",base="вода'"),
 pick("⚡ Electric cars","В электромоби'ле нет ___.","бензи'на",["бензи'н","бензи'на","бензи'не","бензи'ну"],"There is no gasoline in an electric car.","{{бензи'н → бензи'на}}.",base="бензи'н"),
 listen("👂 Listening","Listen. What is missing?","У меня' нет электромоби'ля.","An electric car",["An electric car","A cat","Bread","A computer"],"I do not have an electric car.","You heard {{электромоби'ля}}."),
 listen("👂 Listening","Listen. Where is there no water?","На «Росина'нте» нет воды'.","On the Rocinante",["On the Rocinante","In Paris","On the TARDIS","At the store"],"There is no water on the Rocinante.","{{на «Росина'нте»}} is the place, {{нет воды'}} is what is missing."),
 listen("👂 Listening","Listen. Is there a computer?","Нет, у нас нет компью'тера.","No, there is no computer",["No, there is no computer","Yes, there is a computer","We want a computer","The computer is good"],"No, we have no computer.","You heard {{нет компью'тера}}."),
 typ("🎤 Niletto","У меня' нет ___ Нилетто.","му'зыки","I have no Niletto music.","{{му'зыка → му'зыки}}, ending in -и after к.",base="му'зыка"),
 typ("🥤 Soviet drinks","У нас нет ___.","ква'са","We have no kvass.","{{ква'с → ква'са}}.",base="ква'с"),
 typ("👵 Family","У меня' нет ___.","ба'бушки","I have no grandma.","{{ба'бушка → ба'бушки}}.",base="ба'бушка"),
 typ("🍲 Russian food","На столе' нет ___.","борща'","There is no borscht on the table.","{{борщ → борща'}}, and the stress moves to the end.",base="борщ"),
 typ("⚡ Electric cars","Здесь нет ___ «Моски'вич».","электромоби'ля","There is no Moskvich electric car here.","Ending -ь becomes {{-я}}.",base="электромоби'ль")])

# ---------------------------------------------------------------- 3. с + instrumental
write("ru", "s-with-instrumental",
 title="Борщ со смета'ной: with", pattern="Instrumental after с: -ом / -ой",
 blurb="Say what goes with what: борщ со смета'ной, пирожки' с карто'шкой, я с До'ктором. Food, friends and space.",
 tags=["Russian food","Doctor Who","The Expanse","Scooby-Doo"], hintLabel="Dictionary form",
 learn=[
 card("“With” is с + a new ending", """<p>The word <b>с</b> means “with”, and the word after it takes the <i>instrumental</i> ending. You can call it “the with-form”.</p>
<p class='big'>{{Борщ со смета'ной.|p}}</p><p class='muted'>Borscht with sour cream. (Before some consonant clusters, с becomes со.)</p>"""),
 card("The endings", """<table><tr><th>Dictionary</th><th></th><th>With-form</th></tr>
<tr><td>{{лимо'н}}</td><td class='arrow'>→</td><td>{{лимо'н}}<span class='end'>ом</span> [[с лимо'ном]]</td></tr>
<tr><td>{{ма'сло}}</td><td class='arrow'>→</td><td>{{ма'сл}}<span class='end'>ом</span> [[с ма'слом]]</td></tr>
<tr><td>{{карто'шка}}</td><td class='arrow'>→</td><td>{{карто'ш}}<span class='end'>кой</span> [[с карто'шкой]]</td></tr>
<tr><td>{{ма'ма}}</td><td class='arrow'>→</td><td>{{ма'м}}<span class='end'>ой</span> [[с ма'мой]]</td></tr></table>
<div class='note'>Masculine and neuter: <b>-ом</b>. Feminine: <b>-ой</b>. The stress stays on the same syllable as in the dictionary form.</div>"""),
 card("Food and people", """<ul class='tight'>
<li>{{Пирожки' с карто'шкой.|p}} <span class='muted'>Pirozhki with potato.</span></li>
<li>{{Ску'би-Ду ест бутербро'д с колбасо'й.|p}} <span class='muted'>Scooby-Doo eats a sandwich with sausage.</span></li>
<li>{{Я на «Росина'нте» с Хо'лденом.|p}} <span class='muted'>I am on the Rocinante with Holden.</span></li></ul>
<div class='note'>The same pattern works for people: с мамой, с братом, с Доктором.</div>""")],
 wordsTitle="With what?", wordsSub="Tap ▶ for each one.", wordCols=["Dictionary","With"],
 words=[["лимо'н","с лимо'ном","with lemon"],["мёд","с мёдом","with honey"],["ма'сло","с ма'слом","with butter (Borodino bread!)"],
  ["лук","с лу'ком","with onion (herring)"],["карто'шка","с карто'шкой","with potato (pirozhki)"],["смета'на","со смета'ной","with sour cream (borscht)"],
  ["друг","с дру'гом","with a friend"],["ма'ма","с ма'мой","with mom"],["До'ктор","с До'ктором","with the Doctor"],["Хо'лден","с Хо'лденом","with Holden"]],
 ex=[
 pick("🍋 Russian food","Чай с ___.","лимо'ном",["лимо'н","лимо'ном","лимо'ну","лимо'на"],"Tea with lemon.","Masculine: add {{-ом}}.",base="лимо'н"),
 pick("🍯 Russian food","Чай с ___.","мёдом",["мёд","мёдом","мёду","мёда"],"Tea with honey.","{{мёд → мёдом}}.",base="мёд"),
 pick("🍞 Russian food","Бороди'нский хлеб с ___.","ма'слом",["ма'сло","ма'слом","ма'слу","ма'сла"],"Borodino bread with butter.","Neuter {{-о}} becomes {{-ом}}.",base="ма'сло"),
 pick("🥟 Russian food","Пирожки' с ___.","карто'шкой",["карто'шка","карто'шкой","карто'шку","карто'шки"],"Pirozhki with potato.","Feminine {{-а}} becomes {{-ой}}: {{карто'шкой}}.",base="карто'шка"),
 pick("🍲 Russian food","Борщ со ___.","смета'ной",["смета'на","смета'ной","смета'ну","смета'ны"],"Borscht with sour cream.","{{смета'на → смета'ной}}.",base="смета'на"),
 pick("🐟 Russian food","Селёдка с ___.","лу'ком",["лук","лу'ком","лу'ку","лу'ка"],"Herring with onion.","{{лук → лу'ком}}.",base="лук"),
 pick("🐶 Scooby-Doo","Ску'би-Ду ест бутербро'д с ___.","колбасо'й",["колбаса'","колбасо'й","колбасу'","колбасы'"],"Scooby-Doo eats a sandwich with sausage.","{{колбаса' → колбасо'й}}.",base="колбаса'"),
 pick("🚀 The Expanse","Я на «Росина'нте» с ___.","Хо'лденом",["Хо'лден","Хо'лденом","Хо'лдену","Хо'лдена"],"I am on the Rocinante with Holden.","People work the same way: {{с Хо'лденом}}.",base="Хо'лден"),
 listen("👂 Listening","Listen. What is in the tea?","Чай с лимо'ном.","Lemon",["Lemon","Honey","Sugar","Cheese"],"Tea with lemon.","You heard {{с лимо'ном}}."),
 listen("👂 Listening","Listen. What is with the herring?","Селёдка с лу'ком.","Onion",["Onion","Milk","Sugar","Sausage"],"Herring with onion.","{{с лу'ком}}."),
 listen("👂 Listening","Listen. Who is with me in space?","Я в ко'смосе с До'ктором.","The Doctor",["The Doctor","My brother","My friend","My mother"],"I am in space with the Doctor.","You heard {{с До'ктором}}."),
 typ("🥟 Russian food","Пирожки' с ___.","капу'стой","Pirozhki with cabbage.","{{капу'ста → капу'стой}}.",base="капу'ста"),
 typ("👯 Friends","Я в кафе' с ___.","дру'гом","I am at the cafe with a friend.","{{друг → дру'гом}}.",base="друг"),
 typ("🎤 Niletto","Я на конце'рте Нилетто с ___.","ма'мой","I am at the Niletto concert with mom.","Feminine: {{-ой}}.",base="ма'ма"),
 typ("🍕 Food","Пи'цца с ___.","ветчино'й","Pizza with ham.","{{ветчина' → ветчино'й}}.",base="ветчина'"),
 typ("🐶 Scooby-Doo","Ску'би-Ду в Пари'же с ___.","Ве'лмой","Scooby-Doo is in Paris with Velma.","{{Ве'лма → Ве'лмой}}.",base="Ве'лма")])

# ---------------------------------------------------------------- 4. ordering
write("ru", "mozhno-ordering",
 title="Мо'жно ква'с, пожа'луйста?", pattern="Ordering: Мо'жно + thing, пожа'луйста",
 blurb="Order like a Muscovite: kvass, shawarma, a vatrushka. A polite chunk plus the -а → -у rule.",
 tags=["Russian food","Soviet drinks","French culture","Scooby-Doo"], hintLabel="Dictionary form",
 learn=[
 card("One chunk for asking", """<p>{{Мо'жно}} means “is it allowed” or “may I”. Put the thing you want right after it, and finish with {{пожа'луйста}}.</p>
<p class='big'>{{Мо'жно ква'с, пожа'луйста?|p}}</p><p class='muted'>May I have kvass, please?</p>"""),
 card("The thing you order", """<p>This is the “thing you want” form (the accusative case, which is where the -а → -у change comes from). <b>Masculine and neuter words do not change.</b> Feminine words ending in -а change to <b>-у</b>.</p>
<ul class='tight'>
<li>{{ква'с}} → {{Мо'жно ква'с?|p}}</li>
<li>{{круасса'н}} → {{Мо'жно круасса'н?|p}}</li>
<li>{{ва'трушка}} → {{Мо'жно ва'трушку?|p}}</li>
<li>{{шаурма'}} → {{Мо'жно шаурму'?|p}}</li></ul>"""),
 card("Paying", """<ul class='tight'>
<li>{{Счёт, пожа'луйста.|p}} <span class='muted'>The bill, please.</span></li>
<li>{{Спаси'бо!|p}} <span class='muted'>Thank you!</span></li></ul>
<div class='note'>You can also order two things: {{Мо'жно ква'с и ва'трушку, пожа'луйста?|p}}</div>""")],
 wordsTitle="What to order", wordsSub="Tap ▶ for each one.", wordCols=["Item","Ordering"],
 words=[["ква'с","Мо'жно ква'с, пожа'луйста?","May I have kvass, please?"],["«Байка'л»","Мо'жно «Байка'л», пожа'луйста?","Baikal (Soviet soda)"],
  ["пломби'р","Мо'жно пломби'р, пожа'луйста?","ice cream (Soviet classic)"],["круасса'н","Мо'жно круасса'н, пожа'луйста?","croissant"],
  ["ко'фе","Мо'жно ко'фе, пожа'луйста?","coffee"],["вода'","Мо'жно во'ду, пожа'луйста?","water"],
  ["шаурма'","Мо'жно шаурму', пожа'луйста?","shawarma (Moscow street food)"],["ва'трушка","Мо'жно ва'трушку, пожа'луйста?","vatrushka (cheese pastry)"],
  ["селёдка","Мо'жно селёдку, пожа'луйста?","herring"],["ко'ла","Мо'жно ко'лу, пожа'луйста?","cola"]],
 ex=[
 pick("🥧 Russian food","Мо'жно ___, пожа'луйста?","ва'трушку",["ва'трушка","ва'трушку","ва'трушки","ва'трушке"],"May I have a vatrushka, please?","Feminine {{-а}} becomes {{-у}}.",base="ва'трушка"),
 pick("🌯 Moscow street food","Мо'жно ___, пожа'луйста?","шаурму'",["шаурма'","шаурму'","шаурмы'","шаурме'"],"May I have shawarma, please?","{{шаурма' → шаурму'}}.",base="шаурма'"),
 pick("🥤 Soviet drinks","Мо'жно ___, пожа'луйста?","ква'с",["ква'с","ква'са","ква'су","ква'сом"],"May I have kvass, please?","Masculine things do not change here.",base="ква'с"),
 pick("🥤 Soviet drinks","Мо'жно ___, пожа'луйста?","«Байка'л»",["«Байка'л»","«Байка'ла»","«Байка'лу»"],"May I have a Baikal, please?","Masculine, so it stays the same.",base="«Байка'л»"),
 pick("🐟 Russian food","Мо'жно ___, пожа'луйста?","селёдку",["селёдка","селёдку","селёдки","селёдке"],"May I have herring, please?","{{селёдка → селёдку}}.",base="селёдка"),
 pick("🍦 Soviet sweets","___ мне пломби'р, пожа'луйста?","Мо'жно",["Мо'жно","Нельзя'","Нет","Мо'жешь"],"May I have an ice cream, please?","{{Мо'жно}} = may I. {{нельзя'}} means not allowed.",base="May I"),
 pick("🐶 Shaggy","Шэ'гги: «Мо'жно ___, пожа'луйста?»","ко'лу",["ко'ла","ко'лу","ко'лы","ко'ле"],"Shaggy: “May I have cola, please?”","{{ко'ла → ко'лу}}.",base="ко'ла"),
 pick("🥐 French culture","Мо'жно ___, пожа'луйста?","круасса'н",["круасса'н","круасса'ну","круасса'на","круасса'ном"],"May I have a croissant, please?","Masculine and inanimate, so no change.",base="круасса'н"),
 listen("👂 Listening","Listen. What is ordered?","Мо'жно ква'с, пожа'луйста?","Kvass",["Kvass","Tea","Pizza","Soup"],"May I have kvass, please?","You heard {{ква'с}}."),
 listen("👂 Listening","Listen. What is ordered?","Мо'жно шаурму' и «Байка'л», пожа'луйста?","Shawarma and Baikal",["Shawarma and Baikal","Soup and tea","Porridge and water","Coffee and bread"],"May I have shawarma and a Baikal, please?","{{шаурму'}} and {{«Байка'л»}}."),
 listen("👂 Listening","Listen. What does the person want?","Счёт, пожа'луйста.","The bill",["The bill","The menu","Water","A table"],"The bill, please.","{{счёт}} is the bill."),
 typ("🥣 Russian food","Мо'жно ___, пожа'луйста?","ка'шу","May I have porridge, please?","{{ка'ша → ка'шу}}.",base="ка'ша"),
 typ("🥔 Russian food","Мо'жно ___, пожа'луйста?","карто'шку","May I have a potato, please?","{{карто'шка → карто'шку}}.",base="карто'шка"),
 typ("💧 Basics","Мо'жно ___, пожа'луйста?","во'ду","May I have water, please?","{{вода' → во'ду}}.",base="вода'"),
 typ("🥄 Russian food","Мо'жно ___, пожа'луйста?","ло'жку","May I have a spoon, please?","{{ло'жка → ло'жку}}.",base="ло'жка"),
 typ("🙏 Polite","___ мне ква'с, пожа'луйста?","Мо'жно","May I have kvass, please?","{{Мо'жно}} starts a polite request.",base="May I")])

# ---------------------------------------------------------------- 5. future
write("ru", "budu-future",
 title="Я бу'ду смотре'ть: I will", pattern="Future: бу'ду + infinitive",
 blurb="Talk about plans: За'втра я бу'ду смотре'ть «Простра'нство». One helper word plus a verb you already know.",
 tags=["The Expanse","Foundation","Stromae","French culture","Soviet tech"], hintLabel="Hint",
 learn=[
 card("Future = “will be” + verb", """<p>To say what you <i>will</i> do, use a form of {{бу'ду}} (“will be”) and then the dictionary form of the verb.</p>
<p class='big'>{{Я бу'ду смотре'ть «Простра'нство».|p}}</p><p class='muted'>I will watch “The Expanse”.</p>"""),
 card("The six forms", """<table><tr><th>Who</th><th>will</th></tr>
<tr><td>{{я}}</td><td>{{бу'ду|p}}</td></tr><tr><td>{{ты}}</td><td>{{бу'дешь|p}}</td></tr>
<tr><td>{{он / она'}}</td><td>{{бу'дет|p}}</td></tr><tr><td>{{мы}}</td><td>{{бу'дем|p}}</td></tr>
<tr><td>{{вы}}</td><td>{{бу'дете|p}}</td></tr><tr><td>{{они'}}</td><td>{{бу'дут|p}}</td></tr></table>"""),
 card("Say when", """<ul class='tight'>
<li>{{За'втра я бу'ду чита'ть «Осно'вание».|p}} <span class='muted'>Tomorrow I will read Foundation.</span></li>
<li>{{Мы бу'дем гото'вить пельме'ни.|p}} <span class='muted'>We will cook pelmeni.</span></li></ul>
<div class='note'>Time words like {{за'втра}} (tomorrow) can go first. The verb after бу'ду stays in its dictionary form.</div>""")],
 wordsTitle="The forms and some verbs", wordsSub="Tap ▶ for each one.", wordCols=["Word","Future"],
 words=[["я","я бу'ду","I will"],["ты","ты бу'дешь","you will"],["он","он бу'дет","he will"],["мы","мы бу'дем","we will"],
  ["вы","вы бу'дете","you (plural) will"],["они'","они' бу'дут","they will"],["смотре'ть","бу'ду смотре'ть","I will watch"],
  ["слу'шать","бу'ду слу'шать","I will listen"],["чита'ть","бу'ду чита'ть","I will read"],["игра'ть","бу'ду игра'ть","I will play"]],
 ex=[
 pick("🚀 The Expanse","Я ___ смотре'ть «Простра'нство» за'втра.","бу'ду",["бу'ду","бу'дешь","бу'дет","бу'дем"],"I will watch The Expanse tomorrow.","{{я бу'ду}}.",base="I will"),
 pick("🎤 Stromae","Ты ___ слу'шать «Папаута'й»?","бу'дешь",["бу'ду","бу'дешь","бу'дет","бу'дем"],"Will you listen to “Papaoutai”?","{{ты бу'дешь}}.",base="you will"),
 pick("📚 Foundation","Мы ___ чита'ть «Осно'вание».","бу'дем",["бу'ду","бу'дешь","бу'дет","бу'дем"],"We will read Foundation.","{{мы бу'дем}}.",base="we will"),
 pick("☢️ Atomic Heart","Он ___ игра'ть в «Ато'мное се'рдце».","бу'дет",["бу'ду","бу'дешь","бу'дет","бу'дут"],"He will play Atomic Heart.","{{он бу'дет}}.",base="he will"),
 pick("🎬 Chernobyl","Они' ___ смотре'ть «Черно'быль».","бу'дут",["бу'дем","бу'дете","бу'дет","бу'дут"],"They will watch Chernobyl.","{{они' бу'дут}}.",base="they will"),
 pick("🥟 Russian food","Вы ___ гото'вить пельме'ни?","бу'дете",["бу'ду","бу'дешь","бу'дем","бу'дете"],"Will you (plural) cook pelmeni?","{{вы бу'дете}}.",base="you (plural) will"),
 pick("🥤 Soviet drinks","Я ___ пить ква'с.","бу'ду",["бу'ду","бу'дешь","бу'дет","бу'дем"],"I will drink kvass.","{{я бу'ду}}.",base="I will"),
 pick("🌌 Doctor Who","За'втра я бу'ду смотре'ть «До'ктор Кто».","Tomorrow I will watch Doctor Who.",["Tomorrow I will watch Doctor Who.","Yesterday I watched Doctor Who.","I want to watch Doctor Who.","I am watching Doctor Who now."],"Tomorrow I will watch Doctor Who.","{{за'втра}} = tomorrow and {{бу'ду}} = I will.",base="Pick the English meaning"),
 listen("👂 Listening","Listen. What will I do?","Я бу'ду смотре'ть «До'ктор Кто».","Watch Doctor Who",["Watch Doctor Who","Read a book","Cook borscht","Listen to music"],"I will watch Doctor Who.","You heard {{бу'ду смотре'ть}}."),
 listen("👂 Listening","Listen. Who will cook?","Мы бу'дем гото'вить борщ.","We will",["We will","I will","You will","They will"],"We will cook borscht.","{{мы бу'дем}}."),
 listen("👂 Listening","Listen. When will they play?","За'втра они' бу'дут игра'ть.","Tomorrow",["Tomorrow","Today","Yesterday","At night"],"Tomorrow they will play.","{{за'втра}} = tomorrow."),
 typ("📚 Foundation","Я ___ чита'ть «Осно'вание».","бу'ду","I will read Foundation.","{{я бу'ду}}.",base="I will"),
 typ("🎤 Niletto","Ты ___ слу'шать «Любимку»?","бу'дешь","Will you listen to “Lyubimka”?","{{ты бу'дешь}}. And {{«Любимка» → «Любимку»}} is the -а → -у rule.",base="you will"),
 typ("🗼 French culture","Мы ___ смотре'ть «Амели'».","бу'дем","We will watch “Amélie”.","{{мы бу'дем}}.",base="we will"),
 typ("🥟 Russian food","Они' ___ гото'вить пельме'ни.","бу'дут","They will cook pelmeni.","{{они' бу'дут}}.",base="they will"),
 typ("🕹️ Soviet tech","Он ___ игра'ть в «Те'трис».","бу'дет","He will play Tetris.","{{он бу'дет}}.",base="he will")])
