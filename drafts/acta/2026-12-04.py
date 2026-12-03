# Ex Ōre Equī · Deutsch · Freitag 4 Dezember 2026. Free voices (Jenny + Thorsten). English → German on every line, then all the German again.
# Level: week 2 = A1 to A2 (Perfekt, weil / dass, separable verbs, dative, comparatives). Grammar of the day (Friday): the future with werden.
# New from 4 Dec: the opinion piece + the Hörtest (exam ear).
# Sources (read 4 Dec 2026, early morning, Canberra): Bureau of Meteorology place pages (MS25 Canberra, Mount Hawthorn, North Hobart, Berrimah),
# WillyWeather (Sydney Airport, Melbourne, Brisbane) · ABC 3 Dec (mid-year budget, revenue; politics live blog; Jess Wilson cabinet), Yahoo/AAP,
# The Nightly, Liberal Party, Selfwealth, Finscans, Bush Letter/ABS (Australia) · Daily Caller, Al Jazeera, Iran International, Reuters,
# House of Saud, Business Upturn, The Boston Report/NYT, MyJoyOnline, Yahoo Finance, Times of Israel (Iran) · h.ua, Kyiv Independent, Interfax-Ukraine,
# Yahoo, Reuters (Ukraine) · Qué!, Canal26, Euronews (Spain) · The Spectator Australia (opinion) · Good News Network / CBS News Atlanta (good news).
import json, re
L = []
def en(t): L.append(['en', t])
def p1(t): L.append(['p1', t])
def pl(e, t): L.append(['pl', e, t])
def spl(e, t): L.append(['spl', e, t])
def p1pl(e, t): L.append(['p1pl', e, t])

# ---------------- opening ----------------
spl("Hello, listeners. This is the news, straight from the horse's mouth.", "Hallo, liebe Hörer. Hier sind die Nachrichten, direkt vom Pferd.")
pl("Today is Friday, the fourth of December, 2026.", "Heute ist Freitag, der vierte Dezember zweitausendsechsundzwanzig.")
pl("First the weather. After that Australia: the budget has less money, and Labor argues about taxes.", "Zuerst das Wetter. Danach Australien: Das Budget hat weniger Geld, und Labor streitet über Steuern.")
pl("Then the world: Iran, Ukraine and briefly Spain. Then, new: an opinion, and a short listening test.", "Dann die Welt: der Iran, die Ukraine und kurz Spanien. Dann, neu: eine Meinung und ein kurzer Hörtest.")
pl("And at the end a good piece of news from America. Let's go!", "Und am Ende eine gute Nachricht aus Amerika. Los geht's!")

# ---------------- weather ----------------
en("The weather. Canberra today: 19 to 33, mostly sunny. Saturday: 15 to 32, sunny, no rain.")
spl("The weather.", "Das Wetter.")
pl("Today in Canberra: mostly sun. In the morning nineteen degrees, in the afternoon thirty-three degrees.", "Heute in Canberra: meistens Sonne. Am Morgen neunzehn Grad, am Nachmittag dreiunddreißig Grad.")
pl("It probably does not rain. The chance is only ten per cent.", "Es regnet wohl nicht. Die Chance ist nur zehn Prozent.")
pl("The wind comes first from the north, then from the west: up to forty kilometres an hour.", "Der Wind kommt zuerst aus dem Norden, dann aus dem Westen: bis zu vierzig Kilometer pro Stunde.")
pl("Tomorrow, Saturday: fifteen to thirty-two degrees, sun, and it does not rain at all.", "Morgen, am Samstag: fünfzehn bis zweiunddreißig Grad, Sonne, und es regnet gar nicht.")
pl("In Sydney thirty-nine degrees. In the afternoon probably a thunderstorm, in the west perhaps a strong one.", "In Sydney neununddreißig Grad. Am Nachmittag wohl ein Gewitter, im Westen vielleicht ein starkes.")
pl("Thirty-nine degrees and then a thunderstorm. A good day for a cool stable.", "Neununddreißig Grad und dann ein Gewitter. Ein guter Tag für einen kühlen Stall.")
pl("In Melbourne twenty-four degrees and clouds. In the afternoon perhaps a shower.", "In Melbourne vierundzwanzig Grad und Wolken. Am Nachmittag vielleicht ein Schauer.")
pl("In Brisbane thirty-one degrees and a few clouds. In Perth thirty-seven degrees and sun.", "In Brisbane einunddreißig Grad und ein paar Wolken. In Perth siebenunddreißig Grad und Sonne.")
pl("In Hobart nineteen degrees, a few clouds and a lot of wind.", "In Hobart neunzehn Grad, ein paar Wolken und viel Wind.")
pl("In Darwin thirty-five degrees, showers and in the afternoon a thunderstorm. For Adelaide we have no new numbers today.", "In Darwin fünfunddreißig Grad, Schauer und am Nachmittag ein Gewitter. Für Adelaide haben wir heute keine neuen Zahlen.")

