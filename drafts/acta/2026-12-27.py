# Ex Ōre Equī · Deutsch · Sonntag 27 Dezember 2026. Free voices (Jenny + Thorsten). English → German on every line, then all the German again.
# Level: from 11 Dec = A2 (wenn, relative clauses, werden future). Grammar of the day (Sunday): clock times.
# Sources (read 27 Dec 2026, early morning, Canberra): see the job summary.
import json, re
L = []
def en(t): L.append(['en', t])
def p1(t): L.append(['p1', t])
def pl(e, t): L.append(['pl', e, t])
def spl(e, t): L.append(['spl', e, t])
def p1pl(e, t): L.append(['p1pl', e, t])

# ---------------- opening ----------------
spl("Hello, listeners. This is the news, straight from the horse's mouth.", "Hallo, liebe Hörer. Hier sind die Nachrichten, direkt vom Pferd.")
pl("Today is Sunday, the twenty-seventh of December, 2026.", "Heute ist Sonntag, der siebenundzwanzigste Dezember zweitausendsechsundzwanzig.")
pl("First the weather. Then Australia: the hackers, the sales, sport and an opinion.", "Zuerst das Wetter. Dann Australien: die Hacker, der Schlussverkauf, Sport und eine Meinung.")
pl("Then the world, a famous ship, and three brave men.", "Dann die Welt, ein berühmtes Schiff und drei mutige Männer.")

# ---------------- weather ----------------
en("Weather. Canberra: 13 to 26, partly cloudy, hardly any rain. Tomorrow 13 to 32.")
spl("The weather.", "Das Wetter.")
pl("In the morning thirteen degrees, in the afternoon twenty-six degrees. Partly cloudy.", "Am Morgen dreizehn Grad, am Nachmittag sechsundzwanzig Grad. Teilweise bewölkt.")
pl("Chance of rain: forty per cent, but hardly any rain: zero to one millimetre.", "Regen: vierzig Prozent, aber kaum Regen: null bis ein Millimeter.")
pl("Tomorrow, Monday: thirteen to thirty-two degrees, sun in the morning. Chance of rain: twenty per cent. Tomorrow it will certainly be hot.", "Morgen, am Montag: dreizehn bis zweiunddreißig Grad, am Morgen Sonne. Regen: zwanzig Prozent. Morgen wird es bestimmt heiß.")
pl("In Sydney twenty-eight degrees, partly cloudy. In Melbourne twenty-three degrees and showers.", "In Sydney achtundzwanzig Grad, teilweise bewölkt. In Melbourne dreiundzwanzig Grad und Schauer.")
pl("In some cities it is hot: in Brisbane thirty-three degrees and a lot of sun. In Perth and in Adelaide thirty-one degrees, both with sun.", "In einigen Städten ist es heiß: In Brisbane dreiunddreißig Grad und viel Sonne. In Perth und in Adelaide einunddreißig Grad, beide mit Sonne.")
pl("And right down at the bottom, in Hobart: twenty-four degrees, maybe a shower.", "Und ganz unten, in Hobart: vierundzwanzig Grad, vielleicht ein Schauer.")
pl("A horse in the sun is always in a good mood. Honestly. Until the flies come.", "Ein Pferd ist in der Sonne immer gut drauf. Ehrlich. Bis die Fliegen kommen.")

