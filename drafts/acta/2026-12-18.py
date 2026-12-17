# Ex Ōre Equī · Deutsch · Freitag 18 Dezember 2026. Free voices (Jenny + Thorsten). English → German on every line, then all the German again.
# Level: from 11 Dec = A2 (wenn, relative clauses, werden future). Grammar of the day (Friday): the future with werden.
# Sources (read 18 Dec 2026, early morning, Canberra): Bureau of Meteorology (O'Connor, The Rocks, East Melbourne, Brisbane City, North Perth,
# Thebarton, North Hobart, Berrimah) · ABS, The Nightly, Investing.com, investinglive, Yahoo Finance, ABC, Australian Jewish News, J-Wire,
# The New Daily · IPA (opinion) · The New Arab / Reuters, Al-Monitor, GV Wire, Arab News, Gulf News, Tasnim, The Defense Post, Fox News, Al Jazeera (Iran, oil) ·
# h.ua, Kyiv Post, Kyiv Independent, Ukrinform (Ukraine) · Al Jazeera, Yahoo, 
# History.com, CBS News, TodayIFoundOut (history) · ABC News (good news).
import json, re
L = []
def en(t): L.append(['en', t])
def p1(t): L.append(['p1', t])
def pl(e, t): L.append(['pl', e, t])
def spl(e, t): L.append(['spl', e, t])
def p1pl(e, t): L.append(['p1pl', e, t])

# ---------------- opening ----------------
spl("Hello, listeners. This is the news, straight from the horse's mouth.", "Hallo, liebe Hörer. Hier sind die Nachrichten, direkt vom Pferd.")
pl("Today is Friday, the eighteenth of December, 2026.", "Heute ist Freitag, der achtzehnte Dezember zweitausendsechsundzwanzig.")
pl("First the weather. Then Australia: the jobs, a report for the nation, Woolworths, and an opinion.", "Zuerst das Wetter. Dann Australien: die Jobs, ein Bericht für die Nation, Woolworths und eine Meinung.")
pl("Then the world, history, and a dog with a secret.", "Dann die Welt, die Geschichte und eine Hündin mit einem Geheimnis.")

# ---------------- weather ----------------
en("Weather. Canberra: 14 to 29, partly cloudy, an east wind. Saturday 13 to 28.")
spl("The weather.", "Das Wetter.")
pl("Today in Canberra: partly cloudy. In the morning fourteen degrees, in the afternoon twenty-nine degrees.", "Heute in Canberra: teils bewölkt. Am Morgen vierzehn Grad, am Nachmittag neunundzwanzig Grad.")
pl("Rain: only ten per cent. Wind from the east.", "Regen: nur zehn Prozent. Wind aus Osten.")
pl("Tomorrow, Saturday: thirteen to twenty-eight degrees, partly cloudy. Yesterday thirty-seven degrees. The heat has gone.", "Morgen, am Samstag: dreizehn bis achtundzwanzig Grad, teils bewölkt. Gestern siebenunddreißig Grad. Die Hitze ist gegangen.")
pl("In Sydney twenty-five degrees and clouds, perhaps showers. In Melbourne only twenty degrees and clouds.", "In Sydney fünfundzwanzig Grad und Wolken, vielleicht Schauer. In Melbourne nur zwanzig Grad und Wolken.")
pl("In Brisbane thirty-three degrees and perhaps showers. In Perth thirty-four degrees, sun and clouds.", "In Brisbane dreiunddreißig Grad und vielleicht Schauer. In Perth vierunddreißig Grad, Sonne und Wolken.")
pl("In Adelaide thirty degrees and sun. In Hobart twenty-three degrees. In Darwin thirty-five degrees and probably a thunderstorm.", "In Adelaide dreißig Grad und Sonne. In Hobart dreiundzwanzig Grad. In Darwin fünfunddreißig Grad und wahrscheinlich ein Gewitter.")
pl("Yesterday the horse drank a whole bucket of water. Today it drinks only half. The other half is for the flies. They have earned it.", "Gestern hat das Pferd einen ganzen Eimer Wasser getrunken. Heute trinkt es nur die Hälfte. Die andere Hälfte ist für die Fliegen. Sie haben sie verdient.")

