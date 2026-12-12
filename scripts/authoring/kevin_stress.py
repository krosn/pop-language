#!/usr/bin/env python3
"""Kevin's "Stress & endings" collection (2 lessons). Run: python3 scripts/authoring/kevin_stress.py, then scripts/build_audio.py."""
from common import *

def said(tag, word, a, opts, en, why, kind="pick"):
    """'<word> is said ___' question; the audio plays the real word, not the blank sentence."""
    d = dict(k=kind, tag=tag, s=f"{word} is said ___.", base="How it sounds", a=a, en=en, why=why, say=word)
    if kind == "pick": d["opts"] = opts
    return d

# ------------------------------------------------------------ 1. loud and quiet vowels
write("ru", "stress-reduction",
 title="Ударе'ние: the loud syllable", pattern="Stress: quiet о sounds like а, quiet е like и",
 blurb="Why молоко' sounds like малако'. Learn to hear the loud syllable, with Бельмо'нт, метро' and Москва'.",
 tags=["Castlevania","Metroid","Scooby-Doo","Pop punk","Outer Worlds"], hintLabel="Word",
 learn=[
 card("Every word has one loud syllable", """<p>In Russian, one syllable in each word is <b>loud and long</b>. That is the stress, and it is the only place where the vowel is said fully. Everywhere else the vowels get quiet. Real Russian text has no stress marks, so learn the loud syllable together with the word.</p>
<ul class='tight'><li>{{молоко'|p}} <span class='muted'>milk, loud on the last syllable</span></li>
<li>{{Москва'|p}} <span class='muted'>Moscow, loud on the last syllable</span></li>
<li>{{соба'ка|p}} <span class='muted'>dog, loud on the middle syllable (Scooby-Doo, the famous one)</span></li></ul>"""),
 card("Quiet о sounds like а", """<p>Spelling stays the same, but a quiet {{о}} is said like {{а}}. Only the loud one is a real {{о}}.</p>
<table><tr><th>Written</th><th>Said</th></tr>
<tr><td>{{молоко'|p}}</td><td>{{малако'|p}}</td></tr>
<tr><td>{{хорошо'|p}}</td><td>{{харашо'|p}}</td></tr>
<tr><td>{{соба'ка|p}}</td><td>{{саба'ка|p}}</td></tr></table>
<div class='note'>This is why Russians can hear that you are reading letters instead of words. Say the loud syllable longer and the rest short.</div>"""),
 card("Quiet е and я sound like и", """<p>A quiet {{е}} (or {{я}}) before the loud syllable is said like a short {{и}}.</p>
<table><tr><th>Written</th><th>Said</th></tr>
<tr><td>{{метро'|p}}</td><td>{{митро'|p}}</td></tr>
<tr><td>{{сестра'|p}}</td><td>{{систра'|p}}</td></tr>
<tr><td>{{Бельмо'нт|p}}</td><td>{{бильмо'нт|p}}</td></tr></table>
<p class='muted'>Yes, Richter Belmont from Castlevania has a quiet е.</p>""")],
 wordsTitle="Written and said", wordsSub="Tap ▶ and listen for the loud syllable. The second column is how it really sounds.", wordCols=["Written","Said"],
 words=[["молоко'","малако'","milk"],["хорошо'","харашо'","good, well"],["Москва'","масква'","Moscow"],["голова'","галава'","head"],
  ["соба'ка","саба'ка","dog · Scooby-Doo"],["спаси'бо","спаси'ба","thank you"],["пожа'луйста","пажа'луста","please"],
  ["метро'","митро'","metro · Metroid"],["сестра'","систра'","sister"],["Бельмо'нт","бильмо'нт","Belmont · Castlevania"]],
 ex=[
 pick("🥛 Groceries","Я люблю' ___.","молоко'",["молоко'","мо'локо","моло'ко"],"I like milk.","The loud syllable is the last one: {{молоко'}}. The two earlier о's are quiet, so they sound like а.","Pick the right stress"),
 pick("🚇 Moscow","Э'то ___.","Москва'",["Москва'","Мо'сква","Москова'"],"This is Moscow.","{{Москва'}} is loud on the last syllable. The first о is quiet and sounds like а: масква'.","Pick the right stress"),
 listen("👂 Listening","Listen. What is it?","Э'то метро'.","метро'",["метро'","молоко'","мо'ре","ко'шка"],"This is the metro.","You heard {{метро'}}."),
 said("🥛 Groceries","молоко'","малако'",["малако'","молоко'","мулуко'"],"Milk","A quiet о sounds like а, so it is said {{малако'}}."),
 said("🐶 Scooby-Doo","соба'ка","саба'ка",None,"Dog","The first о is quiet, so it is said {{саба'ка}}. The loud syllable is ба'.","type"),
 pick("🧛 Castlevania","Ри'хтер ___.","Бельмо'нт",["Бельмо'нт","Бе'льмонт"],"Richter Belmont.","{{Бельмо'нт}} is loud on the о. The first е is quiet.","Pick the right stress"),
 said("🧛 Castlevania","Бельмо'нт","бильмо'нт",None,"Belmont","A quiet е sounds like и, so it is said {{бильмо'нт}}.","type"),
 said("🪐 Metroid","метро'","митро'",["митро'","матро'","метро'"],"Metro","A quiet е sounds like и: {{митро'}}."),
 said("🧠 Basics","голова'","галава'",None,"Head","Both о's are quiet, so both sound like а: {{галава'}}. The loud syllable is the last.","type"),
 listen("👂 Listening","Listen. What did you hear?","Спаси'бо!","Спаси'бо",["Спаси'бо","Пожа'луйста","Хорошо'","Приве'т"],"Thank you!","You heard {{Спаси'бо}}."),
 pick("🎸 Pop punk","___ за пе'сню.","Спаси'бо",["Спаси'бо","Спа'сибо"],"Thanks for the song.","{{Спаси'бо}} is loud on the second syllable. The last о is quiet: спаси'ба.","Pick the right stress"),
 said("🎸 Pop punk","пожа'луйста","пажа'луста",None,"Please","The first о is quiet, so it is said {{пажа'луста}}.","type"),
 pick("🌃 Synthwave","Э'та пе'сня ___ звучи'т.","хорошо'",["хорошо'","хоро'шо","хо'рошо"],"This song sounds good.","{{хорошо'}} is loud on the last syllable, and both earlier о's are quiet: харашо'.","Pick the right stress"),
 said("👪 Family","сестра'","систра'",None,"Sister","A quiet е sounds like и: {{систра'}}.","type"),
 listen("🚀 Outer Worlds","Listen. What did you hear?","Хорошо', капита'н!","Хорошо', капита'н!",["Хорошо', капита'н!","Спаси'бо, капита'н!","Пожа'луйста, капита'н!","Э'то капита'н!"],"Okay, captain!","You heard {{Хорошо', капита'н!}}"),
 ])

