#!/usr/bin/env python3
"""Brian's Swedish starter lessons (5). Run: python3 scripts/authoring/brian_sv.py, then scripts/build_audio.py.
Swedish has no stress marks in these lessons."""
from common import *

# ---------------------------------------------------------------- 1. en / ett
write("sv", "en-ett",
 title="En bil, ett hus: two kinds of nouns", pattern="Every noun is en or ett, and the = a tail",
 blurb="Learn en and ett, and how Swedish says the: bilen, huset. Candy, cars and vacuum cleaners.",
 tags=["Candy","Electric cars","Vacuum cleaners"], hintLabel="Hint",
 learn=[
 card("Every noun is en or ett", """<p>Swedish nouns come in two kinds. Most are <b>en</b> words, a smaller group are <b>ett</b> words. You learn the little word together with the noun.</p>
<p class='big'>{{en dammsugare|p}} &nbsp; {{ett godis|p}}</p>
<p class='muted'>a vacuum cleaner, a piece of candy</p>
<div class='note'>When you are not sure, en is the safer guess. About three out of four nouns are en words.</div>"""),
 card("“The” goes on the end", """<p>Swedish does not put a word for <i>the</i> in front. It adds a tail to the noun.</p>
<table><tr><th>A</th><th></th><th>The</th></tr>
<tr><td>{{en bil}}</td><td class='arrow'>→</td><td>{{bil}}<span class='end'>en</span> [[bilen]]</td></tr>
<tr><td>{{ett hus}}</td><td class='arrow'>→</td><td>{{hus}}<span class='end'>et</span> [[huset]]</td></tr>
<tr><td>{{en dammsugare}}</td><td class='arrow'>→</td><td>{{dammsugare}}<span class='end'>n</span> [[dammsugaren]]</td></tr>
<tr><td>{{ett äpple}}</td><td class='arrow'>→</td><td>{{äpple}}<span class='end'>t</span> [[äpplet]]</td></tr></table>
<div class='note'>En words add <b>-en</b> (or just <b>-n</b> after a vowel). Ett words add <b>-et</b> (or just <b>-t</b> after a vowel).</div>"""),
 card("In a sentence", """<ul class='tight'>
<li>{{Jag har en elbil.|p}} <span class='muted'>I have an electric car.</span></li>
<li>{{Elbilen är här.|p}} <span class='muted'>The electric car is here.</span></li>
<li>{{Jag äter ett godis.|p}} <span class='muted'>I eat a piece of candy.</span></li></ul>""")],
 wordsTitle="A and the", wordsSub="Tap ▶ for each one.", wordCols=["A / an","The"],
 words=[["en dammsugare","dammsugaren","the vacuum cleaner"],["en elbil","elbilen","the electric car"],["en kanelbulle","kanelbullen","the cinnamon bun"],
  ["en lakrits","lakritsen","the licorice"],["en glass","glassen","the ice cream"],["en vän","vännen","the friend"],
  ["ett godis","godiset","the candy"],["ett äpple","äpplet","the apple"],["ett hus","huset","the house"],["ett bröd","brödet","the bread"]],
 ex=[
 pick("🔌 Vacuum cleaners","Jag har ___ dammsugare.","en",["en","ett"],"I have a vacuum cleaner.","{{en dammsugare}} is an en word.",base="a"),
 pick("⚡ Electric cars","Jag har ___ elbil.","en",["en","ett"],"I have an electric car.","{{en elbil}}.",base="an"),
 pick("🍬 Candy","Jag äter ___ godis.","ett",["en","ett"],"I eat a piece of candy.","{{ett godis}} is an ett word.",base="a"),
 pick("🍬 Candy","Hon köper ___ lakrits.","en",["en","ett"],"She buys a licorice.","{{en lakrits}}.",base="a"),
 pick("🏠 Basics","Vi har ___ hus.","ett",["en","ett"],"We have a house.","{{ett hus}}.",base="a"),
 pick("🥐 Fika","Jag gillar ___.","kanelbullen",["kanelbullen","kanelbullet","kanelbulle"],"I like the cinnamon bun.","En word, so the tail is {{-en}}.",base="the cinnamon bun"),
 pick("🍬 Candy","___ är god.","Lakritsen",["Lakritsen","Lakritset","Lakrits"],"The licorice is good.","{{en lakrits}} becomes {{lakritsen}}.",base="the licorice"),
 pick("🏠 Basics","___ är här.","Huset",["Huset","Husen","Hus"],"The house is here.","{{ett hus}} becomes {{huset}}.",base="the house"),
 pick("⚡ Electric cars","Där är ___.","elbilen",["elbilen","elbilet","elbil"],"There is the electric car.","{{en elbil}} becomes {{elbilen}}.",base="the electric car"),
 listen("👂 Listening","Listen. Is it an en word or an ett word?","Jag har en dammsugare.","An en word",["An en word","An ett word"],"I have a vacuum cleaner.","You heard {{en dammsugare}}."),
 listen("👂 Listening","Listen. What is it?","Det är ett äpple.","An apple",["An apple","A house","A car","A bun"],"It is an apple.","{{ett äpple}}."),
 listen("👂 Listening","Listen. What is red?","Bilen är röd.","The car",["The car","The house","The bun","The apple"],"The car is red.","{{bilen}} means the car."),
 typ("👯 Friends","Jag har ___ vän.","en","I have a friend.","{{en vän}}.",base="a"),
 typ("🍞 Basics","Vi äter ___ bröd.","ett","We eat a bread (a loaf).","{{ett bröd}}.",base="a"),
 typ("🚗 Basics","___ är här.","Bilen","The car is here.","{{en bil}} becomes {{bilen}}.",base="the car (en bil)"),
 typ("🍬 Candy","Jag gillar ___.","godiset","I like the candy.","{{ett godis}} becomes {{godiset}}.",base="the candy (ett godis)")])