# ---------------- Australia: jobs ----------------
en("Australia. Unemployment falls to 4.8 per cent. 18,000 more jobs, but 42,000 fewer full-time jobs.")
spl("Australia.", "Australien.")
pl("Do you remember? Yesterday we said: at half past eleven the new jobs figures come. Today: the figures are here.", "Erinnern Sie sich? Gestern haben wir gesagt: Um halb zwölf kommen die neuen Zahlen zu den Jobs. Heute: Die Zahlen sind da.")
pl("Unemployment has fallen to four point eight per cent. In October it was four point nine per cent. Eighteen thousand more people have a job.", "Die Arbeitslosigkeit ist auf vier Komma acht Prozent gefallen. Im Oktober war sie bei vier Komma neun Prozent. Achtzehntausend Menschen mehr haben einen Job.")
pl("The economists thought: it stays at four point nine. It did not stay there.", "Die Ökonomen haben gedacht: Sie bleibt bei vier Komma neun. Sie ist nicht dort geblieben.")
pl("But forty-two thousand full-time jobs have been lost. Part-time jobs: sixty thousand more. Part-time has helped.", "Aber zweiundvierzigtausend Vollzeitjobs sind verloren gegangen. Teilzeitjobs: sechzigtausend mehr. Die Teilzeit hat geholfen.")
pl("A horse in part-time? Possible. But it still eats full-time.", "Ein Pferd in Teilzeit? Möglich. Aber es frisst trotzdem in Vollzeit.")
pl("Chalmers says: unemployment is up since the start of the year, but below the historical average.", "Chalmers sagt: Die Arbeitslosigkeit ist seit Jahresbeginn gestiegen, aber sie liegt unter dem historischen Durchschnitt.")
pl("And Shane Oliver, from the bank AMP, thinks: unemployment will rise to five point seven five per cent. A worry.", "Und Shane Oliver von der Bank AMP denkt: Die Arbeitslosigkeit wird auf fünf Komma sieben fünf Prozent steigen. Eine Sorge.")
pl("Once more: unemployment has fallen to four point eight per cent.", "Noch einmal: Die Arbeitslosigkeit ist auf vier Komma acht Prozent gefallen.")

# ---------------- Australia: royal commission ----------------
en("The royal commission on antisemitism hands over its final report today, one year after Bondi.")
spl("A report for the nation.", "Ein Bericht für die Nation.")
pl("Yesterday we said: on the eighteenth of December the final report on antisemitism comes. Today is the eighteenth of December.", "Gestern haben wir gesagt: Am achtzehnten Dezember kommt der Abschlussbericht zu Antisemitismus. Heute ist der achtzehnte Dezember.")
pl("The commission of inquiry presents its final report today. Virginia Bell hands it to the Governor-General, Sam Mostyn.", "Die Untersuchungskommission präsentiert heute ihren Abschlussbericht. Virginia Bell gibt ihn der Generalgouverneurin, Sam Mostyn.")
pl("Then the cabinet meets. Probably around midday the prime minister will speak to the press.", "Dann trifft sich das Kabinett. Wahrscheinlich gegen Mittag wird der Premierminister mit der Presse sprechen.")
pl("Has the nation read the report? Not yet. Today it goes online, with gaps.", "Hat die Nation den Bericht gelesen? Noch nicht. Heute geht er online, mit Lücken.")
pl("Michele Goldman, from the NSW Jewish Board of Deputies, says: the real test will be what happens next.", "Michele Goldman vom Jewish Board of Deputies in New South Wales sagt: Der echte Test wird sein: Was passiert danach?")
pl("Once more: today the commission presents its report to the nation.", "Noch einmal: Heute präsentiert die Kommission ihren Bericht für die Nation.")

