# Ex Ōre Equī · Deutsch · Donnerstag 17 Dezember 2026. Free voices (Jenny + Thorsten). English → German on every line, then all the German again.
# Level: from 11 Dec = A2 (wenn, relative clauses, werden future). Grammar of the day (Thursday): war / hatte.
# Sources (read 17 Dec 2026, early morning, Canberra): Bureau of Meteorology (Canberra MS25, The Rocks, East Melbourne, Brisbane City, North Perth,
# Thebarton, North Hobart, Berrimah) · The New Daily, ABC (politics live, markets live), ABS, savings.com.au, InDaily, Wisevoter (Australia) ·
# The Spectator Australia (opinion) · Arab News / Reuters, Eurasia Review, Gulf News, Al Arabiya, Al Jazeera, Fox News, 24NewsHD, Siasat / AP,
# SCMP (Iran, oil) · Latin Times, SBS (G20) · Meduza, Kyiv Post, Ukrinform, Yahoo / Kyiv Independent, Censor.net (Ukraine) ·
# NPS, NASA, Library of Congress, Wright State University Libraries (history) · Good News Network (good news).
import json, re
L = []
def en(t): L.append(['en', t])
def p1(t): L.append(['p1', t])
def pl(e, t): L.append(['pl', e, t])
def spl(e, t): L.append(['spl', e, t])
def p1pl(e, t): L.append(['p1pl', e, t])

# ---------------- opening ----------------
spl("Hello, listeners. This is the news, straight from the horse's mouth.", "Hallo, liebe Hörer. Hier sind die Nachrichten, direkt vom Pferd.")
pl("Today is Thursday, the seventeenth of December, 2026.", "Heute ist Donnerstag, der siebzehnte Dezember zweitausendsechsundzwanzig.")
pl("First the weather. Then Australia: cyber attacks, Woolworths, jobs, and an opinion.", "Zuerst das Wetter. Dann Australien: Cyberangriffe, Woolworths, Jobs und eine Meinung.")
pl("Then the world, history, and a boy with a big wish. Let's go!", "Dann die Welt, die Geschichte und ein Junge mit einem großen Wunsch. Los geht's!")

# ---------------- weather ----------------
en("Weather. Canberra: 14 to 37, partly cloudy, perhaps a thunderstorm in the afternoon. Friday 14 to 29, windy.")
spl("The weather.", "Das Wetter.")
pl("Today in Canberra: partly cloudy. In the morning fourteen degrees, in the afternoon thirty-seven degrees.", "Heute in Canberra: teils bewölkt. Am Morgen vierzehn Grad, am Nachmittag siebenunddreißig Grad.")
pl("Thirty-seven degrees! Imagine that: in the afternoon perhaps also a thunderstorm. Rain: twenty per cent.", "Siebenunddreißig Grad! Stellen Sie sich das vor: Am Nachmittag vielleicht auch ein Gewitter. Regen: zwanzig Prozent.")
pl("Tomorrow, Friday: fourteen to twenty-nine degrees, and a strong wind from the south-east. Tomorrow the heat disappears.", "Morgen, am Freitag: vierzehn bis neunundzwanzig Grad, und ein starker Wind aus Südosten. Morgen verschwindet die Hitze.")
pl("In Sydney twenty-nine degrees and clouds. In Melbourne twenty-six degrees and clouds.", "In Sydney neunundzwanzig Grad und Wolken. In Melbourne sechsundzwanzig Grad und Wolken.")
pl("In Brisbane thirty-three degrees and showers, perhaps a thunderstorm. In Perth thirty-eight degrees, sun and clouds.", "In Brisbane dreiunddreißig Grad und Schauer, vielleicht ein Gewitter. In Perth achtunddreißig Grad, Sonne und Wolken.")
pl("In Adelaide thirty-one degrees and sun. In Hobart only twenty-one degrees. In Darwin thirty-five degrees and probably a thunderstorm.", "In Adelaide einunddreißig Grad und Sonne. In Hobart nur einundzwanzig Grad. In Darwin fünfunddreißig Grad und wahrscheinlich ein Gewitter.")
pl("At thirty-seven degrees the flies come. Against flies a horse has only its tail. The flies have a plan against the horse.", "Bei siebenunddreißig Grad kommen die Fliegen. Gegen Fliegen hat ein Pferd nur seinen Schweif. Die Fliegen haben gegen das Pferd einen Plan.")
pl("Who wins? The flies. For ten thousand years. Who rescues the horse? Nobody.", "Wer gewinnt? Die Fliegen. Seit zehntausend Jahren. Wer rettet das Pferd? Niemand.")

