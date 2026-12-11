#!/usr/bin/env python3
"""Brian's Russian starter lessons (5). Run: python3 scripts/authoring/brian_ru.py, then scripts/build_audio.py."""
from common import *

# ---------------------------------------------------------------- 1. мне нравится
write("ru", "mne-nravitsya",
 title="Мне нра'вится: I like it", pattern="Liking: мне нра'вится / нра'вятся",
 blurb="Say what you like, with one chunk: Мне нра'вится борщ. Perfect for food, music and shows.",
 tags=["Food","Klava Koka","Doctor Who","Vacuum cleaners"], hintLabel="Hint",
 learn=[
 card("“To like” works backwards", """<p>Russian does not say <i>I like borscht</i>. It says “<b>borscht is pleasing to me</b>”. Treat {{мне нра'вится|p}} as one chunk meaning “I like”.</p>
<p class='big'>{{Мне нра'вится борщ.|p}}</p>
<p class='muted'>I like borscht. (Word for word: to-me is-pleasing borscht.)</p>
<div class='note'>The thing you like stays in its dictionary form. Only the little word for the person changes.</div>"""),
 card("The person word", """<ul class='tight'>
<li>{{Мне нра'вится пылесо'с.|p}} <span class='muted'>I like the vacuum cleaner.</span></li>
<li>{{Тебе' нра'вится э'та пе'сня.|p}} <span class='muted'>You like this song.</span></li>
<li>{{Ему' нра'вится Кла'ва Ко'ка.|p}} <span class='muted'>He likes Klava Koka.</span></li>
<li>{{Ей нра'вится «До'ктор Кто».|p}} <span class='muted'>She likes Doctor Who.</span></li>
<li>{{Нам нра'вится э'то ме'сто.|p}} <span class='muted'>We like this place.</span></li>
<li>{{Им нра'вится бо'рщ.|p}} <span class='muted'>They like borscht.</span></li></ul>"""),
 card("One thing or many", """<p>If the thing you like is plural, the verb changes from {{нра'вится}} to {{нра'вятся}}. To say you do not like it, put {{не}} in front.</p>
<ul class='tight'>
<li>{{Мне нра'вятся электромоби'ли.|p}} <span class='muted'>I like electric cars.</span></li>
<li>{{Мне не нра'вится э'тот фильм.|p}} <span class='muted'>I do not like this film.</span></li></ul>""")],
 wordsTitle="The person words", wordsSub="Tap ▶ to hear each one. Memorize them as pairs.", wordCols=["Who","Likes it"],
 words=[["я","мне нра'вится","I like"],["ты","тебе' нра'вится","you like"],["он","ему' нра'вится","he likes"],
  ["она'","ей нра'вится","she likes"],["мы","нам нра'вится","we like"],["они'","им нра'вится","they like"],
  ["пылесо'с","мне нра'вится пылесо'с","I like the vacuum cleaner"],["пирожки'","им нра'вятся пирожки'","they like pirozhki"],
  ["электромоби'ли","мне нра'вятся электромоби'ли","I like electric cars"],["фильм","мне не нра'вится фильм","I do not like the film"]],
 ex=[
 pick("🍲 Food","___ нра'вится борщ.","Мне",["Мне","Я","Меня'","Мой"],"I like borscht.","{{Мне}} means “to me”. Do not use {{я}} here.",base="to me"),
 pick("🎤 Klava Koka","___ нра'вится Кла'ва Ко'ка.","Ему'",["Ему'","Он","Его'","Им"],"He likes Klava Koka.","{{Ему'}} means “to him”.",base="to him"),
 pick("🎤 Stromae","___ нра'вится э'та пе'сня.","Тебе'",["Тебе'","Ты","Тебя'","Твой"],"You like this song.","{{Тебе'}} means “to you”.",base="to you"),
 pick("🔌 Vacuum cleaners","Мне нра'вится ___.","пылесо'с",["пылесо'с","пылесо'са","пылесо'сы","пылесо'су"],"I like the vacuum cleaner.","The thing you like stays in its dictionary form: {{пылесо'с}}.",base="vacuum cleaner"),
 pick("🔌 Vacuum cleaners","Мне ___ пылесо'сы.","нра'вятся",["нра'вится","нра'вятся"],"I like vacuum cleaners.","Plural thing, so {{нра'вятся}}.",base="like (many)"),
 pick("⚡ Electric cars","Нам ___ электромоби'ли.","нра'вятся",["нра'вится","нра'вятся"],"We like electric cars.","{{электромоби'ли}} is plural, so {{нра'вятся}}.",base="like (many)"),
 pick("🌌 Doctor Who","Ей ___ «До'ктор Кто».","нра'вится",["нра'вится","нра'вятся"],"She likes Doctor Who.","One show, so {{нра'вится}}.",base="like (one thing)"),
 pick("☢️ Atomic Heart","___ нра'вится «Ато'мное се'рдце».","Им",["Им","Они'","Их","Ему'"],"They like Atomic Heart.","{{Им}} means “to them”.",base="to them"),
 listen("👂 Listening","Listen. What does the speaker like?","Мне нра'вится сериа'л.","A series",["A series","Soup","A song","A car"],"I like the series.","You heard {{сериа'л}}, a TV series."),
 listen("👂 Listening","Listen. Who likes cars?","Ему' нра'вятся маши'ны.","He does",["He does","I do","She does","We do"],"He likes cars.","{{Ему'}} is “to him”, and {{нра'вятся}} goes with plural {{маши'ны}}."),
 listen("👂 Listening","Listen. Is it about one thing or many?","Тебе' нра'вятся пирожки'?","Many things",["Many things","One thing"],"Do you like pirozhki?","{{нра'вятся}} tells you the thing is plural."),
 typ("🍲 Food","Мне ___ борщ.","нра'вится","I like borscht.","{{нра'вится}} for one thing.",base="like (one thing)"),
 typ("🎤 Niletto","___ нра'вится му'зыка.","Ей","She likes music.","{{Ей}} means “to her”.",base="to her"),
 typ("🥟 Food","Им ___ пирожки'.","нра'вятся","They like pirozhki.","Plural, so {{нра'вятся}}.",base="like (many)"),
 typ("🎬 Chernobyl","Мне не ___ э'тот фильм.","нра'вится","I do not like this film.","{{не}} goes in front of the verb.",base="like (one thing)"),
 typ("☕ Food","___ нра'вится ко'фе?","Тебе'","Do you like coffee?","{{Тебе'}} means “to you”.",base="to you")])

