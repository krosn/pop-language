#!/usr/bin/env python3
"""Brian's Swedish starter lessons (5). Run: python3 scripts/authoring/brian_sv.py, then scripts/build_audio.py.
Swedish has no stress marks in these lessons. Examples lean on specific, culturally fitting references
(Volvo, Polestar, Electrolux, Marabou, Ahlgrens bilar, ABBA, Drottningholm...) instead of the bare topic word."""
from common import *

# ---------------------------------------------------------------- 1. en / ett
write("sv", "en-ett",
 title="En bil, ett slott: two kinds of nouns", pattern="Every noun is en or ett, and the = a tail",
 blurb="Learn en and ett, and how Swedish says the: elbilen, slottet. Polestar, Electrolux, Marabou and Drottningholm.",
 tags=["Electrolux","Polestar","Marabou","Ahlgrens bilar"], hintLabel="Hint",
 learn=[
 card("Every noun is en or ett", """<p>Swedish nouns come in two kinds. Most are <b>en</b> words, a smaller group are <b>ett</b> words. You learn the little word together with the noun.</p>
<p class='big'>{{en dammsugare|p}} &nbsp; {{ett godis|p}}</p>
<p class='muted'>a vacuum cleaner (think Electrolux), a piece of candy (think Ahlgrens bilar)</p>
<div class='note'>When you are not sure, en is the safer guess. About three out of four nouns are en words.</div>"""),
 card("“The” goes on the end", """<p>Swedish does not put a word for <i>the</i> in front. It adds a tail to the noun.</p>
<table><tr><th>A</th><th></th><th>The</th></tr>
<tr><td>{{en elbil}}</td><td class='arrow'>→</td><td>{{elbil}}<span class='end'>en</span> [[elbilen]]</td></tr>
<tr><td>{{ett slott}}</td><td class='arrow'>→</td><td>{{slott}}<span class='end'>et</span> [[slottet]]</td></tr>
<tr><td>{{en dammsugare}}</td><td class='arrow'>→</td><td>{{dammsugare}}<span class='end'>n</span> [[dammsugaren]]</td></tr>
<tr><td>{{ett äpple}}</td><td class='arrow'>→</td><td>{{äpple}}<span class='end'>t</span> [[äpplet]]</td></tr></table>
<div class='note'>En words add <b>-en</b> (or just <b>-n</b> after a vowel). Ett words add <b>-et</b> (or just <b>-t</b> after a vowel).</div>"""),
 card("In a sentence", """<ul class='tight'>
<li>{{Jag har en Polestar.|p}} <span class='muted'>I have a Polestar.</span></li>
<li>{{Elbilen är här.|p}} <span class='muted'>The electric car is here.</span></li>
<li>{{Drottningholm är ett slott.|p}} <span class='muted'>Drottningholm is a castle.</span></li></ul>""")],
 wordsTitle="A and the", wordsSub="Tap ▶ for each one.", wordCols=["A / an","The"],
 words=[["en dammsugare","dammsugaren","the vacuum cleaner (Electrolux)"],["en elbil","elbilen","the electric car (Polestar, Volvo)"],["en kanelbulle","kanelbullen","the cinnamon bun"],
  ["en chokladkaka","chokladkakan","the chocolate bar (Marabou)"],["en glass","glassen","the ice cream"],["en vän","vännen","the friend"],
  ["ett godis","godiset","the candy (Ahlgrens bilar)"],["ett äpple","äpplet","the apple"],["ett slott","slottet","the castle (Drottningholm)"],["ett tåg","tåget","the train"]],
 ex=[
 pick("🔌 Electrolux","Jag har ___ dammsugare från Electrolux.","en",["en","ett"],"I have a vacuum cleaner from Electrolux.","{{en dammsugare}} is an en word.",base="a"),
 pick("⚡ Polestar","Han har ___ elbil, en Polestar.","en",["en","ett"],"He has an electric car, a Polestar.","{{en elbil}}.",base="an"),
 pick("🍬 Ahlgrens bilar","Jag äter ___ godis: Ahlgrens bilar.","ett",["en","ett"],"I eat candy: Ahlgrens bilar.","{{ett godis}} is an ett word.",base="a"),
 pick("🍫 Marabou","Hon köper ___ chokladkaka från Marabou.","en",["en","ett"],"She buys a chocolate bar from Marabou.","{{en chokladkaka}}.",base="a"),
 pick("🏰 Culture","Drottningholm är ___ slott.","ett",["en","ett"],"Drottningholm is a castle.","{{ett slott}}.",base="a"),
 pick("🥐 Fika","Jag gillar ___.","kanelbullen",["kanelbullen","kanelbullet","kanelbulle"],"I like the cinnamon bun.","En word, so the tail is {{-en}}.",base="the cinnamon bun"),
 pick("🍫 Marabou","___ är god.","Chokladkakan",["Chokladkakan","Chokladkaket","Chokladkaka"],"The chocolate bar is good.","{{en chokladkaka}} becomes {{chokladkakan}}.",base="the chocolate bar"),
 pick("🏰 Culture","___ är här.","Slottet",["Slottet","Slotten","Slott"],"The castle is here.","{{ett slott}} becomes {{slottet}}.",base="the castle"),
 pick("⚡ Volvo","Där är ___.","elbilen",["elbilen","elbilet","elbil"],"There is the electric car.","{{en elbil}} becomes {{elbilen}}.",base="the electric car"),
 listen("👂 Listening","Listen. Is it an en word or an ett word?","Jag har en dammsugare.","An en word",["An en word","An ett word"],"I have a vacuum cleaner.","You heard {{en dammsugare}}."),
 listen("👂 Listening","Listen. What is it?","Det är ett slott.","A castle",["A castle","A house","A car","A bun"],"It is a castle.","{{ett slott}}."),
 listen("👂 Listening","Listen. What is a Polestar?","En Polestar är en elbil.","An electric car",["An electric car","A castle","A candy","A vacuum cleaner"],"A Polestar is an electric car.","You heard {{en elbil}}."),
 typ("👯 Friends","Jag har ___ vän.","en","I have a friend.","{{en vän}}.",base="a"),
 typ("🚆 Culture","Vi tar ___ tåg.","ett","We take a train.","{{ett tåg}}.",base="a"),
 typ("⚡ Volvo","___ är här.","Bilen","The car is here.","{{en bil}} becomes {{bilen}}.",base="the car (en bil)"),
 typ("🍬 Ahlgrens bilar","Jag gillar ___.","godiset","I like the candy.","{{ett godis}} becomes {{godiset}}.",base="the candy (ett godis)")])