# ---------------- Australia ----------------
en("Australia. A wave of cyber attacks. Albanese, in Miami, calls a national cabinet. Woolworths online: not until the new year. Jobs figures at 11:30.")
spl("Australia.", "Australien.")
pl("Do you remember? Yesterday we said: the Woolworths online shop is still offline. Today: it stays offline until the new year.", "Erinnern Sie sich? Gestern haben wir gesagt: Der Online-Shop von Woolworths ist weiter offline. Heute: Er bleibt bis zum neuen Jahr offline.")
pl("The boss of Woolworths, Amanda Bardwell, says: the online services will come back only in the new year. In stages, when we know: they are safe.", "Die Chefin von Woolworths, Amanda Bardwell, sagt: Die Online-Dienste kommen erst im neuen Jahr zurück. In Etappen, wenn wir wissen: Sie sind sicher.")
pl("The bank J.P. Morgan estimates: Woolworths loses about eight hundred and fifty to eight hundred and ninety million dollars of sales.", "Die Bank J.P. Morgan schätzt: Woolworths verliert rund achthundertfünfzig bis achthundertneunzig Millionen Dollar Umsatz.")
pl("The share has fallen by eleven per cent in one month. Can Woolworths still save Christmas online? No.", "Die Aktie ist in einem Monat um elf Prozent gefallen. Kann Woolworths Weihnachten online noch retten? Nein.")
pl("And Woolworths is not alone. Hackers have also attacked the police in New South Wales, Origin Energy and Australia Post.", "Und Woolworths ist nicht allein. Hacker haben auch die Polizei in New South Wales, Origin Energy und Australia Post angegriffen.")
pl("Albanese has been at the G20 in Miami. From there he calls a national cabinet on cyber security.", "Albanese ist beim G-Zwanzig in Miami gewesen. Von dort ruft er ein nationales Kabinett zur Cybersicherheit zusammen.")
pl("A national cabinet on computers. In the stable there is a password too. It is: oats. Please do not pass it on.", "Ein nationales Kabinett über Computer. Im Stall gibt es auch ein Passwort. Es heißt: Hafer. Bitte nicht weitersagen.")
pl("And the opposition? Tim Wilson says about the trip: on both measures that were set, I think it is a failure. So: no success.", "Und die Opposition? Tim Wilson sagt über die Reise: Bei beiden Zielen, die man gesetzt hat, ist sie, glaube ich, ein Misserfolg. Also: kein Erfolg.")
pl("And the jobs? Today at half past eleven the new figures come. In October unemployment was at four point nine per cent.", "Und die Jobs? Heute um halb zwölf kommen die neuen Zahlen. Im Oktober war die Arbeitslosigkeit bei vier Komma neun Prozent.")
pl("In September and October almost eighty thousand jobs disappeared.", "Im September und Oktober sind fast achtzigtausend Jobs verschwunden.")
pl("The banks expect thirty-five thousand new jobs. Thirty-five thousand: that is not enough for eighty thousand.", "Die Banken erwarten fünfunddreißigtausend neue Jobs. Fünfunddreißigtausend: Das reicht nicht für achtzigtausend.")
pl("And the worries? Shane Oliver, from the bank AMP, says: the risk of a mild recession next year is fifty-five per cent.", "Und die Sorgen? Shane Oliver von der Bank AMP sagt: Das Risiko für eine milde Rezession im nächsten Jahr liegt bei fünfundfünfzig Prozent.")
pl("And tomorrow, on the eighteenth of December, the final report on antisemitism comes, after Bondi.", "Und morgen, am achtzehnten Dezember, kommt der Abschlussbericht zu Antisemitismus, nach Bondi.")
pl("Once more: the Woolworths online shop stays offline until the new year.", "Noch einmal: Der Online-Shop von Woolworths bleibt bis zum neuen Jahr offline.")