# ---------------------------------------------------------------- 2. нет + genitive
write("ru", "net-genitive",
 title="Нет, нет, нет: there is no…", pattern="Genitive after нет: -а / -ы",
 blurb="Say what is missing: У меня' нет пылесо'са. The word after нет changes its ending.",
 tags=["Vacuum cleaners","Food","Electric cars"], hintLabel="Dictionary form",
 learn=[
 card("Нет means “there is no”", """<p>After {{нет}} the thing you are missing takes a new ending. Linguists call this the genitive case. You can call it “the missing form”.</p>
<p class='big'>{{У меня' нет пылесо'са.|p}}</p>
<p class='muted'>I do not have a vacuum cleaner. (Compare {{У меня' есть пылесо'с.}} I have a vacuum cleaner.)</p>"""),
 card("Masculine words: add -а", """<table><tr><th>Dictionary</th><th></th><th>After нет</th></tr>
<tr><td>{{сыр}}</td><td class='arrow'>→</td><td>{{сы'р}}<span class='end'>а</span> [[нет сы'ра]]</td></tr>
<tr><td>{{хлеб}}</td><td class='arrow'>→</td><td>{{хле'б}}<span class='end'>а</span> [[нет хле'ба]]</td></tr>
<tr><td>{{чай}}</td><td class='arrow'>→</td><td>{{ча}}<span class='end'>я</span> [[нет ча'я]]</td></tr>
<tr><td>{{электромоби'ль}}</td><td class='arrow'>→</td><td>{{электромоби'л}}<span class='end'>я</span> [[нет электромоби'ля]]</td></tr></table>
<div class='note'>Words ending in -й or -ь swap that ending for <b>-я</b>.</div>"""),
 card("Feminine words: -а becomes -ы", """<table><tr><th>Dictionary</th><th></th><th>After нет</th></tr>
<tr><td>{{вода'}}</td><td class='arrow'>→</td><td>{{вод}}<span class='end'>ы'</span> [[нет воды']]</td></tr>
<tr><td>{{сестра'}}</td><td class='arrow'>→</td><td>{{сестр}}<span class='end'>ы'</span> [[нет сестры']]</td></tr>
<tr><td>{{му'зыка}}</td><td class='arrow'>→</td><td>{{му'зык}}<span class='end'>и</span> [[нет му'зыки]]</td></tr></table>
<div class='note'>After к, г, х, ж, ч, ш, щ the ending is <b>-и</b> instead of -ы. Watch the stress marks, they sometimes jump.</div>""")],
 wordsTitle="Things that might be missing", wordsSub="Tap ▶ for each one. Hear the new ending.", wordCols=["Dictionary","After нет"],
 words=[["пылесо'с","нет пылесо'са","no vacuum cleaner"],["борщ","нет борща'","no borscht"],["хлеб","нет хле'ба","no bread"],
  ["сыр","нет сы'ра","no cheese"],["чай","нет ча'я","no tea"],["электромоби'ль","нет электромоби'ля","no electric car"],
  ["вода'","нет воды'","no water"],["сестра'","нет сестры'","no sister"],["му'зыка","нет му'зыки","no music"],["ко'шка","нет ко'шки","no cat"]],
 ex=[
 pick("🔌 Vacuum cleaners","У меня' нет ___.","пылесо'са",["пылесо'с","пылесо'са","пылесо'се","пылесо'су"],"I do not have a vacuum cleaner.","Masculine consonant: add {{-а}}.",base="пылесо'с"),
 pick("🧀 Food","В холоди'льнике нет ___.","сы'ра",["сыр","сы'ра","сы'ре","сы'ру"],"There is no cheese in the fridge.","{{сыр → сы'ра}} after {{нет}}.",base="сыр"),
 pick("🍞 Food","Здесь нет ___.","хле'ба",["хлеб","хле'ба","хле'бе","хле'бу"],"There is no bread here.","{{хлеб → хле'ба}}.",base="хлеб"),
 pick("🍲 Food","У нас нет ___.","борща'",["борщ","борща'","борще'","борщу'"],"We have no borscht.","{{борщ → борща'}}, and the stress moves to the end.",base="борщ"),
 pick("💧 Basics","В до'ме нет ___.","воды'",["вода'","воды'","воде'","во'ду"],"There is no water in the house.","Feminine {{-а}} becomes {{-ы}}: {{вода' → воды'}}.",base="вода'"),
 pick("👭 Family","У него' нет ___.","сестры'",["сестра'","сестры'","сестре'","сестру'"],"He has no sister.","{{сестра' → сестры'}}.",base="сестра'"),
 pick("📺 King of the Hill","У Ха'нка нет ___.","ко'шки",["ко'шка","ко'шки","ко'шке","ко'шку"],"Hank has no cat.","{{ко'шка → ко'шки}}.",base="ко'шка"),
 pick("⚡ Electric cars","В электромоби'ле нет ___.","бензи'на",["бензи'н","бензи'на","бензи'не","бензи'ну"],"There is no gasoline in an electric car.","{{бензи'н → бензи'на}}.",base="бензи'н"),
 listen("👂 Listening","Listen. What is missing?","У меня' нет пылесо'са.","A vacuum cleaner",["A vacuum cleaner","A cat","Bread","A car"],"I do not have a vacuum cleaner.","You heard {{пылесо'са}}."),
 listen("👂 Listening","Listen. Where is there no bread?","В магази'не нет хле'ба.","In the store",["In the store","At work","In Moscow","In the castle"],"There is no bread in the store.","{{в магази'не}} is the place, {{нет хле'ба}} is what is missing."),
 listen("👂 Listening","Listen. Is there cheese?","Нет, у нас нет сы'ра.","No, there is no cheese",["No, there is no cheese","Yes, there is cheese","We want cheese","The cheese is good"],"No, we have no cheese.","You heard {{нет сы'ра}}."),
 typ("🎤 Klava Koka","У меня' нет ___.","му'зыки","I have no music.","{{му'зыка → му'зыки}}, ending in -и after к.",base="му'зыка"),
 typ("🍵 Food","У нас нет ___.","ча'я","We have no tea.","{{чай → ча'я}}.",base="чай"),
 typ("👵 Family","У меня' нет ___.","ба'бушки","I have no grandma.","{{ба'бушка → ба'бушки}}.",base="ба'бушка"),
 typ("🧀 Food","На столе' нет ___.","сы'ра","There is no cheese on the table.","{{сыр → сы'ра}}.",base="сыр"),
 typ("⚡ Electric cars","Здесь нет ___.","электромоби'ля","There is no electric car here.","Ending -ь becomes {{-я}}.",base="электромоби'ль")])