# ---------------- Australia: hackers + sales ----------------
en("Australia: more hacks over Christmas. And a slow start to the sales.")
spl("Australia.", "Australien.")
pl("Yesterday we said: hackers have stolen card details from Supré.", "Gestern haben wir gesagt: Hacker haben Kartendaten von Supré gestohlen.")
pl("Today: on Christmas Day hackers attacked Electrolux, the company for household appliances.", "Heute: Am ersten Weihnachtstag haben Hacker Electrolux angegriffen, die Firma für Hausgeräte.")
pl("On five Australian websites there was suspicious activity. Online you cannot pay there by card now.", "Auf fünf australischen Webseiten gab es verdächtige Aktivität. Online kann man dort jetzt nicht mit Karte bezahlen.")
pl("And Bunnings wrote to customers on Boxing Day: again there was access without permission.", "Und Bunnings hat am Boxing Day an Kunden geschrieben: Wieder gab es einen Zugriff ohne Erlaubnis.")
pl("Somehow the hackers keep coming back. And some online registers of the agency ASIC stay offline until the fourth of January.", "Irgendwie kommen die Hacker immer wieder. Und einige Online-Register von der Behörde ASIC bleiben bis zum vierten Januar offline.")
pl("What do hackers steal from a horse? Only the menu: hay, hay and more hay. Don't worry, it is not secret.", "Was stehlen Hacker von einem Pferd? Bloß den Speiseplan: Heu, Heu und noch mehr Heu. Keine Sorge, der ist nicht geheim.")
pl("And the sales? On Boxing Day there were fewer people in the shops early on. The forecast: one billion six hundred and forty million dollars.", "Und der Schlussverkauf? Am Boxing Day waren am Morgen weniger Leute in den Geschäften. Die Prognose: eine Milliarde sechshundertvierzig Millionen Dollar.")
pl("A shopper said: I expected it to be more packed.", "Ein Käufer hat gesagt: Ich habe es mir voller vorgestellt.")
pl("A horse never goes to the sales. Oats are never on discount. The farmer always says to the horses: your oats cost what they cost.", "Ein Pferd geht nie zum Schlussverkauf. Hafer gibt es nie im Angebot. Der Bauer sagt immer zu den Pferden: Euer Hafer kostet, was er kostet.")

# ---------------- sport ----------------
en("Sport: rain on day one of the Test. And hardly any wind for the yachts.")
spl("Sport.", "Sport.")
pl("Yesterday we said: today at half past ten the Boxing Day Test begins in Melbourne.", "Gestern haben wir gesagt: Heute um halb elf fängt der Boxing-Day-Test in Melbourne an.")
pl("Today: the first day was short. It rained, and there were only twenty-nine overs.", "Heute: Der erste Tag war kurz. Es hat geregnet, und es gab bloß neunundzwanzig Overs.")
pl("New Zealand's captain, Tom Latham, won the toss, in his hundredth Test.", "Der Kapitän von Neuseeland, Tom Latham, hat den Münzwurf gewonnen, in seinem hundertsten Test.")
pl("At the end of the day: Australia has eighty-one runs, three wickets are gone. Travis Head made forty-eight runs.", "Am Ende vom Tag: Australien hat einundachtzig Runs, drei Wickets sind weg. Travis Head hat achtundvierzig Runs gemacht.")
pl("Eighty-three thousand six hundred and twenty people were at the MCG.", "Dreiundachtzigtausendsechshundertzwanzig Leute waren im MCG.")
pl("Rain at the cricket: bad weather, and everyone pulls a long face. A horse, by the way, always has a long face. Even in the sun.", "Regen beim Cricket: schlechtes Wetter, und jeder macht ein langes Gesicht. Ein Pferd hat übrigens immer ein langes Gesicht. Auch bei Sonne.")
pl("Yesterday we also said: at one o'clock the race from Sydney to Hobart begins.", "Gestern haben wir auch gesagt: Um ein Uhr beginnt die Segelregatta von Sydney nach Hobart.")
pl("There is hardly any wind. At times the yachts almost stood still.", "Es gibt kaum Wind. Manchmal standen die Jachten fast still.")
pl("Somehow the favourite Tribeca LOYAL took the lead again. At eleven o'clock in the evening it was in first place.", "Irgendwie hat der Favorit Tribeca LOYAL wieder die Führung übernommen. Um elf Uhr abends war er an erster Stelle.")
pl("A record? Certainly not. The broadcaster ABC says: no chance.", "Ein Rekord? Bestimmt nicht. Der Sender ABC sagt: keine Chance.")
pl("A sailing boat without wind is like a horse without oats: it only moves when it really has to.", "Ein Segelboot ohne Wind ist wie ein Pferd ohne Hafer: Es bewegt sich bloß, wenn es unbedingt muss.")