# ---------------- Australia ----------------
en("Australia. Tax revenue $14 billion lower than in the May budget; Chalmers plans a 'mini budget'. Labor fights over its tax changes.")
spl("Australia.", "Australien.")
pl("Yesterday: the economy grows by only zero point three per cent. Today: the budget has less money.", "Gestern: Die Wirtschaft wächst nur um null Komma drei Prozent. Heute: Das Budget hat weniger Geld.")
pl("The broadcaster ABC says: over the next four years taxes bring in fourteen billion dollars less than in the May budget.", "Der Sender ABC sagt: In den nächsten vier Jahren bringen die Steuern vierzehn Milliarden Dollar weniger als im Mai-Budget.")
pl("Fourteen billion dollars are gone. We have looked in the stable. Nothing. Not even under the straw.", "Vierzehn Milliarden Dollar sind weg. Wir haben im Stall gesucht. Nichts. Auch nicht unter dem Stroh.")
pl("Treasurer Jim Chalmers says himself: the economy is going through a difficult time.", "Finanzminister Jim Chalmers sagt selbst: Die Wirtschaft macht eine schwierige Zeit durch.")
pl("Now Chalmers is planning a mini budget, with savings. Help for the cost of living? Probably not.", "Nun plant Chalmers ein Mini-Budget, mit Einsparungen. Hilfe für das teure Leben? Wohl nicht.")
pl("What else? Labor argues about its tax plans. From July 2028 there is to be a new tax on trusts: thirty per cent.", "Was noch? Labor streitet über die Steuerpläne. Ab Juli zweitausendachtundzwanzig soll es eine neue Steuer auf Trusts geben: dreißig Prozent.")
pl("Bill Kelty, an old hand at Labor, writes: Chalmers' path to tax reform is like an operation without an anaesthetic.", "Bill Kelty, ein alter Kämpfer bei Labor, schreibt: Der Weg von Chalmers zur Steuerreform ist wie eine Operation ohne Narkose.")
pl("But Chalmers does not drop the plans. He says: we have made difficult decisions, and we are going ahead with them.", "Aber Chalmers lässt die Pläne nicht fallen. Er sagt: Wir haben schwierige Entscheidungen getroffen, und wir machen weiter.")
pl("Opposition leader Angus Taylor says: there is a civil war in the government, right up to the top. He wants to scrap the new taxes.", "Oppositionsführer Angus Taylor sagt: Es gibt einen Bürgerkrieg in der Regierung, bis ganz nach oben. Er will die neuen Steuern streichen.")
pl("A civil war in the stable: everybody kicks, but nobody mucks out.", "Ein Bürgerkrieg im Stall: Alle treten, aber niemand mistet aus.")
pl("And trade? In October Australia buys a lot more fuel: plus thirty point eight per cent. The trade surplus falls by about forty-five per cent.", "Und der Handel? Im Oktober kauft Australien viel mehr Treibstoff: plus dreißig Komma acht Prozent. Der Handelsüberschuss fällt um etwa fünfundvierzig Prozent.")
pl("On Tuesday at half past two the Reserve Bank decides. The banks say: the rate probably stays at four point eight five per cent.", "Am Dienstag um halb drei entscheidet die Zentralbank. Die Banken sagen: Der Zins bleibt wohl bei vier Komma acht fünf Prozent.")
pl("Once more: fourteen billion dollars less tax, and Labor argues about its taxes.", "Noch einmal: vierzehn Milliarden Dollar weniger Steuern, und Labor streitet über die Steuern.")