# ---------------------------------------------------------------- 2. verbs don't change
write("sv", "present-verbs",
 title="Jag tittar, vi tittar: verbs never change", pattern="Present tense: one form for everyone",
 blurb="The best news in Swedish: the verb is the same for I, you, he, we and they. Doctor Who, ABBA, Minecraft and salmiak.",
 tags=["Doctor Who","ABBA","Minecraft","Candy"], hintLabel="Verb",
 learn=[
 card("One verb form for everyone", """<p>In Swedish the present tense does not change with the person. Only the little word in front changes.</p>
<ul class='tight'>
<li>{{Jag tittar på Doctor Who.|p}} <span class='muted'>I watch Doctor Who.</span></li>
<li>{{Hon tittar på Doctor Who.|p}} <span class='muted'>She watches Doctor Who.</span></li>
<li>{{Vi tittar på Doctor Who.|p}} <span class='muted'>We watch Doctor Who.</span></li></ul>"""),
 card("Making the present", """<table><tr><th>Infinitive</th><th></th><th>Present</th></tr>
<tr><td>{{titta}}</td><td class='arrow'>→</td><td>{{titta}}<span class='end'>r</span> → {{tittar}} [[tittar]]</td></tr>
<tr><td>{{lyssna}}</td><td class='arrow'>→</td><td>{{lyssna}}<span class='end'>r</span> → {{lyssnar}} [[lyssnar]]</td></tr>
<tr><td>{{äta}}</td><td class='arrow'>→</td><td>{{ät}}<span class='end'>er</span> → {{äter}} [[äter]]</td></tr>
<tr><td>{{köpa}}</td><td class='arrow'>→</td><td>{{köp}}<span class='end'>er</span> → {{köper}} [[köper]]</td></tr></table>
<div class='note'>Two common patterns: the infinitive ends in -a. Either add <b>-r</b> (titta → tittar) or replace -a with <b>-er</b> (äta → äter). You learn which group a verb is in as you meet it.</div>"""),
 card("Little words", """<p>Two phrases to learn whole: {{titta på}} (watch) and {{lyssna på}} (listen to).</p>
<ul class='tight'><li>{{Du lyssnar på ABBA.|p}} <span class='muted'>You listen to ABBA.</span></li>
<li>{{Vi spelar Minecraft.|p}} <span class='muted'>We play Minecraft (made in Sweden).</span></li></ul>""")],
 wordsTitle="Ten verbs", wordsSub="Tap ▶ for the verb, then the present form.", wordCols=["Infinitive","Present"],
 words=[["titta","tittar","watch"],["lyssna","lyssnar","listen"],["gilla","gillar","like"],["älska","älskar","love"],["spela","spelar","play"],
  ["laga","lagar","cook, fix"],["äta","äter","eat"],["köpa","köper","buy"],["dricka","dricker","drink"],["läsa","läser","read"]],
 ex=[
 pick("🌌 Doctor Who","Jag ___ på Doctor Who.","tittar",["tittar","titta","tittat"],"I watch Doctor Who.","{{titta → tittar}}.",base="titta"),
 pick("🎶 ABBA","Hon ___ på ABBA.","lyssnar",["lyssnar","lyssna","lyssnat"],"She listens to ABBA.","{{lyssna → lyssnar}}.",base="lyssna"),
 pick("🍬 Ahlgrens bilar","Vi ___ Ahlgrens bilar.","äter",["äter","äta","ätar"],"We eat Ahlgrens bilar.","{{äta → äter}}.",base="äta"),
 pick("⚡ Volvo","De ___ en Volvo.","köper",["köper","köpa","köpar"],"They buy a Volvo.","{{köpa → köper}}.",base="köpa"),
 pick("📚 Foundation","Han ___ Foundation av Asimov.","läser",["läser","läsa","läsar"],"He reads Foundation by Asimov.","{{läsa → läser}}.",base="läsa"),
 pick("🍬 Salmiak","Jag ___ salmiak.","älskar",["älskar","älska","älsker"],"I love salmiak (salty licorice).","{{älska → älskar}}.",base="älska"),
 pick("☕ Fika","Ni ___ kaffe.","dricker",["dricker","dricka","drickar"],"You (plural) drink coffee.","{{dricka → dricker}}.",base="dricka"),
 pick("🎮 Minecraft","Vi ___ Minecraft.","spelar",["spelar","spela","speler"],"We play Minecraft.","{{spela → spelar}}.",base="spela"),
 listen("👂 Listening","Listen. Who watches Doctor Who?","Hon tittar på Doctor Who.","She does",["She does","I do","You do","We do"],"She watches Doctor Who.","The verb {{tittar}} is the same for everyone, so the little word {{hon}} tells you who."),
 listen("👂 Listening","Listen. What do we eat?","Vi äter Ahlgrens bilar på lördag.","Candy",["Candy","Bread","An apple","Ice cream"],"We eat Ahlgrens bilar on Saturday.","{{äter Ahlgrens bilar}}, a candy."),
 listen("👂 Listening","Listen. What do I do?","Jag lyssnar på ABBA.","Listen to music",["Listen to music","Watch TV","Buy a car","Read a book"],"I listen to ABBA.","{{lyssnar på ABBA}}."),
 typ("🍬 Ahlgrens bilar","Jag ___ Ahlgrens bilar.","äter","I eat Ahlgrens bilar.","{{äta → äter}}.",base="äta"),
 typ("⚡ Polestar","Han ___ en Polestar.","köper","He buys a Polestar.","{{köpa → köper}}.",base="köpa"),
 typ("🐶 Scooby-Doo","Du ___ på Scooby-Doo.","tittar","You watch Scooby-Doo.","{{titta → tittar}}.",base="titta"),
 typ("🎶 ABBA","Vi ___ på ABBA.","lyssnar","We listen to ABBA.","{{lyssna → lyssnar}}.",base="lyssna"),
 typ("☕ Fika","De ___ kaffe på Espresso House.","dricker","They drink coffee at Espresso House.","{{dricka → dricker}}.",base="dricka")])