# ---------------- opinion ----------------
en("Opinion: Alan Moran, The Spectator Australia: the housing experts got it wrong.")
spl("Now: an opinion.", "Jetzt: eine Meinung.")
pl("This is the opinion of Alan Moran in The Spectator Australia. The title: Housing market experts got it wrong.", "Das ist die Meinung von Alan Moran in The Spectator Australia. Der Titel: Die Experten für den Wohnungsmarkt haben sich geirrt.")
pl("Most experts said: house prices will rise. At first they rose. Then, compared with wages, they fell by about ten per cent. Exactly that the experts did not expect, he writes.", "Die meisten Experten haben gesagt: Die Hauspreise steigen. Am Anfang sind sie auch gestiegen. Dann sind sie im Vergleich zu den Löhnen um etwa zehn Prozent gefallen. Eben das haben die Experten nicht erwartet, schreibt er.")
pl("The reason, he thinks: too many rules for building land.", "Der Grund, meint er: zu viele Regeln für Bauland.")
pl("In Sydney a house costs about fourteen annual wages. In Dallas about six.", "In Sydney kostet ein Haus etwa vierzehn Jahreslöhne. In Dallas etwa sechs.")
pl("And: every one per cent more interest costs seven thousand dollars a year, on a loan of seven hundred thousand dollars.", "Und: Jedes Prozent mehr Zinsen kostet siebentausend Dollar im Jahr, bei einem Kredit von siebenhunderttausend Dollar.")
pl("House prices rise, house prices fall. A horse only cares about the price of hay. And that knows only one direction: up. Never down.", "Hauspreise steigen, Hauspreise fallen. Ein Pferd interessiert nur der Preis für Heu. Und der kennt nur eine Richtung: nach oben. Nie nach unten.")

# ---------------- Iran ----------------
en("Iran: Iran calls the Australian navy terrorists. And more claims about mines.")
spl("The world. First, Iran.", "Die Welt. Zuerst der Iran.")
pl("Yesterday we said: Trump says: we control everything in Iran. And: they had better behave.", "Gestern haben wir gesagt: Trump sagt: Wir kontrollieren alles im Iran. Und: Sie sollten sich besser benehmen.")
pl("Today: Iran has an answer for Australia. Iran's foreign ministry says: the Australian navy is a terrorist organisation.", "Heute: Der Iran hat eine Antwort für Australien. Das iranische Außenministerium sagt: Die australische Marine ist eine Terrororganisation.")
pl("The reason: Australia has put the Revolutionary Guard on its list of terrorists.", "Der Grund: Australien hat die Revolutionsgarde auf seine Terrorliste gesetzt.")
pl("And at sea? Iran ups the ante: now it speaks of five tankers. Iran says: they ran onto mines and caught fire.", "Und auf dem Meer? Der Iran legt noch einen drauf: Jetzt spricht er von fünf Tankern. Der Iran sagt: Sie sind auf Minen gelaufen und haben Feuer gefangen.")
pl("Two of them on Friday evening, between twenty to ten and a quarter to eleven, local time.", "Zwei davon am Freitagabend, zwischen zwanzig vor zehn und Viertel vor elf, Ortszeit.")
pl("But what is the truth? It is not confirmed.", "Aber was ist die Wahrheit? Bestätigt ist das nicht.")
pl("The news agency AFP counts: in three months the Revolutionary Guard has blamed mines more than forty times.", "Die Nachrichtenagentur AFP zählt: In drei Monaten hat die Revolutionsgarde mehr als vierzigmal den Minen die Schuld gegeben.")
pl("The shipping associations say something different: drones and missiles hit the ships, about one a day since October.", "Die Schifffahrtsverbände sagen etwas anderes: Drohnen und Raketen treffen die Schiffe, etwa eins pro Tag seit Oktober.")
pl("Forty times the same story? Honestly: even a horse with blinkers notices something there.", "Vierzigmal die gleiche Geschichte? Ehrlich gesagt: Da merkt sogar ein Pferd mit Scheuklappen etwas.")

