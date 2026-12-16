#!/usr/bin/env python3
"""Kevin: past tense of Duolingo verbs (быть, есть, пить, готовить...). Run: python3 scripts/authoring/kevin_past_duo.py, then scripts/build_audio.py."""
from common import *
M = lambda a,b,c: [a,b,c]
write("ru", "past-duo-verbs",
 title="Был, была', ел, гото'вил: was, ate, cooked", pattern="Past -л / -ла / -ли on Duolingo verbs (быть, есть, пить, гото'вить)",
 blurb="The same past endings, now on verbs you meet in Duolingo. Two of them look different from the dictionary form.",
 tags=["Taskmaster","King of the Hill","Fallout","Metroid","Castlevania","Groceries"], hintLabel="Verb",
 learn=[
 card("Same endings, familiar verbs", """<p>You know the rule: drop {{-ть}}, add {{-л}} for he, {{-ла}} for she, {{-ли}} for they. Duolingo's most common verbs follow it too.</p>
<table><tr><th>Verb</th><th>he</th><th>she</th><th>they</th></tr>
<tr><td>{{быть}} <span class='muted'>to be</span></td><td>{{был|p}}</td><td>{{была'|p}}</td><td>{{бы'ли|p}}</td></tr>
<tr><td>{{гото'вить}} <span class='muted'>to cook</span></td><td>{{гото'вил|p}}</td><td>{{гото'вила|p}}</td><td>{{гото'вили|p}}</td></tr></table>
<p class='big'>{{Где ты был вчера'?|p}}</p><p class='muted'>Where were you yesterday?</p>"""),
 card("Spot the odd one: есть", """<p>{{есть}} (to eat) has no {{-ть}} to drop in the usual way. Drop the whole {{-сть}} and you get the stem {{е-}}.</p>
<ul class='tight'><li>{{Хэ'нк ел.|p}} <span class='muted'>Hank ate.</span></li>
<li>{{Она' е'ла.|p}} <span class='muted'>She ate.</span></li>
<li>{{Мы е'ли борщ.|p}} <span class='muted'>We ate borscht.</span></li></ul>
<div class='note'>Do not confuse {{ел}} (he ate) with {{ем}} (I eat). Today is only the past.</div>"""),
 card("Where does the loud syllable go?", """<p>For some short verbs, the feminine form is the one that is loud on the ending. Listen for it.</p>
<table><tr><th>he</th><th>she</th><th>they</th></tr>
<tr><td>{{пил|p}}</td><td>{{пила'|p}}</td><td>{{пи'ли|p}}</td></tr>
<tr><td>{{спал|p}}</td><td>{{спала'|p}}</td><td>{{спа'ли|p}}</td></tr></table>
<div class='note'>Only the feminine jumps to the end: {{была'}}, {{пила'}}, {{спала'}}. Longer verbs like {{гото'вить}} keep the loud syllable in place.</div>""")],
 wordsTitle="Six Duolingo verbs", wordsSub="Tap ▶ to hear he, she and they.", wordCols=["Verb","он · она' · они'"],
 words=[["быть","был · была' · бы'ли","to be"],["есть","ел · е'ла · е'ли","to eat · stem is е-"],["пить","пил · пила' · пи'ли","to drink"],
  ["гото'вить","гото'вил · гото'вила · гото'вили","to cook"],["спать","спал · спала' · спа'ли","to sleep"],["купи'ть","купи'л · купи'ла · купи'ли","to buy"]],
 ex=[
 pick("📺 King of the Hill","Хэ'нк ___ пи'во.","пил",["пил","пила'","пи'ли"],"Hank drank beer.","Hank is he, so {{пил}}.","Pick the past form"),
 pick("🚀 Metroid","Са'мус ___ на пла'нете.","была'",["был","была'","бы'ли"],"Samus was on the planet.","Samus is she, so {{была'}}. Loud syllable at the end.","Pick the past form"),
 pick("🍽️ Groceries","Ба'бушка ___ борщ.","е'ла",["ел","е'ла","е'ли"],"Grandma ate borscht.","She: {{е'ла}}. The stem is {{е-}}.","Pick the past form"),
 typ("📺 Taskmaster","Грег ___ торт. (гото'вить, он)","гото'вил","Greg cooked a cake.","He: {{гото'вил}}.","гото'вить"),
 pick("🧛 Castlevania","Алука'рд ___ в за'мке.","спал",["спал","спала'","спа'ли"],"Alucard slept in the castle.","He: {{спал}}.","Pick the past form"),
 listen("👂 Listening","Listen. Who ate?","Хэ'нк ел.","Хэ'нк",["Хэ'нк","Бе'лль","мы","они'"],"Hank ate.","You heard {{ел}}, the he-form."),
 pick("☢️ Fallout","Мы ___ в у'бежище.","бы'ли",["был","была'","бы'ли"],"We were in the vault.","We: {{бы'ли}}.","Pick the past form"),
 typ("🍽️ Groceries","Я ___ молоко'. (купи'ть, я, a woman)","купи'ла","I bought milk.","A woman says {{купи'ла}}.","купи'ть"),
 pick("🧞 Disney","Ты ___ чай? (пить, ты, a man)","пил",["пил","пила'","пи'ли"],"Did you drink tea?","A man: {{пил}}.","Pick the past form"),
 pick("📺 Taskmaster","Они' ___ в студии.","бы'ли",["был","была'","бы'ли"],"They were in the studio.","They: {{бы'ли}}.","Pick the past form"),
 listen("👂 Listening","Listen. Who cooked?","Ба'бушка гото'вила обе'д.","Ба'бушка",["Ба'бушка","Де'душка","мы","они'"],"Grandma cooked dinner.","You heard {{гото'вила}}, with -ла, so a woman."),
 typ("👪 Family","Она' ___ пельме'ни. (есть)","е'ла","She ate dumplings.","She: {{е'ла}}.","есть"),
 pick("🚀 Outer Worlds","Они' ___ на корабле'.","спа'ли",["спал","спала'","спа'ли"],"They slept on the ship.","They: {{спа'ли}}.","Pick the past form"),
 typ("🍽️ Groceries","Мы ___ хлеб. (купи'ть)","купи'ли","We bought bread.","We: {{купи'ли}}.","купи'ть"),
 typ("🧛 Castlevania","Где ты ___ вчера'? (быть, ты, a man)","был","Where were you yesterday?","A man: {{был}}.","быть"),
 pick("🧞 Disney","Мама ___ ужин.","гото'вила",["гото'вил","гото'вила","гото'вили"],"Mom cooked dinner.","She: {{гото'вила}}.","Pick the past form"),
 ])