# ---------------------------------------------------------------- 3. с + instrumental
write("ru", "s-with-instrumental",
 title="Чай с лимо'ном: with", pattern="Instrumental after с: -ом / -ой",
 blurb="Say what goes with what: чай с лимо'ном, ко'фе с молоко'м. Food and friends.",
 tags=["Food","Scooby-Doo","Friends"], hintLabel="Dictionary form",
 learn=[
 card("“With” is с + a new ending", """<p>The word <b>с</b> means “with”, and the word after it takes the <i>instrumental</i> ending. You can call it “the with-form”.</p>
<p class='big'>{{Чай с лимо'ном.|p}}</p><p class='muted'>Tea with lemon.</p>"""),
 card("The endings", """<table><tr><th>Dictionary</th><th></th><th>With-form</th></tr>
<tr><td>{{лимо'н}}</td><td class='arrow'>→</td><td>{{лимо'н}}<span class='end'>ом</span> [[с лимо'ном]]</td></tr>
<tr><td>{{молоко'}}</td><td class='arrow'>→</td><td>{{молок}}<span class='end'>о'м</span> [[с молоко'м]]</td></tr>
<tr><td>{{ветчина'}}</td><td class='arrow'>→</td><td>{{ветчин}}<span class='end'>о'й</span> [[с ветчино'й]]</td></tr>
<tr><td>{{ма'ма}}</td><td class='arrow'>→</td><td>{{ма'м}}<span class='end'>ой</span> [[с ма'мой]]</td></tr></table>
<div class='note'>Masculine and neuter: <b>-ом</b>. Feminine: <b>-ой</b>. Note that the stress stays on the same syllable as it was in the dictionary form.</div>"""),
 card("Food and people", """<ul class='tight'>
<li>{{Ску'би-Ду ест бутербро'д с колбасо'й.|p}} <span class='muted'>Scooby-Doo eats a sandwich with sausage.</span></li>
<li>{{Я в ба'ре с дру'гом.|p}} <span class='muted'>I am at the bar with a friend.</span></li></ul>
<div class='note'>The same pattern works for people: с мамой, с братом, с другом.</div>""")],
 wordsTitle="With what?", wordsSub="Tap ▶ for each one.", wordCols=["Dictionary","With"],
 words=[["лимо'н","с лимо'ном","with lemon"],["са'хар","с са'харом","with sugar"],["молоко'","с молоко'м","with milk"],
  ["сыр","с сы'ром","with cheese"],["ветчина'","с ветчино'й","with ham"],["колбаса'","с колбасо'й","with sausage"],
  ["вода'","с водо'й","with water"],["ма'ма","с ма'мой","with mom"],["друг","с дру'гом","with a friend"],["брат","с бра'том","with a brother"]],
 ex=[
 pick("🍋 Food","Чай с ___.","лимо'ном",["лимо'н","лимо'ном","лимо'ну","лимо'на"],"Tea with lemon.","Masculine: add {{-ом}}.",base="лимо'н"),
 pick("☕ Food","Ко'фе с ___.","молоко'м",["молоко'","молоко'м","молоку'","молока'"],"Coffee with milk.","Neuter {{-о}} becomes {{-ом}}: {{молоко'м}}.",base="молоко'"),
 pick("🥪 Food","Бутербро'д с ___.","сы'ром",["сыр","сы'ром","сы'ру","сы'ра"],"A sandwich with cheese.","{{сыр → сы'ром}}.",base="сыр"),
 pick("🥪 Food","Бутербро'д с ___.","ветчино'й",["ветчина'","ветчино'й","ветчину'","ветчины'"],"A sandwich with ham.","Feminine {{-а}} becomes {{-ой}}: {{ветчино'й}}.",base="ветчина'"),
 pick("🐶 Scooby-Doo","Ску'би-Ду ест бутербро'д с ___.","колбасо'й",["колбаса'","колбасо'й","колбасу'","колбасы'"],"Scooby-Doo eats a sandwich with sausage.","{{колбаса' → колбасо'й}}.",base="колбаса'"),
 pick("🍵 Food","Чай с ___.","са'харом",["са'хар","са'харом","са'хару","са'хара"],"Tea with sugar.","{{са'хар → са'харом}}.",base="са'хар"),
 pick("👯 Friends","Я в ба'ре с ___.","дру'гом",["друг","дру'гом","дру'гу","дру'га"],"I am at the bar with a friend.","People work the same way: {{с дру'гом}}.",base="друг"),
 pick("🎤 Niletto","Я на конце'рте с ___.","ма'мой",["ма'ма","ма'мой","ма'му","ма'мы"],"I am at the concert with mom.","Feminine: {{-ой}}. And {{на конце'рте}} is lesson 1.",base="ма'ма"),
 listen("👂 Listening","Listen. What is in the tea?","Чай с лимо'ном.","Lemon",["Lemon","Milk","Sugar","Cheese"],"Tea with lemon.","You heard {{с лимо'ном}}."),
 listen("👂 Listening","Listen. What is with the coffee?","Ко'фе с молоко'м.","Milk",["Milk","Lemon","Sugar","Sausage"],"Coffee with milk.","{{с молоко'м}}."),
 listen("👂 Listening","Listen. Who is with me?","Я в Москве' с бра'том.","My brother",["My brother","My friend","My mother","My sister"],"I am in Moscow with my brother.","You heard {{с бра'том}}."),
 typ("🍵 Food","Чай с ___.","са'харом","Tea with sugar.","{{са'хар → са'харом}}.",base="са'хар"),
 typ("👯 Friends","Я в кафе' с ___.","дру'гом","I am at the cafe with a friend.","{{друг → дру'гом}}.",base="друг"),
 typ("👬 Family","Я с ___.","бра'том","I am with my brother.","{{брат → бра'том}}.",base="брат"),
 typ("🍕 Food","Пи'цца с ___.","ветчино'й","Pizza with ham.","{{ветчина' → ветчино'й}}.",base="ветчина'"),
 typ("👨‍👩‍👧 Family","Ма'ма с ___.","па'пой","Mom with dad.","Feminine ending {{-ой}}: {{па'па → па'пой}}.",base="па'па")])

