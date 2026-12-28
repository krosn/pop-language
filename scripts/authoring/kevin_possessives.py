#!/usr/bin/env python3
"""Kevin's possessives set: твой/наш/ваш, owner after the thing (брат папы), and свой.
Run: python3 scripts/authoring/kevin_possessives.py, then scripts/build_audio.py."""
from common import *

# ---------------------------------------------------------------- 1. твой, наш, ваш, его, её, их
H = "Pick the right word"
write("ru", "tvoy-nash-vash",
 title="Твой, наш, ваш, его': whose is it?", pattern="твой / наш / ваш agree with the thing; его', её, их never change",
 blurb="Your, our, their. The word follows the thing you own, not the owner. Hank Hill, Dracula and a pop punk album will help.",
 tags=["King of the Hill", "Castlevania", "Pop punk", "Family"], hintLabel="Whose",
 learn=[
 card("Твой works just like мой", """<p>You already know {{мой}}, {{моя'}}, {{моё}}. {{Твой}} (your, to a friend) follows the same pattern, and so does the plural.</p>
<table><tr><th></th><th>my</th><th>your</th></tr>
<tr><td>masculine</td><td>{{мой брат|p}}</td><td>{{твой брат|p}}</td></tr>
<tr><td>feminine</td><td>{{моя' игра'|p}}</td><td>{{твоя' игра'|p}}</td></tr>
<tr><td>neuter</td><td>{{моё мо'ре|p}}</td><td>{{твоё мо'ре|p}}</td></tr>
<tr><td>plural</td><td>{{мои' друзья'|p}}</td><td>{{твои' друзья'|p}}</td></tr></table>
<div class='note'>Use {{твой}} for one friend or family member. For one person you respect, or for several people, use {{ваш}}.</div>"""),
 card("Наш and ваш", """<p>{{Наш}} (our) and {{ваш}} (your, polite or plural) take the same endings. The stress sits on the first syllable.</p>
<table><tr><th></th><th>our</th><th>your (polite or plural)</th></tr>
<tr><td>masculine</td><td>{{наш за'мок|p}}</td><td>{{ваш за'мок|p}}</td></tr>
<tr><td>feminine</td><td>{{на'ша ма'ма|p}}</td><td>{{ва'ша ма'ма|p}}</td></tr>
<tr><td>neuter</td><td>{{на'ше мо'ре|p}}</td><td>{{ва'ше мо'ре|p}}</td></tr>
<tr><td>plural</td><td>{{на'ши друзья'|p}}</td><td>{{ва'ши друзья'|p}}</td></tr></table>"""),
 card("The word follows the thing, not the owner", """<p>In English, he says <i>his</i> and she says <i>her</i>. In Russian the word depends on the <b>thing owned</b>. Gender of the owner does not matter.</p>
<p>Peggy Hill talks about her son, and she still says {{мой}}, because {{сын}} is masculine.</p>
<p class='big'>{{Э'то мой сын.|p}}</p>
<p class='muted'>This is my son. Same words if Hank says it.</p>"""),
 card("Его', её, их never change", """<p>For <i>his</i>, <i>her</i> and <i>their</i> there are only three words, and they <b>never</b> change their endings.</p>
<ul class='tight'><li>{{Э'то его' гита'ра.|p}} <span class='muted'>This is his guitar.</span></li>
<li>{{Э'то её гита'ра.|p}} <span class='muted'>This is her guitar.</span></li>
<li>{{Э'то их гита'ра.|p}} <span class='muted'>This is their guitar.</span></li></ul>
<div class='note'>{{Его'}} sounds like "yeh-VO". The г is pronounced like a в.</div>""")],
 wordsTitle="Whose is it?", wordsSub="Tap ▶ to hear the word with its owner.", wordCols=["Thing","With an owner"],
 words=[["брат","твой брат","your brother"],
  ["сестра'","твоя' сестра'","your sister"],
  ["па'па","наш па'па","our dad"],
  ["ма'ма","на'ша ма'ма","our mom"],
  ["ба'бушка","ва'ша ба'бушка","your grandma (polite)"],
  ["за'мок","наш за'мок","our castle · Castlevania"],
  ["пика'п","его' пика'п","his pickup · King of the Hill"],
  ["гита'ра","её гита'ра","her guitar · Pop punk"],
  ["альбо'м","их альбо'м","their album · Pop punk"],
  ["мо'ре","на'ше мо'ре","our sea · Disney"]],
 ex=[
 pick("🧛 Castlevania","Э'то ___ за'мок. (our)","наш",["наш","на'ша","на'ше"],"This is our castle.","{{За'мок}} is masculine, so {{наш}}.",H),
 pick("🎮 Basics","Где ___ игра'? (your, to a friend)","твоя'",["твоя'","твой","твоё"],"Where is your game?","{{Игра'}} is feminine, so {{твоя'}}.",H),
 pick("🦁 Disney","Му'фаса — оте'ц Си'мбы. Э'то ___ оте'ц. (his)","его'",["его'","её","их"],"This is his father.","His is always {{его'}}, whatever follows.",H),
 pick("🎸 Basics","Э'то ___ гита'ра. (your, polite or plural)","ва'ша",["ва'ша","ваш","ва'ше"],"This is your guitar.","{{Гита'ра}} is feminine, so {{ва'ша}}.",H),
 pick("🌊 Disney","Э'то ___ мо'ре. (our)","на'ше",["на'ше","наш","на'ша"],"This is our sea.","{{Мо'ре}} is neuter, so {{на'ше}}.",H),
 pick("🚙 King of the Hill","Пе'гги говори'т: «Э'то ___ сын.» (my)","мой",["мой","моя'","моё"],"Peggy says: This is my son.","{{Сын}} is masculine. A woman still says {{мой}}.",H),
 listen("👂 Listening","Listen. What did you hear?","Э'то твои' друзья'.","Э'то твои' друзья'.",["Э'то твои' друзья'.","Э'то твой друг.","Э'то твоя' сестра'.","Э'то на'ши друзья'."],"These are your friends.","You heard {{твои'}}, the plural."),
 typ("🎤 Pop punk","Э'то ___ альбо'м. (their)","их","This is their album.","Their is always {{их}}.","Type the word"),
 pick("🎸 Pop punk","Э'то ___ ба'бушка. (her)","её",["её","его'","их"],"This is her grandma.","Her is always {{её}}.",H),
 pick("🥛 Groceries","Э'то ___ молоко'. (your, to a friend)","твоё",["твоё","твой","твоя'"],"This is your milk.","{{Молоко'}} is neuter, so {{твоё}}.",H),
 typ("👪 Family","Э'то ___ ма'ма. (our)","на'ша","This is our mom.","{{Ма'ма}} is feminine, so {{на'ша}}.","Type the word"),
 pick("🚙 King of the Hill","У Хэ'нка есть пика'п и гита'ра. Э'то ___ гита'ра. (his)","его'",["его'","её","моя'"],"This is his guitar.","Not {{его'а}}. His never changes, even before a feminine word.",H),
 pick("🎬 Basics","Э'то ___ студи'я. (their)","их",["их","его'","её"],"This is their studio.","Their never changes.",H),
 pick("🧛 Castlevania","Где ___ друзья'? (your, polite or plural)","ва'ши",["ва'ши","ва'ша","ваш"],"Where are your friends?","{{Друзья'}} is plural, so {{ва'ши}}.",H),
 pick("🏰 Castlevania","Э'то ___ ба'шня. (our)","на'ша",["на'ша","наш","на'ше"],"This is our tower.","{{Ба'шня}} is feminine, so {{на'ша}}.",H),
 typ("👪 Family","Э'то ___ друг. (your, to a friend)","твой","This is your friend.","{{Друг}} is masculine, so {{твой}}.","Type the word"),
 ])