# ---------------- opinion ----------------
en("Opinion. Dight Canning in The Spectator Australia: Labor's 'carnage' in Victoria is a warning for Albanese.")
spl("Now, new: an opinion.", "Jetzt, neu: eine Meinung.")
pl("This is the opinion of Dight Canning in The Spectator Australia.", "Das ist die Meinung von Dight Canning im Spectator Australia.")
pl("First the facts: in Victoria Premier Jess Wilson now has a cabinet with twenty-one ministers.", "Zuerst die Fakten: In Victoria hat Premierin Jess Wilson jetzt ein Kabinett mit einundzwanzig Ministern.")
pl("Now the opinion. Canning writes: the message for Anthony Albanese could not be clearer.", "Jetzt die Meinung. Canning schreibt: Die Botschaft für Anthony Albanese kann nicht klarer sein.")
pl("Voters punish governments. They punish lies, waste of money and broken promises.", "Die Wähler bestrafen Regierungen. Sie bestrafen Lügen, Geldverschwendung und gebrochene Versprechen.")
pl("Canning says: Labor in Victoria had literally run out of spin.", "Canning sagt: Labor in Victoria hatte wirklich keinen Spin mehr.")
pl("A horse without horseshoes does not run far. A party without spin does not either.", "Ein Pferd ohne Hufeisen läuft nicht weit. Eine Partei ohne Spin auch nicht.")
pl("His example for Canberra: Labor changes the taxes for investors after all. For Canning that is a broken promise.", "Sein Beispiel für Canberra: Labor ändert doch die Steuern für Investoren. Für Canning ist das ein gebrochenes Versprechen.")
pl("His last word: politicians can listen, or not. That is their choice.", "Sein letztes Wort: Die Politiker können zuhören, oder nicht. Das ist ihre Wahl.")

# ---------------- Iran ----------------
en("Iran. Trump: 'the best Blockade in Naval history'. Iran claims another tanker hit a mine; an expert sees 'almost zero evidence'. CENTCOM: 163 ships turned back.")
spl("The world. First, Iran.", "Die Welt. Zuerst der Iran.")
pl("Yesterday: Trump says: we do not need an agreement any more. Today: Trump praises the blockade.", "Gestern: Trump sagt: Wir brauchen kein Abkommen mehr. Heute: Trump lobt die Blockade.")
pl("He writes: we have the best blockade in naval history. We could end it very quickly.", "Er schreibt: Wir haben die beste Blockade in der Marinegeschichte. Wir können das sehr schnell beenden.")
pl("The blockade goes on. The United States do not let ships through to the ports of Iran.", "Die Blockade geht weiter. Die USA lassen keine Schiffe zu den Häfen vom Iran durch.")
pl("A blockade is a fence on the sea. And no horse likes a fence.", "Eine Blockade ist ein Zaun auf dem Meer. Und kein Pferd mag einen Zaun.")
pl("The American command CENTCOM says: up to now one hundred and sixty-three ships have turned back.", "Das amerikanische Kommando CENTCOM sagt: Bis jetzt sind hundertdreiundsechzig Schiffe umgekehrt.")
pl("Iran's army says itself: the blockade is worse than a war.", "Die Armee vom Iran sagt selbst: Die Blockade ist schlimmer als ein Krieg.")
pl("What else? The Revolutionary Guard says again: a tanker on a mine, with fire. But it names no ship.", "Was noch? Die Revolutionsgarde sagt wieder: ein Tanker auf einer Mine, mit Feuer. Aber sie nennt kein Schiff.")
pl("Is the Revolutionary Guard right? The expert Farzin Nadimi says: there is almost zero evidence of damage from mines.", "Hat die Revolutionsgarde recht? Der Experte Farzin Nadimi sagt: Es gibt fast null Beweise für Schäden durch Minen.")
pl("Captain Tim Hawkins of CENTCOM says: Iran has not broken the blockade in seven months. And: let them just try.", "Kapitän Tim Hawkins von CENTCOM sagt: Der Iran hat die Blockade in sieben Monaten nicht gebrochen. Und: Sollen sie es nur versuchen.")
pl("And Iran? Mohammad Mokhber says: Iran's geography cannot be sanctioned.", "Und der Iran? Mohammad Mokhber sagt: Gegen die Geographie vom Iran gibt es keine Sanktionen.")
pl("True. There are no sanctions against a map. Against the man who draws maps, perhaps.", "Stimmt. Gegen eine Landkarte gibt es keine Sanktionen. Gegen den Kartenzeichner vielleicht.")
pl("And oil? On Thursday at about four in the morning a barrel of Brent costs ninety-five dollars and thirty-seven cents.", "Und das Öl? Am Donnerstag um etwa vier Uhr früh kostet ein Barrel Brent fünfundneunzig Dollar und siebenunddreißig Cent.")
pl("Once more: Trump says: the best blockade in naval history. And the blockade goes on.", "Noch einmal: Trump sagt: die beste Blockade in der Marinegeschichte. Und die Blockade geht weiter.")