# ---------------- Ukraine ----------------
en("Ukraine: after the ceasefire, the missiles came back within an hour.")
spl("Now Ukraine.", "Jetzt die Ukraine.")
pl("Yesterday we said: the ceasefire is over. Each side blames the other.", "Gestern haben wir gesagt: Der Waffenstillstand ist vorbei. Jede Seite gibt der anderen die Schuld.")
pl("Today we know: about one hour after the end, Russia attacked again.", "Heute wissen wir: Etwa eine Stunde nach dem Ende hat Russland wieder angegriffen.")
pl("A horseshoe lasts about six weeks. This ceasefire lasted two days.", "Ein Hufeisen hält etwa sechs Wochen. Dieser Waffenstillstand hat zwei Tage gehalten.")
pl("In Kyiv the first explosions came at five past twelve at night, the second wave at a quarter past two.", "In Kiew kamen die ersten Explosionen um fünf nach zwölf in der Nacht, die zweite Welle um Viertel nach zwei.")
pl("Mayor Vitali Klitschko wrote: the capital is under ballistic missile attack. Take cover!", "Bürgermeister Vitali Klitschko hat geschrieben: Die Hauptstadt ist unter Beschuss mit ballistischen Raketen. Gehen Sie in Deckung!")
pl("Zelensky says: eleven ballistic missiles, some of them from North Korea, and dozens of drones.", "Selenskyj sagt: elf ballistische Raketen, einige davon aus Nordkorea, und Dutzende Drohnen.")
pl("At least three people died. Klitschko says: in Kyiv there are fourteen injured.", "Mindestens drei Menschen sind gestorben. Klitschko sagt: In Kiew gibt es vierzehn Verletzte.")
pl("Zelensky says: at least three thousand apartment buildings in Kyiv are without heating.", "Selenskyj sagt: Mindestens dreitausend Wohnhäuser in Kiew sind ohne Heizung.")
pl("The next ceasefire: from the thirty-first of December at one minute past eight in the morning, our time in Canberra, to the second of January.", "Der nächste Waffenstillstand: ab dem einunddreißigsten Dezember um acht Uhr eins am Morgen, bei uns in Canberra, bis zum zweiten Januar.")

# ---------------- today in history ----------------
en("Today in history: Charles Darwin sails on the Beagle, 27 December 1831.")
spl("Today in history.", "Heute in der Geschichte.")
pl("The twenty-seventh of December 1831. In Plymouth, in England, the ship Beagle sets off.", "Der siebenundzwanzigste Dezember achtzehnhunderteinunddreißig. In Plymouth, in England, fährt das Schiff Beagle los.")
pl("On board: a young man of twenty-two, Charles Darwin.", "An Bord: ein junger Mann von zweiundzwanzig Jahren, Charles Darwin.")
pl("Goodbye, England! The journey lasts almost five years: South America, the Galápagos Islands, and in 1836 also Australia.", "Auf Wiedersehen, England! Die Reise dauert fast fünf Jahre: Südamerika, die Galápagos-Inseln und achtzehnhundertsechsunddreißig auch Australien.")
pl("In 1859 Darwin published his famous book: On the Origin of Species.", "Achtzehnhundertneunundfünfzig hat Darwin sein berühmtes Buch veröffentlicht: Über die Entstehung der Arten.")
pl("Later Darwin wrote: the journey was by far the most important event in his life.", "Später hat Darwin geschrieben: Die Reise war bei weitem das wichtigste Ereignis in seinem Leben.")
pl("Almost five years on a ship, without grass. A horse says politely: goodbye. And it waits in Plymouth.", "Fast fünf Jahre auf einem Schiff, ohne Gras. Ein Pferd sagt da höflich: Auf Wiedersehen. Und es wartet in Plymouth.")

# ---------------- good news ----------------
en("Good news: three prisoners save two children and their grandmother from a fire.")
spl("And now, a good piece of news.", "Und jetzt eine gute Nachricht.")
pl("Russellville, in the American state of Kentucky. The fourth of December, at about twenty to eight in the morning.", "Russellville, im amerikanischen Bundesstaat Kentucky. Der vierte Dezember, gegen zwanzig vor acht am Morgen.")
pl("Three prisoners are on the way to work: Kevin Dennis, George Ridener and Michael Talley.", "Drei Gefangene sind auf dem Weg zur Arbeit: Kevin Dennis, George Ridener und Michael Talley.")
pl("They see a house that is burning. Inside: a grandmother and two children, two and four years old.", "Sie sehen ein Haus, das brennt. Drinnen: eine Großmutter und zwei Kinder, zwei und vier Jahre alt.")
pl("The rescue takes about one minute. Nobody is hurt.", "Die Rettung dauert etwa eine Minute. Niemand ist verletzt.")
pl("A horse runs away from fire. That is clever. But these three men ran in. That is brave.", "Ein Pferd rennt vor Feuer weg. Das ist klug. Aber diese drei Männer sind hineingelaufen. Das ist mutig.")
pl("George Ridener says: just because we made mistakes in our past don't mean we're still bad people.", "George Ridener sagt: Nur weil wir in der Vergangenheit Fehler gemacht haben, heißt das nicht, dass wir immer noch schlechte Menschen sind.")
pl("Three men with a big heart. And a second chance, for everyone in the house.", "Drei Männer mit einem großen Herzen. Und eine zweite Chance, für alle im Haus.")

