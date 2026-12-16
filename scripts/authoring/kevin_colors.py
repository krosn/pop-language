#!/usr/bin/env python3
"""Kevin's colors lesson (adjective endings match the noun). Run: python3 scripts/authoring/kevin_colors.py, then scripts/build_audio.py."""
from common import *


RED = ["кра'сный", "кра'сная", "кра'сное", "кра'сные"]
ORG = ["ора'нжевый", "ора'нжевая", "ора'нжевое", "ора'нжевые"]
YEL = ["жёлтый", "жёлтая", "жёлтое", "жёлтые"]
GRN = ["зелёный", "зелёная", "зелёное", "зелёные"]
BLU = ["си'ний", "си'няя", "си'нее", "си'ние"]
LBL = ["голубо'й", "голуба'я", "голубо'е", "голубы'е"]
BRN = ["кори'чневый", "кори'чневая", "кори'чневое", "кори'чневые"]
BLK = ["чёрный", "чёрная", "чёрное", "чёрные"]
WHT = ["бе'лый", "бе'лая", "бе'лое", "бе'лые"]
PNK = ["ро'зовый", "ро'зовая", "ро'зовое", "ро'зовые"]
H = "Pick the ending"
T = "Type the color"

write("ru", "tsveta",
 title="Кра'сная луна': colors that match", pattern="Color words match the noun: -ый / -ая / -ое / -ые",
 blurb="Red moons, a blue Nuka-Cola and pink elephants. Make every color agree with its noun, plus the plural and two sneaky colors.",
 tags=["Castlevania","Fallout","Metroid","Disney","Groceries","Synthwave"], hintLabel="Color",
 learn=[
 card("Four endings, one for each kind of noun", """<p>You know that {{ста'рый за'мок}} and {{но'вая игра'}} match. Colors work exactly the same way, and now we add the <b>plural</b>.</p>
<table><tr><th>Noun</th><th>Ending</th><th>Example</th></tr>
<tr><td>masculine</td><td>{{-ый}}</td><td>{{кра'сный за'мок|p}}</td></tr>
<tr><td>feminine</td><td>{{-ая}}</td><td>{{кра'сная луна'|p}}</td></tr>
<tr><td>neuter</td><td>{{-ое}}</td><td>{{кра'сное вино'|p}}</td></tr>
<tr><td>plural</td><td>{{-ые}}</td><td>{{кра'сные шо'рты|p}}</td></tr></table>"""),
 card("Plural: every gender shares one ending", """<p>When the noun is plural, the color ends in {{-ые}}, whether the noun was masculine, feminine or neuter. You already know how to make plural nouns from the {{-ы}} lesson.</p>
<ul class='tight'><li>{{ро'зовые слоны'|p}} <span class='muted'>pink elephants (Dumbo)</span></li>
<li>{{кори'чневые яйца'|p}} <span class='muted'>brown eggs</span></li></ul>
<div class='note'>To pick the ending, find the noun first. What gender is it, or is it plural? The color just copies it.</div>"""),
 card("Two sneaky colors", """<p>Two colors look a little different, but the idea is the same.</p>
<ul class='tight'><li><b>{{си'ний}}</b> is a soft color: {{си'ний}}, {{си'няя}}, {{си'нее}}, {{си'ние}}. Think {{-ий / -яя / -ее / -ие}}.</li>
<li><b>{{голубо'й}}</b> (light blue) has the loud syllable on the ending: {{голубо'й}}, {{голуба'я}}, {{голубо'е}}, {{голубы'е}}.</li></ul>
<p>{{Голуба'я пла'нета|p}} is what Russians call Earth, the blue planet.</p>""")],
 wordsTitle="Ten colors", wordsSub="Tap ▶ to hear the color, then a phrase. Watch the ending change with the noun.", wordCols=["Color","In a phrase"],
 words=[["кра'сный","кра'сные шо'рты","red shorts · Mickey"],["ора'нжевый","ора'нжевый костю'м","orange suit · Metroid"],
  ["жёлтый","жёлтое пла'тье","yellow gown · Belle"],["зелёный","зелёный экра'н","green screen · Pip-Boy"],
  ["си'ний","си'няя «Ну'ка-Ко'ла»","blue Nuka-Cola · Fallout"],["голубо'й","голубо'й джин","blue Genie · Disney"],
  ["кори'чневый","кори'чневые яйца'","brown eggs · Groceries"],["чёрный","чёрный хлеб","black bread · Groceries"],
  ["бе'лый","бе'лый «Феррари»","white Ferrari · Synthwave"],["ро'зовый","ро'зовые слоны'","pink elephants · Dumbo"]],
 ex=[
 pick("🧞 Disney","Вот ___ шо'рты.","кра'сные",RED,"Here are red shorts.","{{шо'рты}} is plural, so the color ends in {{-ые}}.",H),
 pick("🚀 Metroid","Вот ___ костю'м.","ора'нжевый",ORG,"Here is an orange suit.","{{костю'м}} is masculine, so {{-ый}}.",H),
 pick("🧞 Disney","Вот ___ пла'тье Бе'лль.","жёлтое",YEL,"Here is Belles yellow gown.","{{пла'тье}} is neuter, so {{-ое}}.",H),
 pick("☢️ Fallout","Вот ___ «Ну'ка-Ко'ла».","си'няя",BLU,"Here is a blue Nuka-Cola.","{{ко'ла}} is feminine, so the soft color ends in {{-яя}}.",H),
 pick("🧞 Disney","Вот ___ джин.","голубо'й",LBL,"Here is the blue Genie.","{{джин}} is masculine, so {{голубо'й}}. The loud syllable stays on the ending.",H),
 typ("🧛 Castlevania","Вот ___ луна'.","кра'сная","Here is a red moon.","{{луна'}} is feminine, so {{-ая}}.",T),
 listen("👂 Listening","Listen. What did you hear?","Вот чёрный хлеб.","Вот чёрный хлеб.",["Вот чёрный хлеб.","Вот бе'лый хлеб.","Вот чёрные оли'вки.","Вот чёрная ко'шка."],"Here is black bread.","You heard {{чёрный}} with the masculine {{хлеб}}."),
 pick("🎸 Pop punk","Вот ___ джи'нсы.","си'ние",BLU,"Here are blue jeans.","{{джи'нсы}} is plural, so the soft color ends in {{-ие}}.",H),
 typ("🍷 Groceries","Вот ___ вино'.","бе'лое","Here is white wine.","{{вино'}} is neuter, so {{-ое}}.",T),
 pick("🚀 Metroid","Вот ___ пла'нета.","голуба'я",LBL,"Here is the blue planet.","{{пла'нета}} is feminine, so {{голуба'я}}. Russians call Earth {{Голуба'я пла'нета}}.",H),
 pick("🌃 Synthwave","Вот ___ «Феррари».","бе'лый",WHT,"Here is a white Ferrari.","{{Феррари}} is masculine here (a car), so {{-ый}}.",H),
 typ("🧞 Disney","Вот ___ слоны'.","ро'зовые","Here are pink elephants.","{{слоны'}} is plural, so {{-ые}}.",T),
 pick("🧞 Disney","Вот ___ пла'тье Зо'лушки.","си'нее",BLU,"Here is Cinderellas blue gown.","{{пла'тье}} is neuter, so the soft color ends in {{-ее}}.",H),
 pick("🥚 Groceries","Вот ___ яйца'.","кори'чневые",BRN,"Here are brown eggs.","{{яйца'}} is plural, so {{-ые}}.",H),
 listen("👂 Listening","Listen. What did you hear?","Вот зелёный экра'н.","Вот зелёный экра'н.",["Вот зелёный экра'н.","Вот зелёная ма'шина.","Вот зелёное мо'ре.","Вот зелёные я'блоки."],"Here is a green screen.","You heard {{зелёный}} with the masculine {{экра'н}}."),
 typ("🌃 Synthwave","Вот ___ не'бо.","голубо'е","Here is a blue sky.","{{не'бо}} is neuter, so {{голубо'е}}.",T),
 ])