# ---------------- Australia: Woolworths ----------------
en("Woolworths: the boss says recovery will be 'a marathon'. A seller claims data on 10.3 million customers.")
spl("And Woolworths.", "Und Woolworths.")
pl("The Woolworths online shop has stayed offline. The boss, Amanda Bardwell, says to her staff: this is going to be a marathon.", "Der Online-Shop von Woolworths ist offline geblieben. Die Chefin, Amanda Bardwell, sagt zu ihren Mitarbeitern: Das wird ein Marathon.")
pl("And: it is 2026, but in many ways we are working like 1980.", "Und: Es ist zweitausendsechsundzwanzig, aber in vielen Dingen arbeiten wir wie neunzehnhundertachtzig.")
pl("1980? For a horse that is modern. A horse works like 1880. And it works.", "Neunzehnhundertachtzig? Für ein Pferd ist das modern. Ein Pferd arbeitet wie achtzehnhundertachtzig. Und es funktioniert.")
pl("A seller on the internet says: he has private data on ten point three million customers. Price: one hundred to two hundred thousand US dollars.", "Ein Verkäufer im Internet sagt: Er hat private Daten von zehn Komma drei Millionen Kunden. Preis: hundert- bis zweihunderttausend US-Dollar.")
pl("A court has stopped that for now. Today Woolworths is in court again.", "Ein Gericht hat das vorerst gestoppt. Heute ist Woolworths wieder vor Gericht.")

# ---------------- opinion ----------------
en("Opinion: Adam Creighton, chief economist at the Institute of Public Affairs: 'Migration smashes another government forecast'.")
spl("Now: an opinion.", "Jetzt: eine Meinung.")
pl("This is the opinion of Adam Creighton from the Institute of Public Affairs. The title: migration beats the government's forecast again.", "Das ist die Meinung von Adam Creighton vom Institute of Public Affairs. Der Titel: Die Migration schlägt wieder die Prognose von der Regierung.")
pl("New figures from the ABS: in the last financial year two hundred and eighty-six thousand more people came to Australia than left.", "Neue Zahlen vom ABS: Im letzten Finanzjahr sind zweihundertsechsundachtzigtausend Menschen mehr nach Australien gekommen als gegangen.")
pl("The government wanted two hundred and thirty-five thousand. In four years: one point five six million. The forecast was nine hundred and forty thousand.", "Die Regierung wollte zweihundertfünfunddreißigtausend. In vier Jahren: eins Komma fünf sechs Millionen. Die Prognose war neunhundertvierzigtausend.")
pl("Creighton has read the new figures and writes: the difference is more than all of Tasmania. Tasmania has about five hundred and eighty thousand people.", "Creighton hat die neuen Zahlen gelesen und schreibt: Der Unterschied ist mehr als ganz Tasmanien. Tasmanien hat rund fünfhundertachtzigtausend Menschen.")
pl("His opinion: more people make the economy bigger, but only on paper. And the cities are full.", "Seine Meinung: Mehr Menschen machen die Wirtschaft größer, aber nur auf dem Papier. Und die Städte sind voll.")
pl("More horses on the racetrack do not make the race faster. Only the queue at the start longer.", "Mehr Pferde auf der Rennbahn machen das Rennen nicht schneller. Nur die Schlange am Start länger.")

