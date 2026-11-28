# Ex Ōre Equī · Deutsch · Sonntag 29 November 2026. Free voices (Jenny + Thorsten). English → German on every line, then all the German again.
# Level: week 1 = A1 (main clauses, present tense; past only war/hatte). Grammar of the day (Sunday): clock times.
# Sources (read 29 Nov 2026, early morning, Canberra): Bureau of Meteorology place pages (Mount Stromlo/MS25 detailed, Braddon, Carlton NSW,
# West Melbourne, Norman Park, Yokine, Netley, Sandy Bay, Berrimah) + BOM national summary · ABC live blog 28 Nov, AAP via InDaily 28 Nov,
# The Conversation via Yahoo, Yahoo (Victorian election) · Reuters via AsiaOne, IBTimes AU, FinanceFeeds 28 Nov (oil, OPEC+) · Xinhua 28 Nov,
# straits.live 28 Nov, Iran International 28 Nov, Breitbart 27 Nov, Newsmax/Yahoo (Axios, WSJ) 27 Nov, bdnews24/Al Jazeera 28 Nov (Iran) ·
# Interfax-Ukraine, Ukrinform, AP via ABC News, Kyiv Independent, LB.ua, Reuters via Mix929, Kyiv Post 25 + 28 Nov (Ukraine) ·
# Parade / Yahoo Life 28 Nov, B104.7 25 Nov (Murphy the dog, Wamego, Kansas).
import json, re
L = []
def en(t): L.append(['en', t])
def p1(t): L.append(['p1', t])
def pl(e, t): L.append(['pl', e, t])
def spl(e, t): L.append(['spl', e, t])
def p1pl(e, t): L.append(['p1pl', e, t])

# ---------------- opening ----------------
spl("Hello, listeners. This is the news, straight from the horse's mouth.", "Hallo, liebe Hörer. Hier sind die Nachrichten, direkt vom Pferd.")
pl("Today is Sunday, the twenty-ninth of November, 2026.", "Heute ist Sonntag, der neunundzwanzigste November zweitausendsechsundzwanzig.")
pl("First the weather. After that Australia: Victoria has a new government.", "Zuerst das Wetter. Danach Australien: Victoria hat eine neue Regierung.")
pl("Then the world: Iran and Ukraine.", "Dann die Welt: der Iran und die Ukraine.")
pl("Then a good piece of news, about a dog. Afterwards the grammar of the day and the words of the day.", "Dann eine gute Nachricht, über einen Hund. Nachher die Grammatik des Tages und die Wörter des Tages.")

# ---------------- weather ----------------
en("The weather. Canberra today: 14 to 23, partly cloudy, a shower possible in the morning, storms possible 8 to 11 am. Monday: 9 to 25, mostly sunny.")
spl("The weather.", "Das Wetter.")
pl("Today in Canberra it is partly cloudy. The wind comes from the west.", "Heute ist es in Canberra teilweise bewölkt. Der Wind kommt aus dem Westen.")
pl("In the morning fourteen degrees, in the afternoon twenty-three degrees.", "Am Morgen vierzehn Grad, am Nachmittag dreiundzwanzig Grad.")
pl("Perhaps it rains in the morning. From eight to eleven o'clock thunderstorms are possible. From two o'clock it is quiet again.", "Am Morgen regnet es vielleicht. Von acht bis elf Uhr sind Gewitter möglich. Ab zwei Uhr ist es wieder ruhig.")
pl("So take an umbrella along this morning.", "Also heute Morgen einen Schirm mitnehmen.")
pl("Tomorrow, Monday, it becomes warm: nine to twenty-five degrees, mostly sunny. It does not rain.", "Morgen, am Montag, wird es warm: neun bis fünfundzwanzig Grad, meistens sonnig. Es regnet nicht.")
pl("Sun after rain: then the grass grows. A good day for good grass.", "Sonne nach Regen: Dann wächst das Gras. Ein guter Tag für gutes Gras.")
pl("In Sydney twenty-six degrees and showers. From eight o'clock to two o'clock thunderstorms are possible.", "In Sydney sechsundzwanzig Grad und Schauer. Von acht bis zwei Uhr sind Gewitter möglich.")
pl("In Melbourne it is cloudy and it rains. Nineteen degrees. The laundry stays inside today.", "In Melbourne ist es bewölkt, und es regnet. Neunzehn Grad. Die Wäsche bleibt heute drinnen.")
pl("In Brisbane rain and thunderstorms, twenty-eight degrees.", "In Brisbane Regen und Gewitter, achtundzwanzig Grad.")
pl("In Perth thirty-eight degrees and only sun. In Perth the laundry is dry in five minutes.", "In Perth achtunddreißig Grad und nur Sonne. In Perth ist die Wäsche in fünf Minuten trocken.")
pl("In Adelaide twenty-one degrees and perhaps a shower or two.", "In Adelaide einundzwanzig Grad und vielleicht ein oder zwei Schauer.")
pl("In Hobart nineteen degrees, and more and more rain. Please take a beanie along.", "In Hobart neunzehn Grad, und immer mehr Regen. Bitte eine Mütze mitnehmen.")
pl("Yesterday Hobart was a dishwasher. Today Hobart is a washing machine. That is progress.", "Gestern war Hobart eine Spülmaschine. Heute ist Hobart eine Waschmaschine. Das ist Fortschritt.")
pl("In Darwin thirty-four degrees, and from twelve o'clock showers and thunderstorms.", "In Darwin vierunddreißig Grad, und ab zwölf Uhr Schauer und Gewitter.")