# ---------------------------------------------------------------- 2. verbs don't change
write("sv", "present-verbs",
 title="Jag tittar, vi tittar: verbs never change", pattern="Present tense: one form for everyone",
 blurb="The best news in Swedish: the verb is the same for I, you, he, we and they.",
 tags=["Doctor Who","Candy","Music","Games"], hintLabel="Verb",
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
 card("Little words", """<p>Useful ones to pair with these verbs: {{på}} (at/on) in {{titta på}} (watch), and {{till}}. In this lesson we only use <b>titta på</b> and <b>lyssna på</b>.</p>
<ul class='tight'><li>{{Du lyssnar på musik.|p}} <span class='muted'>You listen to music.</span></li></ul>""")],
 wordsTitle="Ten verbs", wordsSub="Tap ▶ for the verb, then the present form.", wordCols=["Infinitive","Present"],
 words=[["titta","tittar","watch"],["lyssna","lyssnar","listen"],["gilla","gillar","like"],["älska","älskar","love"],["spela","spelar","play"],
  ["laga","lagar","cook, fix"],["äta","äter","eat"],["köpa","köper","buy"],["dricka","dricker","drink"],["läsa","läser","read"]],
 ex=[
 pick("🌌 Doctor Who","Jag ___ på Doctor Who.","tittar",["tittar","titta","tittat"],"I watch Doctor Who.","{{titta → tittar}}.",base="titta"),
 pick("🎶 Music","Hon ___ på musik.","lyssnar",["lyssnar","lyssna","lyssnat"],"She listens to music.","{{lyssna → lyssnar}}.",base="lyssna"),
 pick("🍬 Candy","Vi ___ godis.","äter",["äter","äta","ätar"],"We eat candy.","{{äta → äter}}.",base="äta"),
 pick("⚡ Electric cars","De ___ en elbil.","köper",["köper","köpa","köpar"],"They buy an electric car.","{{köpa → köper}}.",base="köpa"),
 pick("📚 Foundation","Han ___ Foundation.","läser",["läser","läsa","läsar"],"He reads Foundation.","{{läsa → läser}}.",base="läsa"),
 pick("🍬 Candy","Jag ___ lakrits.","älskar",["älskar","älska","älsker"],"I love licorice.","{{älska → älskar}}.",base="älska"),
 pick("☕ Fika","Ni ___ kaffe.","dricker",["dricker","dricka","drickar"],"You (plural) drink coffee.","{{dricka → dricker}}.",base="dricka"),
 pick("🎮 Games","Vi ___ datorspel.","spelar",["spelar","spela","speler"],"We play computer games.","{{spela → spelar}}.",base="spela"),
 listen("👂 Listening","Listen. Who watches Doctor Who?","Hon tittar på Doctor Who.","She does",["She does","I do","You do","We do"],"She watches Doctor Who.","The verb {{tittar}} is the same for everyone, so the little word {{hon}} tells you who."),
 listen("👂 Listening","Listen. What do we eat?","Vi äter godis på lördag.","Candy",["Candy","Bread","An apple","Ice cream"],"We eat candy on Saturday.","{{äter godis}}."),
 listen("👂 Listening","Listen. What do I do?","Jag lyssnar på musik.","Listen to music",["Listen to music","Watch TV","Buy a car","Read a book"],"I listen to music.","{{lyssnar på musik}}."),
 typ("🍬 Candy","Jag ___ godis.","äter","I eat candy.","{{äta → äter}}.",base="äta"),
 typ("⚡ Electric cars","Han ___ en bil.","köper","He buys a car.","{{köpa → köper}}.",base="köpa"),
 typ("🌌 Doctor Who","Du ___ på Doctor Who.","tittar","You watch Doctor Who.","{{titta → tittar}}.",base="titta"),
 typ("🎶 Music","Vi ___ på musik.","lyssnar","We listen to music.","{{lyssna → lyssnar}}.",base="lyssna"),
 typ("☕ Fika","De ___ kaffe.","dricker","They drink coffee.","{{dricka → dricker}}.",base="dricka")])