# ------------------------------------------------------------ 2. stress and case endings
write("ru", "stress-on-endings",
 title="Карто'шку: stress and endings", pattern="Stress usually stays put when the ending changes",
 blurb="Why карто'шка, карто'шку and карто'шке all stay loud in the same place, and the four common words that jump.",
 tags=["Russian food","Pop punk","Fallout","Synthwave","Disney"], hintLabel="Word",
 learn=[
 card("The loud syllable usually stays put", """<p>When a noun changes its ending for a case or a plural, the loud syllable almost always stays where it was. The ending is just a quiet tail.</p>
<table><tr><th>Form</th><th>Example</th></tr>
<tr><td>this is</td><td>{{карто'шка|p}}</td></tr>
<tr><td>I like (-у)</td><td>{{Я люблю' карто'шку.|p}}</td></tr>
<tr><td>about (-е)</td><td>{{Я ду'маю о карто'шке.|p}}</td></tr>
<tr><td>plural (-и)</td><td>{{ко'шки|p}}</td></tr></table>
<p class='muted'>Loud on the {{то'}} in карто'шка every time. Same for ко'шка, ко'шку, ко'шке, ко'шки.</p>"""),
 card("How the quiet endings sound", """<ul class='tight'>
<li>{{-у}} stays a clear {{у}}: {{ко'шку|p}}.</li>
<li>{{-ы}} stays {{ы}}, and {{-и}} stays {{и}}: {{ко'шки|p}}.</li>
<li>A quiet {{-е}} is said like {{и}}: {{ко'шке|p}} sounds like {{ко'шки|p}}. This is why you cannot hear the difference between the two, and everyone relies on context.</li>
<li>A quiet {{-а}} is short and weak, like a soft “uh”: {{ко'шка|p}}.</li></ul>"""),
 card("Four common words that jump", """<p>A few very common words are loud on the ending in the dictionary form, but jump back to the front in the -у form.</p>
<ul class='tight'><li>{{вода'|p}} → {{Я пью' во'ду.|p}} <span class='muted'>I drink water.</span></li>
<li>{{рука'|p}} → {{ру'ку|p}} <span class='muted'>hand, arm</span></li>
<li>{{нога'|p}} → {{но'гу|p}} <span class='muted'>leg, foot</span></li>
<li>{{голова'|p}} → {{го'лову|p}} <span class='muted'>head</span></li></ul>
<div class='note'>Most words do not jump: {{игра'}} → {{игру'}}, {{сестра'}} → {{сестру'}}. Learn these four as pairs.</div>""")],
 wordsTitle="Nominative and -у", wordsSub="Tap ▶ to hear both. The first six keep the loud syllable. The last four jump.", wordCols=["This is","With -у"],
 words=[["карто'шка","карто'шку","potato"],["ко'шка","ко'шку","cat"],["му'зыка","му'зыку","music · Synthwave"],["гита'ра","гита'ру","guitar · Pop punk"],
  ["пи'цца","пи'ццу","pizza"],["игра'","игру'","game · stays"],["вода'","во'ду","water · jumps"],["рука'","ру'ку","hand · jumps · Fallout"],
  ["нога'","но'гу","leg · jumps"],["голова'","го'лову","head · jumps"]],
 ex=[
 pick("🥔 Russian food","Я люблю' ___.","карто'шку",["карто'шку","картошку'","карто'шка"],"I like potatoes.","The loud syllable stays on {{то'}}: {{карто'шку}}. The ending -у is quiet but clear.","Stress stays put"),
 listen("👂 Listening","Listen. Which ending did you hear?","Я люблю' карто'шку.","карто'шку",["карто'шку","карто'шка","карто'шке","карто'шки"],"I like potatoes.","You heard {{карто'шку}}, with the -у ending."),
 pick("🐱 Disney","Я ви'жу ___ Мари'.","ко'шку",["ко'шку","кошку'","ко'шка"],"I see Marie the cat.","{{ко'шка}} becomes {{ко'шку}} and stays loud at the front.","Stress stays put"),
 said("🐱 Disney","ко'шке","ко'шки",["ко'шки","ко'шку","ко'шка"],"(About) the cat","A quiet -е is said like и, so {{ко'шке}} sounds like {{ко'шки}}."),
 said("🥔 Russian food","карто'шке","карто'шки",None,"(About) the potato","A quiet -е sounds like и: {{карто'шки}}.","type"),
 pick("🎸 Paramore","Хе'йли игра'ет на ___.","гита'ре",["гита'ре","ги'таре","гита'ру"],"Hayley plays the guitar.","{{гита'ра}} keeps the loud syllable on та': {{гита'ре}}. It is said like гита'ри.","Stress stays put"),
 pick("🌃 Synthwave","Я слу'шаю ___.","му'зыку",["му'зыку","музы'ку","му'зыка"],"I listen to music.","{{му'зыка}} → {{му'зыку}}. The loud syllable stays on му'.","Stress stays put"),
 pick("💧 Basics","Я пью' ___.","во'ду",["во'ду","воду'","вода'"],"I drink water.","{{вода'}} is a jumper: the loud syllable moves to the front, {{во'ду}}.","This one jumps"),
 typ("💧 Basics","вода' → я пью' ___.","во'ду","I drink water.","{{вода'}} jumps to {{во'ду}}.","This one jumps"),
 pick("☢️ Fallout","Он потеря'л ___.","ру'ку",["ру'ку","руку'","рука'"],"He lost an arm.","{{рука'}} jumps: {{ру'ку}}. A Fallout fan would know the feeling.","This one jumps"),
 pick("📺 King of the Hill","Хэнк слома'л ___.","но'гу",["но'гу","ногу'","нога'"],"Hank broke a leg.","{{нога'}} jumps: {{но'гу}}.","This one jumps"),
 pick("🎮 Expedition 33","Я люблю' э'ту ___.","игру'",["игру'","и'гру","игра'"],"I like this game.","{{игра'}} does not jump: {{игру'}} keeps the loud syllable at the end.","Stays or jumps?"),
 listen("👂 Listening","Listen. What did I drink?","Я пью' во'ду.","во'ду",["во'ду","воды'","вода'","во'ды"],"I drink water.","You heard {{во'ду}}, loud at the front."),
 listen("👂 Listening","Listen. What did you hear?","Я ви'жу ко'шку.","ко'шку",["ко'шку","карто'шку","гита'ру","во'ду"],"I see a cat.","You heard {{ко'шку}}."),
 typ("🎸 Pop punk","гита'ра → я люблю' ___.","гита'ру","I love the guitar.","{{гита'ра}} → {{гита'ру}}. The loud syllable stays on та'.","Stress stays put"),
 ])

