# Ex Ōre Equī · Deutsch · Samstag 26 Dezember 2026 (zweiter Weihnachtstag, Boxing Day). Free voices (Jenny + Thorsten). English → German on every line, then all the German again.
# Level: from 11 Dec = A2 (wenn, relative clauses, werden future). Grammar of the day (Saturday): separable verbs.
# Sources (read 26 Dec 2026, early morning, Canberra): see the job summary.
import json, re
L = []
def en(t): L.append(['en', t])
def p1(t): L.append(['p1', t])
def pl(e, t): L.append(['pl', e, t])
def spl(e, t): L.append(['spl', e, t])
def p1pl(e, t): L.append(['p1pl', e, t])

# ---------------- opening ----------------
spl("Hello, listeners. This is the news, straight from the horse's mouth.", "Hallo, liebe Hörer. Hier sind die Nachrichten, direkt vom Pferd.")
pl("Today is Saturday, the twenty-sixth of December, 2026. Today is the second day of Christmas; in Australia: Boxing Day.", "Heute ist Samstag, der sechsundzwanzigste Dezember zweitausendsechsundzwanzig. Heute ist der zweite Weihnachtstag, in Australien: Boxing Day.")
pl("First the weather. Then Australia: the sales, the hackers, sport and an opinion.", "Zuerst das Wetter. Dann Australien: der Schlussverkauf, die Hacker, Sport und eine Meinung.")
pl("Then the world, the first race to Hobart, and two small fighters.", "Dann die Welt, die erste Regatta nach Hobart und zwei kleine Kämpfer.")

# ---------------- weather ----------------
en("Weather. Canberra: 10 to 25, showers and thunderstorms. Tomorrow 12 to 25.")
spl("The weather.", "Das Wetter.")
pl("In the morning ten degrees, in the afternoon twenty-five degrees. Cloudy.", "Am Morgen zehn Grad, am Nachmittag fünfundzwanzig Grad. Bewölkt.")
pl("Chance of rain: ninety per cent, four to twenty millimetres. In the afternoon and in the evening probably thunderstorms.", "Regen: neunzig Prozent, vier bis zwanzig Millimeter. Am Nachmittag und am Abend wahrscheinlich Gewitter.")
pl("Tomorrow, Sunday: twelve to twenty-five degrees, partly cloudy. Chance of rain: fifty per cent.", "Morgen, am Sonntag: zwölf bis fünfundzwanzig Grad, teilweise bewölkt. Regen: fünfzig Prozent.")
pl("In Sydney twenty-five degrees and showers. Maybe a thunderstorm comes, maybe a dangerous one. And the waves are big.", "In Sydney fünfundzwanzig Grad und Schauer. Vielleicht kommt ein Gewitter, vielleicht ein gefährliches. Und die Wellen sind hoch.")
pl("In Melbourne twenty-three degrees, clouds and showers. In Hobart twenty-two degrees, partly cloudy.", "In Melbourne dreiundzwanzig Grad, Wolken und Schauer. In Hobart zweiundzwanzig Grad, teilweise bewölkt.")
pl("In Brisbane thirty-one degrees and a lot of sun. In Adelaide twenty-eight degrees, in Perth twenty-nine degrees, both with sun.", "In Brisbane einunddreißig Grad und viel Sonne. In Adelaide achtundzwanzig Grad, in Perth neunundzwanzig Grad, beide mit Sonne.")
pl("In a thunderstorm a horse needs only two things: a dry stable and dry hay. And maybe a third: more hay.", "Bei Gewitter braucht ein Pferd nur zwei Dinge: einen trockenen Stall und trockenes Heu. Und vielleicht noch ein drittes: mehr Heu.")