# ---------------- Ukraine ----------------
en("Ukraine. A drone hits a shopping centre in Kyiv: at least 4 dead. 33 killed across Ukraine in a day. Rubio: the talks take 'longer than expected'.")
spl("Now Ukraine.", "Jetzt die Ukraine.")
pl("Yesterday: nine dead in Kyiv, six dead in Kharkiv. Today: the attacks go on.", "Gestern: neun Tote in Kiew, sechs Tote in Charkiw. Heute: Die Angriffe gehen weiter.")
pl("In the night to Thursday Russia sends eighty-eight drones. The air force stops seventy-six.", "In der Nacht auf Donnerstag schickt Russland achtundachtzig Drohnen. Die Luftwaffe stoppt sechsundsiebzig.")
pl("In Kyiv, at ten to nine in the morning, a drone hits a shopping centre. At least four people are dead, at least twelve are injured.", "In Kiew trifft um zehn vor neun am Morgen eine Drohne ein Einkaufszentrum. Mindestens vier Menschen sind tot, mindestens zwölf sind verletzt.")
pl("In one day thirty-three people die in Ukraine. One hundred and twenty-four are injured.", "An einem Tag sterben in der Ukraine dreiunddreißig Menschen. Hundertvierundzwanzig sind verletzt.")
pl("In Kyiv there is fire near the opera and near the German embassy. Berlin summons the Russian ambassador.", "In Kiew gibt es Feuer bei der Oper und bei der deutschen Botschaft. Berlin bestellt den russischen Botschafter ein.")
pl("The German defence minister Boris Pistorius says: the drone incident in Kyiv can lead to an escalation.", "Der deutsche Verteidigungsminister Boris Pistorius sagt: Der Drohnen-Vorfall in Kiew kann zu einer Eskalation führen.")
pl("What else? Zelensky asks for more air defence and for ammunition for the F-16 jets.", "Was noch? Selenskyj bittet um mehr Luftabwehr und um Munition für die F-sechzehn-Jets.")
pl("And the talks? US Secretary of State Marco Rubio says: the talks for a peaceful solution are taking longer than expected.", "Und die Gespräche? US-Außenminister Marco Rubio sagt: Die Gespräche für eine friedliche Lösung dauern länger als erwartet.")
pl("And: both sides will have to take difficult steps.", "Und: Beide Seiten müssen schwierige Schritte machen.")
pl("Once more: a drone hits a shopping centre in Kyiv. And the talks take longer.", "Noch einmal: Eine Drohne trifft ein Einkaufszentrum in Kiew. Und die Gespräche dauern länger.")