# ---------------- Australia ----------------
en("Australia. A Coalition landslide in Victoria. Jess Wilson will be premier. Ben Carroll loses his own seat. Counting goes on; seat numbers are projections.")
spl("Australia.", "Australien.")
pl("Yesterday: Victoria votes, and the traffic light for Labor was red. Today: the result.", "Gestern: Victoria wählt, und die Ampel für Labor war rot. Heute: das Ergebnis.")
pl("The thing is clear: the Coalition wins, and clearly. After twelve years Labor is out.", "Die Sache ist klar: Die Koalition gewinnt, und zwar deutlich. Nach zwölf Jahren ist Labor weg.")
pl("So yesterday's poll is correct.", "Die Umfrage von gestern stimmt also.")
pl("Jess Wilson, the leader of the Liberals, becomes the new premier. She is thirty-six years old.", "Jess Wilson, die Chefin von den Liberalen, wird die neue Premierin. Sie ist sechsunddreißig Jahre alt.")
pl("For the first time a woman wins an election in Victoria and becomes premier.", "Zum ersten Mal gewinnt eine Frau eine Wahl in Victoria und wird Premierin.")
pl("The broadcaster ABC says: the Coalition gets about forty-eight seats, perhaps even more than fifty.", "Der Sender ABC sagt: Die Koalition bekommt etwa achtundvierzig Sitze, vielleicht sogar mehr als fünfzig.")
pl("The Greens get perhaps eight seats. And Labor? Perhaps only five. That hurts.", "Die Grünen bekommen vielleicht acht Sitze. Und Labor? Vielleicht nur fünf. Das tut weh.")
pl("But the counting is not finished. At one minute to eleven at night only thirty-five per cent is done. We wait.", "Aber das Zählen ist nicht fertig. Um eine Minute vor elf in der Nacht sind erst fünfunddreißig Prozent fertig. Wir warten.")
pl("No photo finish here. The Coalition is already in the stable, and Labor is still looking for the racetrack.", "Hier gibt es kein Fotofinish. Die Koalition ist schon im Stall, und Labor sucht noch die Rennbahn.")
pl("Ben Carroll was premier for only a hundred and twenty-three days. And now he even loses his own seat, Niddrie.", "Ben Carroll war nur hundertdreiundzwanzig Tage Premier. Und jetzt verliert er sogar seinen eigenen Sitz, Niddrie.")
pl("Samantha Byrne, a Liberal, gets the seat. A premier loses his seat: the last time that happened was 1945.", "Samantha Byrne, eine Liberale, bekommt den Sitz. Ein Premier verliert seinen Sitz: Das letzte Mal war das neunzehnhundertfünfundvierzig.")
pl("At half past eight in the evening Carroll calls Jess Wilson. At eight forty-two he speaks. So almost a quarter to nine.", "Um halb neun am Abend ruft Carroll Jess Wilson an. Um acht Uhr zweiundvierzig spricht er. Also fast Viertel vor neun.")
pl("Carroll says: democracy is beautiful and brutal. Victorians want change.", "Carroll sagt: Die Demokratie ist schön und brutal. Die Menschen in Victoria wollen einen Wechsel.")
pl("Jess Wilson says: tonight Victoria is open for business again.", "Jess Wilson sagt: Heute Abend ist Victoria wieder offen für Geschäfte.")
pl("One Nation probably wins its first seat in the lower house: Kalkallo. Kalkallo? Please spell it: K, A, L, K, A, L, L, O. Thank you. For the archive.", "One Nation gewinnt wohl ihren ersten Sitz im Unterhaus: Kalkallo. Kalkallo? Bitte buchstabieren: K, A, L, K, A, L, L, O. Danke. Für das Archiv.")
pl("In Canberra Angus Taylor says: the Liberal Party is back in town.", "In Canberra sagt Angus Taylor: Die Liberale Partei ist wieder in der Stadt.")
pl("Richard Marles from Labor says: a bad night for Labor. Is Labor in Canberra afraid now? We will see.", "Richard Marles von Labor sagt: eine schlechte Nacht für Labor. Hat Labor in Canberra jetzt Angst? Mal sehen.")
pl("Once more: Jess Wilson becomes premier, and for Labor that hurts.", "Noch einmal: Jess Wilson wird Premierin, und für Labor tut das weh.")