# ---------------------------------------------------------------- 2. брат папы
H = "Pick the right ending"
write("ru", "brat-papy",
 title="Брат па'пы: the owner comes after", pattern="thing + owner with -а / -ы / -и (брат па'пы = dad brother)",
 blurb="Russian has no apostrophe s. You say the thing first, then the owner with a new ending. Uncles, Simba and Hank Hill.",
 tags=["Disney", "King of the Hill", "Castlevania", "Taskmaster", "Family"], hintLabel="Owner",
 learn=[
 card("Thing first, owner second", """<p>English says <i>dad brother</i> with an apostrophe s. Russian says <i>brother of dad</i>: the thing first, then the owner with a changed ending.</p>
<p class='big'>{{брат па'пы|p}}</p>
<p class='muted'>The brother of dad. The owner {{па'па}} became {{па'пы}}.</p>
<ul class='tight'><li>{{Му'фаса — оте'ц Си'мбы.|p}} <span class='muted'>Mufasa is the father of Simba.</span></li>
<li>{{Шрам — брат Муфа'сы.|p}} <span class='muted'>Scar is the brother of Mufasa.</span></li></ul>"""),
 card("How the owner changes", """<table><tr><th>Owner ends in</th><th>Owner</th><th></th><th>After the thing</th></tr>
<tr><td>a consonant</td><td>{{Хэнк}}</td><td class='arrow'>→</td><td>{{пика'п Хэ'нк}}<span class='end'>а</span> [[пика'п Хэ'нка]]</td></tr>
<tr><td>-а</td><td>{{ма'ма}}</td><td class='arrow'>→</td><td>{{сестра' ма'м}}<span class='end'>ы</span> [[сестра' ма'мы]]</td></tr>
<tr><td>-а, stress at end</td><td>{{сестра'}}</td><td class='arrow'>→</td><td>{{кни'га сестр}}<span class='end'>ы'</span> [[кни'га сестры']]</td></tr>
<tr><td>-ка (к, г, х, ж, ч, ш, щ)</td><td>{{ба'бушка}}</td><td class='arrow'>→</td><td>{{борщ ба'бушк}}<span class='end'>и</span> [[борщ ба'бушки]]</td></tr></table>
<div class='note'>You met these endings after {{нет}}. The owner is the only word that changes. The thing stays in its dictionary form.</div>"""),
 card("Whose is it? And an easy exception", """<p>To ask <i>whose</i>, use {{чей}} (masculine), {{чья}} (feminine), {{чьё}} (neuter). It follows the <b>thing</b>, like {{мой}}.</p>
<ul class='tight'><li>{{Чей э'то пика'п?|p}} <span class='muted'>Whose pickup is this?</span></li>
<li>{{Пика'п Хэ'нка.|p}} <span class='muted'>The pickup of Hank.</span></li></ul>
<div class='note'>Names that end in -и, like {{Бо'бби}}, do not change: {{па'па Бо'бби|p}}. You will also hear the informal {{па'пин брат}}. It means the same thing as {{брат па'пы}}.</div>""")],
 wordsTitle="Thing and owner", wordsSub="Tap ▶ to hear the whole phrase.", wordCols=["Owner","Thing + owner"],
 words=[["па'па","брат па'пы","brother of dad (uncle)"],
  ["ма'ма","сестра' ма'мы","sister of mom (aunt)"],
  ["Хэнк","пика'п Хэ'нка","pickup of Hank · King of the Hill"],
  ["Си'мба","оте'ц Си'мбы","father of Simba · Disney"],
  ["Муфа'са","брат Муфа'сы","brother of Mufasa · Disney"],
  ["Дра'кула","замо'к Дра'кулы","castle of Dracula · Castlevania"],
  ["Грег","помо'щник Гре'га","assistant of Greg · Taskmaster"],
  ["ба'бушка","борщ ба'бушки","borscht of grandma"],
  ["брат","друг бра'та","friend of brother"],
  ["сестра'","кни'га сестры'","book of sister"]],
 ex=[
 pick("🚙 King of the Hill","Э'то пика'п ___. (owner: Hank)","Хэ'нка",["Хэ'нка","Хэ'нк","Хэ'нку"],"This is the pickup of Hank.","Hank ends in a consonant, so add {{-а}}.",H),
 pick("🦁 Disney","Му'фаса — оте'ц ___. (owner: Simba)","Си'мбы",["Си'мбы","Си'мба","Си'мбе"],"Mufasa is the father of Simba.","{{Си'мба}} ends in -а, so {{-ы}}.",H),
 pick("🍲 Groceries","Э'то борщ ___. (owner: grandma)","ба'бушки",["ба'бушки","ба'бушка","ба'бушку"],"This is the borscht of grandma.","After {{к}} the ending is {{-и}}.",H),
 pick("🎬 Taskmaster","Алекс — помо'щник ___. (owner: Greg)","Гре'га",["Гре'га","Грег","Гре'гу"],"Alex is the assistant of Greg.","Greg ends in a consonant, so add {{-а}}.",H),
 pick("🧛 Castlevania","Э'то замо'к ___. (owner: Dracula)","Дра'кулы",["Дра'кулы","Дра'кула","Дра'куле"],"This is the castle of Dracula.","{{Дра'кула}} ends in -а, so {{-ы}}.",H),
 listen("👂 Listening","Listen. What did you hear?","Э'то брат па'пы.","Э'то брат па'пы.",["Э'то брат па'пы.","Э'то брат ма'мы.","Э'то сестра' па'пы.","Э'то па'па бра'та."],"This is the brother of dad.","You heard {{брат па'пы}}."),
 typ("👪 Family","Э'то друг ___. (owner: brother)","бра'та","This is the friend of my brother.","Add {{-а}} to {{брат}}.","Type the owner"),
 pick("🥖 Groceries","Э'то хлеб ___. (owner: grandpa)","де'душки",["де'душки","де'душка","де'душку"],"This is the bread of grandpa.","After {{ш}} the ending is {{-и}}.",H),
 pick("👪 Family","Э'то сестра' ___. (owner: mom)","ма'мы",["ма'мы","ма'ма","ма'му"],"This is the sister of mom.","{{Ма'ма}} ends in -а, so {{-ы}}.",H),
 pick("❓ Whose","___ э'то пика'п?","Чей",["Чей","Чья","Чьё"],"Whose pickup is this?","{{Пика'п}} is masculine, so {{чей}}.","Pick the right word"),
 pick("🚙 King of the Hill","Э'то па'па ___. (owner: Bobby)","Бо'бби",["Бо'бби","Бо'бба","Бо'ббе"],"This is the dad of Bobby.","Names ending in -и do not change.",H),
 pick("❓ Whose","___ э'то гита'ра?","Чья",["Чья","Чей","Чьё"],"Whose guitar is this?","{{Гита'ра}} is feminine, so {{чья}}.","Pick the right word"),
 listen("👂 Listening","Listen. What did you hear?","Э'то пика'п Хэ'нка.","Э'то пика'п Хэ'нка.",["Э'то пика'п Хэ'нка.","Э'то пика'п Хэ'нк.","Э'то гита'ра Хэ'нка.","Э'то па'па Хэ'нка."],"This is the pickup of Hank.","You heard {{Хэ'нка}}."),
 typ("🦁 Disney","Шрам — брат ___. (owner: Mufasa)","Муфа'сы","Scar is the brother of Mufasa.","{{Муфа'са}} ends in -а, so {{-ы}}.","Type the owner"),
 pick("🎬 Taskmaster","Э'то телефо'н ___. (owner: Alex)","Але'кса",["Але'кса","Але'кс","Але'ксу"],"This is the phone of Alex.","Alex ends in a consonant, so add {{-а}}.",H),
 typ("🎸 Pop punk","Э'то гита'ра ___. (owner: dad)","па'пы","This is the guitar of dad.","{{Па'па}} ends in -а, so {{-ы}}.","Type the owner"),
 ])