# ---------------- Australia: Boxing Day + hackers ----------------
en("Australia: a record Boxing Day. And a new hack.")
spl("Australia.", "Australien.")
pl("Today is the big day of the sales. Many Australians go shopping today.", "Heute ist der große Tag vom Schlussverkauf. Viele Australier kaufen heute ein.")
pl("Although prices are rising, the retail council expects a record: one billion six hundred and forty million dollars, in one day.", "Obwohl die Preise steigen, erwartet der Handelsverband einen Rekord: eine Milliarde sechshundertvierzig Millionen Dollar, an einem Tag.")
pl("That is three point six per cent more than last year, but less than inflation.", "Das sind drei Komma sechs Prozent mehr als letztes Jahr, aber weniger als die Inflation.")
pl("One billion six hundred and forty million dollars. That is money like hay (German for loads of money). But for hay nobody spends a cent today.", "Eine Milliarde sechshundertvierzig Millionen Dollar. Das ist Geld wie Heu. Aber für Heu gibt heute niemand einen Cent aus.")
pl("Yesterday we said: the opposition says: the government is asleep at the wheel. The reason: the hackers.", "Gestern haben wir gesagt: Die Opposition sagt: Die Regierung schläft am Steuer. Der Grund: die Hacker.")
pl("Today: a new hack. The fashion label Supré says: hackers have stolen card details and personal data.", "Heute: ein neuer Hack. Die Modemarke Supré sagt: Hacker haben Kartendaten und persönliche Daten gestohlen.")
pl("Up to thirty-two thousand four hundred and sixty-two customers may be affected.", "Bis zu zweiunddreißigtausendvierhundertzweiundsechzig Kunden sind vielleicht betroffen.")
pl("And many agencies have taken some online services offline until the fourth of January. Woolworths online comes back only in the new year, step by step.", "Und viele Behörden haben einige Online-Dienste bis zum vierten Januar vom Netz genommen. Woolworths online kommt erst im neuen Jahr zurück, Schritt für Schritt.")
pl("A horse has no credit card. That is why it is not afraid of hackers. Only afraid for its oats.", "Ein Pferd hat keine Kreditkarte. Deshalb hat es keine Angst vor Hackern. Nur Angst um seinen Hafer.")

# ---------------- sport ----------------
en("Sport: the Boxing Day Test begins today. And 92 yachts sail to Hobart.")
spl("Sport.", "Sport.")
pl("Yesterday we said: Mitchell Starc is out. Today at half past ten the Boxing Day Test begins in Melbourne.", "Gestern haben wir gesagt: Mitchell Starc fällt aus. Heute um halb elf fängt der Boxing-Day-Test in Melbourne an.")
pl("It is the third of four Tests. New Zealand leads one to nil.", "Es ist der dritte von vier Tests. Neuseeland führt eins zu null.")
pl("In the Australian team there are four changes. Captain Pat Cummins and Josh Hazlewood are back.", "Im australischen Team gibt es vier Änderungen. Kapitän Pat Cummins und Josh Hazlewood sind wieder da.")
pl("A Test lasts five days, and at the end maybe nobody wins. A horse race lasts two minutes, and somebody always wins. And then there are oats.", "Ein Test dauert fünf Tage, und am Ende gewinnt vielleicht niemand. Ein Pferderennen dauert zwei Minuten, und immer gewinnt jemand. Und dann gibt es Hafer.")
pl("Also today, at one o'clock: the yacht race from Sydney to Hobart. Ninety-two yachts are at the start.", "Auch heute, um ein Uhr: die Segelregatta von Sydney nach Hobart. Zweiundneunzig Jachten sind am Start.")
pl("The course is six hundred and twenty-eight nautical miles long. The favourite: Tribeca LOYAL.", "Die Strecke ist sechshundertachtundzwanzig Seemeilen lang. Der Favorit: Tribeca LOYAL.")
pl("And the weather service warns: maybe thunderstorms, and waves of two and a half to three and a half metres.", "Und der Wetterdienst warnt: vielleicht Gewitter, und Wellen von zweieinhalb bis dreieinhalb Metern.")
pl("Waves of three and a half metres? A horse has a simple plan for that: it stays in Sydney.", "Wellen von dreieinhalb Metern? Ein Pferd hat dafür einen einfachen Plan: Es bleibt in Sydney.")

