# Ex Ōre Equī · Deutsch · Montag 30 November 2026. Free voices (Jenny + Thorsten). English → German on every line, then all the German again.
# Level: week 1 = A1 (main clauses, present tense; past only war/hatte). Grammar of the day (Monday): er / sie / es + -t (and sein, haben).
# Sources (read 30 Nov 2026, early morning, Canberra): Bureau of Meteorology place pages (Braddon, Mascot, South Melbourne, Brisbane City, Netley, Sandy Bay;
# Perth and Darwin pages stale: left out) · ABC election results + ABC 29 Nov, AAP 29 Nov, Michael West Media, Gaia Glint, InDaily, Bush Letter, CommBank (Australia) ·
# Gulf News, Mugglehead, FinanceFeeds, DroneXL, Tribune India, Good Morning America/ABC News, Dawn, ThePrint (Reuters) (Iran, oil, OPEC+) ·
# h.ua, Al Jazeera 29 Nov, Kyiv Independent, Yahoo News, UNN (Ukrenergo), NikVesti (Ukraine) · Good News Network 28 Nov, CBS News (Banana Man, Linton, Indiana).
import json, re
L = []
def en(t): L.append(['en', t])
def p1(t): L.append(['p1', t])
def pl(e, t): L.append(['pl', e, t])
def spl(e, t): L.append(['spl', e, t])
def p1pl(e, t): L.append(['p1pl', e, t])

# ---------------- opening ----------------
spl("Hello, listeners. This is the news, straight from the horse's mouth.", "Hallo, liebe Hörer. Hier sind die Nachrichten, direkt vom Pferd.")
pl("Today is Monday, the thirtieth of November, 2026. A new week begins.", "Heute ist Montag, der dreißigste November zweitausendsechsundzwanzig. Eine neue Woche beginnt.")
pl("First the weather. After that Australia: the count in Victoria, and a correction.", "Zuerst das Wetter. Danach Australien: die Zählung in Victoria, und eine Korrektur.")
pl("Then the world: Iran and Ukraine.", "Dann die Welt: der Iran und die Ukraine.")
pl("Then a good piece of news, about a banana. Yes, a banana. Afterwards the grammar of the day and the words of the day.", "Dann eine gute Nachricht, über eine Banane. Ja, eine Banane. Danach die Grammatik des Tages und die Wörter des Tages.")

# ---------------- weather ----------------
en("The weather. Canberra today: 8 to 24, sunny, UV extreme. Tuesday: 10 to 26, cloud clearing. No fresh figures for Perth and Darwin.")
spl("The weather.", "Das Wetter.")
pl("Today in Canberra the sun shines. The wind comes from the north-west.", "Heute scheint in Canberra die Sonne. Der Wind kommt aus dem Nordwesten.")
pl("In the morning eight degrees, in the afternoon twenty-four degrees. It does not rain.", "Am Morgen acht Grad, am Nachmittag vierundzwanzig Grad. Es regnet nicht.")
pl("The UV index is eleven. That is extreme. Today the sun cream must not be missing.", "Der UV-Index ist elf. Das ist extrem. Heute darf die Sonnencreme nicht fehlen.")
pl("Tomorrow, Tuesday, it becomes warmer: ten to twenty-six degrees. First clouds, then sun.", "Morgen, am Dienstag, wird es wärmer: zehn bis sechsundzwanzig Grad. Zuerst Wolken, dann Sonne.")
pl("Tomorrow is the first of December. Then summer begins. In Germany winter begins.", "Morgen ist der erste Dezember. Dann beginnt der Sommer. In Deutschland beginnt der Winter.")
pl("In Sydney twenty-two degrees and some clouds. Perhaps a shower.", "In Sydney zweiundzwanzig Grad und ein paar Wolken. Vielleicht ein Schauer.")
pl("In Melbourne it is cloudy. Only seventeen degrees. Summer begins tomorrow, and in Melbourne it begins in a jumper.", "In Melbourne ist es bewölkt. Nur siebzehn Grad. Morgen beginnt der Sommer, und in Melbourne beginnt er im Pullover.")
pl("In Brisbane thirty-three degrees and sun. In the evening thunderstorms are possible. Time for an ice cream.", "In Brisbane dreiunddreißig Grad und Sonne. Am Abend sind Gewitter möglich. Zeit für ein Eis.")
pl("In Adelaide twenty-three degrees and some clouds.", "In Adelaide dreiundzwanzig Grad und ein paar Wolken.")
pl("In Hobart seventeen degrees, and the chance of rain is eighty per cent. Please take a jumper along.", "In Hobart siebzehn Grad, und die Chance auf Regen ist achtzig Prozent. Bitte einen Pullover mitnehmen.")
pl("For Perth and Darwin we have no new numbers today. The grass grows there anyway.", "Für Perth und Darwin haben wir heute keine neuen Zahlen. Das Gras wächst dort trotzdem.")