# ---------------------------------------------------------------- 3. fika
write("sv", "fika-ordering",
 title="Fika: Jag vill ha en kanelbulle", pattern="Ordering: Jag vill ha / Kan jag få",
 blurb="Order coffee and a pastry like a local, and understand the price.",
 tags=["Fika","Culture","Candy"], hintLabel="Hint",
 learn=[
 card("Fika is a coffee break with something sweet", """<p>Fika is a Swedish habit, and a word that is both a noun and a verb. Here are two polite ways to order.</p>
<ul class='tight'>
<li>{{Jag vill ha en kanelbulle, tack.|p}} <span class='muted'>I would like a cinnamon bun, thanks.</span></li>
<li>{{Kan jag få ett kaffe?|p}} <span class='muted'>Can I have a coffee?</span></li></ul>
<div class='note'>{{vill ha}} literally means “want to have”. {{Kan jag få}} means “can I get”.</div>"""),
 card("Don't forget en or ett", """<p>The thing you order has its en or ett, as in the first lesson.</p>
<ul class='tight'><li>{{en kopp te|p}} <span class='muted'>a cup of tea</span></li><li>{{ett glas vatten|p}} <span class='muted'>a glass of water</span></li>
<li>{{en glass|p}} <span class='muted'>an ice cream (note: glass, with two s)</span></li></ul>"""),
 card("Thanks and price", """<ul class='tight'>
<li>{{Tack!|p}} <span class='muted'>Thanks.</span> {{Varsågod.|p}} <span class='muted'>Here you go / you are welcome.</span></li>
<li>{{Hur mycket kostar det?|p}} <span class='muted'>How much does it cost?</span></li>
<li>{{Det kostar trettio kronor.|p}} <span class='muted'>It costs thirty crowns.</span> ({{tjugo}} is twenty.)</li></ul>""")],
 wordsTitle="Ordering at a fika", wordsSub="Tap ▶ for each one.", wordCols=["Item","Order it"],
 words=[["en kanelbulle","Jag vill ha en kanelbulle, tack.","a cinnamon bun"],["ett kaffe","Kan jag få ett kaffe?","a coffee"],
  ["en kopp te","Kan jag få en kopp te?","a cup of tea"],["en kladdkaka","Jag vill ha en kladdkaka, tack.","a sticky chocolate cake"],
  ["en glass","Jag vill ha en glass, tack.","an ice cream"],["en prinsesstårta","Kan jag få en prinsesstårta?","a princess cake"],
  ["en smörgås","Jag vill ha en smörgås, tack.","a sandwich"],["ett glas vatten","Kan jag få ett glas vatten?","a glass of water"],
  ["en lussekatt","Kan jag få en lussekatt, tack?","a saffron bun"],["lösgodis","Jag vill ha lösgodis, tack.","pick-and-mix candy"]],
 ex=[
 pick("🥐 Fika","Jag ___ ha en kanelbulle, tack.","vill",["vill","kan","har","är"],"I would like a cinnamon bun, thanks.","{{vill ha}} = want to have.",base="want"),
 pick("🍵 Fika","Kan jag ___ en kopp te?","få",["få","ha","ta","gå"],"Can I have a cup of tea?","{{Kan jag få}} = can I get.",base="get"),
 pick("☕ Fika","Jag vill ha ___ kaffe.","ett",["en","ett"],"I would like a coffee.","{{ett kaffe}}.",base="a"),
 pick("🍫 Fika","Kan jag få ___ kladdkaka?","en",["en","ett"],"Can I have a sticky chocolate cake?","{{en kladdkaka}}.",base="a"),
 pick("💧 Basics","Jag vill ha ___ glas vatten.","ett",["en","ett"],"I would like a glass of water.","{{ett glas}}.",base="a"),
 pick("🥯 Fika","Kan jag få ___ lussekatt, tack?","en",["en","ett"],"Can I have a saffron bun, please?","{{en lussekatt}}.",base="a"),
 pick("🙏 Polite","Tack! — ___.","Varsågod",["Varsågod","Hej","Nej","Ursäkta"],"Thanks! — Here you go.","{{Varsågod}} is the reply to tack.",base="Here you go"),
 pick("💰 Shopping","___ mycket kostar det?","Hur",["Hur","Vad","Var","Vem"],"How much does it cost?","{{Hur mycket}} = how much.",base="How"),
 listen("👂 Listening","Listen. What do I want?","Jag vill ha en kanelbulle, tack.","A cinnamon bun",["A cinnamon bun","A coffee","Ice cream","Candy"],"I would like a cinnamon bun, thanks.","{{en kanelbulle}}."),
 listen("👂 Listening","Listen. What is being asked?","Kan jag få ett kaffe?","May I have a coffee?",["May I have a coffee?","Do you have a bun?","Where is the cafe?","How much is it?"],"Can I have a coffee?","{{Kan jag få}} asks politely."),
 listen("👂 Listening","Listen. How much is it?","Det kostar trettio kronor.","Thirty crowns",["Thirty crowns","Twenty crowns","Ten crowns","Forty crowns"],"It costs thirty crowns.","{{trettio}} is thirty."),
 typ("🥐 Fika","Jag vill ___ en kladdkaka.","ha","I would like a sticky chocolate cake.","{{vill ha}}.",base="have"),
 typ("🍦 Fika","Kan jag ___ en glass?","få","Can I have an ice cream?","{{Kan jag få}}.",base="get"),
 typ("💧 Basics","Jag vill ha ett ___ vatten.","glas","I would like a glass of water.","{{glas}} (one s) is the glass you drink from. {{glass}} (two s) is ice cream.",base="glass (to drink from)"),
 typ("🙏 Polite","Jag vill ha en kanelbulle, ___.","tack","I would like a cinnamon bun, thanks.","{{tack}} = thanks.",base="thanks"),
 typ("💰 Shopping","Det ___ tjugo kronor.","kostar","It costs twenty crowns.","{{kostar}} = costs.",base="costs")])

