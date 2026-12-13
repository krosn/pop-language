#!/usr/bin/env python3
"""Kevin's "Where? Part two" lesson. Run: python3 scripts/authoring/kevin_where2.py, then scripts/build_audio.py ru/prepositional-where-2."""
from common import *

def interleave(qs, order):
    """Reorder questions so the same scenario (-у', unchanging, -е) never runs back to back."""
    assert sorted(order) == list(range(len(qs)))
    return [qs[i] for i in order]

write("ru", "prepositional-where-2",
 title="Where? Part two: в лесу' и в метро'", pattern="Where-form exceptions: -у' words and words that never change",
 blurb="Two exceptions to в/на + -е: в лесу', на мосту', and borrowed words like в метро', в кафе', в кино'.",
 tags=["Castlevania","Taskmaster","King of the Hill","Fallout","Disney"], hintLabel="Dictionary form",
 learn=[
 card("Exception 1: a loud -у' ending", """<p>In part one, the where-form ended in <b>-е</b>. A small group of short, common masculine words use a loud <b>-у'</b> instead.</p>
<p class='big'>{{Бэ'мби в лесу'.|p}}</p>
<p class='muted'>Bambi is in the forest. The dictionary form is {{лес}}, the where-form is {{лесу'}}, not лесе.</p>
<ul class='tight'><li>{{лес|p}} → {{в лесу'|p}} <span class='muted'>forest</span></li>
<li>{{сад|p}} → {{в саду'|p}} <span class='muted'>garden (Peggy Hill's roses)</span></li>
<li>{{шкаф|p}} → {{в шкафу'|p}} <span class='muted'>cupboard (hiding a Taskmaster prize)</span></li></ul>"""),
 card("More -у' words to learn as pairs", """<p>There is no rule for which words do this, so learn them as pairs. These are the ones you will meet most:</p>
<ul class='tight'><li>{{пол|p}} → {{на полу'|p}} <span class='muted'>floor</span></li>
<li>{{мост|p}} → {{на мосту'|p}} <span class='muted'>bridge</span></li>
<li>{{аэропорт|p}} → {{в аэропорту'|p}} <span class='muted'>airport</span></li>
<li>{{у'гол|p}} → {{в углу'|p}} <span class='muted'>corner</span></li>
<li>{{год|p}} → {{в э'том году'|p}} <span class='muted'>this year</span></li></ul>
<div class='note'>The stress sits on the -у', so the word feels like it is shouting its ending. Most other masculine words still use -е: {{в за'мке}}, {{на конце'рте}}, {{в магази'не}}.</div>"""),
 card("Exception 2: words that never change", """<p>Some borrowed words end in a vowel and <b>never change</b>. The where-form is just в or на plus the same word.</p>
<table><tr><th>Word</th><th>Where-form</th></tr>
<tr><td>{{метро'|p}}</td><td>{{в метро'|p}}</td></tr>
<tr><td>{{кафе'|p}}</td><td>{{в кафе'|p}}</td></tr>
<tr><td>{{кино'|p}}</td><td>{{в кино'|p}}</td></tr>
<tr><td>{{такси'|p}}</td><td>{{в такси'|p}}</td></tr>
<tr><td>{{казино'|p}}</td><td>{{в казино'|p}}</td></tr></table>
<div class='note'>Do not add -е to these. Not кафее, not метре. Their ending stays the same in every case, forever.</div>"""),
 card("Which one do I use?", """<ol class='tight'><li>Does the word end in -о, -е or -и and come from another language (метро', кафе', такси')? Then <b>it never changes</b>.</li>
<li>Is it one of the short -у' words (лес, сад, шкаф, пол, мост, аэропорт, у'гол, год)? Then <b>-у'</b>.</li>
<li>Anything else? Then the part one rule, <b>-е</b>.</li></ol>
<p class='muted'>Questions in this lesson mix all three, so keep checking the list.</p>""")],
 wordsTitle="Hear the exceptions", wordsSub="Tap ▶ next to a word to hear it, then the phrase.", wordCols=["Word","In / at"],
 words=[["лес","в лесу'","forest · Disney"],["сад","в саду'","garden · King of the Hill"],["шкаф","в шкафу'","cupboard · Taskmaster"],
  ["пол","на полу'","floor"],["мост","на мосту'","bridge · Castlevania"],["аэропорт","в аэропорту'","airport · relatives"],
  ["метро'","в метро'","metro · never changes"],["кафе'","в кафе'","café · never changes"],["кино'","в кино'","cinema · never changes"],["такси'","в такси'","taxi · never changes"]],
 ex=interleave([
 pick("🧛 Castlevania","Ри'хтер на ___.","мосту'",["мосту'","мосте'","моста'","мост"],"Richter is on the bridge.","{{мост}} is one of the loud -у' words: {{на мосту'}}.","Dictionary form: мост"),
 pick("🧛 Castlevania","Мари'я в ___.","за'мке",["за'мке","замку'","за'мок","за'мка"],"Maria is in the castle.","{{за'мок}} is a regular word, so it takes -е: {{в за'мке}}. Only the short -у' words are different.","Dictionary form: за'мок"),
 pick("📺 King of the Hill","Пе'гги в ___.","саду'",["саду'","саде'","сада'","сад"],"Peggy is in the garden.","{{сад}} is a loud -у' word: {{в саду'}}.","Dictionary form: сад"),
 pick("🎭 Taskmaster","Приз в ___.","шкафу'",["шкафе'","шкафу'","шкафа'","шкаф"],"The prize is in the cupboard.","{{шкаф}} takes loud -у': {{в шкафу'}}.","Dictionary form: шкаф"),
 listen("👂 Moscow","Listen. Where are they?","Мы в метро'.","Мы в метро'.",["Мы в метро'.","Мы в кино'.","Мы в кафе'.","Мы в такси'."],"We are in the metro.","You heard {{Мы в метро'.}} The word {{метро'}} never changes."),
 pick("🎭 Taskmaster","Уча'стник шо'у на ___.","полу'",["полу'","поле'","пола'","пол"],"The contestant is on the floor.","{{пол}} is a loud -у' word: {{на полу'}}.","Dictionary form: пол"),
 pick("🚇 Moscow","Мы в ___.","метро'",["метре'","метро'","метру'"],"We are in the metro.","{{метро'}} is borrowed and never changes: {{в метро'}}.","Dictionary form: метро'"),
 pick("🪐 Metroid","Са'мус на ___.","пла'нете",["пла'нете","планету'","пла'нет","пла'неты"],"Samus is on the planet.","{{пла'нета}} is a regular -а word, so it takes -е: {{на пла'нете}}.","Dictionary form: пла'нета"),
 pick("☢️ Fallout","Курье'р в ___.","казино'",["казине'","казино'","казину'"],"The Courier is in the casino.","{{казино'}} ends in -о and never changes: {{в казино'}}.","Dictionary form: казино'"),
 pick("🎸 Pop punk","Мы в ___ по'сле конце'рта.","кафе'",["кафе'","кафи'","кафее'"],"We are in a café after the concert.","{{кафе'}} never changes. Even though a quiet -е sounds like и, you still write {{в кафе'}}.","Dictionary form: кафе'"),
 pick("🐾 Disney","Бэ'мби в ___.","лесу'",["лесу'","лесе'","леса'","лес"],"Bambi is in the forest.","{{лес}} is a loud -у' word: {{в лесу'}}.","Dictionary form: лес"),
 typ("🌃 Synthwave","Мы в ___ и слу'шаем синтве'йв.","такси'","We are in a taxi and listening to synthwave.","{{такси'}} never changes: {{в такси'}}.","Dictionary form: такси'"),
 typ("👪 Family","Ба'бушка в ___.","аэропорту'","Grandma is at the airport.","{{аэропо'рт}} takes loud -у': {{в аэропорту'}}.","Dictionary form: аэропорт"),
 pick("🚀 Outer Worlds","Мы на ___.","корабле'",["корабле'","кора'бле","кора'блю","корабли'"],"We are on the ship.","{{кора'бль}} ends in -ь, so it takes -е and the stress moves: {{на корабле'}}.","Dictionary form: кора'бль"),
 pick("🐾 Disney","Мы в ___ на мультфи'льме.","кино'",["кине'","кино'","кину'"],"We are at the movies, at a cartoon.","{{кино'}} is borrowed and never changes: {{в кино'}}.","Dictionary form: кино'"),
 pick("🎸 Pop punk","Мы на ___.","конце'рте",["конце'рте","концерту'","конце'рт","конце'рта"],"We are at the concert.","{{конце'рт}} is a regular word, so it takes -е: {{на конце'рте}}.","Dictionary form: конце'рт"),
 ], [0,4,1,2,6,7,3,8,5,13,9,10,15,11,12,14]))