# ---------------- Australia ----------------
en("Australia. The Victorian count goes on: Coalition 58, Greens 7, Labor 3, 20 seats in doubt (ABC, 71.9% counted). Correction: Kalkallo went to the Liberals, not One Nation. Labor has no leader yet.")
spl("Australia.", "Australien.")
pl("Yesterday: the Coalition wins in Victoria, and clearly. Jess Wilson becomes premier. Today: the count goes on.", "Gestern: Die Koalition gewinnt in Victoria, und zwar deutlich. Jess Wilson wird Premierin. Heute: Die Zählung geht weiter.")
pl("Sunday evening, at a quarter to nine, the broadcaster ABC says: seventy-one point nine per cent is done.", "Am Sonntagabend, um Viertel vor neun, sagt der Sender ABC: Einundsiebzig Komma neun Prozent sind fertig.")
pl("There are eighty-eight seats. The Coalition has fifty-eight. The Greens have seven. Labor has three.", "Es gibt achtundachtzig Sitze. Die Koalition hat achtundfünfzig. Die Grünen haben sieben. Labor hat drei.")
pl("Twenty seats are still open. So perhaps even more for the Coalition.", "Zwanzig Sitze sind noch offen. Also vielleicht noch mehr für die Koalition.")
pl("Three seats for Labor. That is not a party in parliament. That is a sofa.", "Drei Sitze für Labor. Das ist keine Partei im Parlament. Das ist ein Sofa.")
pl("The head of the electoral commission says: the count is unusually complex. Ten to fifteen seats must be counted again.", "Der Chef von der Wahlkommission sagt: Die Zählung ist ungewöhnlich komplex. Zehn bis fünfzehn Sitze muss man noch einmal zählen.")
pl("And then perhaps again. And then? Then someone counts the counters.", "Und dann vielleicht noch einmal. Und dann? Dann zählt jemand die Zähler.")
pl("Now a correction. Yesterday our news was: One Nation probably wins Kalkallo. That is not correct.", "Jetzt eine Korrektur. Gestern war unsere Nachricht: One Nation gewinnt wohl Kalkallo. Das stimmt nicht.")
pl("Kalkallo goes to the Liberals, to Eddie Dadisho. The letters were correct. Only the party was wrong.", "Kalkallo geht an die Liberalen, an Eddie Dadisho. Die Buchstaben waren richtig. Nur die Partei war falsch.")
pl("So One Nation wins no seat in the lower house? Yes, perhaps: in Sunbury, Lara and Melton One Nation is ahead.", "Gewinnt One Nation also keinen Sitz im Unterhaus? Doch, vielleicht: In Sunbury, Lara und Melton liegt One Nation vorne.")
pl("And Labor? Labor has no leader yet. The party wants to meet in a few days.", "Und Labor? Labor hat noch keinen Chef. Die Partei will sich in ein paar Tagen treffen.")
pl("Ellen Sandell from the Greens says: perhaps the Greens even become the opposition.", "Ellen Sandell von den Grünen sagt: Vielleicht werden die Grünen sogar die Opposition.")
pl("Jess Wilson has plans. Parliament is to meet before Christmas: for new laws on bail and sentences.", "Jess Wilson hat Pläne. Das Parlament soll vor Weihnachten zusammenkommen: für neue Gesetze über Kaution und Strafen.")
pl("The debt is to fall by twenty billion dollars, in four years.", "Die Schulden sollen um zwanzig Milliarden Dollar sinken, in vier Jahren.")
pl("The treaty with the First Peoples is to go by March.", "Der Vertrag mit den Ureinwohnern soll bis März weg sein.")
pl("And Canberra? Jane Hume from the Liberals says: the people in Victoria say to me: Albo is next.", "Und Canberra? Jane Hume von den Liberalen sagt: Die Leute in Victoria sagen zu mir: Albo ist der Nächste.")
pl("At the racetrack they say: after the race is before the race. We will see.", "Auf der Rennbahn sagt man: Nach dem Rennen ist vor dem Rennen. Mal sehen.")
pl("And the money: the central bank decides on the eighth of December, at half past two. The interest rate is at four point eight five per cent.", "Und das Geld: Die Zentralbank entscheidet am achten Dezember, um halb drei. Der Zins liegt bei vier Komma acht fünf Prozent.")
pl("The Commonwealth Bank says: the interest rate probably stays the same.", "Die Commonwealth Bank sagt: Der Zins bleibt wohl gleich.")
pl("Once more: the Coalition has fifty-eight seats, and Labor has no leader.", "Noch einmal: Die Koalition hat achtundfünfzig Sitze, und Labor hat keinen Chef.")

