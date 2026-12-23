#!/usr/bin/env python3
"""Kevin's год / го'да / лет lesson. Run: python3 scripts/authoring/kevin_god_let.py, then scripts/build_audio.py."""
from common import *

Y = ["год", "го'да", "лет"]
H = "Pick the word for years"
write("ru", "god-goda-let",
 title="Год, го'да, лет: how old", pattern="1 год, 2-4 го'да, 5+ лет (and 11-14 лет)",
 blurb="Say how old someone is, or how long ago something came out. Years have three shapes.",
 tags=["Metroid", "Fallout", "Castlevania", "Disney", "Basics"], hintLabel="Years",
 learn=[
 card("Three shapes for years", """<p>The word for <b>year</b> changes with the last number you say. Only three shapes to learn.</p>
<table><tr><th>Ends in</th><th>Word</th><th>Example</th></tr>
<tr><td>1</td><td>{{год}}</td><td>{{оди'н год|p}}</td></tr>
<tr><td>2, 3, 4</td><td>{{го'да}}</td><td>{{три го'да|p}}</td></tr>
<tr><td>5 to 0</td><td>{{лет}}</td><td>{{пять лет|p}}</td></tr></table>
<p>Only the <b>last</b> word counts: {{два'дцать оди'н год}}, {{три'дцать три го'да}}, {{со'рок лет}}.</p>"""),
 card("The exception: 11 to 14", """<p>The teens are always {{лет}}, even though they end in 1, 2, 3 or 4.</p>
<ul class='tight'><li>{{оди'ннадцать лет|p}}</li><li>{{двена'дцать лет|p}}</li><li>{{четы'рнадцать лет|p}}</li></ul>
<div class='note'>So {{два'дцать два го'да}} (22) but {{двена'дцать лет}} (12).</div>"""),
 card("Saying your age", """<p>Age uses {{мне}} (to me) and {{тебе'}} (to you) with no verb. Learn these as blocks.</p>
<ul class='tight'><li>{{Мне три'дцать оди'н год.|p}} <span class='muted'>I am 31.</span></li>
<li>{{Ей два'дцать два го'да.|p}} <span class='muted'>She is 22.</span></li>
<li>{{Ему' со'рок лет.|p}} <span class='muted'>He is 40.</span></li>
<li>{{Ско'лько тебе' лет?|p}} <span class='muted'>How old are you?</span></li></ul>
<p>Use {{Ско'лько вам лет?}} to be polite. After {{ско'лько}} and {{мно'го}}, always {{лет}}.</p>""")],
 wordsTitle="Years", wordsSub="Tap ▶ to hear the number, then the phrase.", wordCols=["Number","In a phrase"],
 words=[["оди'н год","Мне два'дцать оди'н год","I am 21 · Basics"],
  ["два го'да","Сериа'лу «Fallout» два го'да","The Fallout series is 2 years old · Fallout"],
  ["три го'да","Ма'льчику три го'да","The boy is 3 · Basics"],
  ["четы'ре го'да","Мое'й игре' четы'ре го'да","My game is 4 years old · Games"],
  ["пять лет","Пять лет назад","Five years ago · Basics"],
  ["со'рок лет","Игре' «Метро'ид» со'рок лет","Metroid is 40 years old · Metroid"],
  ["шестна'дцать лет","Ариэ'ли шестна'дцать лет","Ariel is 16 · Disney"],
  ["пятьсо'т лет","Вампи'ру пятьсо'т лет","The vampire is 500 · Castlevania"],
  ["мно'го лет","Он живёт здесь мно'го лет","He has lived here many years · Basics"],
  ["Ско'лько лет?","Ско'лько тебе' лет?","How old are you? · Basics"]],
 ex=[
 pick("🧛 Castlevania","Вампи'ру пятьсо'т ___.","лет",Y,"The vampire is five hundred years old.","{{пятьсо'т}} ends in the big-number group, so {{лет}}.",H),
 pick("🇷🇺 Basics","Мне два'дцать оди'н ___.","год",Y,"I am twenty-one.","The last word is {{оди'н}}, so {{год}}.",H),
 pick("🇷🇺 Basics","Ему' три'дцать три ___.","го'да",Y,"He is thirty-three.","The last word is {{три}}, so {{го'да}}.",H),
 pick("🧞 Disney","Ариэ'ли шестна'дцать ___.","лет",Y,"Ariel is sixteen.","Teens are always {{лет}}.",H),
 listen("👂 Listening","Listen. What did you hear?","Мое'й игре' четы'ре го'да.","Мое'й игре' четы'ре го'да.",["Мое'й игре' четы'ре го'да.","Мое'й игре' пять лет.","Мое'й игре' оди'н год.","Мое'й игре' четы'рнадцать лет."],"My game is four years old.","You heard {{четы'ре го'да}}."),
 typ("🚗 Basics","Мое'й ма'шине оди'н ___.","год","My car is one year old.","{{оди'н}} means {{год}}.","Type the word"),
 pick("🚀 Metroid","Игре' «Метро'ид» со'рок ___.","лет",Y,"Metroid is forty years old.","{{со'рок}} is a big number, so {{лет}}.",H),
 pick("☢️ Fallout","Сериа'лу «Fallout» два ___.","го'да",Y,"The Fallout series is two years old.","{{два}} means {{го'да}}.",H),
 pick("🇷🇺 Basics","Ребёнку четы'рнадцать ___.","лет",Y,"The kid is fourteen.","14 is a teen, so {{лет}}, not {{го'да}}.",H),
 typ("🇷🇺 Basics","Подру'ге два'дцать четы'ре ___.","го'да","My friend is twenty-four.","The last word is {{четы'ре}}, so {{го'да}}.","Type the word"),
 pick("🐱 Basics","Коту' оди'н ___.","год",Y,"The cat is one.","{{оди'н}} means {{год}}.",H),
 pick("🇷🇺 Basics","Он живёт здесь мно'го ___.","лет",Y,"He has lived here for many years.","After {{мно'го}} it is always {{лет}}.",H),
 pick("🇷🇺 Basics","Ма'льчику три ___.","го'да",Y,"The boy is three.","{{три}} means {{го'да}}.",H),
 listen("👂 Listening","Listen. What did you hear?","Ему' пятьдеся'т лет.","Ему' пятьдеся'т лет.",["Ему' пятьдеся'т лет.","Ему' пятьдеся'т оди'н год.","Ему' пятьдеся'т два го'да.","Ему' пятна'дцать лет."],"He is fifty.","You heard {{пятьдеся'т лет}}."),
 pick("🌃 Synthwave","Дидже'ю три'дцать оди'н ___.","год",Y,"The DJ is thirty-one.","The last word is {{оди'н}}, so {{год}}.",H),
 typ("🇷🇺 Basics","Ско'лько тебе' ___?","лет","How old are you?","After {{ско'лько}} it is always {{лет}}.","Type the word"),
 ])