# ---------------- opinion ----------------
en("Opinion: Michael de Percy, The Spectator Australia: 'Albanese gets global grilling while Australians eat cake'.")
spl("Now: an opinion.", "Jetzt: eine Meinung.")
pl("This is the opinion of Michael de Percy in The Spectator Australia. The title: the world grills Albanese, and Australians eat cake.", "Das ist die Meinung von Michael de Percy im Spectator Australia. Der Titel: Die Welt grillt Albanese, und die Australier essen Kuchen.")
pl("De Percy writes: political leadership is mostly about turning up.", "De Percy schreibt: Politische Führung heißt vor allem: da sein.")
pl("Where has Albanese been? In Miami. Not at the Bondi anniversary, and not in the cyber crisis at home. For de Percy that is a mistake.", "Wo ist Albanese gewesen? In Miami. Nicht beim Jahrestag in Bondi und nicht in der Cyberkrise zu Hause. Für de Percy ist das ein Fehler.")
pl("At the G20 Albanese wanted rules for artificial intelligence. Trump said no.", "Albanese wollte beim G-Zwanzig Regeln für künstliche Intelligenz. Trump hat Nein gesagt.")
pl("In the Newspoll Labor has fallen to twenty-five per cent. And as prime minister, Angus Taylor is now more popular than Albanese.", "In der Newspoll-Umfrage ist Labor auf fünfundzwanzig Prozent gefallen. Und als Premierminister ist Angus Taylor jetzt beliebter als Albanese.")
pl("Every racehorse knows: whoever is not at the start cannot win. Not even come second.", "Jedes Rennpferd weiß: Wer nicht am Start ist, kann nicht gewinnen. Nicht einmal Zweiter werden.")

# ---------------- Iran ----------------
en("Iran: Tehran says the first order to break the blockade has gone out. Bessent: Iran will lose all oil income by the end of the month.")
spl("The world. First, Iran.", "Die Welt. Zuerst der Iran.")
pl("Do you remember? Yesterday we said: Araghchi has a plan for two days. Today: Iran speaks of force.", "Erinnern Sie sich? Gestern haben wir gesagt: Araghchi hat einen Plan für zwei Tage. Heute: Der Iran spricht von Gewalt.")
pl("Mohsen Rezaei, from Iran's Security Council, says: the first order to break the blockade has gone to the armed forces.", "Mohsen Rezaei vom iranischen Sicherheitsrat sagt: Der erste Befehl, die Blockade zu durchbrechen, ist an die Streitkräfte gegangen.")
pl("And an Iranian general warns: soon there may be attacks on American ships, before America attacks. Is that true, or only words?", "Und ein iranischer General warnt: Bald sind vielleicht Angriffe auf amerikanische Schiffe möglich, bevor Amerika angreift. Ist das wahr oder nur Worte?")
pl("Break through a blockade. Every horse tries that once, at the fence. Afterwards it still has the fence. And a headache.", "Eine Blockade durchbrechen. Das versucht jedes Pferd einmal, am Zaun. Danach hat es immer noch den Zaun. Und Kopfschmerzen.")
pl("The US treasury secretary, Scott Bessent, says: for the first time in forty-seven years Iran will lose all its oil income by the end of the month.", "Der US-Finanzminister Scott Bessent sagt: Zum ersten Mal seit siebenundvierzig Jahren wird der Iran bis zum Monatsende alle Einnahmen aus dem Öl verlieren.")
pl("If that is true, the money disappears. Trump says: they have no oil, they have no money, they have inflation.", "Wenn das wahr ist, verschwindet das Geld. Trump sagt: Sie haben kein Öl, sie haben kein Geld, sie haben Inflation.")
pl("Once more: Iran wants to break the blockade. And Bessent says: Iran loses all its oil income.", "Noch einmal: Der Iran will die Blockade durchbrechen. Und Bessent sagt: Der Iran verliert alle Einnahmen aus dem Öl.")