# ---------------- Iran ----------------
en("Iran. OPEC+ sets no 2027 output quotas and will decide by 6 June 2027. Araghchi: 'our two-day plan is still on the table'. Iran claims a US drone hit a fishing boat (unverified). Brent closed Friday at $95.44.")
spl("The world. First, Iran.", "Die Welt. Zuerst der Iran.")
pl("Yesterday: Iran has demands, and Rubio says: the plan is ridiculous. Today: Iran says again: first our demands.", "Gestern: Der Iran hat Forderungen, und Rubio sagt: Der Plan ist lächerlich. Heute: Der Iran sagt wieder: zuerst unsere Forderungen.")
pl("Abbas Araghchi, the foreign minister, says: our two-day plan is still on the table.", "Abbas Araghtschi, der Außenminister, sagt: Unser Zwei-Tage-Plan liegt noch auf dem Tisch.")
pl("And: the Strait of Hormuz is then open again, but first one must meet our demands. On many of them is Donald Trump's signature.", "Und: Die Straße von Hormus ist dann wieder offen, aber zuerst muss man unsere Forderungen erfüllen. Auf vielen davon steht die Unterschrift von Donald Trump.")
pl("The army chief of Iran says: the strait stays closed. That is a sacred mission. For Iran that means: no ship may go through.", "Der Armeechef vom Iran sagt: Die Straße bleibt zu. Das ist eine heilige Mission. Für den Iran heißt das: Kein Schiff darf durch.")
pl("Iran's army says: at half past three at night an American drone hits a fishing boat. Three people are on board. The owner is missing.", "Die Armee vom Iran sagt: Um halb vier in der Nacht trifft eine amerikanische Drohne ein Fischerboot. Drei Menschen sind an Bord. Der Besitzer ist verschwunden.")
pl("Is that correct? That is not confirmed.", "Stimmt das? Das ist nicht bestätigt.")
pl("And the oil? Yesterday OPEC Plus had a meeting. The countries say: no targets for 2027 yet. We decide on the sixth of June 2027. Or earlier.", "Und das Öl? Gestern hatte die OPEC plus ein Treffen. Die Länder sagen: Noch keine Ziele für zweitausendsiebenundzwanzig. Wir entscheiden am sechsten Juni zweitausendsiebenundzwanzig. Oder früher.")
pl("Or later? No. Later is not in the text. We read it three times.", "Oder später? Nein. Später steht nicht im Text. Wir lesen ihn dreimal.")
pl("Seven countries say: shipping and insurance cost more than a third of the oil price. That is a lot.", "Sieben Länder sagen: Der Transport und die Versicherung kosten mehr als ein Drittel vom Ölpreis. Das ist viel.")
pl("With hay it is the same: the hay is cheap, the cart is expensive.", "Beim Heu ist das genauso: Das Heu ist billig, der Wagen ist teuer.")
pl("On Friday a barrel of Brent oil costs ninety-five dollars and forty-four cents. Today the markets open again.", "Am Freitag kostet ein Barrel Brent-Öl fünfundneunzig Dollar und vierundvierzig Cent. Heute öffnen die Märkte wieder.")
pl("Once more: Iran says: first our demands, then the strait. And OPEC Plus decides in June. Or earlier.", "Noch einmal: Der Iran sagt: zuerst unsere Forderungen, dann die Straße. Und die OPEC plus entscheidet im Juni. Oder früher.")