# ---------------- Spain (short) ----------------
en("Spain, briefly. Feijóo and Abascal meet; small teams will negotiate a government.")
spl("Briefly, Spain.", "Kurz: Spanien.")
pl("Yesterday: Vox has a plan for December. Today: Feijóo and Abascal met on Wednesday in a hotel in Madrid.", "Gestern: Vox hat einen Plan für Dezember. Heute: Feijóo und Abascal haben sich am Mittwoch in einem Hotel in Madrid getroffen.")
pl("Now they talk about a new government. Each party has a small team, and the names stay secret.", "Nun reden sie über eine neue Regierung. Jede Partei hat ein kleines Team, und die Namen bleiben geheim.")
pl("The two parties promise: no hidden clauses and no half-truths.", "Die zwei Parteien versprechen: keine geheimen Klauseln und keine Halbwahrheiten.")
pl("Secret names, but no secrets. A very fine distinction. Every lawyer is glad.", "Geheime Namen, aber keine Geheimnisse. Ein sehr feiner Unterschied. Jeder Anwalt freut sich.")

# ---------------- good news ----------------
en("Good news. About 400 people come to the funeral of a Korean War veteran who died with no relatives.")
spl("And now, a good piece of news. From America.", "Und jetzt eine gute Nachricht. Aus Amerika.")
pl("John Bernard Tabor was a soldier in the Korean War. He died on the twenty-eighth of September in Atlanta, at ninety-four.", "John Bernard Tabor war Soldat im Koreakrieg. Er ist am achtundzwanzigsten September in Atlanta gestorben, mit vierundneunzig.")
pl("He had a long life. Nobody knows any relatives of his.", "Er hatte ein langes Leben. Niemand kennt Verwandte von ihm.")
pl("A funeral home, owned by Kimberly and Don Ware, looks for relatives for about forty days. Without success.", "Ein Bestattungshaus von Kimberly und Don Ware sucht etwa vierzig Tage nach Verwandten. Ohne Erfolg.")
pl("Then Kimberly Ware asks for help on Facebook: who carries the coffin?", "Dann bittet Kimberly Ware auf Facebook um Hilfe: Wer trägt den Sarg?")
pl("On the day after Thanksgiving, on a cold morning, about four hundred people come to the national cemetery in Canton, in Georgia.", "Am Tag nach Thanksgiving, an einem kalten Morgen, kommen etwa vierhundert Menschen zum Nationalfriedhof in Canton, in Georgia.")
pl("Some ride more than two hours on a motorbike.", "Ein paar fahren mehr als zwei Stunden mit dem Motorrad.")
pl("In the past: the cavalry. Today: motorbikes. The respect is the same.", "Früher: die Kavallerie. Heute: Motorräder. Der Respekt ist der gleiche.")
pl("Kimberly Ware says: I arrived, and I simply cried.", "Kimberly Ware sagt: Ich bin angekommen, und ich habe einfach geweint.")
pl("Her father was a soldier in Korea himself. He lies in the same cemetery.", "Ihr Vater war selbst Soldat in Korea. Er liegt auf dem gleichen Friedhof.")
pl("At the end soldiers fire a rifle salute. A peaceful goodbye.", "Am Ende schießen Soldaten Salut mit Gewehren. Ein friedlicher Abschied.")
pl("Four hundred people for a man without a family. Well done, Georgia.", "Vierhundert Menschen für einen Mann ohne Familie. Gut gemacht, Georgia.")