# ---------------- G20 ----------------
en("The G20 in Miami: a 'Doral Declaration', but Brazil says no. The trade truce with China: no extension yet.")
spl("And the summit in Miami.", "Und der Gipfel in Miami.")
pl("Yesterday we said: the summit is over, a joint declaration was still open. Today: there is a declaration. But not from everyone.", "Gestern haben wir gesagt: Der Gipfel ist vorbei, eine gemeinsame Erklärung war noch offen. Heute: Es gibt eine Erklärung. Aber nicht von allen.")
pl("Nineteen of twenty-one members have signed the Doral Declaration. China too. Brazil said no. South Africa was not invited at all.", "Neunzehn von einundzwanzig Mitgliedern haben die Erklärung von Doral unterschrieben. China auch. Brasilien hat Nein gesagt. Südafrika war gar nicht eingeladen.")
pl("Nineteen of twenty-one. In a herd that is normal: two always go in the other direction.", "Neunzehn von einundzwanzig. In einer Herde ist das normal: Zwei gehen immer in die andere Richtung.")
pl("And otherwise? Trump and Xi had a dinner, about two and a half hours. The trade truce with China runs until the tenth of January. An extension? Not yet official.", "Und sonst? Trump und Xi hatten ein Abendessen, rund zweieinhalb Stunden. Der Waffenstillstand im Handelsstreit mit China läuft bis zum zehnten Januar. Eine Verlängerung? Noch nicht offiziell.")

# ---------------- Ukraine ----------------
en("Ukraine: part two of the big prisoner exchange: 502 for 502. More stages before the new year.")
spl("Now Ukraine.", "Jetzt die Ukraine.")
pl("Yesterday we said: five hundred Ukrainians have come home. Today: part two is over. Five hundred and two for five hundred and two.", "Gestern haben wir gesagt: Fünfhundert Ukrainer sind nach Hause gekommen. Heute: Der zweite Teil ist vorbei. Fünfhundertzwei für fünfhundertzwei.")
pl("So far one thousand and two from each side have come home. Many are defenders of Mariupol. Some have been in captivity since 2022.", "Bis jetzt sind eintausendzwei von jeder Seite nach Hause gekommen. Viele sind Verteidiger von Mariupol. Manche sind seit zweitausendzweiundzwanzig in Gefangenschaft gewesen.")
pl("But the war is not over. In the night to Wednesday Russia sent one hundred and forty drones and ballistic missiles. The air defence stopped one hundred and sixteen drones. But no ballistic missile.", "Aber der Krieg ist nicht vorbei. In der Nacht auf Mittwoch hat Russland hundertvierzig Drohnen und ballistische Raketen geschickt. Die Luftabwehr hat hundertsechzehn Drohnen gestoppt. Aber keine ballistische Rakete.")
pl("In one day fifteen people died, seven of them in Kyiv. At least fifty-eight people were hurt, among them eight children.", "An einem Tag sind fünfzehn Menschen gestorben, sieben davon in Kyjiw. Mindestens achtundfünfzig Menschen waren verletzt, darunter acht Kinder.")
pl("Zelensky says: we are working twenty-four hours a day, seven days a week, to bring all Ukrainians home to their families.", "Selenskyj sagt: Wir arbeiten vierundzwanzig Stunden am Tag, sieben Tage die Woche, um alle Ukrainer nach Hause zu ihren Familien zu bringen.")
pl("By the end of the year about seven hundred more from each side are to come.", "Bis zum Jahresende sollen noch rund siebenhundert von jeder Seite kommen.")
pl("And the ceasefires at the holidays: three times forty-eight hours. The first from the twenty-fourth of December.", "Und die Waffenstillstände an den Feiertagen: dreimal achtundvierzig Stunden. Der erste ab dem vierundzwanzigsten Dezember.")
pl("Who counts the breaches? The Americans talked about that at the border. In the stable the oldest horse counts. It counts to three. Then it starts again.", "Wer zählt die Verstöße? Darüber haben die Amerikaner an der Grenze gesprochen. Im Stall zählt das älteste Pferd. Es zählt bis drei. Dann fängt es wieder an.")
pl("Once more: five hundred and two Ukrainians have come home. So far one thousand and two from each side.", "Noch einmal: Fünfhundertzwei Ukrainer sind nach Hause gekommen. Bis jetzt eintausendzwei von jeder Seite.")