# ---------------- Ukraine ----------------
en("Ukraine. 140 drones overnight into Sunday, 101 downed; at least 3 dead, about 25 hurt. All-day power cuts today. Zelensky: 'ceasefire on the contact line'. Still no date for the prisoner swap.")
spl("Now Ukraine.", "Jetzt die Ukraine.")
pl("Yesterday: Kyrylo Budanov says: the exchange of prisoners comes perhaps at the end of November or at the beginning of December.", "Gestern: Kyrylo Budanow sagt: Der Austausch von Gefangenen kommt vielleicht Ende November oder Anfang Dezember.")
pl("Today is the last day in November. And? Unfortunately still no date.", "Heute ist der letzte Tag im November. Und? Leider immer noch kein Termin.")
pl("Ukraine hopes: more than one thousand five hundred people in one exchange.", "Die Ukraine hofft: mehr als eintausendfünfhundert Menschen in einem Austausch.")
pl("In the night to Sunday Russia sends one hundred and forty drones. The air force stops one hundred and one.", "In der Nacht auf Sonntag schickt Russland hundertvierzig Drohnen. Die Luftwaffe stoppt hunderteins.")
pl("At least three people die, about twenty-five are injured.", "Mindestens drei Menschen sterben, etwa fünfundzwanzig sind verletzt.")
pl("In Odesa a tall building burns, with fourteen floors. One person dies, five are injured.", "In Odessa brennt ein Hochhaus, mit vierzehn Stockwerken. Ein Mensch stirbt, fünf sind verletzt.")
pl("In Zaporizhzhia a mother dies. The rescuers fetch her daughter alive out of the rubble. The girl is fourteen years old.", "In Saporischschja stirbt eine Mutter. Die Retter holen ihre Tochter lebend aus den Trümmern. Das Mädchen ist vierzehn Jahre alt.")
pl("In Kharkiv at least fourteen people are injured, also a child of one year and a child of five years.", "In Charkiw sind mindestens vierzehn Menschen verletzt, auch ein Kind von einem Jahr und ein Kind von fünf Jahren.")
pl("Today there are power cuts in all of Ukraine, hour by hour. Many people have no light.", "Heute gibt es in der ganzen Ukraine Stromausfälle, Stunde für Stunde. Viele Leute haben kein Licht.")
pl("No power, no light, and no lift. Fourteen floors on foot: that is a long way.", "Kein Strom, kein Licht, und kein Aufzug. Vierzehn Stockwerke zu Fuß: Das ist ein langer Weg.")
pl("Oats need no power and no fridge. A good food for dark days.", "Hafer braucht keinen Strom und keinen Kühlschrank. Ein gutes Lebensmittel für dunkle Tage.")
pl("Volodymyr Zelensky says: we say: a ceasefire on the front line. That is a very big compromise.", "Wolodymyr Selenskyj sagt: Wir sagen: ein Waffenstillstand an der Frontlinie. Das ist ein sehr großer Kompromiss.")
pl("Once more: one hundred and forty drones, power cuts and no light, and unfortunately still no date for the exchange.", "Noch einmal: hundertvierzig Drohnen, Stromausfälle und kein Licht, und leider immer noch kein Termin für den Austausch.")