# ---------------- Iran ----------------
en("Iran. Rubio calls Iran's seven-point plan 'outrageous and ridiculous'. The IRGC claims two more tankers hit mines (unverified). Brent closed Friday at $95.44. OPEC+ meets today.")
spl("The world. First, Iran.", "Die Welt. Zuerst der Iran.")
pl("Yesterday: Italy says: the drone comes from Iran. Now Antonio Tajani says more.", "Gestern: Italien sagt: Die Drohne kommt aus dem Iran. Jetzt sagt Antonio Tajani mehr.")
pl("He says: the investigators in Kuwait say: the drone is from Iran. But the friends of Iran also have drones from Iran.", "Er sagt: Die Ermittler in Kuwait sagen: Die Drohne ist aus dem Iran. Aber die Freunde vom Iran haben auch Drohnen aus dem Iran.")
pl("Iran says again: it was not us. And it offers a commission with Italy and Kuwait.", "Der Iran sagt wieder: Wir waren es nicht. Und er bietet eine Kommission mit Italien und Kuwait an.")
pl("Iran has seven conditions for a deal. Abbas Araghchi, the foreign minister, says: we have demands.", "Der Iran hat sieben Bedingungen für einen Deal. Abbas Araghtschi, der Außenminister, sagt: Wir haben Forderungen.")
pl("First one must meet these demands. Then the Strait of Hormuz is open again.", "Zuerst muss man diese Forderungen erfüllen. Dann ist die Straße von Hormus wieder offen.")
pl("Marco Rubio, the foreign minister of the USA, says: the plan with seven points is outrageous and ridiculous.", "Marco Rubio, der Außenminister von den USA, sagt: Der Plan mit sieben Punkten ist unverschämt und lächerlich.")
pl("Seven conditions. In the stable there is only one condition: oats, and at once. Never later.", "Sieben Bedingungen. Im Stall gibt es nur eine Bedingung: Hafer, und zwar sofort. Nie später.")
pl("Donald Trump says: Iran wants to make a deal. But it does not want a deal acceptable to me.", "Donald Trump sagt: Der Iran will einen Deal machen. Aber er will keinen akzeptablen Deal für mich.")
pl("Qatar offers help. So people are talking. But nobody signs yet.", "Katar bietet Hilfe an. Man redet also. Aber noch unterschreibt niemand.")
pl("The Revolutionary Guard says: again two tankers run onto mines. They explode and burn. Is that correct? That is not confirmed.", "Die Revolutionsgarde sagt: Wieder laufen zwei Tanker auf Minen. Sie explodieren und brennen. Stimmt das? Das ist nicht bestätigt.")
pl("On Friday evening a barrel of Brent oil costs ninety-five dollars and forty-four cents. The price falls by a dollar and thirteen cents.", "Am Freitagabend kostet ein Barrel Brent-Öl fünfundneunzig Dollar und vierundvierzig Cent. Der Preis fällt um einen Dollar und dreizehn Cent.")
pl("Today OPEC Plus meets. Three sources say to Reuters: the targets for oil stay the same, from January to March 2027.", "Heute trifft sich die OPEC plus. Drei Quellen sagen zu Reuters: Die Ziele für das Öl bleiben gleich, von Januar bis März zweitausendsiebenundzwanzig.")
pl("But that is not official yet. The oil countries earn a lot of money. Money like hay.", "Aber das ist noch nicht offiziell. Die Ölländer verdienen viel Geld. Geld wie Heu.")
pl("Once more: Rubio says: the plan is ridiculous. And Iran says: first our demands, then the strait.", "Noch einmal: Rubio sagt: Der Plan ist lächerlich. Und der Iran sagt: Zuerst unsere Forderungen, dann die Straße.")