# ---------------------------------------------------------------- 3. свой
H = "Pick the right word"
write("ru", "svoy",
 title="Свой: his own, her own, my own", pattern="свой = the subject own (свою', своего'), and моего' / мое'й after the thing",
 blurb="When do you say свою' ма'му instead of её ма'му? Own versus someone else, plus how to say brother of my dad.",
 tags=["Disney", "King of the Hill", "Castlevania", "Taskmaster", "Family"], hintLabel="Own",
 learn=[
 card("Свой means one own", """<p>{{Свой}} points back to the person doing the action. Compare:</p>
<ul class='tight'><li>{{Грег лю'бит своего' помо'щника.|p}} <span class='muted'>Greg loves his own assistant.</span></li>
<li>{{Грег лю'бит его' помо'щника.|p}} <span class='muted'>Greg loves his assistant, that is, the assistant of somebody else.</span></li></ul>
<p>So for <i>he</i>, <i>she</i> and <i>they</i>: use {{свой}} when the owner is the subject, and {{его'}}, {{её}}, {{их}} when it is somebody else.</p>
<div class='note'>With я, ты, мы, вы you may say {{мой}} or {{свой}}: {{Я люблю' свою' ма'му}} and {{Я люблю' мою' ма'му}} both work. For he, she and they, {{свой}} is the one that carries the meaning.</div>"""),
 card("The forms of свой", """<p>{{Свой}} has the endings of {{мой}}. When it is the thing in the sentence, it changes like the words you know.</p>
<table><tr><th>Thing</th><th>Form</th><th>Example</th></tr>
<tr><td>feminine -а → -у</td><td>{{свою'}}</td><td>{{Дра'кула лю'бит свою' жену'.|p}}</td></tr>
<tr><td>masculine, a thing</td><td>{{свой}}</td><td>{{Он смо'трит свой сериа'л.|p}}</td></tr>
<tr><td>masculine, a person or animal</td><td>{{своего'}}</td><td>{{Хэнк лю'бит своего' сы'на.|p}}</td></tr>
<tr><td>neuter</td><td>{{своё}}</td><td>{{Она' лю'бит своё мо'ре.|p}}</td></tr></table>
<div class='note'>A masculine person or animal takes {{-ого}}: {{своего'}}, {{моего'}}. This is true even for {{па'па}} and {{дя'дя}}. They end in -а and -я, but they are men.</div>"""),
 card("Brother of my dad", """<p>Put it together. The owner comes after the thing, and {{мой}} agrees with the owner word.</p>
<table><tr><th>Owner word</th><th>my</th><th>Example</th></tr>
<tr><td>masculine (па'па, брат)</td><td>{{моего'}}</td><td>{{брат моего' па'пы|p}}</td></tr>
<tr><td>feminine (ма'ма, сестра')</td><td>{{мое'й}}</td><td>{{сестра' мое'й ма'мы|p}}</td></tr></table>
<p>{{Твоего'}}, {{твое'й}} and {{своего'}}, {{свое'й}} work the same way. And the short version is {{дя'дя}} (uncle) and {{тётя}} (aunt).</p>
<p class='big'>{{Си'мба не лю'бит своего' дя'дю.|p}}</p>
<p class='muted'>Simba does not love his own uncle, Scar.</p>""")],
 wordsTitle="The family tree", wordsSub="Tap ▶ to hear each relative and how to say it in pieces.", wordCols=["Relative","In pieces"],
 words=[["дя'дя","брат па'пы","uncle: the brother of dad"],
  ["дя'дя","брат ма'мы","uncle: the brother of mom"],
  ["тётя","сестра' ма'мы","aunt: the sister of mom"],
  ["тётя","сестра' па'пы","aunt: the sister of dad"],
  ["двою'родный брат","сын дя'ди","cousin: the son of uncle"],
  ["племя'нница","дочь бра'та","niece: the daughter of brother"],
  ["племя'нник","сын сестры'","nephew: the son of sister"],
  ["дед","оте'ц па'пы","grandpa: the father of dad"],
  ["ба'бушка","ма'ма ма'мы","grandma: the mother of mom"],
  ["дя'дя","брат моего' па'пы","my uncle: the brother of my dad"]],
 ex=[
 pick("🧛 Castlevania","Дра'кула лю'бит ___ жену'. (his own)","свою'",["свою'","своя'","свой"],"Dracula loves his own wife.","{{Жена'}} is feminine and is the thing in the sentence: {{свою'}}.",H),
 pick("📺 Basics","Он смо'трит ___ сериа'л. (his own)","свой",["свой","своего'","свою'"],"He watches his own series.","A masculine thing does not change.",H),
 pick("🚙 King of the Hill","Хэнк лю'бит ___ сы'на. (his own)","своего'",["своего'","его'","свой"],"Hank loves his own son.","{{Сын}} is a masculine person: {{своего'}}.",H),
 pick("🎬 Taskmaster","Greg loves the assistant of somebody else.","Грег лю'бит его' помо'щника.",["Грег лю'бит его' помо'щника.","Грег лю'бит своего' помо'щника."],"Greg loves the assistant of somebody else.","Someone else owner: {{его'}}.","Pick the correct sentence"),
 pick("👪 Family","Э'то брат ___ па'пы. (my)","моего'",["моего'","моя'","мое'й"],"This is my dad brother.","{{Па'па}} is a man, so {{моего'}}.",H),
 pick("👪 Family","Он лю'бит ___ сестру'. (his own)","свою'",["свою'","своя'","свой"],"He loves his own sister.","{{Сестра'}} is feminine, the thing: {{свою'}}.",H),
 listen("👂 Listening","Listen. What did you hear?","Хэнк лю'бит свою' жену'.","Хэнк лю'бит свою' жену'.",["Хэнк лю'бит свою' жену'.","Хэнк лю'бит своего' сы'на.","Хэнк лю'бит его' жену'.","Хэнк лю'бит свой пика'п."],"Hank loves his own wife.","You heard {{свою'}}."),
 pick("👪 Family","Э'то сестра' ___ ма'мы. (my)","мое'й",["мое'й","моего'","моя'"],"This is my mom sister.","{{Ма'ма}} is a woman, so {{мое'й}}.",H),
 pick("🦁 Disney","Си'мба не лю'бит ___ дя'дю. (his own)","своего'",["своего'","свою'","свой"],"Simba does not love his own uncle.","{{Дя'дя}} is a man, so {{своего'}}, even though it ends in -я.",H),
 pick("👪 Family","Дя'дя — э'то ___.","брат па'пы",["брат па'пы","сестра' па'пы","па'па бра'та"],"An uncle is the brother of dad.","Thing first: {{брат}}, then the owner: {{па'пы}}.","Pick the right phrase"),
 pick("👪 Family","Э'то брат ___ ма'мы. (your, to a friend)","твое'й",["твое'й","твоего'","твой"],"This is the brother of your mom.","The owner word is {{ма'ма}}, a woman: {{твое'й}}. It follows the owner, not {{брат}}.",H),
 pick("🎬 Taskmaster","Greg loves his own assistant.","Грег лю'бит своего' помо'щника.",["Грег лю'бит своего' помо'щника.","Грег лю'бит его' помо'щника."],"Greg loves his own assistant.","His own: {{своего'}}.","Pick the correct sentence"),
 pick("🦁 Disney","Му'фаса лю'бит ___ жену'. (his own)","свою'",["свою'","своего'","свой"],"Mufasa loves his own wife.","{{Жена'}} is feminine: {{свою'}}.",H),
 pick("👪 Family","Тётя — э'то ___ ма'мы или' па'пы.","сестра'",["сестра'","брат","оте'ц"],"An aunt is the sister of mom or dad.","Thing first: {{сестра'}}.","Pick the right word"),
 typ("👪 Family","Э'то сестра' ___ па'пы. (my)","моего'","This is the sister of my dad.","{{Па'па}} is a man, so {{моего'}}. It follows the owner, not {{сестра'}}.","Type the word"),
 typ("🚙 King of the Hill","Пе'гги лю'бит ___ сы'на. (her own)","своего'","Peggy loves her own son.","{{Сын}} is a masculine person: {{своего'}}.","Type the word"),
 ])