# ---------------- grammar of the day: clock times ----------------
spl("The grammar of the day.", "Die Grammatik des Tages.")
en("Pattern of the day: clock times. Halb elf means half past ten: halfway to eleven.")
pl("Half past ten: today at half past ten day two of the Test begins.", "Halb elf: Heute um halb elf fängt der zweite Tag vom Test an.")
pl("A quarter past two: in Kyiv the second wave came at a quarter past two.", "Viertel nach zwei: In Kiew kam die zweite Welle um Viertel nach zwei.")
pl("Five past twelve: the first explosions came at five past twelve at night.", "Fünf nach zwölf: Die ersten Explosionen kamen um fünf nach zwölf in der Nacht.")
pl("Twenty to eight: at about twenty to eight the house was burning.", "Zwanzig vor acht: Gegen zwanzig vor acht hat das Haus gebrannt.")
pl("A quarter to eleven: Iran says two tankers exploded between twenty to ten and a quarter to eleven.", "Viertel vor elf: Der Iran sagt, zwischen zwanzig vor zehn und Viertel vor elf sind zwei Tanker explodiert.")
pl("Eleven o'clock: at eleven o'clock in the evening Tribeca LOYAL was in first place.", "Elf Uhr: Um elf Uhr abends war Tribeca LOYAL an erster Stelle.")

# ---------------- Hörtest (exam ear) ----------------
spl("The exam ear.", "Der Hörtest.")
en("Exam ear. German only, one time. An announcement at a swimming pool. Listen for the time.")
pl("Listen carefully. Afterwards comes a question. Let's go!", "Hören Sie gut zu. Nachher kommt eine Frage. Los geht's!")
p1("Hallo Kinder, hier spricht euer Bademeister!")
p1("Bitte kommt jetzt alle aus dem Wasser. Ein Gewitter kommt.")
p1("Keine Sorge: Das Bad bleibt nicht lange zu. Wir machen nicht um vier Uhr wieder auf, sondern um Viertel nach vier.")
p1("Eure Sachen könnt ihr unten an der Kasse lassen. Ein Eis kostet heute nur einen Euro fünfzig. Bis gleich!")
pl("Question: when does the pool open again?", "Frage: Wann macht das Bad wieder auf?")
pl("Answer: at a quarter past four, not at four. Were you right?", "Antwort: um Viertel nach vier, nicht um vier. Hatten Sie recht?")

# ---------------- recap ----------------
spl("In short.", "Kurz gesagt.")
pl("Somehow the hackers keep coming back: Electrolux, and again Bunnings.", "Irgendwie kommen die Hacker immer wieder: Electrolux, und wieder Bunnings.")
pl("The first day of the Test: hardly any cricket, only twenty-nine overs. Australia has eighty-one runs, three wickets are gone.", "Der erste Tag vom Test: kaum Cricket, bloß neunundzwanzig Overs. Australien hat einundachtzig Runs, drei Wickets sind weg.")
pl("Tribeca LOYAL is in first place. But there is hardly any wind and no chance of a record.", "Tribeca LOYAL ist an erster Stelle. Aber es gibt kaum Wind und keine Chance auf einen Rekord.")
pl("Iran calls the Australian navy a terrorist organisation. And Iran ups the ante: five tankers. What is the truth?", "Der Iran nennt die australische Marine eine Terrororganisation. Und der Iran legt noch einen drauf: fünf Tanker. Was ist die Wahrheit?")
pl("In Ukraine Russia attacked again about one hour after the end of the ceasefire.", "In der Ukraine hat Russland etwa eine Stunde nach dem Ende vom Waffenstillstand wieder angegriffen.")
pl("Three men with a big heart saved two children and their grandmother.", "Drei Männer mit einem großen Herzen haben zwei Kinder und ihre Großmutter gerettet.")