# ---------------------------------------------------------------- 4. questions
write("sv", "question-words",
 title="Vad? Var? Vem?: asking questions", pattern="Question word first, then the verb",
 blurb="Ask a friend things: Vad gillar du? Var bor du? Plus simple yes or no questions.",
 tags=["Friends","Doctor Who","Candy"], hintLabel="Hint",
 learn=[
 card("Question word first, verb second", """<p>Start with the question word. The verb comes right after it, then the person.</p>
<p class='big'>{{Vad gillar du?|p}}</p><p class='muted'>What do you like?</p>"""),
 card("The question words", """<ul class='tight'>
<li>{{vad}} what: {{Vad äter du?|p}}</li><li>{{var}} where: {{Var bor du?|p}}</li>
<li>{{vem}} who: {{Vem är Doktorn?|p}}</li><li>{{när}} when: {{När äter vi fika?|p}}</li>
<li>{{hur}} how: {{Hur mår du?|p}}</li><li>{{varför}} why: {{Varför gillar du lakrits?|p}}</li></ul>"""),
 card("Yes or no questions", """<p>With no question word, put the verb first.</p>
<ul class='tight'>
<li>{{Gillar du godis?|p}} <span class='muted'>Do you like candy?</span></li>
<li>{{Har du en katt?|p}} <span class='muted'>Do you have a cat?</span></li>
<li>{{Bor du i Sverige?|p}} <span class='muted'>Do you live in Sweden?</span></li></ul>""")],
 wordsTitle="Six words and some questions", wordsSub="Tap ▶ for each one.", wordCols=["Word","In a question"],
 words=[["vad","Vad gillar du?","What do you like?"],["var","Var bor du?","Where do you live?"],["vem","Vem är det?","Who is it?"],
  ["när","När äter vi?","When do we eat?"],["hur","Hur mår du?","How are you?"],["varför","Varför gillar du lakrits?","Why do you like licorice?"],
  ["din vän","Var bor din vän?","your friend: Where does your friend live?"],["gillar du","Gillar du godis?","Do you like candy?"],
  ["har du","Har du en katt?","Do you have a cat?"],["bor du","Bor du i Sverige?","Do you live in Sweden?"]],
 ex=[
 pick("🍬 Candy","___ gillar du?","Vad",["Vad","Var","Vem","När"],"What do you like?","{{Vad}} = what.",base="What"),
 pick("🏠 Basics","___ bor du?","Var",["Vad","Var","Vem","Hur"],"Where do you live?","{{Var}} = where.",base="Where"),
 pick("🌌 Doctor Who","___ är Doktorn?","Vem",["Vem","Vad","Var","När"],"Who is the Doctor?","{{Vem}} = who.",base="Who"),
 pick("👋 Basics","___ mår du?","Hur",["Hur","Vad","Var","Vem"],"How are you?","{{Hur mår du?}} is the usual greeting question.",base="How"),
 pick("☕ Fika","___ äter vi fika?","När",["När","Vad","Var","Hur"],"When do we have fika?","{{När}} = when.",base="When"),
 pick("🍬 Candy","___ gillar du lakrits?","Varför",["Varför","Vad","Vem","Var"],"Why do you like licorice?","{{Varför}} = why.",base="Why"),
 pick("🍬 Candy","Vad ___ du?","gillar",["gillar","du gillar","gilla"],"What do you like?","The verb comes right after the question word.",base="like"),
 pick("🍬 Candy","___ du godis?","Gillar",["Gillar","Gilla","Gillas"],"Do you like candy?","With no question word the verb goes first.",base="Do you like"),
 listen("👂 Listening","Listen. What is asked?","Var bor din vän?","Where does your friend live?",["Where does your friend live?","Who is your friend?","When does your friend eat?","How is your friend?"],"Where does your friend live?","You heard {{Var bor}}."),
 listen("👂 Listening","Listen. What is asked?","Hur mår du?","How are you?",["How are you?","Who are you?","Where are you?","What are you?"],"How are you?","{{Hur mår du?}}."),
 listen("👂 Listening","Listen. Which question word did you hear?","Varför gillar du lakrits?","Varför",["Varför","Vad","Vem","Var"],"Why do you like licorice?","{{Varför}} = why."),
 typ("🌌 Doctor Who","___ är Doktorn?","Vem","Who is the Doctor?","{{Vem}} = who.",base="Who"),
 typ("🏠 Basics","___ bor du?","Var","Where do you live?","{{Var}} = where.",base="Where"),
 typ("🍬 Candy","Vad ___ du?","äter","What do you eat?","The verb comes second.",base="eat"),
 typ("🐱 Basics","___ du en katt?","Har","Do you have a cat?","Verb first for yes or no questions.",base="Do you have"),
 typ("🇸🇪 Culture","___ du i Sverige?","Bor","Do you live in Sweden?","{{Bor du}}.",base="Do you live")])