# ---------------- opinion ----------------
en("Opinion: Samson Sternhell and W. R. Church, The Spectator Australia.")
spl("Now: an opinion.", "Jetzt: eine Meinung.")
pl("This is the opinion of Samson Sternhell and W. R. Church in The Spectator Australia. The title: A Baltic Christmas, and the crimes we forgot.", "Das ist die Meinung von Samson Sternhell und W. R. Church in The Spectator Australia. Der Titel: Ein baltisches Weihnachten und die Verbrechen, die wir vergessen haben.")
pl("Christmas Eve 1989: the Soviet congress condemned the secret part of the pact between Hitler and Stalin. The pact was from the year 1939.", "Heiligabend neunzehnhundertneunundachtzig: Der sowjetische Kongress hat den geheimen Teil vom Pakt zwischen Hitler und Stalin verurteilt. Der Pakt war aus dem Jahr neunzehnhundertneununddreißig.")
pl("In Estonia the Soviet occupation brought terror and deportations. In March 1949 the Soviet Union deported more than twenty thousand Estonians, mostly women and children.", "In Estland hat die sowjetische Besatzung Terror und Deportationen gebracht. Im März neunzehnhundertneunundvierzig hat die Sowjetunion mehr als zwanzigtausend Esten deportiert, vor allem Frauen und Kinder.")
pl("The authors think: the West remembers the crimes of the Nazis much better than the crimes of the Soviets.", "Die Autoren meinen: Der Westen erinnert sich an die Verbrechen von den Nazis viel besser als an die Verbrechen von den Sowjets.")
pl("And today? the Russian war against Ukraine follows the same old pattern, they think. Whoever gives in to an empire gets more aggression as a consequence.", "Und heute? Der russische Krieg gegen die Ukraine folgt dem gleichen alten Muster, meinen sie. Wer einem Imperium nachgibt, bekommt als Folge mehr Aggression.")
pl("A horse, by the way, remembers everything: who gives it oats, and who takes the oats away.", "Ein Pferd merkt sich übrigens alles: wer ihm Hafer gibt, und wer ihm den Hafer wegnimmt.")

# ---------------- Iran ----------------
en("Iran: Trump: we control everything. Bessent: Iran is lying about the mines.")
spl("The world. First, Iran.", "Die Welt. Zuerst der Iran.")
pl("Yesterday we said: Trump says: nothing is urgent.", "Gestern haben wir gesagt: Trump sagt: Nichts ist dringend.")
pl("On Christmas Eve Trump made Christmas calls, also to soldiers abroad. On the calls he said: we control the oil in Iran. We control the Strait of Hormuz. We control everything in Iran.", "An Heiligabend hat Trump Weihnachtsanrufe gemacht, auch bei Soldaten im Ausland. Dabei hat er gesagt: Wir kontrollieren das Öl im Iran. Wir kontrollieren die Straße von Hormus. Wir kontrollieren alles im Iran.")
pl("And: they had better behave.", "Und: Sie sollten sich besser benehmen.")
pl("The farmer always says that to the young horse too: behave yourself! It helps for about five minutes.", "Das sagt der Bauer auch immer zum jungen Pferd: Benimm dich! Das hilft etwa fünf Minuten.")
pl("And at sea? The Revolutionary Guard says: on Friday, near the island of Ghanam, two more tankers ran onto mines. They caught fire. That is not confirmed.", "Und auf dem Meer? Die Revolutionsgarde sagt: Am Freitag sind in der Nähe von der Insel Ghanam wieder zwei Tanker auf Minen gelaufen. Sie haben Feuer gefangen. Bestätigt ist das nicht.")
pl("The American treasury secretary Scott Bessent says: the crumbling leadership of the Revolutionary Guard is lying when it claims that oil tankers are running onto mines.", "Der amerikanische Finanzminister Scott Bessent sagt: Die bröckelnde Führung von der Revolutionsgarde lügt, wenn sie behauptet, dass Öltanker auf Minen laufen.")
pl("Yesterday we also said: near Sohar in Oman an attack hit a tanker. Now we know more: two Indian sailors are missing, three are injured.", "Gestern haben wir auch gesagt: In der Nähe von Sohar im Oman hat ein Angriff einen Tanker getroffen. Jetzt wissen wir mehr: Zwei indische Seeleute werden vermisst, drei sind verletzt.")