# ---------------- good news ----------------
en("Good news. 'Banana Man': a boy in a banana suit rides his bike around Linton, Indiana, and makes the town smile (CBS News, Good News Network).")
spl("And now, a good piece of news. From America.", "Und jetzt eine gute Nachricht. Aus Amerika.")
pl("Linton is a small town in Indiana. There lives a boy, a schoolboy.", "Linton ist eine kleine Stadt in Indiana. Dort wohnt ein Junge, ein Schüler.")
pl("His name and his age are a secret. In English he is called Banana Man. In German: the banana man.", "Sein Name und sein Alter sind ein Geheimnis. Auf Englisch heißt er Banana Man. Auf Deutsch: der Bananenmann.")
pl("His mother buys a banana costume in a second-hand shop. And now the boy rides through the town by bike, as a banana.", "Seine Mutter kauft ein Bananenkostüm in einem Secondhandladen. Und jetzt fährt der Junge mit dem Fahrrad durch die Stadt, als Banane.")
pl("May one do that? Yes, one may. In Linton one may be a banana.", "Darf man das? Ja, man darf. In Linton darf man eine Banane sein.")
pl("He shows: thumbs up! With his yellow hand. And he hands out cards: with a smiling banana and the letters B and M.", "Er zeigt: Daumen hoch! Mit seiner gelben Hand. Und er verteilt Karten: mit einer lachenden Banane und den Buchstaben B und M.")
pl("The people in Linton collect the cards. They honk, they wave, and they stop. They photograph the banana man.", "Die Leute in Linton sammeln die Karten. Sie hupen, sie winken, und sie bleiben stehen. Sie fotografieren den Bananenmann.")
pl("At Halloween some people are banana men too. And some people wear a Banana Man T-shirt.", "An Halloween sind manche Leute auch Bananenmänner. Und manche Leute tragen ein T-Shirt vom Bananenmann.")
pl("A girls' team runs a race for him.", "Ein Team von Mädchen läuft ein Rennen für ihn.")
pl("A hero on a bicycle, not on a horse. Well. Nobody is perfect.", "Ein Held auf einem Fahrrad, nicht auf einem Pferd. Na ja. Niemand ist perfekt.")
pl("The banana man says in English: many people smile, and I like to make people smile.", "Der Bananenmann sagt auf Englisch: Viele Leute lächeln, und ich bringe Leute gern zum Lächeln.")
pl("He says: as a child his dream was a superhero. But a banana? That was not the plan.", "Er sagt: Als Kind war sein Traum ein Superheld. Aber eine Banane? Das war nicht der Plan.")
pl("Is a banana no superhero? Yes, it is! He says: I am proud.", "Ist eine Banane kein Superheld? Doch! Er sagt: Ich bin stolz.")
pl("A banana is food. But this banana is not food. Please do not eat.", "Eine Banane ist ein Lebensmittel. Aber diese Banane ist kein Lebensmittel. Bitte nicht essen.")
pl("Once more: a boy in a banana costume rides through Linton, and the people smile and take photos.", "Noch einmal: Ein Junge im Bananenkostüm fährt durch Linton, und die Leute lächeln und fotografieren.")

# ---------------- grammar of the day: er / sie / es + -t ----------------
spl("The grammar of the day.", "Die Grammatik des Tages.")
en("Pattern of the day: he, she, it. The verb ends in -t: er zeigt, sie schickt. Two key verbs are irregular: er ist, sie hat. And some change the vowel: er fährt, sie läuft.")
pl("The boy rides through the town.", "Der Junge fährt durch die Stadt.")
pl("He shows: thumbs up!", "Er zeigt: Daumen hoch!")
pl("He is proud.", "Er ist stolz.")
pl("Jess Wilson has plans.", "Jess Wilson hat Pläne.")
pl("Labor has no leader yet.", "Labor hat noch keinen Chef.")
pl("Russia sends one hundred and forty drones.", "Russland schickt hundertvierzig Drohnen.")

# ---------------- recap ----------------
spl("In short.", "Kurz gesagt.")
pl("In Victoria the count goes on. The Coalition has fifty-eight seats, Labor has three.", "In Victoria geht die Zählung weiter. Die Koalition hat achtundfünfzig Sitze, Labor hat drei.")
pl("A correction: Kalkallo goes to the Liberals, not to One Nation.", "Eine Korrektur: Kalkallo geht an die Liberalen, nicht an One Nation.")
pl("Labor has no leader. Jane Hume says: the people say: Albo is next.", "Labor hat keinen Chef. Jane Hume sagt: Die Leute sagen: Albo ist der Nächste.")
pl("Iran says: first our demands, then the strait. OPEC Plus decides in June.", "Der Iran sagt: zuerst unsere Forderungen, dann die Straße. Die OPEC plus entscheidet im Juni.")
pl("In Ukraine Russia sends one hundred and forty drones. Today many people have no light.", "In der Ukraine schickt Russland hundertvierzig Drohnen. Heute haben viele Leute kein Licht.")
pl("Today is the last day in November, and unfortunately still no date for the exchange.", "Heute ist der letzte Tag im November, und leider immer noch kein Termin für den Austausch.")
pl("In Linton a boy rides by bike as a banana, and the people photograph him.", "In Linton fährt ein Junge als Banane mit dem Fahrrad, und die Leute fotografieren ihn.")