# ---------------- Iran ----------------
en("Iran: at least eight tankers hit in one day, the most since the war began in February. Oil rises over 3 per cent.")
spl("The world. First, Iran.", "Die Welt. Zuerst der Iran.")
pl("Do you remember? Yesterday we said: Iran wants to break the blockade. Today: new attacks on tankers.", "Erinnern Sie sich? Gestern haben wir gesagt: Der Iran will die Blockade durchbrechen. Heute: neue Angriffe auf Tanker.")
pl("Reuters reports: in one day attacks hit at least eight tankers, more than on any day since February. According to sources, it was Iran.", "Reuters meldet: An einem Tag haben Angriffe mindestens acht Tanker getroffen, mehr als an jedem anderen Tag seit Februar. Laut Quellen war es der Iran.")
pl("The Revolutionary Guard says: a new phase for control in the Strait of Hormuz has begun.", "Die Revolutionsgarde sagt: Eine neue Phase für die Kontrolle in der Straße von Hormus hat begonnen.")
pl("A new phase for control. Every young horse says that too, the first time it throws its rider. The control then mostly lasts three seconds.", "Eine neue Phase für die Kontrolle. Das sagt auch jedes junge Pferd, wenn es zum ersten Mal seinen Reiter abwirft. Die Kontrolle dauert dann meistens drei Sekunden.")
pl("An Iranian general says: the blockade must go, and we have taken the first steps.", "Ein iranischer General sagt: Die Blockade muss weg, und wir haben die ersten Schritte gemacht.")
pl("And America? The US treasury secretary, Scott Bessent, says: this regime is dead, but now they know it.", "Und Amerika? Der US-Finanzminister Scott Bessent sagt: Dieses Regime ist tot, aber jetzt wissen sie es.")
pl("The oil price rises. Brent on Thursday at ten to eleven, American time: eighty-eight dollars eighty-six. Three per cent more.", "Der Ölpreis steigt. Brent am Donnerstag um zehn vor elf, amerikanische Zeit: achtundachtzig Dollar sechsundachtzig. Drei Prozent mehr.")
pl("Once more: in one day attacks hit at least eight tankers.", "Noch einmal: An einem Tag haben Angriffe mindestens acht Tanker getroffen.")

# ---------------- Ukraine ----------------
en("Ukraine: Trump: 2,004 prisoners home, the largest exchange of the war. 700 more from each side by the new year.")
spl("Now Ukraine.", "Jetzt die Ukraine.")
pl("Yesterday we said: five hundred and two for five hundred and two. Today Trump says: the prisoner exchange has brought two thousand and four prisoners home.", "Gestern haben wir gesagt: Fünfhundertzwei für fünfhundertzwei. Heute sagt Trump: Der Gefangenenaustausch hat zweitausendvier Gefangene nach Hause gebracht.")
pl("One thousand and two from each side. So double: two thousand and four. The largest exchange since the start of the war.", "Eintausendzwei von jeder Seite. Also doppelt: zweitausendvier. Der größte Austausch seit Kriegsbeginn.")
pl("Trump says: a wonderful day for thousands of families. By the end of the year about seven hundred more from each side. The next phase.", "Trump sagt: ein wunderbarer Tag für Tausende Familien. Bis zum Jahresende noch rund siebenhundert von jeder Seite. Die nächste Phase.")
pl("And the ceasefires at the holidays? Peskov says: they do not cover the Black Sea.", "Und die Waffenstillstände an den Feiertagen? Peskow sagt: Sie gelten nicht für das Schwarze Meer.")
pl("Not on the water. A horse understands that. Its rule for the sea is simple: do not go in.", "Nicht auf dem Wasser. Das versteht ein Pferd. Seine Regel für das Meer ist einfach: nicht hineingehen.")
pl("But the war is not over. In the night to Thursday Russia sent one hundred and fifty-two drones. The air defence stopped one hundred and five.", "Aber der Krieg ist nicht vorbei. In der Nacht auf Donnerstag hat Russland hundertzweiundfünfzig Drohnen geschickt. Die Luftabwehr hat hundertfünf gestoppt.")
pl("In one day twelve people died, among them a child. At least seventy-three people were hurt. A brutal day.", "An einem Tag sind zwölf Menschen gestorben, darunter ein Kind. Mindestens dreiundsiebzig Menschen waren verletzt. Ein brutaler Tag.")
pl("Once more: the exchange has brought two thousand and four prisoners home. But the war stays brutal.", "Noch einmal: Der Austausch hat zweitausendvier Gefangene nach Hause gebracht. Aber der Krieg bleibt brutal.")