# ---------------- Ukraine ----------------
en("Ukraine: the Christmas ceasefire is over. It mostly held.")
spl("Now Ukraine.", "Jetzt die Ukraine.")
pl("Yesterday we said: the ceasefire ends tomorrow morning at one minute past eight, our time in Canberra. Now it is over.", "Gestern haben wir gesagt: Der Waffenstillstand endet morgen früh um acht Uhr eins, bei uns in Canberra. Jetzt ist er vorbei.")
pl("Up to yesterday: no missiles and no long-range drones. But at the front the fighting went on.", "Bis gestern: keine Raketen und keine Drohnen mit großer Reichweite. Aber an der Front sind die Kämpfe weitergegangen.")
pl("Again each side blames the other. Russia says: in twenty-four hours Ukraine broke the ceasefire three thousand two hundred and ten times.", "Wieder gibt jede Seite der anderen die Schuld. Russland sagt: In vierundzwanzig Stunden hat die Ukraine den Waffenstillstand dreitausendzweihundertzehnmal gebrochen.")
pl("Ukraine says: on the first day there were one hundred and one battles.", "Die Ukraine sagt: Am ersten Tag gab es hunderteins Kämpfe.")
pl("Who is to blame? In the stable it is simple: when the bucket falls over, it was always the wind. Even when there was no wind.", "Wer hat die Schuld? Im Stall ist das einfach: Wenn der Eimer umfällt, war es immer der Wind. Auch wenn kein Wind da war.")
pl("Putin says: there are some small violations, but without important consequences.", "Putin sagt: Es gibt ein paar kleine Verstöße, aber ohne wichtige Folgen.")
pl("Zelensky says: in most sectors of the front it is calm. He wanted the quiet for two weeks. But Moscow says no.", "Selenskyj sagt: In den meisten Abschnitten an der Front ist es ruhig. Er wollte die Ruhe für zwei Wochen. Aber Moskau sagt nein.")
pl("The next ceasefires: from the thirty-first of December to the second of January, and from the sixth to the eighth of January.", "Die nächsten Waffenstillstände: vom einunddreißigsten Dezember bis zum zweiten Januar und vom sechsten bis zum achten Januar.")
pl("And since eight this morning? We do not know that yet.", "Und seit acht Uhr heute früh? Das wissen wir noch nicht.")

# ---------------- today in history ----------------
en("Today in history: the first Sydney to Hobart, 26 December 1945.")
spl("Today in history.", "Heute in der Geschichte.")
pl("The twenty-sixth of December 1945. Nine yachts set off in Sydney.", "Der sechsundzwanzigste Dezember neunzehnhundertfünfundvierzig. Neun Jachten fahren in Sydney los.")
pl("Actually only a trip to Hobart was planned. But a British navy captain, John Illingworth, had an idea: a race.", "Eigentlich war nur eine Fahrt nach Hobart geplant. Aber ein britischer Marinekapitän, John Illingworth, hatte eine Idee: ein Rennen.")
pl("On the way a strong storm came. Seven yachts looked for shelter on the coast.", "Unterwegs kam ein starker Sturm. Sieben Jachten haben an der Küste Schutz gesucht.")
pl("The Rani had no radio. That is why the team learned late that it was leading. A boat with New Year's partygoers told it.", "Die Rani hatte kein Radio. Deshalb hat das Team erst spät erfahren, dass es führt. Das hat ihm ein Boot mit Silvestergästen erzählt.")
pl("Finally, on the second of January 1946, the Rani arrived in Hobart first: after six days, fourteen hours and twenty-two minutes.", "Endlich, am zweiten Januar neunzehnhundertsechsundvierzig, ist die Rani als erste in Hobart angekommen: nach sechs Tagen, vierzehn Stunden und zweiundzwanzig Minuten.")
pl("A horse needs no radio. It always knows where it is: near the oats.", "Ein Pferd braucht kein Radio. Es weiß immer, wo es ist: in der Nähe vom Hafer.")

# ---------------- good news ----------------
en("Good news: twins born far too early have their first Christmas at home together.")
spl("And now, a good piece of news.", "Und jetzt eine gute Nachricht.")
pl("In Katy, in the American state of Texas, there are twins: Case and Cooper Brown.", "In Katy, im amerikanischen Bundesstaat Texas, gibt es Zwillinge: Case und Cooper Brown.")
pl("They were born on the twenty-seventh of December 2024, far too early: after twenty-three weeks. Each weighed about seven hundred grams.", "Sie sind am siebenundzwanzigsten Dezember zweitausendvierundzwanzig auf die Welt gekommen, viel zu früh: nach dreiundzwanzig Wochen. Jeder hat etwa siebenhundert Gramm gewogen.")
pl("That is dangerous. Only about half of these babies survive.", "Das ist gefährlich. Nur etwa die Hälfte von diesen Babys überlebt.")
pl("Cooper had twenty-six operations. In hospital they called him the mayor.", "Cooper hatte sechsundzwanzig Operationen. Im Krankenhaus haben sie ihn den Bürgermeister genannt.")
pl("In May 2026, after five hundred and nine days, he finally came home.", "Im Mai zweitausendsechsundzwanzig, nach fünfhundertneun Tagen, ist er endlich nach Hause gekommen.")
pl("Now it is the first Christmas for the whole family at home. And tomorrow the twins turn two.", "Jetzt ist es das erste Weihnachten für die ganze Familie zu Hause. Und morgen werden die Zwillinge zwei.")
pl("A foal stands up after one hour. A person needs about one year. But in return a person gets a birthday cake.", "Ein Fohlen steht nach einer Stunde auf. Ein Mensch braucht etwa ein Jahr. Aber dafür bekommt ein Mensch einen Geburtstagskuchen.")