spl("The words of the day.", "Die Wörter des Tages.")
pl("may, to be allowed to", "dürfen")
pl("In Linton one may be a banana.", "In Linton darf man eine Banane sein.")
pl("should, to be supposed to", "sollen")
pl("The debt is to fall by twenty billion dollars.", "Die Schulden sollen um zwanzig Milliarden Dollar sinken.")
pl("to begin", "beginnen")
pl("Tomorrow summer begins.", "Morgen beginnt der Sommer.")
pl("the jumper", "der Pullover")
pl("In Melbourne summer begins in a jumper.", "In Melbourne beginnt der Sommer im Pullover.")
pl("the ice cream", "das Eis")
pl("In Brisbane: time for an ice cream.", "In Brisbane: Zeit für ein Eis.")
pl("the light", "das Licht")
pl("Many people have no light.", "Viele Leute haben kein Licht.")
pl("the lift", "der Aufzug")
pl("No power, no light, and no lift.", "Kein Strom, kein Licht, und kein Aufzug.")
pl("the T-shirt", "das T-Shirt")
pl("Some people wear a Banana Man T-shirt.", "Manche Leute tragen ein T-Shirt vom Bananenmann.")
pl("English, the language", "Englisch")
pl("In English he is called Banana Man.", "Auf Englisch heißt er Banana Man.")
pl("Germany", "Deutschland")
pl("In Germany winter begins.", "In Deutschland beginnt der Winter.")
pl("yes it is, after a 'no'", "doch")
pl("Is a banana no superhero? Yes, it is!", "Ist eine Banane kein Superheld? Doch!")

# ---------------- close ----------------
pl("That was the news, straight from the horse's mouth. Goodbye, listeners. See you tomorrow.", "Das waren die Nachrichten, direkt vom Pferd. Auf Wiederhören, liebe Hörer. Bis morgen.")
p1pl("Now everything again, in German only.", "Jetzt alles noch einmal, nur auf Deutsch.")