# ---------------- today in history ----------------
en("Today in history: 17 December 1903: the Wright brothers fly. 12 seconds, 37 metres.")
spl("Today in history.", "Heute in der Geschichte.")
pl("The seventeenth of December 1903. That was a Thursday, like today. Kill Devil Hills, near Kitty Hawk, in North Carolina.", "Der siebzehnte Dezember neunzehnhundertdrei. Das war ein Donnerstag, wie heute. Kill Devil Hills, bei Kitty Hawk, in North Carolina.")
pl("Two brothers try something new: Orville and Wilbur Wright. They had a bicycle shop in Dayton, in Ohio.", "Zwei Brüder versuchen etwas Neues: Orville und Wilbur Wright. Sie hatten ein Fahrradgeschäft in Dayton, in Ohio.")
pl("At twenty-five to eleven Orville flies. The plane is called the Wright Flyer. The wind was strong.", "Um fünf nach halb elf fliegt Orville. Das Flugzeug heißt Wright Flyer. Der Wind war stark.")
pl("The first flight: twelve seconds and about thirty-seven metres. Twelve seconds were enough. Imagine that.", "Der erste Flug: zwölf Sekunden und rund siebenunddreißig Meter. Zwölf Sekunden haben gereicht. Stellen Sie sich das vor.")
pl("That day there were four flights. The longest: Wilbur, fifty-nine seconds.", "An dem Tag gab es vier Flüge. Der längste: Wilbur, neunundfünfzig Sekunden.")
pl("Then a telegram to their father in Dayton: Success. Four flights on Thursday morning.", "Dann ein Telegramm an ihren Vater in Dayton: Erfolg. Vier Flüge am Donnerstagmorgen.")
pl("First the bicycle, then the aeroplane. And the horse? The horse had big worries back then. Rightly so.", "Erst das Fahrrad, dann das Flugzeug. Und das Pferd? Das Pferd hatte damals große Sorgen. Zu Recht.")

# ---------------- good news ----------------
en("Good news: Jude Baker, 14, from Georgia in the USA, gives his Make-A-Wish wish to homeless people.")
spl("And now, a good piece of news.", "Und jetzt eine gute Nachricht.")
pl("Jude Baker is fourteen. He lives in Summerville, in Georgia, in the USA. At twelve he had cancer, a bone cancer.", "Jude Baker ist vierzehn. Er wohnt in Summerville, in Georgia, in den USA. Mit zwölf hatte er Krebs, einen Knochenkrebs.")
pl("The charity Make-A-Wish grants sick children a wish. Jude wanted something special.", "Die Organisation Make-A-Wish erfüllt kranken Kindern einen Wunsch. Jude wollte etwas Besonderes.")
pl("He wished for help for homeless people: backpacks, sleeping bags and a warm meal. For more than three hundred people.", "Er hat sich Hilfe für Obdachlose gewünscht: Rucksäcke, Schlafsäcke und ein warmes Essen. Für mehr als dreihundert Menschen.")
pl("Jude cannot rescue everyone. But he tries. And he says: it doesn't have to come from a wish. You can help too.", "Jude kann nicht alle retten. Aber er versucht es. Und er sagt: Es muss nicht von einem Wunsch kommen. Sie können auch helfen.")
pl("At fourteen a horse does mostly one thing: it eats. Jude does something better.", "Mit vierzehn macht ein Pferd vor allem eins: Es frisst. Jude macht etwas Besseres.")