# ---------------- today in history ----------------
en("Today in history: 18 December 1892, Saint Petersburg: Tchaikovsky's 'The Nutcracker' is performed for the first time.")
spl("Today in history.", "Heute in der Geschichte.")
pl("The eighteenth of December 1892. Saint Petersburg, in Russia. The Mariinsky Theatre presents a new ballet: The Nutcracker. The music is by Tchaikovsky.", "Der achtzehnte Dezember achtzehnhundertzweiundneunzig. Sankt Petersburg, in Russland. Das Mariinski-Theater präsentiert ein neues Ballett: den Nussknacker. Die Musik ist von Tschaikowsky.")
pl("One critic wrote: the whole stage is full of children. Another critic wrote: you cannot call The Nutcracker a ballet at all.", "Ein Kritiker hat geschrieben: Die ganze Bühne ist voll mit Kindern. Ein anderer Kritiker hat geschrieben: Den Nussknacker kann man gar nicht Ballett nennen.")
pl("And Tchaikovsky? He wrote: the papers, as always, abused me cruelly.", "Und Tschaikowsky? Er hat geschrieben: Die Zeitungen haben mich wie immer grausam beschimpft.")
pl("Today The Nutcracker is a tradition at Christmas. Many generations of children know it.", "Heute ist der Nussknacker eine Tradition zu Weihnachten. Viele Generationen von Kindern kennen ihn.")
pl("Mice, soldiers, a king. But not one real horse. A clear mistake. Perhaps that is why the critics were so angry.", "Mäuse, Soldaten, ein König. Aber kein einziges echtes Pferd. Ein klarer Fehler. Vielleicht waren die Kritiker darum so böse.")

# ---------------- good news ----------------
en("Good news: Pepper the dachshund, from the Adelaide Hills, leads her family to her four hidden puppies.")
spl("And now, a good piece of news.", "Und jetzt eine gute Nachricht.")
pl("Pepper is a dachshund, seven years old. She lives in Littlehampton, in the Adelaide Hills, in South Australia. And she was pregnant.", "Pepper ist eine Dackelhündin, sieben Jahre alt. Sie wohnt in Littlehampton, in den Adelaide Hills, in Südaustralien. Und sie war trächtig.")
pl("On Tuesday morning Pepper disappeared. The family searched for six hours, in the heat.", "Am Dienstagmorgen ist Pepper verschwunden. Die Familie hat sechs Stunden gesucht, in der Hitze.")
pl("The next morning Pepper came home. Without the big belly!", "Am nächsten Morgen ist Pepper nach Hause gekommen. Ohne den dicken Bauch!")
pl("Pepper drank some water. Then she went with Rachel to a pile of sticks at the neighbour's. The pile was meant to be burnt.", "Pepper hat Wasser getrunken. Dann ist sie mit Rachel zu einem Haufen Holz beim Nachbarn gegangen. Den Haufen wollte man verbrennen.")
pl("Volunteers from the fire brigade helped. They brought four newborn puppies to safety.", "Freiwillige von der Feuerwehr haben geholfen. Sie haben vier neugeborene Welpen in Sicherheit gebracht.")
pl("Rachel Crawford says: I'm sure half of Littlehampton knows her name now, because we called so loudly.", "Rachel Crawford sagt: Ich bin sicher, halb Littlehampton kennt jetzt ihren Namen, weil wir so laut gerufen haben.")
pl("A dog hides four puppies in a pile of wood. A horse hides only one thing: the last apple. And that one nobody finds.", "Eine Hündin versteckt vier Welpen in einem Haufen Holz. Ein Pferd versteckt nur eins: den letzten Apfel. Und den findet niemand.")