# ---------------- Ukraine ----------------
en("Ukraine. 162 drones overnight, 141 downed. Seven killed in a strike on a business in Nizhyn. Still no date for the prisoner swap.")
spl("Now Ukraine.", "Jetzt die Ukraine.")
pl("Yesterday: still no date for the exchange of prisoners. Today: unfortunately still no date.", "Gestern: noch kein Termin für den Austausch von Gefangenen. Heute: leider immer noch kein Termin.")
pl("Kyrylo Budanov, the head of the president's office, says: perhaps at the end of November, at the beginning of December.", "Kyrylo Budanow, der Chef vom Präsidentenbüro, sagt: vielleicht Ende November, Anfang Dezember.")
pl("Today is already the twenty-ninth of November. Tomorrow is the last day in November. We wait. We will see.", "Heute ist schon der neunundzwanzigste November. Morgen ist der letzte Tag im November. Wir warten. Mal sehen.")
pl("From six o'clock on Friday evening Russia sends one hundred and sixty-two drones. No missiles.", "Ab achtzehn Uhr am Freitag schickt Russland hundertzweiundsechzig Drohnen. Keine Raketen.")
pl("By eight o'clock in the morning the air force stops one hundred and forty-one.", "Bis acht Uhr am Morgen stoppt die Luftwaffe hunderteinundvierzig.")
pl("In Nizhyn, in the Chernihiv region, an attack hits a company. Seven people die, seven are injured.", "In Nischyn, in der Region Tschernihiw, trifft ein Angriff eine Firma. Sieben Menschen sterben, sieben sind verletzt.")
pl("The rescuers fetch one person alive out of the rubble.", "Die Retter holen einen Menschen lebend aus den Trümmern.")
pl("In Kharkiv three girls are injured. In Kremenchuk the attacks hit two schools.", "In Charkiw sind drei Mädchen verletzt. In Krementschuk treffen die Angriffe zwei Schulen.")
pl("In the region of Kyiv the power goes out. Ukraine sells no more electricity to other countries.", "In der Region Kiew fällt der Strom aus. Die Ukraine verkauft keinen Strom mehr an andere Länder.")
pl("Russia says: in the night we stop one thousand two hundred and forty-six drones from Ukraine. Is that correct? We will see.", "Russland sagt: In der Nacht stoppen wir eintausendzweihundertsechsundvierzig Drohnen aus der Ukraine. Stimmt das? Mal sehen.")
pl("In the past the army had horses and horseshoes. Today it has drones.", "Früher hatte die Armee Pferde und Hufeisen. Heute hat sie Drohnen.")
pl("And a drone flies without a horseshoe. A pity for the blacksmith.", "Und eine Drohne fliegt ohne Hufeisen. Schade für den Schmied.")
pl("Once more: one hundred and sixty-two drones, seven dead in Nizhyn, and unfortunately still no date for the exchange.", "Noch einmal: hundertzweiundsechzig Drohnen, sieben Tote in Nischyn, und leider immer noch kein Termin für den Austausch.")