# ---------------- grammar of the day: war / hatte ----------------
spl("The grammar of the day.", "Die Grammatik des Tages.")
en("Pattern of the day: the short past of sein and haben: war and hatte. Ich war, er war, wir waren. Ich hatte, sie hatte, sie hatten.")
pl("In October unemployment was at four point nine per cent.", "Im Oktober war die Arbeitslosigkeit bei vier Komma neun Prozent.")
pl("Albanese was in Miami, not in Bondi.", "Albanese war in Miami, nicht in Bondi.")
pl("The brothers had a bicycle shop in Dayton.", "Die Brüder hatten ein Fahrradgeschäft in Dayton.")
pl("At twelve Jude had cancer. Today he helps others.", "Mit zwölf hatte Jude Krebs. Heute hilft er anderen.")
pl("The horse had big worries. The bicycle was its first mistake.", "Das Pferd hatte große Sorgen. Das Fahrrad war sein erster Fehler.")

# ---------------- Hörtest (exam ear) ----------------
spl("The exam ear.", "Der Hörtest.")
en("Exam ear. German only, one time. An announcement from an aviation museum. Listen for the time.")
pl("Listen carefully. Afterwards comes a question. Let's go!", "Hören Sie gut zu. Nachher kommt eine Frage. Los geht's!")
p1("Liebe Besucher, herzlich willkommen im Flugmuseum. Heute haben wir eine Führung zu den Brüdern Wright.")
p1("Leider hatten wir einen Fehler auf unserer Webseite. Die Führung ist nicht um halb drei, sondern erst um Viertel vor drei.")
p1("Sie beginnt am Eingang, beim großen Flugzeug. Die Führung kostet zwölf Euro fünfzig.")
p1("Bitte verlieren Sie Ihre Eintrittskarte nicht. Sie brauchen sie auch für das Café. Vielen Dank!")
pl("Question: when does the tour begin?", "Frage: Wann beginnt die Führung?")
pl("Answer: at a quarter to three. Not at half past two: that was a mistake on the website. Were you right?", "Antwort: um Viertel vor drei. Nicht um halb drei: Das war ein Fehler auf der Webseite. Hatten Sie recht?")

# ---------------- recap ----------------
spl("In short.", "Kurz gesagt.")
pl("The Woolworths online shop stays offline until the new year.", "Der Online-Shop von Woolworths bleibt bis zum neuen Jahr offline.")
pl("Today at half past eleven the new jobs figures come.", "Heute um halb zwölf kommen die neuen Zahlen zu den Jobs.")
pl("Iran wants to break the blockade. Is that true? We will see.", "Der Iran will die Blockade durchbrechen. Ist das wahr? Wir werden sehen.")
pl("Five hundred and two Ukrainians have come home.", "Fünfhundertzwei Ukrainer sind nach Hause gekommen.")
pl("Jude tries to help. Do you remember? You can help too.", "Jude versucht zu helfen. Erinnern Sie sich? Sie können auch helfen.")

# ---------------- words of the day ----------------
spl("The words of the day. Let's go!", "Die Wörter des Tages. Los geht's!")
pl("to lose", "verlieren")
pl("Woolworths loses sales.", "Woolworths verliert Umsatz.")
pl("to save, to rescue", "retten")
pl("Jude cannot rescue everyone.", "Jude kann nicht alle retten.")
pl("to disappear", "verschwinden")
pl("Tomorrow the heat disappears.", "Morgen verschwindet die Hitze.")
pl("to be enough", "reichen")
pl("Twelve seconds were enough.", "Zwölf Sekunden haben gereicht.")
pl("to imagine", "sich vorstellen")
pl("Imagine that!", "Stellen Sie sich das vor!")
pl("to fall", "fallen")
pl("Labor has fallen to twenty-five per cent.", "Labor ist auf fünfundzwanzig Prozent gefallen.")
pl("the success", "der Erfolg")
pl("Their telegram: success.", "Ihr Telegramm: Erfolg.")