# ---------------- grammar of the day: werden + infinitive ----------------
spl("The grammar of the day.", "Die Grammatik des Tages.")
en("Pattern of the day: the future with werden. A form of werden in second place, the infinitive at the end.")
pl("Around midday the prime minister will speak to the press.", "Gegen Mittag wird der Premierminister mit der Presse sprechen.")
pl("The real test will be: what happens next?", "Der echte Test wird sein: Was passiert danach?")
pl("By the end of the year about seven hundred more prisoners from each side will come home, says Trump.", "Bis zum Jahresende werden noch rund siebenhundert Gefangene von jeder Seite nach Hause kommen, sagt Trump.")
pl("Woolworths will only be online again in the new year.", "Woolworths wird erst im neuen Jahr wieder online sein.")
pl("Shane Oliver thinks: unemployment will rise.", "Shane Oliver denkt: Die Arbeitslosigkeit wird steigen.")
pl("The Nutcracker will stay a tradition.", "Der Nussknacker wird eine Tradition bleiben.")

# ---------------- Hörtest (exam ear) ----------------
spl("The exam ear.", "Der Hörtest.")
en("Exam ear. German only, one time. A radio tip for Saturday. Listen for the price.")
pl("Listen carefully. Afterwards comes a question. Let's go!", "Hören Sie gut zu. Nachher kommt eine Frage. Los geht's!")
p1("Und jetzt ein Tipp für Samstag: Das Tierheim am Stadtpark hat einen Tag der offenen Tür.")
p1("Sie können von zehn Uhr bis halb fünf kommen. Der Eintritt ist frei.")
p1("Viele Hunde und Katzen suchen ein neues Zuhause.")
p1("Kaffee und Kuchen kosten zusammen drei Euro fünfzig. Das Geld bekommen die Tiere.")
p1("Und bitte bringen Sie Ihren eigenen Hund nicht mit. Vielen Dank!")
pl("Question: how much do coffee and cake cost?", "Frage: Wie viel kosten Kaffee und Kuchen?")
pl("Answer: three euros fifty, together. And entry is free. Were you right?", "Antwort: drei Euro fünfzig, zusammen. Und der Eintritt ist frei. Hatten Sie recht?")

# ---------------- recap ----------------
spl("In short.", "Kurz gesagt.")
pl("Unemployment has fallen to four point eight per cent. The economists thought: four point nine.", "Die Arbeitslosigkeit ist auf vier Komma acht Prozent gefallen. Die Ökonomen haben gedacht: vier Komma neun.")
pl("Today the commission presents its report. The nation has not read it yet.", "Heute präsentiert die Kommission ihren Bericht. Die Nation hat ihn noch nicht gelesen.")
pl("In one day attacks hit at least eight tankers. Iran speaks of a new phase.", "An einem Tag haben Angriffe mindestens acht Tanker getroffen. Der Iran spricht von einer neuen Phase.")
pl("The exchange has brought two thousand and four prisoners home.", "Der Austausch hat zweitausendvier Gefangene nach Hause gebracht.")
pl("The Nutcracker is a tradition. Its first critics wrote: that is no ballet.", "Der Nussknacker ist eine Tradition. Seine ersten Kritiker haben geschrieben: Das ist kein Ballett.")
pl("Pepper drank water and then went to her puppies.", "Pepper hat Wasser getrunken und ist dann zu ihren Welpen gegangen.")