# ---------------------------------------------------------------- 4. ordering
write("ru", "mozhno-ordering",
 title="Мо'жно во'ду, пожа'луйста?", pattern="Ordering: Мо'жно + thing, пожа'луйста",
 blurb="Order in a cafe or shop, with a polite chunk and the -а → -у rule.",
 tags=["Food","Scooby-Doo","Shopping"], hintLabel="Dictionary form",
 learn=[
 card("One chunk for asking", """<p>{{Мо'жно}} means “is it allowed” or “may I”. Put the thing you want right after it, and finish with {{пожа'луйста}}.</p>
<p class='big'>{{Мо'жно чай, пожа'луйста?|p}}</p><p class='muted'>May I have tea, please?</p>"""),
 card("The thing you order", """<p>This is the “thing you want” form (the accusative case, which is where the -а → -у change comes from). <b>Masculine and neuter words do not change.</b> Feminine words ending in -а change to <b>-у</b>.</p>
<ul class='tight'>
<li>{{чай}} → {{Мо'жно чай?|p}}</li>
<li>{{ко'фе}} → {{Мо'жно ко'фе?|p}}</li>
<li>{{вода'}} → {{Мо'жно во'ду?|p}}</li>
<li>{{пи'цца}} → {{Мо'жно пи'ццу?|p}}</li></ul>"""),
 card("Paying", """<ul class='tight'>
<li>{{Счёт, пожа'луйста.|p}} <span class='muted'>The bill, please.</span></li>
<li>{{Спаси'бо!|p}} <span class='muted'>Thank you!</span></li></ul>
<div class='note'>You can also order two things: {{Мо'жно пи'ццу и ко'лу, пожа'луйста?|p}}</div>""")],
 wordsTitle="What to order", wordsSub="Tap ▶ for each one.", wordCols=["Item","Ordering"],
 words=[["чай","Мо'жно чай, пожа'луйста?","May I have tea, please?"],["ко'фе","Мо'жно ко'фе, пожа'луйста?","coffee"],["борщ","Мо'жно борщ, пожа'луйста?","borscht"],
  ["вода'","Мо'жно во'ду, пожа'луйста?","water"],["пи'цца","Мо'жно пи'ццу, пожа'луйста?","pizza"],["ко'ла","Мо'жно ко'лу, пожа'луйста?","cola"],
  ["ка'ша","Мо'жно ка'шу, пожа'луйста?","porridge"],["ку'рица","Мо'жно ку'рицу, пожа'луйста?","chicken"],["ры'ба","Мо'жно ры'бу, пожа'луйста?","fish"],["карто'шка","Мо'жно карто'шку, пожа'луйста?","potato"]],
 ex=[
 pick("💧 Basics","Мо'жно ___, пожа'луйста?","во'ду",["вода'","во'ду","воды'","воде'"],"May I have water, please?","Feminine {{-а}} becomes {{-у}}.",base="вода'"),
 pick("🍕 Food","Мо'жно ___, пожа'луйста?","пи'ццу",["пи'цца","пи'ццу","пи'ццы","пи'цце"],"May I have pizza, please?","{{пи'цца → пи'ццу}}.",base="пи'цца"),
 pick("🍵 Food","Мо'жно ___, пожа'луйста?","чай",["чай","ча'я","ча'ю","ча'ем"],"May I have tea, please?","Masculine things do not change here.",base="чай"),
 pick("☕ Food","Мо'жно ___, пожа'луйста?","ко'фе",["ко'фе","ко'фу","ко'фи"],"May I have coffee, please?","{{ко'фе}} never changes.",base="ко'фе"),
 pick("🥣 Food","Мо'жно ___, пожа'луйста?","ка'шу",["ка'ша","ка'шу","ка'ши","ка'ше"],"May I have porridge, please?","{{ка'ша → ка'шу}}.",base="ка'ша"),
 pick("🙏 Polite","___ мне ко'фе, пожа'луйста?","Мо'жно",["Мо'жно","Нельзя'","Нет","Мо'жешь"],"May I have coffee, please?","{{Мо'жно}} = may I. {{нельзя'}} means not allowed.",base="May I"),
 pick("🐶 Scooby-Doo","Мо'жно ___, пожа'луйста?","ку'рицу",["ку'рица","ку'рицу","ку'рицы","ку'рице"],"May I have chicken, please?","{{ку'рица → ку'рицу}}.",base="ку'рица"),
 pick("🥤 Food","Мо'жно ___, пожа'луйста?","ко'лу",["ко'ла","ко'лу","ко'лы","ко'ле"],"May I have cola, please?","{{ко'ла → ко'лу}}.",base="ко'ла"),
 listen("👂 Listening","Listen. What is ordered?","Мо'жно во'ду, пожа'луйста?","Water",["Water","Tea","Pizza","Soup"],"May I have water, please?","You heard {{во'ду}}."),
 listen("👂 Listening","Listen. What is ordered?","Мо'жно пи'ццу и ко'лу, пожа'луйста?","Pizza and cola",["Pizza and cola","Soup and tea","Porridge and water","Coffee and bread"],"May I have pizza and cola, please?","{{пи'ццу}} and {{ко'лу}}."),
 listen("👂 Listening","Listen. What does the person want?","Счёт, пожа'луйста.","The bill",["The bill","The menu","Water","A table"],"The bill, please.","{{счёт}} is the bill."),
 typ("🥣 Food","Мо'жно ___, пожа'луйста?","ка'шу","May I have porridge, please?","{{ка'ша → ка'шу}}.",base="ка'ша"),
 typ("🥔 Food","Мо'жно ___, пожа'луйста?","карто'шку","May I have a potato, please?","{{карто'шка → карто'шку}}.",base="карто'шка"),
 typ("🐟 Food","Мо'жно ___, пожа'луйста?","ры'бу","May I have fish, please?","{{ры'ба → ры'бу}}.",base="ры'ба"),
 typ("🥄 Food","Мо'жно ___, пожа'луйста?","ло'жку","May I have a spoon, please?","{{ло'жка → ло'жку}}.",base="ло'жка"),
 typ("🙏 Polite","___ мне во'ду, пожа'луйста?","Мо'жно","May I have water, please?","{{Мо'жно}} starts a polite request.",base="May I")])