# ---------------- good news ----------------
en("Good news. Murphy the golden retriever comes home after 146 days (Wamego, Kansas; Parade, B104.7).")
spl("And now, a good piece of news. From America.", "Und jetzt eine gute Nachricht. Aus Amerika.")
pl("Murphy is a dog, a golden retriever. He lives in Wamego, a small town in Kansas.", "Murphy ist ein Hund, ein Golden Retriever. Er wohnt in Wamego, einer kleinen Stadt in Kansas.")
pl("His people are called Lori and Marty Martin. In June the two were on a trip.", "Seine Menschen heißen Lori und Marty Martin. Im Juni waren die beiden auf einer Reise.")
pl("And Murphy? Murphy runs away. In the first two days people see him a few times. After that nobody sees him, for months.", "Und Murphy? Murphy läuft weg. In den ersten zwei Tagen sehen ihn Leute ein paar Mal. Danach sieht ihn niemand mehr, monatelang.")
pl("Many people from Wamego and Manhattan, also in Kansas, offer help. They look for Murphy.", "Viele Menschen aus Wamego und Manhattan, auch in Kansas, bieten Hilfe an. Sie suchen Murphy.")
pl("The family looks for Murphy, and Murphy looks for the family. Nobody gives up. Never.", "Die Familie sucht Murphy, und Murphy sucht die Familie. Keiner gibt auf. Nie.")
pl("In October someone sees him again: at a storage facility, further south.", "Im Oktober sieht ihn jemand wieder: bei einem Lager, weiter im Süden.")
pl("Lori calls: Murphy! The dog stops. He looks at her. Then he lies down and does 'sit', like a good dog.", "Lori ruft: Murphy! Der Hund bleibt stehen. Er sieht sie an. Dann legt er sich hin und macht Sitz, wie ein guter Hund.")
pl("Murphy simply closes his eyes. Marty says: he was so relieved.", "Murphy macht einfach die Augen zu. Marty sagt: Er war so erleichtert.")
pl("Lori says: and now he is here. Murphy comes along home.", "Lori sagt: Und jetzt ist er hier. Murphy kommt mit nach Hause.")
pl("A hundred and forty-six days without his family. Before that Murphy weighed about forty-five kilos. Now almost half is missing.", "Hundertsechsundvierzig Tage ohne seine Familie. Vorher war Murphy etwa fünfundvierzig Kilo schwer. Jetzt fehlt fast die Hälfte.")
pl("Now he hopefully gets a lot of food. He deserves it. Perhaps oats? No. Dogs do not like oats. A pity.", "Jetzt bekommt er hoffentlich viel Futter. Das verdient er. Vielleicht Hafer? Nein. Hunde mögen keinen Hafer. Schade.")
pl("The vet says: nothing serious. Before that Murphy was shy. Now he is less afraid.", "Der Tierarzt sagt: nichts Schlimmes. Vorher war Murphy scheu. Jetzt hat er weniger Angst.")
pl("So Murphy was home in time for Thanksgiving. He lives, after all!", "Murphy war also rechtzeitig zu Thanksgiving zu Hause. Er lebt doch!")
pl("Once more: after a hundred and forty-six days Murphy the dog comes home.", "Noch einmal: Nach hundertsechsundvierzig Tagen kommt der Hund Murphy nach Hause.")

# ---------------- grammar of the day: clock times ----------------
spl("The grammar of the day.", "Die Grammatik des Tages.")
en("Pattern of the day: clock times. 'um' means 'at'. 'halb neun' is half TO nine, so 8:30. 'Viertel nach' is quarter past, 'Viertel vor' is quarter to. For exact times: 'acht Uhr zweiundvierzig'.")
pl("At half past eight Carroll calls Jess Wilson.", "Um halb neun ruft Carroll Jess Wilson an.")
pl("At eight forty-two he speaks. So almost a quarter to nine.", "Um acht Uhr zweiundvierzig spricht er. Also fast Viertel vor neun.")
pl("At one minute to eleven only thirty-five per cent is done.", "Um eine Minute vor elf sind erst fünfunddreißig Prozent fertig.")
pl("From eight to eleven o'clock thunderstorms are possible in Canberra.", "Von acht bis elf Uhr sind in Canberra Gewitter möglich.")
pl("From two o'clock it is quiet again.", "Ab zwei Uhr ist es wieder ruhig.")
pl("In Darwin thunderstorms come from twelve o'clock.", "In Darwin kommen ab zwölf Uhr Gewitter.")
pl("And at a quarter past six? Breakfast. With oats, of course.", "Und um Viertel nach sechs? Frühstück. Mit Hafer, natürlich.")