# ---------------- grammar of the day: separable verbs ----------------
spl("The grammar of the day.", "Die Grammatik des Tages.")
en("Pattern of the day: separable verbs. The small front part jumps to the end of the sentence.")
pl("To begin: today at half past ten the Test begins.", "Anfangen: Heute um halb elf fängt der Test an.")
pl("To go shopping: today many Australians go shopping.", "Einkaufen: Heute kaufen viele Australier ein.")
pl("To spend: for hay nobody spends a cent today.", "Ausgeben: Für Heu gibt heute niemand einen Cent aus.")
pl("To set off: in 1945 nine yachts set off in Sydney.", "Losfahren: Neunzehnhundertfünfundvierzig fahren neun Jachten in Sydney los.")
pl("To stand up: a foal stands up after one hour.", "Aufstehen: Ein Fohlen steht nach einer Stunde auf.")
pl("To arrive: in 1946 the Rani arrived in Hobart first.", "Ankommen: Neunzehnhundertsechsundvierzig ist die Rani als erste in Hobart angekommen.")

# ---------------- Hörtest (exam ear) ----------------
spl("The exam ear.", "Der Hörtest.")
en("Exam ear. German only, one time. An announcement in a shop. Listen for the price.")
pl("Listen carefully. Afterwards comes a question. Let's go!", "Hören Sie gut zu. Nachher kommt eine Frage. Los geht's!")
p1("Liebe Kundinnen und Kunden, heute ist Schlussverkauf!")
p1("Alle Winterjacken kosten heute nicht neunundachtzig Euro, sondern nur neunundvierzig Euro.")
p1("Die Schuhe finden Sie oben, im ersten Stock. Dort gibt es zwanzig Prozent Rabatt.")
p1("Bitte beachten Sie: Heute schließen wir schon um halb sechs. Vielen Dank für Ihren Einkauf!")
pl("Question: how much does a winter jacket cost today?", "Frage: Wie viel kostet eine Winterjacke heute?")
pl("Answer: forty-nine euros, not eighty-nine. Were you right?", "Antwort: neunundvierzig Euro, nicht neunundachtzig. Hatten Sie recht?")

# ---------------- recap ----------------
spl("In short.", "Kurz gesagt.")
pl("Although prices are rising, the shops expect a record. And hackers have stolen card details from Supré.", "Obwohl die Preise steigen, erwarten die Geschäfte einen Rekord. Und Hacker haben Kartendaten von Supré gestohlen.")
pl("The Test begins at half past ten. In the Australian team there are four changes. New Zealand leads.", "Der Test fängt um halb elf an. Im australischen Team gibt es vier Änderungen. Neuseeland führt.")
pl("Trump says: we control everything in Iran. Bessent says: the leadership of the Revolutionary Guard is lying.", "Trump sagt: Wir kontrollieren alles im Iran. Bessent sagt: Die Führung von der Revolutionsgarde lügt.")
pl("The ceasefire in Ukraine is over. Each side blames the other. Putin: without important consequences.", "Der Waffenstillstand in der Ukraine ist vorbei. Jede Seite gibt der anderen die Schuld. Putin: ohne wichtige Folgen.")
pl("In 1946 the Rani arrived in Hobart first. And two small fighters are finally at home together.", "Neunzehnhundertsechsundvierzig ist die Rani als erste in Hobart angekommen. Und zwei kleine Kämpfer sind endlich zusammen zu Hause.")