# ---------------- words of the day ----------------
spl("The words of the day. Let's go!", "Die Wörter des Tages. Los geht's!")
pl("honest, honestly", "ehrlich")
pl("Honestly: even a horse with blinkers notices something there.", "Ehrlich gesagt: Da merkt sogar ein Pferd mit Scheuklappen etwas.")
pl("exactly; just now", "eben")
pl("Exactly that the experts did not expect.", "Eben das haben die Experten nicht erwartet.")
pl("certainly", "bestimmt")
pl("Tomorrow it will certainly be hot.", "Morgen wird es bestimmt heiß.")
pl("Don't worry!", "Keine Sorge!")
pl("Don't worry: the pool does not stay closed for long.", "Keine Sorge: Das Bad bleibt nicht lange zu.")
pl("the face", "das Gesicht")
pl("A horse always has a long face.", "Ein Pferd hat immer ein langes Gesicht.")
pl("bad", "schlecht")
pl("That does not mean we are still bad people.", "Das heißt nicht, dass wir immer noch schlechte Menschen sind.")
pl("the heart", "das Herz")
pl("Three men with a big heart.", "Drei Männer mit einem großen Herzen.")
pl("Goodbye!", "Auf Wiedersehen!")
pl("Goodbye, England!", "Auf Wiedersehen, England!")
pl("the truth", "die Wahrheit")
pl("But what is the truth? It is not confirmed.", "Aber was ist die Wahrheit? Bestätigt ist das nicht.")

# ---------------- close ----------------
pl("That was the news, straight from the horse's mouth. Goodbye, listeners. See you tomorrow.", "Das waren die Nachrichten, direkt vom Pferd. Auf Wiederhören, liebe Hörer. Bis morgen.")
p1pl("Now everything again, in German only.", "Jetzt alles noch einmal, nur auf Deutsch.")

JOB = "jobs/0127-news-2026-12-27.json"
job = {
 "type": "news", "lang": "de", "voice_de": "de_DE-thorsten-medium", "speed_de": 1.0,
 "date": "2026-12-27", "music": "v5",
 "title": "Ex Ōre Equī · Deutsch · Sonntag (Sun 27 Dec 2026)",
 "summary": ("Canberra: 13–26°, partly cloudy, 40% showers (0–1 mm), wind light becoming NW 15–20 km/h around midday; Mon 28 Dec 13–32°, sunny morning, 20% (BOM place page MKRU, issued 5:00 am Sun 27 Dec). "
             "Sydney 28 (partly cloudy, chance of a coastal thunderstorm morning/early afternoon; BOM Haymarket 10:09 pm Sat), Melbourne 23 (cloudy, showers, thunderstorms afternoon/evening; Port Melbourne), Brisbane 33 (mostly sunny; St Lucia), Perth 31 (sunny; North Perth), Adelaide 31 (sunny; BOM KHSR), Hobart 24 (possible shower; New Town) — 26/27 Dec issues; Darwin left out (no fresh city issue). "
             "Australia: Electrolux hacked on Christmas Day, suspect activity on five Australian sites, online card payments stopped; Bunnings emailed customers on Boxing Day about further unauthorised access, on top of the 9 Dec breach (~70,000 records); ASIC registers offline until 4 Jan; Home Affairs Minister Tony Burke offers grants of up to $1.2m: 'you do not have to face cyber threats alone' (Yahoo/news.com.au 26 Dec; newsbeep 26 Dec). Boxing Day sales: forecast $1.64bn; early crowds smaller; average planned spend $486 (last year $440); Fleur Brown (Australian Retail Council): 'an explosion in cyber attacks'; shopper Hank Phan: 'I expected [it to be] more packed' (ABC 26 Dec; Archyde 26 Dec). "
             "Sport: Boxing Day Test day 1 (MCG): Tom Latham (NZ captain, 100th Test) won the toss and bowled, ending Cummins' run of 10 straight tosses won; rain, only 29 overs; stumps Australia 3-81, Head 48 (c Latham b Jamieson = Jamieson's 100th Test wicket), Jamieson 2-37; crowd 83,620; day 2 from 10:30 am (cricket.com.au 26 Dec). Sydney to Hobart: 91 starters (Mistral withdrew), very light air, nearly becalmed at times; Tribeca LOYAL retook the lead ~9 pm, 1 nm ahead of Palm Beach XI at 11 pm; ABC: 'no chance of them making a run at the record' (ABC live 26 Dec; Sail-World 26 Dec). "
             "Opinion: Alan Moran, 'Housing market experts got it wrong' (The Spectator Australia, Flat White, 26 Dec): most forecasters expected 2026 price rises; prices rose in Q1 then fell ~10% relative to average earnings; he puts the loss of housing value in the hundreds of billions; new builds down from over 9 per 1,000 people 35 years ago to 6.5 last year; blames land-use planning controls; prices ~14x average wages in Sydney vs 6x in Dallas; 'Every 1 per cent interest rate rise adds $7,000 a year to a $700,000 mortgage'; 'for some 70 years housing in Australia has never been allowed to respond to market forces.' "
             "Iran: on 25 Dec Iran's Foreign Ministry designated the Royal Australian Navy a 'terrorist organization', in retaliation for Australia's listing of the IRGC (Xinhua 26 Dec); Iran's tally rose to five tankers ablaze from 'naval mines' (Army navy: two exploded Fri night 21:40–22:45 local, a third early Sat; IRGC: two more west of the strait) (Xinhua 26 Dec; ANI/Business Standard 26 Dec); unverified; AFP: the IRGC has blamed mines more than 40 times in three months; BIMCO, Intertanko, Lloyd's Market Association: ships hit by drones and anti-ship missiles, about one a day since October (AFP via Stockcircle 26 Dec); IRGC: the strait 'won't reopen until Washington meets Tehran's conditions'. Recap: Trump 24 Dec 'We control everything in Iran… And they better behave.' "
             "Ukraine: strikes resumed about an hour after the truce ended (23:01 Kyiv 25 Dec); explosions in Kyiv from 00:05, second wave 02:15 (Kyiv Independent 26 Dec); Klitschko: 'Explosions in Kyiv. The capital is under ballistic missile attack. Take cover!' (Al Jazeera 26 Dec); Zelensky: 11 ballistic missiles (some North Korean) and dozens of drones; at least 3 killed; 14 wounded in Kyiv (Klitschko); 'At least 3,000 apartment buildings in Kyiv are without heating' (AFP via A News 26 Dec); 07:00–18:30: 187 drones, 146 downed, hits at 22 locations (Air Force via 112.ua); Zelensky: intelligence says 'there could be a massive strike a few days before New Year' (AFP via edition.mv); next truce 00:01 Moscow 31 Dec (= 8:01 am Canberra) to 2 Jan (Al Jazeera). "
             "Today in history: HMS Beagle left Plymouth (Devonport) 27 Dec 1831 after being twice driven back by gales; Captain Robert FitzRoy; Darwin 22; Galápagos 1835, Australia 1836; back 2 Oct 1836; On the Origin of Species 1859; Darwin: the voyage was 'by far the most important event in my life' (History.com; Smithsonian; Cambridge University Library). "
             "Good news: Russellville, Kentucky, 4 Dec ~7:40 am: Logan County Detention Center inmates Kevin Dennis, George Ridener and Michael Talley, on their way to work in the county recycling programme, rescued a 2-year-old, a 4-year-old and their grandmother from a burning house; smoke about four feet below the ceiling; rescue took about a minute; no one hurt; Ridener: 'Just because we made mistakes in our past don't mean we're still bad people.' (Good News Network 24 Dec; Washington Times 23 Dec). "
             "Grammar of the day: clock times. Exam ear: a swimming pool announcement (reopens at a quarter past four). Every line in English, then German; then all the German again."),
 "lines": L,
}