# ---------------- words of the day ----------------
spl("The words of the day. Let's go!", "Die Wörter des Tages. Los geht's!")
pl("has gone", "ist gegangen")
pl("The heat has gone.", "Die Hitze ist gegangen.")
pl("has stayed", "ist geblieben")
pl("The online shop has stayed offline.", "Der Online-Shop ist offline geblieben.")
pl("has thought", "hat gedacht")
pl("The economists thought: four point nine.", "Die Ökonomen haben gedacht: vier Komma neun.")
pl("has helped", "hat geholfen")
pl("Volunteers from the fire brigade helped.", "Freiwillige von der Feuerwehr haben geholfen.")
pl("has brought", "hat gebracht")
pl("They brought four puppies to safety.", "Sie haben vier Welpen in Sicherheit gebracht.")
pl("has drunk", "hat getrunken")
pl("Pepper drank water.", "Pepper hat Wasser getrunken.")
pl("has written", "hat geschrieben")
pl("Tchaikovsky wrote: the papers abused me.", "Tschaikowsky hat geschrieben: Die Zeitungen haben mich beschimpft.")
pl("double", "doppelt")
pl("One thousand and two from each side. So double: two thousand and four.", "Eintausendzwei von jeder Seite. Also doppelt: zweitausendvier.")
pl("private", "privat")
pl("Private data on ten point three million customers.", "Private Daten von zehn Komma drei Millionen Kunden.")
pl("brutal", "brutal")
pl("A brutal day.", "Ein brutaler Tag.")

# ---------------- close ----------------
pl("That was the news, straight from the horse's mouth. Goodbye, listeners. See you tomorrow.", "Das waren die Nachrichten, direkt vom Pferd. Auf Wiederhören, liebe Hörer. Bis morgen.")
p1pl("Now everything again, in German only.", "Jetzt alles noch einmal, nur auf Deutsch.")