# ---------------------------------------------------------------- 3. fika
write("sv", "fika-ordering",
 title="Fika: Jag vill ha en semla", pattern="Ordering: Jag vill ha / Kan jag få",
 blurb="Order coffee and a semla or a kanelbulle like a local, and understand the price.",
 tags=["Fika","Culture","Candy","Julmust"], hintLabel="Hint",
 learn=[
 card("Fika is a coffee break with something sweet", """<p>Fika is a Swedish habit, and a word that is both a noun and a verb. Here are two polite ways to order.</p>
<ul class='tight'>
<li>{{Jag vill ha en kanelbulle, tack.|p}} <span class='muted'>I would like a cinnamon bun, thanks.</span></li>
<li>{{Kan jag få en semla?|p}} <span class='muted'>Can I have a semla? (The cream bun for Fat Tuesday.)</span></li></ul>
<div class='note'>{{vill ha}} literally means “want to have”. {{Kan jag få}} means “can I get”.</div>"""),
 card("Remember en or ett", """<p>The thing you order has its en or ett, as in the first lesson.</p>
<ul class='tight'><li>{{en kopp kaffe|p}} <span class='muted'>a cup of coffee</span></li><li>{{ett glas julmust|p}} <span class='muted'>a glass of julmust (the Christmas soda)</span></li>
<li>{{en glass|p}} <span class='muted'>an ice cream (note: glass, with two s)</span></li></ul>"""),
 card("Thanks and price", """<ul class='tight'>
<li>{{Tack!|p}} <span class='muted'>Thanks.</span> {{Varsågod.|p}} <span class='muted'>Here you go / you are welcome.</span></li>
<li>{{Hur mycket kostar det?|p}} <span class='muted'>How much does it cost?</span></li>
<li>{{Det kostar trettio kronor.|p}} <span class='muted'>It costs thirty crowns.</span> ({{tjugo}} is twenty.)</li></ul>""")],
 wordsTitle="Ordering at a fika", wordsSub="Tap ▶ for each one.", wordCols=["Item","Order it"],
 words=[["en kanelbulle","Jag vill ha en kanelbulle, tack.","a cinnamon bun"],["en semla","Kan jag få en semla?","a cream bun"],
  ["ett kaffe","Kan jag få ett kaffe?","a coffee"],["en kladdkaka","Jag vill ha en kladdkaka, tack.","a sticky chocolate cake"],
  ["en chokladboll","Jag vill ha en chokladboll, tack.","a chocolate ball"],["en prinsesstårta","Kan jag få en prinsesstårta?","a princess cake"],
  ["en pepparkaka","Jag vill ha en pepparkaka, tack.","a ginger snap"],["ett glas julmust","Kan jag få ett glas julmust?","a glass of julmust"],
  ["en lussekatt","Kan jag få en lussekatt, tack?","a saffron bun"],["lösgodis","Jag vill ha lösgodis, tack.","pick-and-mix candy"]],
 ex=[
 pick("🥐 Fika","Jag ___ ha en kanelbulle, tack.","vill",["vill","kan","har","är"],"I would like a cinnamon bun, thanks.","{{vill ha}} = want to have.",base="want"),
 pick("🥐 Fat Tuesday","Kan jag ___ en semla, tack?","få",["få","ha","ta","gå"],"Can I have a semla, please?","{{Kan jag få}} = can I get.",base="get"),
 pick("☕ Gevalia","Jag vill ha ___ kaffe, helst Gevalia.","ett",["en","ett"],"I would like a coffee, preferably Gevalia.","{{ett kaffe}}. ({{helst}} means preferably.)",base="a"),
 pick("🍫 Fika","Kan jag få ___ kladdkaka?","en",["en","ett"],"Can I have a sticky chocolate cake?","{{en kladdkaka}}.",base="a"),
 pick("🎄 Julmust","Jag vill ha ___ glas julmust.","ett",["en","ett"],"I would like a glass of julmust.","{{ett glas}}.",base="a"),
 pick("🥯 Lucia","Kan jag få ___ lussekatt, tack?","en",["en","ett"],"Can I have a saffron bun, please?","{{en lussekatt}}.",base="a"),
 pick("🙏 Polite","Tack! — ___.","Varsågod",["Varsågod","Hej","Nej","Ursäkta"],"Thanks! — Here you go.","{{Varsågod}} is the reply to tack.",base="Here you go"),
 pick("💰 Shopping","___ mycket kostar det?","Hur",["Hur","Vad","Var","Vem"],"How much does it cost?","{{Hur mycket}} = how much.",base="How"),
 listen("👂 Listening","Listen. What do I want?","Jag vill ha en kanelbulle, tack.","A cinnamon bun",["A cinnamon bun","A coffee","Ice cream","Candy"],"I would like a cinnamon bun, thanks.","{{en kanelbulle}}."),
 listen("👂 Listening","Listen. What is being asked?","Kan jag få en semla?","May I have a semla?",["May I have a semla?","Do you have a bun?","Where is the cafe?","How much is it?"],"Can I have a semla?","{{Kan jag få}} asks politely."),
 listen("👂 Listening","Listen. How much is it?","Det kostar trettio kronor.","Thirty crowns",["Thirty crowns","Twenty crowns","Ten crowns","Forty crowns"],"It costs thirty crowns.","{{trettio}} is thirty."),
 typ("🍫 Fika","Jag vill ___ en kladdkaka.","ha","I would like a sticky chocolate cake.","{{vill ha}}.",base="have"),
 typ("🍫 Fika","Kan jag ___ en chokladboll?","få","Can I have a chocolate ball?","{{Kan jag få}}.",base="get"),
 typ("🎄 Julmust","Jag vill ha ett ___ julmust.","glas","I would like a glass of julmust.","{{glas}} (one s) is the glass you drink from. {{glass}} (two s) is ice cream.",base="glass (to drink from)"),
 typ("🏰 Princess cake","Jag vill ha en prinsesstårta, ___.","tack","I would like a princess cake, thanks.","{{tack}} = thanks.",base="thanks"),
 typ("💰 Shopping","Det ___ tjugo kronor.","kostar","It costs twenty crowns.","{{kostar}} = costs.",base="costs")])