# ---------------------------------------------------------------- 5. future
write("ru", "budu-future",
 title="Я бу'ду смотре'ть: I will", pattern="Future: бу'ду + infinitive",
 blurb="Talk about plans: За'втра я бу'ду смотре'ть «До'ктор Кто». One helper word plus the verb you already know.",
 tags=["Doctor Who","Foundation","Chernobyl","Cooking"], hintLabel="Hint",
 learn=[
 card("Future = “will be” + verb", """<p>To say what you <i>will</i> do, use a form of {{бу'ду}} (“will be”) and then the dictionary form of the verb.</p>
<p class='big'>{{Я бу'ду смотре'ть сериа'л.|p}}</p><p class='muted'>I will watch the series.</p>"""),
 card("The six forms", """<table><tr><th>Who</th><th>will</th></tr>
<tr><td>{{я}}</td><td>{{бу'ду|p}}</td></tr><tr><td>{{ты}}</td><td>{{бу'дешь|p}}</td></tr>
<tr><td>{{он / она'}}</td><td>{{бу'дет|p}}</td></tr><tr><td>{{мы}}</td><td>{{бу'дем|p}}</td></tr>
<tr><td>{{вы}}</td><td>{{бу'дете|p}}</td></tr><tr><td>{{они'}}</td><td>{{бу'дут|p}}</td></tr></table>"""),
 card("Say when", """<ul class='tight'>
<li>{{За'втра я бу'ду чита'ть «Осно'вание».|p}} <span class='muted'>Tomorrow I will read Foundation.</span></li>
<li>{{Мы бу'дем гото'вить борщ.|p}} <span class='muted'>We will cook borscht.</span></li></ul>
<div class='note'>Time words like {{за'втра}} (tomorrow) can go first. The verb after бу'ду stays in its dictionary form.</div>""")],
 wordsTitle="The forms and some verbs", wordsSub="Tap ▶ for each one.", wordCols=["Word","Future"],
 words=[["я","я бу'ду","I will"],["ты","ты бу'дешь","you will"],["он","он бу'дет","he will"],["мы","мы бу'дем","we will"],
  ["вы","вы бу'дете","you (plural) will"],["они'","они' бу'дут","they will"],["смотре'ть","бу'ду смотре'ть","I will watch"],
  ["слу'шать","бу'ду слу'шать","I will listen"],["чита'ть","бу'ду чита'ть","I will read"],["гото'вить","бу'ду гото'вить","I will cook"]],
 ex=[
 pick("🌌 Doctor Who","Я ___ смотре'ть «До'ктор Кто» за'втра.","бу'ду",["бу'ду","бу'дешь","бу'дет","бу'дем"],"I will watch Doctor Who tomorrow.","{{я бу'ду}}.",base="I will"),
 pick("🎤 Stromae","Ты ___ слу'шать му'зыку?","бу'дешь",["бу'ду","бу'дешь","бу'дет","бу'дем"],"Will you listen to music?","{{ты бу'дешь}}.",base="you will"),
 pick("📚 Foundation","Мы ___ чита'ть «Осно'вание».","бу'дем",["бу'ду","бу'дешь","бу'дет","бу'дем"],"We will read Foundation.","{{мы бу'дем}}.",base="we will"),
 pick("☢️ Atomic Heart","Он ___ игра'ть в «Ато'мное се'рдце».","бу'дет",["бу'ду","бу'дешь","бу'дет","бу'дут"],"He will play Atomic Heart.","{{он бу'дет}}.",base="he will"),
 pick("🎬 Chernobyl","Они' ___ смотре'ть «Черно'быль».","бу'дут",["бу'дем","бу'дете","бу'дет","бу'дут"],"They will watch Chernobyl.","{{они' бу'дут}}.",base="they will"),
 pick("🍲 Food","Вы ___ гото'вить борщ?","бу'дете",["бу'ду","бу'дешь","бу'дем","бу'дете"],"Will you (plural) cook borscht?","{{вы бу'дете}}.",base="you (plural) will"),
 pick("🍵 Food","Я ___ пить чай.","бу'ду",["бу'ду","бу'дешь","бу'дет","бу'дем"],"I will drink tea.","{{я бу'ду}}.",base="I will"),
 pick("🌌 Doctor Who","За'втра я бу'ду смотре'ть сериа'л.","Tomorrow I will watch a series.",["Tomorrow I will watch a series.","Yesterday I watched a series.","I want to watch a series.","I am watching a series now."],"Tomorrow I will watch a series.","{{за'втра}} = tomorrow and {{бу'ду}} = I will.",base="Pick the English meaning"),
 listen("👂 Listening","Listen. What will I do?","Я бу'ду смотре'ть сериа'л.","Watch a series",["Watch a series","Read a book","Cook borscht","Listen to music"],"I will watch a series.","You heard {{бу'ду смотре'ть}}."),
 listen("👂 Listening","Listen. Who will cook?","Мы бу'дем гото'вить борщ.","We will",["We will","I will","You will","They will"],"We will cook borscht.","{{мы бу'дем}}."),
 listen("👂 Listening","Listen. When will they play?","За'втра они' бу'дут игра'ть.","Tomorrow",["Tomorrow","Today","Yesterday","At night"],"Tomorrow they will play.","{{за'втра}} = tomorrow."),
 typ("📚 Foundation","Я ___ чита'ть.","бу'ду","I will read.","{{я бу'ду}}.",base="I will"),
 typ("🎤 Yelle","Ты ___ слу'шать пе'сню?","бу'дешь","Will you listen to the song?","{{ты бу'дешь}}.",base="you will"),
 typ("🌌 Doctor Who","Мы ___ смотре'ть фильм.","бу'дем","We will watch a film.","{{мы бу'дем}}.",base="we will"),
 typ("🍲 Food","Они' ___ гото'вить обе'д.","бу'дут","They will cook lunch.","{{они' бу'дут}}.",base="they will"),
 typ("🎮 Games","Он ___ игра'ть.","бу'дет","He will play.","{{он бу'дет}}.",base="he will")])