# ---------------- close ----------------
pl("And otherwise? Otherwise nothing. That was the news, straight from the horse's mouth. Goodbye, listeners. See you tomorrow.", "Und sonst? Sonst nichts. Das waren die Nachrichten, direkt vom Pferd. Auf Wiederhören, liebe Hörer. Bis morgen.")
p1pl("Now everything again, in German only.", "Jetzt alles noch einmal, nur auf Deutsch.")

JOB = "jobs/0117-news-2026-12-17.json"
job = {
 "type": "news", "lang": "de", "voice_de": "de_DE-thorsten-medium", "speed_de": 1.0,
 "date": "2026-12-17", "music": "v5",
 "title": "Ex Ōre Equī · Deutsch · Donnerstag (Thu 17 Dec 2026)",
 "summary": ("Canberra: 14–37°, partly cloudy, slight chance of a shower, chance of a thunderstorm in the afternoon and evening, rain 20%, wind NW–SW 15–25 km/h around midday, SE late evening (BOM MS25, issued 5:00 am Thu). Friday 14–29°, partly cloudy, 10%, wind E–SE 25–35 km/h. "
             "Sydney 29 (partly cloudy), Melbourne 26 (partly cloudy), Brisbane 33 (showers, possible storm), Perth 38 (partly cloudy), Adelaide 31 (sunny), Hobart 21 (cloudy, a shower or two), Darwin 35 (showers, thunderstorm likely) (BOM place pages; all but Canberra and Darwin issued 16 Dec). "
             "Australia: Albanese, at the G20 in Miami, calls a national cabinet on cyber and AI after attacks on Woolworths, NSW Police, six Victorian health services, Origin Energy (second attack in three days), Australia Post and Bunnings; Rockliff: 'States and territories cannot and should not bear this responsibility alone.' (The New Daily); "
             "Taylor: 'He can't just run cover here for the Chinese Communist Party.'; Tim Wilson on the trip: 'On both the metrics that have been set, I think it's a failure.' (ABC politics live 16 Dec); "
             "Woolworths CEO Amanda Bardwell: online services 'will not be restored until the new year … These services will return in stages once we know they are safe.'; shares −1.1% Wed, −11% in a month; J.P. Morgan: ~$850m–$890m lost sales (ABC markets live 16 Dec); "
             "ABS November labour force today 11:30 am AEDT; October unemployment 4.9%, highest since Oct 2021; almost 80,000 fewer employed over Sep–Oct; CBA and Westpac expect +35,000 (ABS, savings.com.au); AUD 64.26 US cents Wed ~4:20 pm; Shane Oliver (AMP): 55% chance of a 'mild recession' next year (ABC); "
             "antisemitism royal commission (Virginia Bell) final report to Albanese Fri 18 Dec (Wisevoter); Newspoll 14 Dec Labor 25% (record low), Coalition 26, One Nation 26 (InDaily). "
             "Opinion: Michael de Percy, 'Albanese gets global grilling while Australians eat cake' (The Spectator Australia, Flat White, 16 Dec): 'Political leadership is mostly about turning up.'; the no-domestic-questions-abroad convention; US Energy Secretary Chris Wright disputed his renewables figure; Trump rejected his AI guardrails; absent for the Bondi anniversary and the cyber crisis; Taylor now preferred PM. "
             "Iran: Rezaei (SNSC): 'The first order to break the blockade has been issued to the armed forces'; Brig. Gen. Pourdastan: 'preemptive operations against American vessels may be carried out in the near future' (Al Arabiya 16 Dec); CENTCOM: 170 commercial vessels redirected since July (Al Jazeera); "
             "Bessent: 'For the first time in 47 years, Iran will lose ALL oil income by the end of the month.'; Trump: 'They have no oil, they have no money, they have inflation.' (Fox News); Eisenkot to meet Trump at Mar-a-Lago in the week of 21 Dec, day unconfirmed (Siasat / AP, SCMP); Brent $84.01 at 04:15 GMT Wed after a four-month low Tue (Gulf News). "
             "G20: the 'Doral Declaration' adopted by 19 of 21 members plus 17 invited countries, China signed, Brazil refused, South Africa not invited; first G20 without a unanimous declaration (Latin Times, SBS); Trump–Xi dinner ~2.5 hours; no truce extension announced, the truce expires 10 Jan 2027. "
             "Ukraine: POW swap stage 2 Wed 16 Dec, 502 for 502, 1,002 each so far, ~700 more each expected before the year's end; Azovstal / Mariupol defenders, some held since 2022, youngest 21; Zelensky: 'We are working 24/7 to bring all Ukrainians home to their families and loved ones'; Budanov: 'This is the largest exchange…'; Kushner: 'Nobody's been able to do it in five years.' (Meduza, Kyiv Post, Ukrinform); "
             "holiday truces 24–26 Dec, 31 Dec–2 Jan, 6–8 Jan, 48 h each; Witkoff and Kushner discussed recording violations; night to Wed: 140 drones + ballistic missiles, 116 drones down, no ballistic missile intercepted (Censor.net); past day 15 killed (7 in Kyiv), 58+ injured incl. 8 children (Kyiv Independent via Yahoo). "
             "Today in history: 17 Dec 1903, the Wright brothers at Kill Devil Hills near Kitty Hawk: 10:35 am, Orville, 12 s, 120 ft; four flights, the longest Wilbur 59 s, 852 ft; five witnesses; Dayton bicycle shop; telegram 'Success four flights Thursday morning all against a twenty-one mile wind…' (NPS, NASA, Library of Congress, Wright State University Libraries). "
             "Good news: Jude Baker, 14, Summerville, Georgia, Ewing sarcoma at 12, used his Make-A-Wish to give 300+ homeless people backpacks, sleeping bags and hot meals; 'It doesn't have to come from a wish … You can help, too.'; a GoFundMe for a family trip, ~1,400 donors, nearly the $65,000 goal (Good News Network 15 Dec). "
             "Grammar of the day: war / hatte. Exam ear: an announcement in an aviation museum. Every line in English, then German; then all the German again. "
             "Sources: Bureau of Meteorology; The New Daily; ABC; ABS; savings.com.au; InDaily; Wisevoter; The Spectator Australia; Al Arabiya; Al Jazeera; Fox News; Arab News / Reuters; Gulf News; Siasat / AP; SCMP; Latin Times; SBS; Meduza; Kyiv Post; Ukrinform; Censor.net; Yahoo / Kyiv Independent; NPS; NASA; Library of Congress; Wright State University Libraries; Good News Network."),
 "lines": L,
}