# ---------------- words of the day ----------------
spl("The words of the day. Let's go!", "Die Wörter des Tages. Los geht's!")
pl("the peace and quiet", "die Ruhe")
pl("He wanted the quiet for two weeks.", "Er wollte die Ruhe für zwei Wochen.")
pl("the blame, the fault", "die Schuld")
pl("Who is to blame?", "Wer hat die Schuld?")
pl("to lead", "führen")
pl("New Zealand leads one to nil.", "Neuseeland führt eins zu null.")
pl("to win", "gewinnen")
pl("A horse race lasts two minutes, and somebody always wins.", "Ein Pferderennen dauert zwei Minuten, und immer gewinnt jemand.")
pl("dangerous", "gefährlich")
pl("Maybe a thunderstorm comes, maybe a dangerous one.", "Vielleicht kommt ein Gewitter, vielleicht ein gefährliches.")
pl("that is why", "deshalb")
pl("That is why it is not afraid of hackers.", "Deshalb hat es keine Angst vor Hackern.")
pl("although", "obwohl")
pl("Although prices are rising, the shops expect a record.", "Obwohl die Preise steigen, erwarten die Geschäfte einen Rekord.")
pl("finally, at last", "endlich")
pl("He finally came home.", "Er ist endlich nach Hause gekommen.")

# ---------------- close ----------------
pl("That was the news, straight from the horse's mouth. Goodbye, listeners. See you tomorrow.", "Das waren die Nachrichten, direkt vom Pferd. Auf Wiederhören, liebe Hörer. Bis morgen.")
p1pl("Now everything again, in German only.", "Jetzt alles noch einmal, nur auf Deutsch.")