# ---------------- recap ----------------
spl("In short.", "Kurz gesagt.")
pl("The Coalition wins in Victoria. Jess Wilson becomes premier.", "Die Koalition gewinnt in Victoria. Jess Wilson wird Premierin.")
pl("Ben Carroll loses his own seat. The last time was 1945. For Labor that hurts.", "Ben Carroll verliert seinen eigenen Sitz. Das letzte Mal war neunzehnhundertfünfundvierzig. Für Labor tut das weh.")
pl("Rubio says: the plan of Iran with seven points is ridiculous. Nobody signs yet.", "Rubio sagt: Der Plan vom Iran mit sieben Punkten ist lächerlich. Noch unterschreibt niemand.")
pl("Oil costs ninety-five dollars. Today OPEC Plus meets.", "Öl kostet fünfundneunzig Dollar. Heute trifft sich die OPEC plus.")
pl("In Ukraine seven people die in Nizhyn. Ukraine waits: unfortunately still no date for the exchange.", "In der Ukraine sterben in Nischyn sieben Menschen. Die Ukraine wartet: leider immer noch kein Termin für den Austausch.")
pl("A hundred and forty-six days without the family: now Murphy the dog comes along home. The family never gives up.", "Hundertsechsundvierzig Tage ohne die Familie: Jetzt kommt der Hund Murphy mit nach Hause. Die Familie gibt nie auf.")
pl("Before that Murphy was shy. Now he is less afraid.", "Vorher war Murphy scheu. Jetzt hat er weniger Angst.")

spl("The words of the day.", "Die Wörter des Tages.")
pl("to hurt", "wehtun")
pl("For Labor that hurts.", "Für Labor tut das weh.")
pl("to offer", "anbieten")
pl("Iran offers a commission.", "Der Iran bietet eine Kommission an.")
pl("to sign", "unterschreiben")
pl("So people are talking. But nobody signs yet.", "Man redet also. Aber noch unterschreibt niemand.")
pl("to earn", "verdienen")
pl("The oil countries earn a lot of money.", "Die Ölländer verdienen viel Geld.")
pl("to spell", "buchstabieren")
pl("Kalkallo? Please spell it.", "Kalkallo? Bitte buchstabieren.")
pl("the beanie", "die Mütze")
pl("In Hobart: please take a beanie along.", "In Hobart: Bitte eine Mütze mitnehmen.")
pl("the washing machine", "die Waschmaschine")
pl("Today Hobart is a washing machine.", "Heute ist Hobart eine Waschmaschine.")
pl("the laundry", "die Wäsche")
pl("In Perth the laundry is dry in five minutes.", "In Perth ist die Wäsche in fünf Minuten trocken.")
pl("the fear", "die Angst")
pl("Now Murphy is less afraid.", "Jetzt hat Murphy weniger Angst.")
pl("What a pity!", "Schade!")
pl("Dogs do not like oats. A pity.", "Hunde mögen keinen Hafer. Schade.")

# ---------------- close ----------------
pl("That was the news, straight from the horse's mouth. Goodbye, listeners. See you tomorrow.", "Das waren die Nachrichten, direkt vom Pferd. Auf Wiederhören, liebe Hörer. Bis morgen.")
p1pl("Now everything again, in German only.", "Jetzt alles noch einmal, nur auf Deutsch.")