# target words: NO card first answered on the 4 am days 16–17 Dec (his last answer 16 Dec 21:44), so his most missed cards of the last 7 days.
TARGETS = {
 "verlieren": r"\bverl(ie|ier)(re|r)?n?\b|\bverliert\b|\bverloren\b", "retten": r"\b(ge)?rett(et|en|e)\b", "die Sorge": r"\bsorgen?\b",
 "verschwinden": r"\bverschw(i|u)nd(et|en|e)?\b", "sich vorstellen": r"\bstellen sie sich\b.*?\bvor\b|\bvorstellen\b",
 "fallen": r"\b(ge)?fallen\b|\bfällt\b", "reichen": r"\b(ge)?reich(t|en)\b", "sonst": r"\bsonst\b", "wahr": r"\bwahre?\b",
 "ist gewesen": r"\bgewesen\b", "sich erinnern": r"\berinnern\b", "vorbei": r"\bvorbei\b", "versuchen": r"\bversuch(t|en|e)\b",
 "der Fehler": r"\bfehler\b", "hatte": r"\bhatte(n|st)?\b", "der Erfolg": r"\berfolg\b", }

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
        n = len(re.findall(rx, txt, re.I))
        print(f"  {k}: {n}", end=';')
        if n < 3: low.append(k)
    print("\nTARGETS UNDER 3:", low)
    if low: raise SystemExit("target words under 3")