# ---------------------------------------------------------------- 4. questions
write("sv", "question-words",
 title="Vad? Var? Vem?: asking questions", pattern="Question word first, then the verb",
 blurb="Ask a friend things: Vad lyssnar du på? Vem är Doktorn? Plus simple yes or no questions.",
 tags=["Friends","Doctor Who","ABBA","Candy"], hintLabel="Hint",
 learn=[
 card("Question word first, verb second", """<p>Start with the question word. The verb comes right after it, then the person.</p>
<p class='big'>{{Vad lyssnar du på?|p}}</p><p class='muted'>What do you listen to?</p>"""),
 card("The question words", """<ul class='tight'>
<li>{{vad}} what: {{Vad äter du?|p}}</li><li>{{var}} where: {{Var bor du?|p}}</li>
<li>{{vem}} who: {{Vem är Doktorn?|p}}</li><li>{{när}} when: {{När äter vi semla?|p}}</li>
<li>{{hur}} how: {{Hur mår du?|p}}</li><li>{{varför}} why: {{Varför gillar du salmiak?|p}}</li></ul>"""),
 card("Yes or no questions", """<p>With no question word, put the verb first.</p>
<ul class='tight'>
<li>{{Gillar du ABBA?|p}} <span class='muted'>Do you like ABBA?</span></li>
<li>{{Har du en Volvo?|p}} <span class='muted'>Do you have a Volvo?</span></li>
<li>{{Bor du i Stockholm?|p}} <span class='muted'>Do you live in Stockholm?</span></li></ul>""")],
 wordsTitle="Six words and some questions", wordsSub="Tap ▶ for each one.", wordCols=["Word","In a question"],
 words=[["vad","Vad lyssnar du på?","What do you listen to?"],["var","Var bor du?","Where do you live?"],["vem","Vem är Doktorn?","Who is the Doctor?"],
  ["när","När äter vi semla?","When do we eat semla?"],["hur","Hur mår du?","How are you?"],["varför","Varför gillar du salmiak?","Why do you like salmiak?"],
  ["din vän","Var bor din vän?","your friend: Where does your friend live?"],["gillar du","Gillar du ABBA?","Do you like ABBA?"],
  ["har du","Har du en Volvo?","Do you have a Volvo?"],["bor du","Bor du i Stockholm?","Do you live in Stockholm?"]],
 ex=[
 pick("🎶 ABBA","___ lyssnar du på?","Vad",["Vad","Var","Vem","När"],"What do you listen to?","{{Vad}} = what.",base="What"),
 pick("🏙️ Stockholm","___ bor du?","Var",["Vad","Var","Vem","Hur"],"Where do you live?","{{Var}} = where.",base="Where"),
 pick("🌌 Doctor Who","___ är Doktorn?","Vem",["Vem","Vad","Var","När"],"Who is the Doctor?","{{Vem}} = who.",base="Who"),
 pick("👋 Basics","___ mår du?","Hur",["Hur","Vad","Var","Vem"],"How are you?","{{Hur mår du?}} is the usual greeting question.",base="How"),
 pick("🥐 Fat Tuesday","___ äter vi semla?","När",["När","Vad","Var","Hur"],"When do we eat semla?","{{När}} = when.",base="When"),
 pick("🍬 Salmiak","___ gillar du salmiak?","Varför",["Varför","Vad","Vem","Var"],"Why do you like salmiak?","{{Varför}} = why.",base="Why"),
 pick("🍬 Candy","Vad ___ du?","gillar",["gillar","du gillar","gilla"],"What do you like?","The verb comes right after the question word.",base="like"),
 pick("🎶 ABBA","___ du ABBA?","Gillar",["Gillar","Gilla","Gillas"],"Do you like ABBA?","With no question word the verb goes first.",base="Do you like"),
 listen("👂 Listening","Listen. What is asked?","Var bor din vän?","Where does your friend live?",["Where does your friend live?","Who is your friend?","When does your friend eat?","How is your friend?"],"Where does your friend live?","You heard {{Var bor}}."),
 listen("👂 Listening","Listen. What is asked?","Hur mår du?","How are you?",["How are you?","Who are you?","Where are you?","What are you?"],"How are you?","{{Hur mår du?}}."),
 listen("👂 Listening","Listen. Which question word did you hear?","Varför gillar du salmiak?","Varför",["Varför","Vad","Vem","Var"],"Why do you like salmiak?","{{Varför}} = why."),
 typ("🌌 Doctor Who","___ är Doktorn?","Vem","Who is the Doctor?","{{Vem}} = who.",base="Who"),
 typ("🏙️ Stockholm","___ bor du?","Var","Where do you live?","{{Var}} = where.",base="Where"),
 typ("🍬 Candy","Vad ___ du?","äter","What do you eat?","The verb comes second.",base="eat"),
 typ("⚡ Volvo","___ du en Volvo?","Har","Do you have a Volvo?","Verb first for yes or no questions.",base="Do you have"),
 typ("🇸🇪 Culture","___ du i Stockholm?","Bor","Do you live in Stockholm?","{{Bor du}}.",base="Do you live")])