JOB = "jobs/0100-news-2026-11-30.json"
job = {
 "type": "news", "lang": "de", "voice_de": "de_DE-thorsten-medium", "speed_de": 1.0,
 "date": "2026-11-30", "music": "v5",
 "title": "Ex Ōre Equī · Deutsch · Montag (Mon 30 Nov 2026)",
 "summary": ("Canberra: 8–24°, sunny, 5% rain, NW wind 15–20 km/h turning easterly in the evening, UV 11 (extreme). Tuesday 10–26°, cloud clearing. "
             "Sydney 22 (partly cloudy, 50% showers), Melbourne 17 (cloudy, a shower possible), Brisbane 33 (sunny, storms possible in the evening), Adelaide 23 (partly cloudy), Hobart 17 (showers likely, 80%). Perth and Darwin: no fresh forecast found. "
             "Australia: Victorian count, ABC 8:45 pm Sun 29 Nov, 71.9% counted: Coalition 58, Greens 7, Labor 3, One Nation 0, 20 in doubt (88 seats). "
             "CORRECTION to 29 Nov: Kalkallo is a Liberal gain (Eddie Dadisho), not One Nation; One Nation ahead in Sunbury, Lara and Melton. "
             "Commissioner Sven Bluemmel: count 'unusually complex', 10–15 recounts. Labor has no leader; party room expected in a few days. "
             "Greens' Ellen Sandell: 'Potentially we could end up even being the opposition'. Wilson: parliament recalled before Christmas for bail and sentencing laws; Treaty repeal by March; debt cut $20b over four years. "
             "Jane Hume: voters told her 'Albo is next'; James Paterson: 'The prime minister is deeply unpopular, especially here in Victoria.' "
             "RBA decides 2:30 pm Tue 8 Dec, cash rate 4.85%, CommBank expects a hold; GDP 11:30 am Wed 2 Dec. "
             "Iran: Araghchi: 'our two-day plan is still on the table', Hormuz could reopen 'provided that our demands are met', 'Mr Trump's signature is on many of them'; "
             "army chief Hatami: closure a 'sacred and resolute mission', CENTCOM rejects the closure claim; Iran's army says a US drone hit a fishing boat off Sirik ~3:30 am 29 Nov, 3 aboard, owner missing (unverified, no CENTCOM response); "
             "Houthis threaten Jeddah and Saudi Red Sea ports (Reuters); OPEC+ sets no 2027 quotas, decides 'on 6 June 2027, or earlier'; seven members: shipping and insurance costs 'more than one third of the commodity value'; Brent settled Fri 27 Nov at $95.44. "
             "Ukraine: night to 29 Nov 140 drones, 101 downed (air force); at least 3 killed, ~25 injured; Odesa 1 killed, 5 injured, fire in a 14-storey block; Zaporizhzhia: a mother killed, her daughter (14) pulled alive from the rubble; "
             "Kharkiv: at least 14 injured incl. a 1-year-old and a 5-year-old; Zelensky: in a week 1,960+ drones, 1,600 glide bombs, 8 missiles; Ukrenergo: hourly outages for all consumers on 30 Nov; "
             "Zelensky (Al Jazeera): 'We say ceasefire on the contact line', a 'very big compromise'; POW swap: no date, Usov hopes for 'more than 1,500 people'. "
             "Good news: 'Banana Man', a middle-school boy in Linton, Indiana, rides his bike in a banana suit his mum bought at Goodwill; thumbs-up, homemade 'BM' cards, honks, photos, Halloween costumes, a girls' cross-country team ran in his honour, T-shirts; "
             "'I like making people smile'; 'I didn't expect to be a banana'; 'I feel proud.' "
             "Grammar of the day: er / sie / es + -t (ist, hat). Every line in English, then German; then all the German again. "
             "Sources: Bureau of Meteorology; ABC; AAP; Michael West Media; InDaily; CommBank; Bush Letter; Gulf News; Mugglehead; FinanceFeeds; DroneXL; Tribune India; ABC News (US); Dawn; ThePrint (Reuters); "
             "h.ua; Al Jazeera; Kyiv Independent; Yahoo News; UNN; NikVesti; Good News Network; CBS News."),
 "lines": L,
}

# target words (cards first answered 28–29 Nov, yesterday's 24 left out; Ferien, Fernseher, the household nouns, family words,
# anmelden, Öffnungszeiten, besichtigen skipped: no natural place in today's news / care rule)
TARGETS = {
 "dürfen": r"\b(dürf\w*|darf\w*|durft\w*)\b", "sollen": r"\b(soll\w*)\b", "vielleicht": r"\bvielleicht\b",
 "beginnen": r"\b(beginn\w*|begann\w*)\b", "die Leute": r"\bLeute\b", "das Licht": r"\bLicht\b",
 "der Aufzug": r"\bAufzug\b", "das T-Shirt": r"\bT-Shirt\b", "fotografieren": r"\bfotografier\w*",
 "Englisch": r"\bEnglisch\b", "der Pullover": r"\bPullover\b", "das Eis": r"\bEis\b",
 "das Lebensmittel": r"\bLebensmittel\b", "Deutschland": r"\bDeutschland\b", "doch": r"\bDoch\b",
}

if __name__ == "__main__":
    json.dump(job, open(JOB, "w"), ensure_ascii=False, indent=1)
    de = [r[-1] for k, *r in L if k != 'en']
    w = sum(len(t.split()) for t in de)
    ew = sum(len(r[0].split()) for k, *r in L)
    bad = [t for t in de if re.search(r'\d', t)]
    print(len(L), 'lines ·', len(de), 'German lines ·', w, 'German words ·', ew, 'English words · digits:', bad)
    print('est. minutes ≈', round((2 * w + ew) * 0.0062, 1))
    txt = "\n".join(de)
    low = []
    for k, rx in TARGETS.items():
        n = len(re.findall(rx, txt, re.I))
        print(f"  {k}: {n}", end=';')
        if n < 3: low.append(k)
    print("\nTARGETS UNDER 3:", low)
