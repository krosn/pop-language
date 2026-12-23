#!/usr/bin/env python3
"""Kevin's going verbs lesson (иду', е'ду, хожу', ухожу', прихожу'). Run: python3 scripts/authoring/kevin_going.py, then scripts/build_audio.py."""
from common import *

V = ["иду'", "е'ду", "хожу'", "ухожу'", "прихожу'"]
H = "Pick the verb"
write("ru", "idu-edu-khozhu",
 title="Иду', е'ду, хожу': ways of going", pattern="я иду' / я е'ду / я хожу' / я ухожу' / я прихожу'",
 blurb="Five I-forms for going: on foot, by vehicle, regularly, leaving and coming. Just the I-form of each.",
 tags=["Castlevania", "Fallout", "Pop punk", "Disney", "Groceries", "Family"], hintLabel="Going",
 learn=[
 card("Right now: on foot or by vehicle", """<p>Russian has no single word for <b>go</b>. You choose by <i>how</i> you travel.</p>
<table><tr><th>How</th><th>I-form</th><th>Example</th></tr>
<tr><td>on foot, right now</td><td>{{иду'}}</td><td>{{Я иду' домо'й.|p}}</td></tr>
<tr><td>by car, bus, train, right now</td><td>{{е'ду}}</td><td>{{Я е'ду в Москву'.|p}}</td></tr></table>
<p>{{Я иду'}} also covers <b>I am on my way</b>: {{Я иду'!}} means I am coming.</p>"""),
 card("Regularly: хожу'", """<p>For a habit, a repeated trip, use {{хожу'}}. It is the repeating partner of {{иду'}}. The {{д}} turns into {{ж}}, but only in the {{я}} form.</p>
<ul class='tight'><li>{{Я ка'ждую неде'лю хожу' в магази'н.|p}} <span class='muted'>I go to the store every week.</span></li>
<li>{{Я хожу' в шко'лу.|p}} <span class='muted'>I attend school.</span></li></ul>
<div class='note'>That second one is the <b>I attend</b> meaning: you go there again and again.</div>"""),
 card("Leaving and coming: ухожу', прихожу'", """<p>Add a front piece to {{хожу'}}. {{у-}} means away, {{при-}} means arriving.</p>
<ul class='tight'><li>{{Я ухожу'.|p}} <span class='muted'>I am leaving.</span></li>
<li>{{Я прихожу'.|p}} <span class='muted'>I come, I arrive (usually a habit).</span></li>
<li>{{Я ка'ждое воскресе'нье прихожу' к ба'бушке.|p}} <span class='muted'>Every Sunday I come to Grandma.</span></li></ul>
<div class='note'>For <b>I am coming right now</b>, say {{Я иду'}}, not {{прихожу'}}.</div>""")],
 wordsTitle="Going", wordsSub="Tap ▶ to hear the verb, then the phrase.", wordCols=["Verb","In a phrase"],
 words=[["иду'","Я иду' по за'мку","I am walking through the castle · Castlevania"],
  ["е'ду","Я е'ду по пусты'не","I am driving through the wasteland · Fallout"],
  ["хожу'","Я хожу' в магази'н ка'ждую неде'лю","I go to the store every week · Groceries"],
  ["хожу' в шко'лу","Я хожу' в шко'лу","I attend school · Basics"],
  ["ухожу'","Мне пора'. Я ухожу'","Time to go. I am leaving · Basics"],
  ["прихожу'","Я прихожу' к ба'бушке","I come to Grandma · Family"],
  ["иду' (я иду'!)","Я иду'!","I am coming! · Basics"],
  ["е'ду на метро'","Я е'ду на конце'рт на метро'","I am riding the metro to a concert · Pop punk"],
  ["хожу' в кино'","Я хожу' в кино' на фи'льмы «Ди'снея»","I go to Disney movies · Disney"],
  ["е'ду домо'й","Я е'ду домо'й на авто'бусе","I am riding the bus home · Basics"]],
 ex=[
 pick("🧛 Castlevania","Я ___ по за'мку пешко'м.","иду'",V,"I am walking through the castle.","On foot, right now: {{иду'}}.",H),
 pick("☢️ Fallout","Я ___ на маши'не по пусты'не.","е'ду",V,"I am driving through the wasteland.","By vehicle, right now: {{е'ду}}.",H),
 pick("🛒 Groceries","Я ка'ждую неде'лю ___ в «Пятёрочку».","хожу'",V,"I go to Pyaterochka every week.","Every week means a habit: {{хожу'}}.",H),
 pick("👋 Basics","Пока'! Я ___.","ухожу'",V,"Bye! I am leaving.","Leaving: {{ухожу'}}.",H),
 listen("👂 Listening","Listen. What did you hear?","Я иду' домо'й.","Я иду' домо'й.",["Я иду' домо'й.","Я е'ду домо'й.","Я хожу' домо'й.","Я ухожу' домо'й."],"I am walking home.","You heard {{иду'}}, on foot."),
 pick("👵 Family","Я ка'ждое воскресе'нье ___ к ба'бушке.","прихожу'",V,"Every Sunday I come to Grandma.","A repeated coming: {{прихожу'}}.",H),
 pick("🎸 Pop punk","Я ___ на конце'рт на метро'.","е'ду",V,"I am riding the metro to a concert.","The metro is a vehicle: {{е'ду}}.",H),
 typ("🏫 Basics","Я ка'ждый день ___ в шко'лу.","хожу'","I go to school every day.","Every day, a habit: {{хожу'}}.","Type the verb"),
 listen("👂 Listening","Listen. What did you hear?","Я ухожу' с рабо'ты.","Я ухожу' с рабо'ты.",["Я ухожу' с рабо'ты.","Я прихожу' на рабо'ту.","Я иду' на рабо'ту.","Я хожу' на рабо'ту."],"I am leaving work.","You heard {{ухожу'}}, leaving."),
 pick("🎬 Disney","Я ча'сто ___ в кино' на фи'льмы «Ди'снея».","хожу'",V,"I often go to Disney movies.","Often means a habit: {{хожу'}}.",H),
 pick("🚶 Basics","Я сейча'с ___ в кино' пешко'м.","иду'",V,"I am walking to the movies right now.","On foot, right now: {{иду'}}.",H),
 typ("🚌 Basics","Я сейча'с ___ домо'й на авто'бусе.","е'ду","I am riding the bus home right now.","A bus is a vehicle: {{е'ду}}.","Type the verb"),
 pick("🏫 Basics","Я ___ в шко'лу в понеде'льник.","хожу'",V,"I attend school on Mondays.","A repeated trip: {{хожу'}}. This is the attend meaning.",H),
 pick("📞 Basics","Ты где? — Я ___! Я уже' на у'лице.","иду'",V,"Where are you? I am coming! I am already outside.","I am on my way: {{иду'}}.",H),
 typ("👋 Basics","Мне пора'. Я ___.","ухожу'","Time for me to go. I am leaving.","Leaving: {{ухожу'}}.","Type the verb"),
 ])