# ---------------- grammar of the day: the future with werden ----------------
spl("The grammar of the day.", "Die Grammatik des Tages.")
en("Pattern of the day: for the future, German uses werden, with the infinitive at the end: er wird entscheiden, wir werden sehen.")
pl("On Tuesday the Reserve Bank will decide.", "Am Dienstag wird die Zentralbank entscheiden.")
pl("The rate will probably stay at four point eight five per cent.", "Der Zins wird wohl bei vier Komma acht fünf Prozent bleiben.")
pl("Chalmers will present a mini budget.", "Chalmers wird ein Mini-Budget vorlegen.")
pl("Angus Taylor says: we will scrap the new taxes.", "Angus Taylor sagt: Wir werden die neuen Steuern streichen.")
pl("The parliament in Victoria will meet on the twenty-first of December.", "Das Parlament in Victoria wird am einundzwanzigsten Dezember tagen.")
pl("Will there be a peaceful solution in Ukraine? Nobody knows yet.", "Wird es eine friedliche Lösung in der Ukraine geben? Das weiß noch niemand.")
pl("Who will be right? We will see.", "Wer wird recht haben? Wir werden sehen.")

# ---------------- Hörtest (exam ear) ----------------
spl("The exam ear.", "Der Hörtest.")
en("Exam ear. German only, one time. An announcement at the train station. Listen for the time.")
pl("Listen carefully. Let's go!", "Hören Sie gut zu. Los geht's!")
p1("Achtung, eine Durchsage für Gleis zwei.")
p1("Der Zug nach Sydney fährt heute nicht um acht Uhr zehn ab.")
p1("Es gibt ein Problem mit der Lok. Der Zug hat etwa vierzig Minuten Verspätung.")
p1("Er fährt erst um zehn vor neun ab, und zwar von Gleis fünf.")
p1("Bitte gehen Sie zu Gleis fünf. Wir danken für Ihr Verständnis.")
pl("Question: when does the train to Sydney leave today?", "Frage: Wann fährt der Zug nach Sydney heute ab?")
pl("Answer: at ten to nine, from platform five. Were you right?", "Antwort: um zehn vor neun, von Gleis fünf. Hatten Sie recht?")

# ---------------- recap ----------------
spl("In short.", "Kurz gesagt.")
pl("Fourteen billion dollars less tax. Chalmers is planning a mini budget with savings. Life stays expensive.", "Vierzehn Milliarden Dollar weniger Steuern. Chalmers plant ein Mini-Budget mit Einsparungen. Das Leben bleibt teuer.")
pl("Labor argues about its tax plans. Taylor wants to scrap the new taxes.", "Labor streitet über die Steuerpläne. Taylor will die neuen Steuern streichen.")
pl("On Tuesday the Reserve Bank decides. The rate probably stays at four point eight five per cent.", "Am Dienstag entscheidet die Zentralbank. Der Zins bleibt wohl bei vier Komma acht fünf Prozent.")
pl("Trump says: the best blockade in naval history. The blockade goes on.", "Trump sagt: die beste Blockade in der Marinegeschichte. Die Blockade geht weiter.")
pl("In Kyiv a drone hits a shopping centre. The attacks go on.", "In Kiew trifft eine Drohne ein Einkaufszentrum. Die Angriffe gehen weiter.")
pl("And about four hundred people say goodbye to a veteran without a family.", "Und etwa vierhundert Menschen sagen einem Veteranen ohne Familie Lebewohl.")

# ---------------- words of the day ----------------
spl("The words of the day. Let's go!", "Die Wörter des Tages. Los geht's!")
pl("away, gone", "weg")
pl("Fourteen billion dollars are gone.", "Vierzehn Milliarden Dollar sind weg.")
pl("to let, to leave", "lassen")
pl("The United States do not let ships through.", "Die USA lassen keine Schiffe durch.")
pl("to be right", "recht haben")
pl("Is the Revolutionary Guard right?", "Hat die Revolutionsgarde recht?")
pl("peaceful", "friedlich")
pl("The talks for a peaceful solution take longer.", "Die Gespräche für eine friedliche Lösung dauern länger.")
pl("to ask for", "bitten")
pl("Zelensky asks for more air defence.", "Selenskyj bittet um mehr Luftabwehr.")
pl("to talk", "reden")
pl("Now they talk about a new government.", "Nun reden sie über eine neue Regierung.")
pl("Well done!", "Gut gemacht!")
pl("Four hundred people for a man without a family. Well done.", "Vierhundert Menschen für einen Mann ohne Familie. Gut gemacht.")
pl("to listen", "zuhören")
pl("Politicians can listen, or not.", "Die Politiker können zuhören, oder nicht.")