JOB = "jobs/0126-news-2026-12-26.json"
job = {
 "type": "news", "lang": "de", "voice_de": "de_DE-thorsten-medium", "speed_de": 1.0,
 "date": "2026-12-26", "music": "v5",
 "title": "Ex Ōre Equī · Deutsch · Samstag (Sat 26 Dec 2026)",
 "summary": ("Canberra: 10–25°, cloudy, 90% showers (4–20 mm), thunderstorms likely afternoon/evening, S–SE 25–35 km/h easing around midday; Sun 27 Dec 12–25°, partly cloudy, 50% (BOM Griffith ACT place page, issued 5:00 am Sat 26 Dec). "
             "Sydney 25 (60% showers, possible severe thunderstorm, large powerful surf; BOM Haymarket, 6:51 pm Fri 25 Dec), Melbourne 23 (cloudy, showers 80%; East Melbourne 4:05 am), Brisbane 31 (mostly sunny; Norman Park), Perth 29 (sunny; Leeming), Adelaide 28 (sunny; Lockleys), Hobart 22 (partly cloudy; West Hobart) — 26 Dec issues; Darwin left out (no fresh issue). "
             "Australia: Boxing Day spending forecast a record $1.64bn, +3.6% ($57m), below inflation of 4.9%; Australian Retail Council CEO Chris Rodwell: 'A strong day's trade can help them clear excess stock' (ABC 24 Dec). Supré (Cotton On): payment card and personal details stolen from orders back to 10 Nov, up to 32,462 customers, via 'an external website analytics service', 'We understand this news is concerning and we apologise' (1News 25 Dec). Agencies (ATO, ASIC …) took some online services offline to 4 Jan; Woolworths online 'will not be restored until the new year', 'return in stages' (Woolworths Group update). Coalition 24 Dec: government 'asleep at the wheel'. "
             "Sport: Boxing Day Test, MCG, 10:30 am, 3rd of 4 Tests, NZ lead 1-0; Australia XI Head, Weatherald, Clayton, Smith, Green, Inglis, Carey, Cummins (c), Murphy, Boland, Hazlewood; Cummins and Hazlewood back, Murphy for Swepson, Weatherald for Renshaw, Starc out; Cummins: 'we just decided to go a different way this week with Murph' (Yahoo Sport 25 Dec). Sydney to Hobart: 81st race, 1 pm, 628 nm, 92 starters, favourite Tribeca LOYAL; Anthony Bell: 'The light air is a worry for us'; BOM: possible thunderstorms, seas 2.5–3.5 m (nacionale.com 25 Dec; Sailweb 24 Dec). "
             "Opinion: Samson Sternhell & W.R. Church, 'A Baltic Christmas, and the crimes we forgot' (The Spectator Australia, Flat White, 24 Dec): Christmas Eve 1989 the Soviet Congress condemned the secret protocols of the 1939 Molotov-Ribbentrop pact, an overlooked anniversary; Soviet occupation of Estonia brought 'political terror, mass deportations, dispossession and cultural repression'; 'In March 1949, under Stalin's direction, Operation Priboi deported over 20,000 Estonians, predominantly women and children'; the West remembers Soviet crimes far less than Nazi crimes; Russia's war on Ukraine follows the same imperial pattern; 'appeasing imperial ambition begets further aggression'. "
             "Iran: Trump on Christmas Eve, during his holiday calls (incl. troops overseas): 'We control the oil in Iran. We control the Hormuz Strait. We control everything in Iran… And they better behave.' (India TV / AP; JNS 25 Dec); IRGC claims two more tankers hit mines and caught fire early Fri 25 Dec north of Ghanam island (unverified; DPA via A News); Bessent on X: 'The crumbling IRGC leadership is lying when it claims that oil tankers are hitting mines in the Strait of Hormuz.' (Defense Post 25 Dec); the tanker hit off Sohar/Shinas = MT Al Tarf, 13 Indian crew: 2 missing, 3 injured (India MEA via The Peninsula 25 Dec); Brent settled $90.80 Thu 24 Dec (+0.17%) (The Edge Kuwait; Daily Caller). "
             "Ukraine: the 48 h truce ended 00:01 Moscow 26 Dec (= 8:01 am Canberra); NBC: 'largely holding', no long-range strikes, fighting along the front; Russia's MoD: 3,210 Ukrainian violations 'in the past 24 hours' (Fox 25 Dec); Ukraine's General Staff: 101 combat clashes on the first day (Kyiv Post 25 Dec); Putin: 'some minor violations, but they are of no significant consequence' (Kyiv Post); Zelensky: 'The situation remains calm in most sectors of the front line', wanted the truce for two weeks; Moscow rejected one continuous truce (DPA via Yahoo); next windows 31 Dec–2 Jan and 6–8 Jan; 700 more prisoners each side being negotiated (Korea Times/DPA); Pope Leo XIV, Urbi et Orbi: 'the darkness and cold that children are enduring in Ukraine' (vatican.va). No reports yet of what happened after the truce ended. "
             "Today in history: the first Sydney to Hobart, 26 Dec 1945: nine yachts left Sydney; planned as a cruise, Royal Navy Captain John Illingworth suggested a race; strong weather, seven yachts sheltered; Rani missing for a time, spotted by the Tasman Island lighthouse keeper (white hull, sail number 14); no radio, the crew learned they were leading from a launch of New Year's revellers; Rani first in Hobart 2 Jan 1946 in 6 d 14 h 22 min; Wayfarer took 11 days (Australian National Maritime Museum; rolexsydneyhobart.com). "
             "Good news: twins Case and Cooper Brown (Katy, Texas), born 27 Dec 2024 at 23 weeks 4 days, 1 lb 9 oz (~700 g) each; about half of babies born at 23 weeks survive (NIH, per the article); Case ~7 months in the NICU, home July 2025; Cooper 26 surgeries, 'Mayor of the NICU', home May 2026 after 509 days; first Christmas home together, they turn two on 27 Dec (Good News Network 24 Dec). "
             "Grammar of the day: separable verbs. Exam ear: a shop announcement (sale). Every line in English, then German; then all the German again."),
 "lines": L,
}

# target words: cards first answered on the 4 am day 25 Dec (33 cards; his last answer 25 Dec 17:28); 16 with a natural place.
TARGETS = {
 "die Ruhe": r"\bruhe\b", "endlich": r"\bendlich\b", "etwa": r"\betwa\b", "erste": r"\berste[nrms]?\b",
 "deshalb": r"\bdeshalb\b", "die Schuld": r"\bschuld\b", "führen": r"\bführ(en|t)\b", "die Meinung": r"\bmeinung\b",
 "das Team": r"\bteam\b", "die Folge": r"\bfolgen?\b", "gefährlich": r"\bgefährlich\w*\b",
 "gewinnen": r"\b(gewinnen|gewinnt|gewonnen)\b", "die Nähe": r"\bnähe\b", "obwohl": r"\bobwohl\b", }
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