JOB = "jobs/0099-news-2026-11-29.json"
job = {
 "type": "news", "lang": "de", "voice_de": "de_DE-thorsten-medium", "speed_de": 1.0,
 "date": "2026-11-29", "music": "v5",
 "title": "Ex Ōre Equī · Deutsch · Sonntag (Sun 29 Nov 2026)",
 "summary": ("Canberra: 14–23°, partly cloudy, a shower possible in the morning, storms possible ~8–11 am, none from 2 pm, WNW wind up to 26 km/h. Monday 9–25°, mostly sunny, no rain. "
             "Sydney 26 (showers, storms possible 8 am–2 pm), Melbourne 19 (cloudy, showers), Brisbane 28 (rain, storms), Perth 38 (sunny), Adelaide 21 (a shower or two), Hobart 19 (showers increasing), Darwin 34 (showers and storms from midday). "
             "Australia: Coalition landslide in Victoria, 12 years of Labor end; Jess Wilson (36, Kew) becomes premier, the first woman to win a Victorian election as leader; "
             "88 seats, 45 for a majority; ABC projection: Coalition ~47–48, 'more than 50' expected, Greens 7–8, Labor ~5; ~35% counted at 10:59 pm; "
             "One Nation's first lower-house seat, Kalkallo (Troy Steans beats Ros Spence); Ben Carroll (123 days as premier) loses Niddrie to Liberal Samantha Byrne, "
             "the first premier to lose his seat since 1945; Carroll phoned Wilson ~8:30 pm and spoke ~8:42 pm: 'Democracy is both beautiful and brutal', 'They want change'; "
             "Wilson: 'Victoria is back open for business'; Taylor: 'The Liberal Party is back in town'; Marles: 'A bad night for Labor'. "
             "Iran: Tajani: Kuwaiti investigators say the drone was made in Iran, Iran's allies also have Iranian drones; Iran denies and offers a commission with Italy and Kuwait; "
             "Araghchi: 'We have a set of demands, these demands must be met, so the Strait of Hormuz can be opened'; Rubio: the seven-point plan is 'outrageous and ridiculous'; "
             "Trump: 'Iran wants to make a deal, but they don't want to make a deal that's acceptable to me'; Qatar's al-Ansari: 'both sides are engaging in the mediation as we speak right now'; "
             "IRGC claims two tankers exploded on mines and Iranian media claim a US drone shot down (both unverified); WSJ: Iran cuts fuel and food subsidies; rial above 2.93m per dollar; "
             "Brent closed Fri 27 Nov at $95.44 (−$1.13); OPEC+ meets Sun 29 Nov, sources tell Reuters output targets to stay unchanged in Q1 2027 (not official). "
             "Ukraine: 162 drones from 18:00 on 27 Nov, no missiles, 141 downed/suppressed (Air Force, as of 8 am); Nizhyn (Chernihiv region) strike on an enterprise: 7 killed, 7 injured, one person pulled alive from the rubble; "
             "Kharkiv: 3 girls hurt; Kremenchuk: two schools damaged; emergency power cuts in Kyiv region; Ukraine stops electricity exports; Russia claims 1,246 Ukrainian drones downed, 462 towards Moscow (mayor); "
             "POW swap: no date, Budanov 'the end of November, the beginning of December'; Holodomor Day 28 Nov, Zelensky: 'It is painful to remember. It is impossible to forgive.' "
             "Good news: Murphy the golden retriever (Lori and Marty Martin, Wamego, Kansas) home after 146 days; ran away in June, found at a storage facility in October; ~45 kg before, lost nearly half; vet: nothing serious; "
             "Marty: 'He was just so relieved'; Lori: 'So here he is.' "
             "Grammar of the day: clock times. Every line in English, then German; then all the German again. "
             "Sources: Bureau of Meteorology; ABC; AAP via InDaily; The Conversation via Yahoo; Yahoo; Reuters via AsiaOne; IBTimes AU; FinanceFeeds; Xinhua; straits.live; Iran International; "
             "Breitbart; Newsmax/Yahoo (Axios, WSJ); bdnews24/Al Jazeera; Interfax-Ukraine; Ukrinform; AP via ABC News; Kyiv Independent; LB.ua; Reuters via Mix929; Kyiv Post; Parade; Yahoo Life; B104.7."),
 "lines": L,
}

# target words (cards first answered 27–28 Nov, yesterday's 30 left out; most missed first;
# Kita, wenn, Ehefrau, Hochzeit left out: care rule / above the week-1 ceiling; Post, anmelden, fotografieren, übermorgen, dürfen, zeigen, sollen, die Sache, nachher, doch skipped: no natural place / length)
TARGETS = {
 "anbieten": r"\b(anbieten|biete\w*( \w+){0,5} an\b)", "verdienen": r"\bverdien\w*", 
 "mitnehmen": r"\b(mitnehmen|nimm\w*( \w+){0,5} mit\b|nehm\w*( \w+){0,5} mit\b)", "wehtun": r"\b(wehtun|tu\w*( \w+){0,3} weh\b)",
 "bekommen": r"\bbekomm\w*", "vorher": r"\bvorher\b", "die Wäsche": r"\bWäsche\b",
 "unterschreiben": r"\bunterschreib\w*", "leider": r"\bleider\b", "Mal sehen": r"\bMal sehen\b",
 "das Mal": r"\bMal\b", "buchstabieren": r"\bbuchstabier\w*", "die Mütze": r"\bMütze\b", "die Waschmaschine": r"\bWaschmaschine\b",
 "regnen": r"\bregn\w*", "stimmen": r"\bstimm\w*", "werden": r"\b(werd\w*|wird|wirst)\b", "Schade": r"\bSchade\b",
 "letzte": r"\bletzt\w*", "mitkommen": r"\b(mitkommen|komm\w*( \w+){0,5} mit\b)", "nie": r"\bnie\b",
 "ohne": r"\bohne\b", "die Angst": r"\bAngst\b", "warten": r"\bwart\w*",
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