# target words: cards first answered on the 4 am days 26–27 Dec (18 cards, all scene 66; his last answer 26 Dec 22:24).
TARGETS = {
 "ehrlich": r"\b[Ee]hrlich\w*", "eben": r"\b[Ee]ben\b", "kaum": r"\b[Kk]aum\b", "die Wahrheit": r"\bWahrheit\b",
 "irgendwie": r"\b[Ii]rgendwie\b", "unten": r"\bunten\b", "bloß": r"\b[Bb]loß\b", "die Chance": r"\bChance\b",
 "drauf": r"\bdrauf\b", "einige": r"\b[Ee]inige[nmrs]?\b", "Keine Sorge!": r"Keine Sorge", "die Stelle": r"\bStellen?\b",
 "das Gesicht": r"\bGesicht\w*", "bestimmt": r"\b[Bb]estimmt\b", "Auf Wiedersehen!": r"Auf Wiedersehen",
 "das Herz": r"\bHerz\w*", "euer": r"\b[Ee]u(er|re|ren|rem|res)\b", "schlecht": r"\b[Ss]chlecht\w*", }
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
        n = len(re.findall(rx, txt))
        print(f"  {k}: {n}", end=';')
        if n < 3: low.append(k)
    print("\nTARGETS UNDER 3:", low)
    if low: raise SystemExit("target words under 3")