# ---------------- close ----------------
pl("We thank you for listening. Have a good weekend.", "Wir danken Ihnen fürs Zuhören. Ein schönes Wochenende.")
pl("That was the news, straight from the horse's mouth. Goodbye, listeners. See you tomorrow.", "Das waren die Nachrichten, direkt vom Pferd. Auf Wiederhören, liebe Hörer. Bis morgen.")
p1pl("Now everything again, in German only.", "Jetzt alles noch einmal, nur auf Deutsch.")

JOB = "jobs/0104-news-2026-12-04.json"
job = {
 "type": "news", "lang": "de", "voice_de": "de_DE-thorsten-medium", "speed_de": 1.0,
 "date": "2026-12-04", "music": "v5",
 "title": "Ex Ōre Equī · Deutsch · Freitag (Fri 4 Dec 2026)",
 "summary": ("Canberra: 19–33°, mostly sunny, 10% rain, N–NW 15–25 km/h turning W–NW 25–40 km/h. Saturday 15–32°, sunny, 0% rain. "
             "Sydney 39 (partly cloudy, afternoon/evening storm likely, possibly severe in the west), Melbourne 24 (cloudy, slight chance of an afternoon shower), Brisbane 31 (partly cloudy), Perth 37 (sunny), Hobart 19 (partly cloudy, windy), Darwin 35 (showers, afternoon storm). Adelaide: no fresh forecast. "
             "Australia: tax collections $14bn lower over the four-year estimates than in the May budget (ABC); Chalmers: 'The economy is going through a difficult period', 'pressures intensifying rather than easing'; the mid-year update a 'mini budget' focused on savings. "
             "Bill Kelty (AFR): 'Jim Chalmers' pathway to tax reform is like having an operation without an anaesthetic'; planned 30% tax on discretionary trust distributions from July 2028; Chalmers: 'We've taken some difficult decisions and we intend to proceed with them'. "
             "Angus Taylor: 'We got a civil war that goes to the top right now inside the government', committed to repeal. ABS October trade: fuel imports +30.8% to $7.994bn, goods surplus $1.538bn from $2.775bn (~-45%). RBA Tue 8 Dec 2:30 pm, hold at 4.85% widely tipped. "
             "Victoria: Jess Wilson names a 21-member cabinet; parliament sits 21 Dec. "
             "Opinion: Dight Canning, 'Labor carnage in Victoria dooms: Albanese and Co' (The Spectator Australia, Flat White): 'The message for Anthony Albanese from Labor's demolition in Victoria on Saturday could not be clearer'; 'Victorian Labor meanwhile had literally run out of spin'; the tax backflip as a broken promise; 'Politicians can take note or ignore as they choose'. "
             "Iran: Trump (Truth Social): 'kicking the hell out of Iran, with the best Blockade in Naval history… We could end it very quickly'; CENTCOM: 163 vessels diverted; WaPo: blockade cost Iran >$33bn in oil revenue; IRGC claims a tanker hit a mine on the 'unauthorized southern route' (unverified, no ship named); "
             "Farzin Nadimi: 'almost zero evidence of any damage caused by sea mines'; CENTCOM Capt. Tim Hawkins: Iran has not broken the blockade in 7 months, 'I like to see them try'; Mokhber: 'Iran's geography cannot be sanctioned'; Qatar: 'ongoing communications among all parties'; Brent $95.37 at 03:57 GMT Thu, then $93.24. "
             "Ukraine: 88 drones / 76 downed; Kyiv shopping centre in Obolon hit ~08:50, at least 4 dead, 12 injured; 33 killed, 124 injured nationwide in a day; fires near the National Opera and the German Embassy; Berlin summons Russia's ambassador; Pistorius: 'the drone incident has the potential for escalation'; "
             "Zelensky asks for 'air defense systems, ammunition for F-16s', 60 Patriot interceptors await US approval; Rubio: talks 'taking longer than expected', 'Both sides will have to take difficult steps'. "
             "Spain: Feijóo and Abascal met Wed 2 Dec in a Madrid hotel; small negotiating teams, names withheld; no 'cláusulas ocultas ni medias verdades'; a deal aimed for December. "
             "Good news: Korean War veteran John Bernard Tabor (94, d. 28 Sept, Atlanta), no relatives found; In Their Honor funeral home (Kimberly and Don Ware Jr) searched ~40 days; Facebook call for pallbearers; ~400 people at Georgia National Cemetery, Canton, the day after Thanksgiving; riders from 2+ hours away; "
             "Kimberly Ware: 'I just started crying when I pulled in'; her father, a Korea veteran, is buried there; rifle volley. "
             "Grammar of the day: the future with werden. Exam ear: a station announcement. Every line in English, then German; then all the German again. "
             "Sources: Bureau of Meteorology; WillyWeather; ABC; AAP/Yahoo; The Nightly; Liberal Party; ABS; Daily Caller; Al Jazeera; Iran International; Reuters; NYT; Yahoo Finance; Times of Israel; Kyiv Independent; Interfax-Ukraine; h.ua; Qué!; Euronews; The Spectator Australia; Good News Network / CBS News Atlanta."),
 "lines": L,
}