# ---------------------------------------------------------------- 5. word order + inte
write("sv", "lordagsgodis-word-order",
 title="På lördag äter vi godis: word order", pattern="Verb second, and inte comes after the verb",
 blurb="Start a sentence with a time and the verb still comes second. Plus how to say not, with the Saturday candy tradition.",
 tags=["Candy","Culture","ABBA","Doctor Who"], hintLabel="Hint",
 learn=[
 card("The verb is always second", """<p>Swedes traditionally eat candy on Saturday (lördagsgodis). Watch where the verb goes when a time starts the sentence.</p>
<p class='big'>{{På lördag äter vi godis.|p}}</p><p class='muted'>On Saturday we eat candy.</p>
<div class='note'>The verb stays in second place. So it is not “På lördag vi äter”. The little word {{vi}} moves behind the verb.</div>"""),
 card("Time words", """<ul class='tight'>
<li>{{I morgon tittar jag på Doctor Who.|p}} <span class='muted'>Tomorrow I watch Doctor Who.</span></li>
<li>{{Ikväll lyssnar vi på ABBA.|p}} <span class='muted'>Tonight we listen to ABBA.</span></li>
<li>{{På fredag köper hon en Volvo.|p}} <span class='muted'>On Friday she buys a Volvo.</span></li></ul>"""),
 card("Saying not", """<p>{{inte}} comes right after the verb.</p>
<ul class='tight'>
<li>{{Jag äter inte salmiak.|p}} <span class='muted'>I do not eat salmiak.</span></li>
<li>{{Han tittar inte på Scooby-Doo.|p}} <span class='muted'>He does not watch Scooby-Doo.</span></li></ul>""")],
 wordsTitle="Days and little words", wordsSub="Tap ▶ for each one.", wordCols=["Word","Use it"],
 words=[["lördag","på lördag","on Saturday"],["söndag","på söndag","on Sunday"],["fredag","på fredag","on Friday"],["måndag","på måndag","on Monday"],
  ["i dag","I dag äter jag godis.","today"],["i morgon","I morgon tittar jag på tv.","tomorrow"],["ikväll","Ikväll lyssnar vi på ABBA.","tonight"],
  ["inte","Jag äter inte salmiak.","not"],["alltid","Jag äter alltid godis.","always"],["ibland","Jag äter ibland salmiak.","sometimes"]],
 ex=[
 pick("🍬 Lördagsgodis","On Saturday we eat candy.","På lördag äter vi godis.",["På lördag äter vi godis.","På lördag vi äter godis.","Äter på lördag vi godis."],"On Saturday we eat candy.","The verb stays second: {{På lördag äter vi godis.}}",base="Pick the correct Swedish sentence"),
 pick("🌌 Doctor Who","Tomorrow I watch Doctor Who.","I morgon tittar jag på Doctor Who.",["I morgon tittar jag på Doctor Who.","I morgon jag tittar på Doctor Who.","Tittar i morgon jag på Doctor Who."],"Tomorrow I watch Doctor Who.","Time word, then the verb, then the person.",base="Pick the correct Swedish sentence"),
 pick("🎶 ABBA","Tonight we listen to ABBA.","Ikväll lyssnar vi på ABBA.",["Ikväll lyssnar vi på ABBA.","Ikväll vi lyssnar på ABBA.","Lyssnar ikväll vi på ABBA."],"Tonight we listen to ABBA.","{{lyssnar}} is in second place.",base="Pick the correct Swedish sentence"),
 pick("⚡ Volvo","On Friday she buys a Volvo.","På fredag köper hon en Volvo.",["På fredag köper hon en Volvo.","På fredag hon köper en Volvo.","Köper på fredag hon en Volvo."],"On Friday she buys a Volvo.","Verb second again.",base="Pick the correct Swedish sentence"),
 pick("🍬 Salmiak","I do not eat salmiak.","Jag äter inte salmiak.",["Jag äter inte salmiak.","Jag inte äter salmiak.","Inte jag äter salmiak."],"I do not eat salmiak.","{{inte}} goes right after the verb.",base="Pick the correct Swedish sentence"),
 pick("🐶 Scooby-Doo","He does not watch Scooby-Doo.","Han tittar inte på Scooby-Doo.",["Han tittar inte på Scooby-Doo.","Han inte tittar på Scooby-Doo.","Inte han tittar på Scooby-Doo."],"He does not watch Scooby-Doo.","{{tittar inte}}.",base="Pick the correct Swedish sentence"),
 pick("🍬 Ahlgrens bilar","I dag äter jag ___ Ahlgrens bilar.","inte",["inte","nej","ingen"],"Today I do not eat Ahlgrens bilar.","{{inte}} comes after the verb.",base="not"),
 pick("🍬 Lördagsgodis","På ___ äter vi godis.","lördag",["lördag","söndag","måndag","fredag"],"On Saturday we eat candy.","Lördagsgodis is a Saturday tradition.",base="Saturday"),
 listen("👂 Listening","Listen. When do we eat candy?","På lördag äter vi godis.","On Saturday",["On Saturday","On Sunday","On Friday","On Monday"],"On Saturday we eat candy.","{{på lördag}}."),
 listen("👂 Listening","Listen. Do I eat salmiak?","Jag äter inte salmiak.","No, I do not eat it",["No, I do not eat it","Yes, I eat it","Only on Saturday","I want to eat it"],"I do not eat salmiak.","{{äter inte}}."),
 listen("👂 Listening","Listen. What happens tomorrow?","I morgon tittar jag på Doctor Who.","I watch Doctor Who",["I watch Doctor Who","I read Foundation","I buy a car","I eat candy"],"Tomorrow I watch Doctor Who.","{{I morgon}} = tomorrow."),
 typ("🍬 Lördagsgodis","På ___ äter vi godis.","lördag","On Saturday we eat candy.","{{lördag}}.",base="Saturday"),
 typ("🍬 Salmiak","Jag äter ___ salmiak.","inte","I do not eat salmiak.","{{inte}} after the verb.",base="not"),
 typ("🌌 Doctor Who","I ___ tittar jag på Doctor Who.","morgon","Tomorrow I watch Doctor Who.","{{i morgon}} = tomorrow.",base="tomorrow (i ___)"),
 typ("☕ Fika","På fredag ___ vi fika.","har","On Friday we have fika.","{{har vi fika}}.",base="have"),
 typ("⚡ Polestar","Han köper ___ en Polestar.","inte","He does not buy a Polestar.","{{köper inte}}.",base="not")])