# ------------------------------------------------------------ 3. это vs этот/эта/эти
write("ru", "eto-etot",
 title="Э'то or э'тот: this is, this one", pattern="Э'то (this is) vs э'тот / э'та / э'то / э'ти (this + noun)",
 blurb="Use э'то to say what something is. Use э'тот, э'та, э'то or э'ти when this sits right in front of a noun.",
 tags=["Castlevania","King of the Hill","Taskmaster","Fallout","Synthwave"], hintLabel="Word",
 learn=[
 card("Э'то means “this is”", """<p>To name or identify something, use {{э'то|p}}. It <b>never changes</b>, whatever comes after it.</p>
<ul class='tight'><li>{{Э'то Дра'кула.|p}} <span class='muted'>This is Dracula.</span></li>
<li>{{Э'то мой брат.|p}} <span class='muted'>This is my brother.</span></li>
<li>{{Э'то ко'шки.|p}} <span class='muted'>These are cats.</span></li></ul>"""),
 card("Э'тот, э'та, э'то, э'ти: this + noun", """<p>When “this” sits right before a noun and you say something about that noun (<i>this castle is big</i>), it matches the noun, like {{мой / моя' / моё}}.</p>
<table><tr><th>Noun</th><th>This</th><th>Example</th></tr>
<tr><td>masculine</td><td>{{э'тот}}</td><td>{{Э'тот за'мок большо'й.|p}}</td></tr>
<tr><td>feminine</td><td>{{э'та}}</td><td>{{Э'та игра' хоро'шая.|p}}</td></tr>
<tr><td>neuter</td><td>{{э'то}}</td><td>{{Э'то мо'ре тёплое.|p}}</td></tr>
<tr><td>plural</td><td>{{э'ти}}</td><td>{{Э'ти пе'сни кру'тые.|p}}</td></tr></table>"""),
 card("A quick test", """<p>Try saying “this is” in English. If it works, use {{э'то}}. If you mean “this castle”, “this game”, with something said about it afterward, match the noun.</p>
<ul class='tight'><li>{{Э'то игра'.|p}} <span class='muted'>This is a game.</span></li>
<li>{{Э'та игра' хоро'шая.|p}} <span class='muted'>This game is good.</span></li></ul>
<div class='note'>With a neuter noun the two look the same: {{Э'то мо'ре тёплое}} means “this sea is warm”. The words after the noun tell you which one it is.</div>""")],
 wordsTitle="This + noun", wordsSub="Tap ▶ to hear the noun, then with this.", wordCols=["Word","This…"],
 words=[["за'мок","э'тот за'мок","castle · Castlevania"],["пика'п","э'тот пика'п","pickup truck · King of the Hill"],["компью'тер","э'тот компью'тер","computer · Fallout"],
  ["игра'","э'та игра'","game"],["му'зыка","э'та му'зыка","music · Synthwave"],["гита'ра","э'та гита'ра","guitar"],
  ["мо'ре","э'то мо'ре","sea · Disney"],["зада'ние","э'то зада'ние","task · Taskmaster"],["молоко'","э'то молоко'","milk"],["пе'сни","э'ти пе'сни","songs · Pop punk"]],
 ex=[
 pick("🧛 Castlevania","___ Дра'кула.","Э'то",["Э'то","Э'тот","Э'та"],"This is Dracula.","You are naming someone, so use {{Э'то}}.","Who is it?"),
 pick("🧛 Castlevania","___ за'мок большо'й.","Э'тот",["Э'тот","Э'та","Э'то","Э'ти"],"This castle is big.","{{за'мок}} is masculine, so {{Э'тот}}.","this + noun"),
 pick("🚀 Outer Worlds","___ игра' хоро'шая.","Э'та",["Э'тот","Э'та","Э'то","Э'ти"],"This game is good.","{{игра'}} is feminine, so {{Э'та}}.","this + noun"),
 pick("🧞 Disney","___ мо'ре тёплое.","Э'то",["Э'тот","Э'та","Э'то","Э'ти"],"This sea is warm.","{{мо'ре}} is neuter, so {{Э'то}}.","this + noun"),
 pick("🎸 Pop punk","___ пе'сни кру'тые.","Э'ти",["Э'тот","Э'та","Э'то","Э'ти"],"These songs are cool.","{{пе'сни}} is plural, so {{Э'ти}}.","this + noun"),
 pick("👪 Family","___ мой брат.","Э'то",["Э'то","Э'тот","Э'та"],"This is my brother.","You are identifying someone, so {{Э'то}} even though {{брат}} is masculine.","Who is it?"),
 listen("👂 Listening","Listen. What did you hear?","Э'та игра' хоро'шая.","Э'та игра' хоро'шая.",["Э'та игра' хоро'шая.","Э'тот за'мок большо'й.","Э'то мо'ре тёплое.","Э'ти пе'сни кру'тые."],"This game is good.","You heard {{Э'та игра' хоро'шая.}}"),
 typ("☢️ Fallout","___ компью'тер ста'рый.","Э'тот","This computer is old.","{{компью'тер}} is masculine, so {{Э'тот}}.","this + noun"),
 typ("📺 Taskmaster","___ зада'ние тру'дное.","Э'то","This task is hard.","{{зада'ние}} is neuter, so {{Э'то}}.","this + noun"),
 pick("🛢️ King of the Hill","___ пика'п но'вый.","Э'тот",["Э'тот","Э'та","Э'то","Э'ти"],"This pickup is new.","{{пика'п}} is masculine, so {{Э'тот}}.","this + noun"),
 pick("🌃 Synthwave","___ му'зыка кру'тая.","Э'та",["Э'тот","Э'та","Э'то","Э'ти"],"This music is cool.","{{му'зыка}} is feminine, so {{Э'та}}.","this + noun"),
 pick("🥛 Groceries","___ молоко'.","Э'то",["Э'то","Э'тот","Э'та"],"This is milk.","You are saying what it is, so {{Э'то}}.","What is it?"),
 typ("👪 Family","___ друзья' до'ма.","Э'ти","These friends are home.","{{друзья'}} is plural, so {{Э'ти}}.","this + noun"),
 listen("👂 Listening","Listen. What did you hear?","Э'тот пика'п но'вый.","Э'тот пика'п но'вый.",["Э'тот пика'п но'вый.","Э'та му'зыка кру'тая.","Э'то молоко'.","Э'ти друзья' до'ма."],"This pickup is new.","You heard {{Э'тот пика'п но'вый.}}"),
 pick("🥛 Groceries","___ молоко' све'жее.","Э'то",["Э'тот","Э'та","Э'то","Э'ти"],"This milk is fresh.","{{молоко'}} is neuter, so {{Э'то}}.","this + noun"),
 ])