# target words: cards first answered on the 4 am day 3 Dec (57; the 37 of 2 Dec were yesterday's targets). Skipped: Malsachen, Grimassen
# schneiden, Messe, hinlegen, sich benehmen, ob / damit (clauses above the ceiling); wirklich, sicher, genau, besser, wieso, zu, ab, danken,
# gar nicht and the greetings: no natural place / length (fewer than 3 uses).
TARGETS = {
 "weg": r"\bweg\b", "lassen": r"\b(lass\w*|lässt)\b", "recht haben": r"\brecht\b", "friedlich": r"\bfriedlich\w*",
 "bitten": r"\bbitte[tn]?\b", "reden": r"\bred(e|en|et)\b", "weiter": r"\bweiter\b", "Gut gemacht!": r"\bGut gemacht\b",
 "zuhören": r"\bzuhören\b|\bhören Sie gut zu\b", "wohl": r"\bwohl\b", "es gibt": r"\bgibt es\b|\bes gibt\b",
 "ein paar": r"\bein paar\b", "bei": r"\bbei\b", "nun": r"\bNun\b", "Was noch?": r"\bWas noch\b", "selbst": r"\bselbst\b",
 "das Leben": r"\bLeben\b", "bis": r"\bbis\b", "durch": r"\bdurch\b", "als": r"\bals\b", "Los geht's!": r"\bLos geht's\b",
}

if __name__ == "__main__":
    json.dump(job, open(JOB, "w"), ensure_ascii=False, indent=1)
    de = [r[-1] for k, *r in L if k != 'en']
    w = sum(len(t.split()) for t in de)
    w1 = sum(len(r[-1].split()) for k, *r in L if k == 'p1')
    ew = sum(len(r[0].split()) for k, *r in L if k != 'p1')
    bad = [t for t in de if re.search(r'\d', t)]
    print(len(L), 'lines ·', len(de), 'German lines ·', w, 'German words (p1:', w1, ') ·', ew, 'English words · digits:', bad)
    print('est. minutes ≈', round((2 * (w - w1) + w1 + ew) * 0.0062, 1))
    txt = "\n".join(de)
    low = []
    for k, rx in TARGETS.items():
        n = len(re.findall(rx, txt, re.I if k not in ("nun",) else 0))
        print(f"  {k}: {n}", end=';')
        if n < 3: low.append(k)
    print("\nTARGETS UNDER 3:", low)