# ---------------------------------------------------------------- 5. word order + inte
write("sv", "lordagsgodis-word-order",
 title="På lördag äter vi godis: word order", pattern="Verb second, and inte comes after the verb",
 blurb="Start a sentence with a time and the verb still comes second. Plus how to say not, with the Saturday candy tradition.",
 tags=["Candy","Culture","Doctor Who"], hintLabel="Hint",
 learn=[
 card("The verb is always second", """<p>Swedes traditionally eat candy on Saturday (lördagsgodis). Watch where the verb goes when a time starts the sentence.</p>
<p class='big'>{{På lördag äter vi godis.|p}}</p><p class='muted'>On Saturday we eat candy.</p>
<div class='note'>The verb stays in second place. So it is not “På lördag vi äter”. The little word {{vi}} moves behind the verb.</div>"""),
 card("Time words", """<ul class='tight'>
<li>{{I morgon tittar jag på Doctor Who.|p}} <span class='muted'>Tomorrow I watch Doctor Who.</span></li>
<li>{{Ikväll äter vi fika.|p}} <span class='muted'>Tonight we have fika.</span></li>
<li>{{På fredag köper hon en elbil.|p}} <span class='muted'>On Friday she buys an electric car.</span></li></ul>"""),
 card("Saying not", """<p>{{inte}} comes right after the verb.</p>
<ul class='tight'>
<li>{{Jag äter inte godis.|p}} <span class='muted'>I do not eat candy.</span></li>
<li>{{Han tittar inte på Scooby-Doo.|p}} <span class='muted'>He does not watch Scooby-Doo.</span></li></ul>""")],
 wordsTitle="Days and little words", wordsSub="Tap ▶ for each one.", wordCols=["Word","Use it"],
 words=[["lördag","på lördag","on Saturday"],["söndag","på söndag","on Sunday"],["fredag","på fredag","on Friday"],["måndag","på måndag","on Monday"],
  ["i dag","I dag äter jag godis.","today"],["i morgon","I morgon tittar jag på tv.","tomorrow"],["ikväll","Ikväll äter vi fika.","tonight"],
  ["inte","Jag äter inte godis.","not"],["alltid","Jag äter alltid godis.","always"],["ibland","Jag äter ibland lakrits.","sometimes"]],
 ex=[
 pick("🍬 Candy","On Saturday we eat candy.","På lördag äter vi godis.",["På lördag äter vi godis.","På lördag vi äter godis.","Äter på lördag vi godis."],"On Saturday we eat candy.","The verb stays second: {{På lördag äter vi godis.}}",base="Pick the correct Swedish sentence"),
 pick("🌌 Doctor Who","Tomorrow I watch Doctor Who.","I morgon tittar jag på Doctor Who.",["I morgon tittar jag på Doctor Who.","I morgon jag tittar på Doctor Who.","Tittar i morgon jag på Doctor Who."],"Tomorrow I watch Doctor Who.","Time word, then the verb, then the person.",base="Pick the correct Swedish sentence"),
 pick("🎶 Music","Tonight we listen to music.","Ikväll lyssnar vi på musik.",["Ikväll lyssnar vi på musik.","Ikväll vi lyssnar på musik.","Lyssnar ikväll vi på musik."],"Tonight we listen to music.","{{lyssnar}} is in second place.",base="Pick the correct Swedish sentence"),
 pick("⚡ Electric cars","On Friday she buys an electric car.","På fredag köper hon en elbil.",["På fredag köper hon en elbil.","På fredag hon köper en elbil.","Köper på fredag hon en elbil."],"On Friday she buys an electric car.","Verb second again.",base="Pick the correct Swedish sentence"),
 pick("🍬 Candy","I do not eat candy.","Jag äter inte godis.",["Jag äter inte godis.","Jag inte äter godis.","Inte jag äter godis."],"I do not eat candy.","{{inte}} goes right after the verb.",base="Pick the correct Swedish sentence"),
 pick("🐶 Scooby-Doo","He does not watch Scooby-Doo.","Han tittar inte på Scooby-Doo.",["Han tittar inte på Scooby-Doo.","Han inte tittar på Scooby-Doo.","Inte han tittar på Scooby-Doo."],"He does not watch Scooby-Doo.","{{tittar inte}}.",base="Pick the correct Swedish sentence"),
 pick("🍬 Candy","I dag äter jag ___ godis.","inte",["inte","nej","ingen"],"Today I do not eat candy.","{{inte}} comes after the verb.",base="not"),
 pick("🍬 Candy","På ___ äter vi godis.","lördag",["lördag","söndag","måndag","fredag"],"On Saturday we eat candy.","Lördagsgodis is a Saturday tradition.",base="Saturday"),
 listen("👂 Listening","Listen. When do we eat candy?","På lördag äter vi godis.","On Saturday",["On Saturday","On Sunday","On Friday","On Monday"],"On Saturday we eat candy.","{{på lördag}}."),
 listen("👂 Listening","Listen. Do I eat licorice?","Jag äter inte lakrits.","No, I do not eat it",["No, I do not eat it","Yes, I eat it","Only on Saturday","I want to eat it"],"I do not eat licorice.","{{äter inte}}."),
 listen("👂 Listening","Listen. What happens tomorrow?","I morgon tittar jag på Doctor Who.","I watch Doctor Who",["I watch Doctor Who","I read Foundation","I buy a car","I eat candy"],"Tomorrow I watch Doctor Who.","{{I morgon}} = tomorrow."),
 typ("🍬 Candy","På ___ äter vi godis.","lördag","On Saturday we eat candy.","{{lördag}}.",base="Saturday"),
 typ("🍬 Candy","Jag äter ___ lakrits.","inte","I do not eat licorice.","{{inte}} after the verb.",base="not"),
 typ("📺 Basics","I ___ tittar jag på tv.","morgon","Tomorrow I watch TV.","{{i morgon}} = tomorrow.",base="tomorrow (i ___)"),
 typ("☕ Fika","På fredag ___ vi fika.","har","On Friday we have fika.","{{har vi fika}}.",base="have"),
 typ("⚡ Electric cars","Han köper ___ en elbil.","inte","He does not buy an electric car.","{{köper inte}}.",base="not")])