JOB = "jobs/0118-news-2026-12-18.json"
job = {
 "type": "news", "lang": "de", "voice_de": "de_DE-thorsten-medium", "speed_de": 1.0,
 "date": "2026-12-18", "music": "v5",
 "title": "Ex Ōre Equī · Deutsch · Freitag (Fri 18 Dec 2026)",
 "summary": ("Canberra: 14–29°, partly cloudy, rain 10%, easterly winds 20–30 km/h, no thunderstorm (BOM O'Connor, issued 5:01 am Fri). Saturday 13–28°, partly cloudy, 10%. "
             "Sydney 25 (cloudy, showers likely late), Melbourne 20 (cloudy), Brisbane 33 (partly cloudy, showers), Perth 34 (partly cloudy, showers), Adelaide 30 (sunny), Hobart 23 (partly cloudy), Darwin 35 (thunderstorm likely) (BOM place pages; Sydney, Melbourne, Brisbane, Adelaide and Darwin issued 17 Dec). "
             "Australia: ABS November labour force (Thu 17 Dec 11:30 am): unemployment 4.8% (from 4.9%), +18,000 employed after two months of falls, full-time −42,000, part-time +60,000, participation 66.5%; ABS's Sean Crick: '18,000 more employed people this month, after employment fell for two months in a row' (ABS); economists expected the rate to hold at 4.9%; The Nightly preview: +35,000 expected (Investing.com +23,000); "
             "Chalmers: unemployment 'up since the start of the year but below historical averages' (The Nightly); Shane Oliver (AMP): 55% chance of a mild recession, unemployment to 5.75% (Yahoo Finance). "
             "Antisemitism royal commission (Virginia Bell): final report 'set to' be delivered today to Governor-General Sam Mostyn; findings on the attack withheld to protect the trial of the surviving gunman; flagged recommendations on social media takedowns, terror security, universities; tabled online with redactions, cabinet meets, PM's press conference likely around lunchtime; Michele Goldman (NSW Jewish Board of Deputies): 'The real test of this Royal Commission will be what happens next.' (ABC, Australian Jewish News). "
             "Woolworths: Bardwell to staff: 'This is going to be a marathon… Full operational recovery will take many months.' / 'It's 2026, but in many ways, we're operating like its 1980.'; online back in the new year in stages; seller 'KrimCo' advertises data on 10.3 million customers for US$100,000–200,000; NSW Supreme Court interim injunction 13 Dec; back in court today (ABC). "
             "Opinion: Adam Creighton (IPA chief economist), 'Migration smashes another government forecast' (IPA, 17 Dec): NOM 286,410 in 2025-26 vs a 235,000 target; 1.56m over four years vs 940,000 forecast; the excess is 'more than the entire population of Tasmania (roughly 580,000)'; 'a larger population as a shortcut to increasing the size of the economy on paper'. "
             "Iran: Reuters: at least 8 tankers hit in 24 hours, the most in a single day since the war began in February, attributed by sources to Iran (The New Arab, Al-Monitor); Fujairah: drones hit 3 tankers, 1 crew member hurt (GV Wire); UKMTO: a tanker struck by an unknown projectile while crossing Hormuz; IRGC: 'new chapter in the management, intelligent monitoring, and control of maritime traffic' (Tasnim, The Defense Post); "
             "Pourdastan: 'the blockade must be broken, and we have taken the initial steps' (Arab News); Bessent: 'this regime is dead, but now they know it' (Gulf News); Brent $88.86 (+3.11%) at 10:50 am EST Thu (GV Wire); Eisenkot at Mar-a-Lago in the week of 20 Dec, no exact date (Al Jazeera). "
             "Ukraine: Trump: 'Over two days, 2,004 prisoners returned home in the largest prisoner exchange since the beginning of the war', 'wonderful day for thousands of families', ~700 more each by the year's end (h.ua); night to 17 Dec: 152 drones, 105 down (Kyiv Post); past day 12 killed incl. a child, 73+ injured (Kyiv Independent); Kharkiv man pulled alive from rubble after 21+ hours; seven oblasts without power; Peskov: the holiday truce does not cover the Black Sea (Kyiv Independent). "
             "Today in history: 18 Dec 1892, The Nutcracker premieres at the Mariinsky Theatre, St Petersburg, with Iolanta; Petipa ill, Lev Ivanov took over; from Hoffmann's 1816 'The Nutcracker and the Mouse King'; a critic: 'the entire stage is filled with children'; another: 'The Nutcracker cannot in any event be called a ballet'; Tchaikovsky: 'The papers, as always, reviled me cruelly.' (History.com, CBS, TodayIFoundOut). "
             "Good news: Pepper, a 7-year-old pregnant dachshund from Littlehampton (Adelaide Hills), went missing Tue 15 Dec; a 6-hour search in neck-high grass; next morning she came home without her belly, drank water and led Rachel Crawford to a pile of sticks on a neighbouring property meant to be burnt; Littlehampton CFS volunteers recovered 4 newborn puppies; 'I'm sure half of Littlehampton have learnt her name just from us yelling.' (ABC 16 Dec). "
             "Grammar of the day: the future with werden. Exam ear: a radio tip for an animal shelter open day. Every line in English, then German; then all the German again. "
             "Sources: Bureau of Meteorology; ABS; The Nightly; Investing.com; Yahoo Finance; ABC; Australian Jewish News; J-Wire; IPA; The New Arab; Al-Monitor; GV Wire; Tasnim; The Defense Post; Arab News; Gulf News; Al Jazeera; h.ua; Kyiv Post; Kyiv Independent; History.com; CBS News; TodayIFoundOut."),
 "lines": L,
}

# target words: cards first answered on the 4 am days 17–18 Dec (35; his last answer 17 Dec 22:15); 15 with a natural place.
TARGETS = {
 "ist gegangen": r"\bgegangen\b", "ist geblieben": r"\bgeblieben\b", "hat gedacht": r"\bgedacht\b", "hat geholfen": r"\bgeholfen\b",
 "hat gebracht": r"\bgebracht\b", "hat getrunken": r"\bgetrunken\b", "hat geschrieben": r"\bgeschrieben\b", "hat gelesen": r"\bgelesen\b",
 "brutal": r"\bbrutale?[rsnm]?\b", "privat": r"\bprivate?[rsnm]?\b", "die Tradition": r"\btradition(en)?\b",
 "die Nation": r"\bnation(en)?\b", "die Phase": r"\bphasen?\b", "doppelt": r"\bdoppelt\b", "präsentieren": r"\bpräsentier(t|en|e)\b", }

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
