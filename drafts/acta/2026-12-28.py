# Ex Ōre Equī · Deutsch · Montag 28 Dezember 2026. Free voices (Jenny + Thorsten). English → German on every line, then all the German again.
# Level: from 11 Dec = A2 (wenn, relative clauses, werden future). Grammar of the day (Monday): er / sie / es + -t (and sein, haben).
# Sources (read 28 Dec 2026, early morning, Canberra): see the job summary.
import json, re
L = []
def en(t): L.append(['en', t])
def p1(t): L.append(['p1', t])
def pl(e, t): L.append(['pl', e, t])
def spl(e, t): L.append(['spl', e, t])
def p1pl(e, t): L.append(['p1pl', e, t])

# ---------------- opening ----------------
spl("Hello, listeners. This is the news, straight from the horse's mouth.", "Hallo, liebe Hörer. Hier sind die Nachrichten, direkt vom Pferd.")
pl("Today is Monday, the twenty-eighth of December, 2026.", "Heute ist Montag, der achtundzwanzigste Dezember zweitausendsechsundzwanzig.")
pl("First the weather. Then Australia: the hackers, sport and an opinion.", "Zuerst das Wetter. Dann Australien: die Hacker, Sport und eine Meinung.")
pl("Then the world, a famous old tree, and a ladder on the ice.", "Dann die Welt, ein berühmter alter Baum und eine Leiter auf dem Eis.")

# ---------------- weather ----------------
en("Weather. Canberra: 13 to 32, mostly sunny. Tomorrow 15 to 36.")
spl("The weather.", "Das Wetter.")
pl("In the morning thirteen degrees, in the afternoon thirty-two degrees. Mostly sunny.", "Am Morgen dreizehn Grad, am Nachmittag zweiunddreißig Grad. Meistens sonnig.")
pl("Chance of rain: only ten per cent.", "Regen: nur zehn Prozent.")
pl("Tomorrow, Tuesday: fifteen to thirty-six degrees and sun. Chance of rain: five per cent.", "Morgen, am Dienstag: fünfzehn bis sechsunddreißig Grad und Sonne. Regen: fünf Prozent.")
pl("In Sydney twenty-nine degrees and sun. And in Melbourne? Naturally hot too: thirty-five degrees, partly cloudy.", "In Sydney neunundzwanzig Grad und Sonne. Und in Melbourne? Natürlich auch heiß: fünfunddreißig Grad, teilweise bewölkt.")
pl("In Brisbane thirty-three degrees, maybe a shower. In Adelaide thirty-four degrees and sun.", "In Brisbane dreiunddreißig Grad, vielleicht ein Schauer. In Adelaide vierunddreißig Grad und Sonne.")
pl("In Perth only twenty-four degrees, with strong wind. And in Hobart twenty-five degrees, partly cloudy.", "In Perth nur vierundzwanzig Grad, mit starkem Wind. Und in Hobart fünfundzwanzig Grad, teilweise bewölkt.")
pl("In Victoria a music festival is cancelled. On Tuesday there: forty degrees, and maybe severe storms will move across the land. Too dangerous.", "In Victoria fällt ein Musikfestival aus. Am Dienstag dort: vierzig Grad, und vielleicht ziehen schwere Gewitter über das Land. Zu gefährlich.")
pl("At thirty-six degrees a horse manages only one thing: it stands in the shade and eats. Very slowly. And one bucket of water is certainly not enough.", "Bei sechsunddreißig Grad schafft ein Pferd nur eins: Es steht im Schatten und frisst. Ganz langsam. Und ein Eimer Wasser reicht bestimmt nicht.")

# ---------------- Australia: hackers ----------------
en("Australia: the Bunnings hack is perhaps much bigger.")
spl("Australia.", "Australien.")
pl("Yesterday we said: hackers attacked Electrolux, and Bunnings wrote to customers again.", "Gestern haben wir gesagt: Hacker haben Electrolux angegriffen, und Bunnings hat wieder an Kunden geschrieben.")
pl("Today: the hack at Bunnings is perhaps much bigger.", "Heute: Der Hackerangriff bei Bunnings ist vielleicht viel größer.")
pl("First Bunnings said: about seventy thousand customers and suppliers. Now the company is writing to hundreds of thousands of customers.", "Zuerst hat Bunnings gesagt: etwa siebzigtausend Kunden und Lieferanten. Jetzt schreibt die Firma an Hunderttausende Kunden.")
pl("The data: names, addresses, phone numbers and Flybuys numbers. But no credit cards.", "Die Daten: Namen, Adressen, Telefonnummern und Flybuys-Nummern. Aber keine Kreditkarten.")
pl("And how many customers are affected? Bunnings does not know.", "Und wie viele Kunden sind betroffen? Das weiß Bunnings nicht.")
pl("A horse always knows exactly how many apples are in the bucket. And who has taken one.", "Ein Pferd weiß immer genau, wie viele Äpfel im Eimer sind. Und wer einen genommen hat.")
pl("And Electrolux? Hackers have perhaps stolen the card details of up to eighteen thousand customers.", "Und Electrolux? Hacker haben vielleicht die Kartendaten von bis zu achtzehntausend Kunden gestohlen.")
pl("Five websites were affected from the start of September. Only on Christmas Day was the problem fixed.", "Fünf Webseiten waren seit Anfang September betroffen. Erst am ersten Weihnachtstag war das Problem gelöst.")

# ---------------- sport ----------------
en("Sport: Australia all out for 228. New Zealand 3 for 109. And a close race to Hobart.")
spl("Sport.", "Sport.")
pl("Yesterday we said: the first day of the Test was short. Australia had eighty-one runs, three wickets were gone.", "Gestern haben wir gesagt: Der erste Tag vom Test war kurz. Australien hatte einundachtzig Runs, drei Wickets waren weg.")
pl("Today: on day two Australia lost all ten wickets: two hundred and twenty-eight runs.", "Heute: Am zweiten Tag hat Australien alle zehn Wickets verloren: zweihundertachtundzwanzig Runs.")
pl("Captain Pat Cummins made the most runs: fifty-eight.", "Kapitän Pat Cummins hat die meisten Runs gemacht: achtundfünfzig.")
pl("Naturally: the captain pulls the cart. Like the lead horse in front of a carriage.", "Natürlich: Der Kapitän zieht den Wagen. Wie das Leitpferd vor einer Kutsche.")
pl("For New Zealand, Rachin Ravindra took four wickets, for only fourteen runs.", "Für Neuseeland hat Rachin Ravindra vier Wickets genommen, für nur vierzehn Runs.")
pl("New Zealand has one hundred and nine runs, three wickets are gone. Ravindra and Rae stayed until the end of the day.", "Neuseeland hat hundertneun Runs, drei Wickets sind weg. Ravindra und Rae sind bis zum Ende vom Tag geblieben.")
pl("Today at ten o'clock day three begins. Will two hundred and twenty-eight runs be enough?", "Heute um zehn Uhr fängt der dritte Tag an. Reichen zweihundertachtundzwanzig Runs?")
pl("Yesterday we also said: Tribeca LOYAL was in first place, but there was hardly any wind.", "Gestern haben wir auch gesagt: Tribeca LOYAL war an erster Stelle, aber es gab kaum Wind.")
pl("Today: Tribeca LOYAL is still in front. But InfoTrack is coming closer.", "Heute: Tribeca LOYAL ist immer noch vorne. Aber InfoTrack kommt näher.")
pl("At half past three on Sunday InfoTrack was only eight point six nautical miles behind.", "Um halb vier am Sonntag war InfoTrack nur acht Komma sechs Seemeilen dahinter.")
pl("Who will make it to Hobart first? Commodore David Jacobs expects the first yachts late this afternoon or early in the evening. He says: anyone can still win.", "Wer schafft es zuerst nach Hobart? Kommodore David Jacobs erwartet die ersten Jachten heute am späten Nachmittag oder am frühen Abend. Er sagt: Jeder kann noch gewinnen.")
pl("A horse would rather walk to Hobart. Oh well, that is difficult. Hobart belongs to Tasmania. And Tasmania is an island.", "Ein Pferd geht lieber zu Fuß nach Hobart. Na ja, das ist schwierig. Hobart gehört zu Tasmanien. Und Tasmanien ist eine Insel.")

# ---------------- opinion ----------------
en("Opinion: Dight Canning, The Spectator Australia: Labor ends the year humiliated.")
spl("Now: an opinion.", "Jetzt: eine Meinung.")
pl("This is the opinion of Dight Canning in The Spectator Australia. The title: Federal Labor ends year humiliated and diminished.", "Das ist die Meinung von Dight Canning in The Spectator Australia. Der Titel: Labor beendet das Jahr gedemütigt und geschwächt.")
pl("Labor is losing support, he writes. The big defeat at the state election in Victoria at the end of November shows that.", "Labor verliert Unterstützung, schreibt er. Das zeigt die große Niederlage bei der Landtagswahl in Victoria Ende November.")
pl("He writes, in essence: what matters to voters: is the money enough? Do I keep my job? Can I pay my mortgage?", "Er schreibt, sinngemäß: Für die Wähler ist wichtig: Reicht das Geld? Behalte ich meinen Job? Kann ich meinen Kredit bezahlen?")
pl("And: Albanese has stopped listening. But so have the voters.", "Und: Albanese hört nicht mehr zu. Aber die Wähler auch nicht.")
pl("So everybody talks and nobody listens. Like in a stable at six in the morning, just before breakfast.", "Also reden alle, und niemand hört zu. Wie in einem Stall um sechs Uhr am Morgen, kurz vor dem Frühstück.")

# ---------------- Iran ----------------
en("Iran: Iran reports four new tankers on mines. And a tanker is hit off Saudi Arabia.")
spl("The world. First, Iran.", "Die Welt. Zuerst der Iran.")
pl("Yesterday we said: Iran calls the Australian navy a terrorist organisation.", "Gestern haben wir gesagt: Der Iran nennt die australische Marine eine Terrororganisation.")
pl("The foreign ministry in Canberra answers: Iran remains a destabilising force.", "Das Außenministerium in Canberra antwortet: Der Iran bleibt eine destabilisierende Kraft.")
pl("Today: Iran says four more tankers have run onto mines.", "Heute: Der Iran sagt: Noch vier Tanker sind auf Minen gelaufen.")
pl("Two of them, says the Revolutionary Guard, exploded on Sunday and caught fire.", "Zwei davon, sagt die Revolutionsgarde, sind am Sonntag explodiert und haben Feuer gefangen.")
pl("Naturally the Revolutionary Guard also says: these ships were smuggling oil.", "Natürlich sagt die Revolutionsgarde auch: Diese Schiffe haben Öl geschmuggelt.")
pl("And: ships may only sail on routes that are coordinated with the Revolutionary Guard. Otherwise there will be a firm response.", "Und: Schiffe dürfen nur auf Routen fahren, die mit der Revolutionsgarde abgestimmt sind. Sonst gibt es eine harte Antwort.")
pl("Names? Damage? Nothing. It is not confirmed.", "Namen? Schäden? Nichts. Bestätigt ist das nicht.")
pl("The Revolutionary Guard counts two tankers, the Iranian navy counts two tankers. Two plus two is four. That is the only thing here you can check.", "Die Revolutionsgarde zählt zwei Tanker, die iranische Marine zählt zwei Tanker. Zwei plus zwei ist vier. Das ist hier das Einzige, was man prüfen kann.")
pl("A horse can count to four as well. With its hoof.", "Bis vier zählen kann ein Pferd auch. Mit dem Huf.")
pl("And the British agency UKMTO reports: an unknown projectile hit a tanker in the Gulf, about one hundred and twenty-eight kilometres from Jubail, in Saudi Arabia.", "Und die britische Behörde UKMTO meldet: Ein unbekanntes Geschoss hat einen Tanker im Golf getroffen, etwa hundertachtundzwanzig Kilometer von Jubail, in Saudi-Arabien.")
pl("The projectile hit the engine room, and there was a fire on deck. The crew is safe.", "Das Geschoss hat den Maschinenraum getroffen, und auf dem Deck gab es ein Feuer. Die Crew ist in Sicherheit.")

# ---------------- Ukraine ----------------
en("Ukraine: Putin speaks of chemistry with Trump. And Russia keeps attacking.")
spl("Now Ukraine.", "Jetzt die Ukraine.")
pl("Yesterday we said: about one hour after the end of the ceasefire, Russia attacked again.", "Gestern haben wir gesagt: Etwa eine Stunde nach dem Ende vom Waffenstillstand hat Russland wieder angegriffen.")
pl("Today: Putin speaks on Russian television about Trump. He says: there is a certain chemistry between us.", "Heute: Putin spricht im russischen Fernsehen über Trump. Er sagt: Es gibt eine gewisse Chemie zwischen uns.")
pl("He says: I trust President Trump. And peace in Ukraine? The sooner, the better.", "Er sagt: Ich vertraue Präsident Trump. Und Frieden in der Ukraine? Je früher, desto besser.")
pl("Chemistry? A horse trusts only one person: the one with the oats.", "Chemie? Ein Pferd vertraut nur einem Menschen: dem mit dem Hafer.")
pl("But Russia keeps attacking. In the night to Sunday Russia sent two hundred and twenty-nine drones.", "Aber Russland greift weiter an. In der Nacht auf Sonntag hat Russland zweihundertneunundzwanzig Drohnen geschickt.")
pl("Ukraine shot down or stopped one hundred and ninety-two of them.", "Hundertzweiundneunzig davon hat die Ukraine abgeschossen oder gestoppt.")
pl("The news agency AP counts: on Sunday at least twelve people died in Ukraine.", "Die Nachrichtenagentur AP zählt: Am Sonntag sind in der Ukraine mindestens zwölf Menschen gestorben.")
pl("In Kremenchuk a drone hit an apartment block. Governor Diakivnych says: a woman died, twenty-nine people are injured, among them a child.", "In Krementschuk hat eine Drohne ein Wohnhaus getroffen. Gouverneur Djakiwnytsch sagt: Eine Frau ist gestorben, neunundzwanzig Menschen sind verletzt, darunter ein Kind.")
pl("The next ceasefire: from the thirty-first of December at one minute past eight in the morning, our time in Canberra, to the second of January.", "Der nächste Waffenstillstand: ab dem einunddreißigsten Dezember um acht Uhr eins am Morgen, bei uns in Canberra, bis zum zweiten Januar.")

# ---------------- today in history ----------------
en("Today in history: South Australia is proclaimed, 28 December 1836.")
spl("Today in history.", "Heute in der Geschichte.")
pl("The twenty-eighth of December 1836. The ship Buffalo arrives at Holdfast Bay, today Glenelg, near Adelaide.", "Der achtundzwanzigste Dezember achtzehnhundertsechsunddreißig. Das Schiff Buffalo kommt in Holdfast Bay an, heute Glenelg, bei Adelaide.")
pl("On board: Governor John Hindmarsh. Under a big gum tree his secretary George Stevenson reads out the proclamation.", "An Bord: Gouverneur John Hindmarsh. Unter einem großen Eukalyptusbaum liest sein Sekretär George Stevenson die Proklamation vor.")
pl("Now South Australia is a colony. About two hundred people are there.", "Jetzt ist Südaustralien eine Kolonie. Etwa zweihundert Leute sind dabei.")
pl("The ship fires a fifteen-gun salute.", "Das Schiff feuert fünfzehn Salutschüsse.")
pl("Fifteen shots for a new colony. A horse thinks nothing of that: too loud. It would rather celebrate quietly, with a carrot.", "Fünfzehn Schüsse für eine neue Kolonie. Ein Pferd hält nichts davon: zu laut. Es feiert lieber leise, mit einer Karotte.")
pl("The tree died, but it has stayed: since 1963 in concrete. Since 1857 people have celebrated there every year.", "Der Baum ist abgestorben, aber er ist geblieben: seit neunzehnhundertdreiundsechzig in Beton. Seit achtzehnhundertsiebenundfünfzig feiern die Leute dort jedes Jahr.")
pl("And today South Australia is glad about a public holiday. Many people may stay at home.", "Und heute freut sich Südaustralien über einen Feiertag. Viele dürfen zu Hause bleiben.")

# ---------------- good news ----------------
en("Good news: a couple in Minnesota rescues two people with a ladder.")
spl("And now, a good piece of news.", "Und jetzt eine gute Nachricht.")
pl("Minnesota, in the USA. The twenty-third of December, in the evening, in a snowstorm.", "Minnesota, in den USA. Der dreiundzwanzigste Dezember, am Abend, in einem Schneesturm.")
pl("Andrew and Gabby Ryski drove home from a shop. They took the back roads.", "Andrew und Gabby Ryski sind von einem Geschäft nach Hause gefahren. Sie haben die Nebenstraßen genommen.")
pl("At Pelican Lake they see a car in the ice, about four and a half metres from the shore.", "Am Pelican Lake sehen sie ein Auto im Eis, etwa viereinhalb Meter vom Ufer.")
pl("The car has broken through the ice. Two people are sitting on the roof. The water reaches up to the roof.", "Das Auto ist durch das Eis gebrochen. Zwei Menschen sitzen auf dem Dach. Das Wasser reicht bis zum Dach.")
pl("Andrew took a ladder from his pick-up and laid it all the way to the car.", "Andrew hat eine Leiter aus seinem Pick-up genommen und bis zum Auto gelegt.")
pl("First the woman comes across, then the man. Nobody is hurt.", "Zuerst kommt die Frau herüber, dann der Mann. Niemand ist verletzt.")
pl("Andrew says: I had a ladder, let's do it.", "Andrew sagt: Ich hatte eine Leiter, also los.")
pl("And Gabby says: that is what Christmas is all about.", "Und Gabby sagt: Darum geht es an Weihnachten.")
pl("A horse on ice: that is dangerous, and not elegant. A horse would rather stay on the shore. And watch.", "Ein Pferd auf dem Eis: Das ist gefährlich und nicht elegant. Ein Pferd bleibt lieber am Ufer. Und schaut zu.")

# ---------------- grammar of the day: er / sie / es + -t ----------------
spl("The grammar of the day.", "Die Grammatik des Tages.")
en("Pattern of the day: after he, she or it, the verb ends in -t. Sein becomes ist, haben becomes hat.")
pl("To write: Bunnings writes to hundreds of thousands of customers.", "Schreiben: Bunnings schreibt an Hunderttausende Kunden.")
pl("To come: InfoTrack is coming closer.", "Kommen: InfoTrack kommt näher.")
pl("To pull: the captain pulls the cart.", "Ziehen: Der Kapitän zieht den Wagen.")
pl("To celebrate: South Australia celebrates today.", "Feiern: Südaustralien feiert heute.")
pl("To be glad: South Australia is glad about a public holiday.", "Sich freuen: Südaustralien freut sich über einen Feiertag.")
pl("To be: Tribeca LOYAL is still in front.", "Sein: Tribeca LOYAL ist immer noch vorne.")
pl("To have: New Zealand has one hundred and nine runs.", "Haben: Neuseeland hat hundertneun Runs.")

# ---------------- Hörtest (exam ear) ----------------
spl("The exam ear.", "Der Hörtest.")
en("Exam ear. German only, one time. An announcement at a zoo. Listen for the time.")
pl("Listen carefully. Afterwards comes a question. Let's go!", "Hören Sie gut zu. Nachher kommt eine Frage. Los geht's!")
p1("Liebe Besucher, herzlich willkommen im Zoo!")
p1("Heute ist es sehr heiß. Darum füttern wir die Pinguine nicht um drei Uhr, sondern erst um zwanzig nach fünf.")
p1("Bitte trinken Sie genug Wasser. Eine Flasche kostet heute nur zwei Euro.")
p1("Und bitte füttern Sie die Tiere nicht selbst. Das ist gefährlich, für Sie und für die Tiere. Vielen Dank!")
pl("Question: when does the zoo feed the penguins today?", "Frage: Wann füttert der Zoo heute die Pinguine?")
pl("Answer: at twenty past five, not at three. Did you manage it?", "Antwort: um zwanzig nach fünf, nicht um drei. Haben Sie es geschafft?")

# ---------------- recap ----------------
spl("In short.", "Kurz gesagt.")
pl("The hack at Bunnings is perhaps much bigger: Bunnings is writing to hundreds of thousands of customers.", "Der Hackerangriff bei Bunnings ist vielleicht viel größer: Bunnings schreibt an Hunderttausende Kunden.")
pl("Australia lost all ten wickets: two hundred and twenty-eight runs. New Zealand has one hundred and nine, three wickets are gone.", "Australien hat alle zehn Wickets verloren: zweihundertachtundzwanzig Runs. Neuseeland hat hundertneun, drei Wickets sind weg.")
pl("Tribeca LOYAL is still in front, but InfoTrack is coming closer. Who will make it to Hobart first?", "Tribeca LOYAL ist immer noch vorne, aber InfoTrack kommt näher. Wer schafft es zuerst nach Hobart?")
pl("Iran says four more tankers have run onto mines. It is not confirmed.", "Der Iran sagt: Noch vier Tanker sind auf Minen gelaufen. Bestätigt ist das nicht.")
pl("Putin says about Trump: there is a certain chemistry between us. But Russia keeps attacking.", "Putin sagt über Trump: Es gibt eine gewisse Chemie zwischen uns. Aber Russland greift weiter an.")
pl("South Australia celebrates its proclamation. And in Minnesota a ladder saved two people.", "Südaustralien feiert seine Proklamation. Und in Minnesota hat eine Leiter zwei Menschen gerettet.")

# ---------------- words of the day ----------------
spl("The words of the day. Let's go!", "Die Wörter des Tages. Los geht's!")
pl("dangerous", "gefährlich")
pl("A horse on ice: that is dangerous.", "Ein Pferd auf dem Eis: Das ist gefährlich.")
pl("has taken", "hat genommen")
pl("Andrew took a ladder from his pick-up.", "Andrew hat eine Leiter aus seinem Pick-up genommen.")
pl("has driven, has gone (in a vehicle)", "ist gefahren")
pl("Andrew and Gabby Ryski drove home from a shop.", "Andrew und Gabby Ryski sind von einem Geschäft nach Hause gefahren.")
pl("has stayed", "ist geblieben")
pl("The tree died, but it has stayed.", "Der Baum ist abgestorben, aber er ist geblieben.")
pl("to manage, to get it done", "schaffen")
pl("Who will make it to Hobart first?", "Wer schafft es zuerst nach Hobart?")
pl("to be enough", "reichen")
pl("Will two hundred and twenty-eight runs be enough?", "Reichen zweihundertachtundzwanzig Runs?")
pl("to belong", "gehören")
pl("Hobart belongs to Tasmania.", "Hobart gehört zu Tasmanien.")
pl("to be glad", "sich freuen")
pl("South Australia is glad about a public holiday.", "Südaustralien freut sich über einen Feiertag.")
pl("may, to be allowed to", "dürfen")
pl("Many people may stay at home.", "Viele dürfen zu Hause bleiben.")
pl("Oh well.", "Na ja.")
pl("Oh well, that is difficult.", "Na ja, das ist schwierig.")

# ---------------- close ----------------
pl("That was the news, straight from the horse's mouth. Goodbye, listeners. See you tomorrow.", "Das waren die Nachrichten, direkt vom Pferd. Auf Wiederhören, liebe Hörer. Bis morgen.")
p1pl("Now everything again, in German only.", "Jetzt alles noch einmal, nur auf Deutsch.")

JOB = "jobs/0131-news-2026-12-28.json"
job = {
 "type": "news", "lang": "de", "voice_de": "de_DE-thorsten-medium", "speed_de": 1.0,
 "date": "2026-12-28", "music": "v5",
 "title": "Ex Ōre Equī · Deutsch · Montag (Mon 28 Dec 2026)",
 "summary": ("Canberra: 13–32°, mostly sunny, slight chance of a shower (10%, 0 mm), wind light becoming NE 15–20 km/h in the evening; Tue 29 Dec 15–36°, sunny, 5% (BOM Lyneham, issued 5:00 am Mon 28 Dec). "
             "Sydney 29 sunny (BOM Haymarket, 12:50 am Mon), Melbourne 35 partly cloudy / cloud clearing (Bundoora, 5:00 am Mon), Brisbane 33 partly cloudy, slight chance of a shower (Ascot, 4:00 am Mon), Perth 24 cloud clearing, S–SW winds 30–45 km/h (Hocking, 2:00 am Mon), Adelaide 34 sunny (O'Halloran Hill, 4:30 am Mon), Hobart 25 partly cloudy (North Hobart, issued 11:03 am Sun 27 Dec); Darwin left out (no fresh issue). Beyond The Valley festival (Barunah Plains, Vic) cancelled for 28–29 Dec: forecast 36°C Mon, 40°C Tue, winds up to 60 km/h, possible severe storms (ABC 27 Dec). "
             "Australia: Bunnings now emailing 'hundreds of thousands' of customers (first estimate 10 Dec: ~70,000 customers and suppliers); names, addresses, phone numbers, Flybuys numbers, no credit cards; Bunnings does not know how many were hit (7NEWS via newsbeep 27 Dec; ABC). Electrolux: up to 18,000 customers' card details may have been stolen; five websites compromised from early September, fixed on Christmas Day (same). More than 100 federal portals across 10 departments closed until early January; Taylor 24 Dec: 'Australians are being left to piece together the extent of the shutdown'; Burke: 'reckless of Angus Taylor to use Christmas Eve to spread fear and panic' (AAP via Yahoo 24 Dec). "
             "Sport: 3rd Test, MCG, day 2: Australia all out 228 (Cummins 58 off 125, Head 48, Smith 27); Ravindra 4-14 (career best), Jamieson 3-66; stumps NZ 3-109 off 45 overs, trail by 119 (Conway 47, Latham 29, Nicholls 5; Ravindra 23*, nightwatchman Rae 5*); Hazlewood: 'It's pretty even, I think, at the moment'; day 3 from 10 am AEDT (WION, Outlook India, ABC live 27 Dec). Sydney to Hobart: 3:30 pm Sun Tribeca LOYAL 306.9 nm to go, InfoTrack 8.6 nm behind (down from 24.6 nm at noon; race site headline 'InfoTrack closes in on Tribeca LOYAL'); Commodore David Jacobs expects a finish 'late Monday afternoon or early evening', 'It's still anyone's game'; retired: Mako, Foggy Dew; 89 racing (rolexsydneyhobart.com day 2). "
             "Opinion: Dight Canning, 'Federal Labor ends year humiliated and diminished' (The Spectator Australia, Flat White, 28 Dec): Labor's support collapsing, shown by its heavy loss at Victoria's late-November state election; no spending cuts to ease inflation and interest rates; 'Voters care about making ends meet, keeping their jobs and paying their mortgages'; 'Albanese has stopped listening – but so too have voters.' "
             "Iran: IRGC Navy says two tankers 'exploded and caught fire after hitting naval mines early on Sunday' (west of the strait; north of Umm al-Ghanam), accuses them of 'oil smuggling'; Iran's Army navy says two more 'violating' tankers hit mines east of the strait; no names, casualties or damage given; unverified; IRGC: ships on routes not coordinated with its traffic control centre will meet a 'firm response' (Tasnim, Xinhua, Türkiye Today 27 Dec). UKMTO: a tanker hit by an 'unknown projectile' ~69 nm (128 km) NE of Jubail, Saudi Arabia; engine room hit, fire on the upper deck; crew 'safe and accounted for' (Times of Israel, AzerNews 27 Dec). DFAT spokesperson 25 Dec on Iran's RAN listing: Iran 'remains a destabilising force… The Australian Government will not allow Iran to undermine the safety of Australians or sow division in our community.' Brent last settled US$90.80 Thu 24 Dec; ICE/NYMEX reopen Mon 28 Dec (FX Leaders 26 Dec). "
             "Ukraine: Putin on state TV (Zarubin, aired 27 Dec): 'There is a certain chemistry between us. I trust President Trump and hope he trusts me too.'; on peace: 'The sooner, the better.' (Kyiv Post). Night to 27 Dec: 229 drones, 192 downed or suppressed (Air Force via Kyiv Post, NV). AP: at least 12 killed on 27 Dec; Kremenchuk: a drone hit a five-storey apartment block, 1 woman killed, 29 injured incl. a child (governor Diakivnych); Kyiv daytime strikes 1 killed, 6 injured incl. a 13-year-old (Kyiv Independent); Zelensky: in the past week 1,750+ drones, nearly 1,000 glide bombs, 87 missiles (Al Jazeera 27 Dec). Next truce 00:01 Moscow 31 Dec (8:01 am Canberra) to 2 Jan. "
             "Today in history: 28 Dec 1836, Holdfast Bay (Glenelg): HMS Buffalo arrived that morning; Governor John Hindmarsh's proclamation read by his private secretary George Stevenson under a large gum tree (the Old Gum Tree); about 200 present; 15-gun salute from the ship; colonists 'to prove themselves worthy to be the Founders of a great and free Colony'; ceremony every year since 1857; tree died, encased in concrete 1963; Mon 28 Dec 2026 is an additional public holiday in SA (SA History Hub, Adelaidia, Holdfast Bay Council, Wikipedia, SafeWork SA). "
             "Good news: Buffalo, Minnesota, Wed 23 Dec, evening, in a snowstorm: Andrew and Gabby Ryski, driving home from a store in Monticello on back roads, found a car that had broken through the ice of Pelican Lake about 15 ft from shore, under water up to the roof, two people on its roof; Andrew laid a ladder from his truck across; the woman, then the man crossed; no one injured; Andrew: 'it was just \"I had a ladder,\" let's do it'; Gabby: 'It's what Christmas is all about.' (CBS Minnesota 24 Dec; CTV/CP24 25 Dec; Good News Network 27 Dec). "
             "Grammar of the day: er/sie/es + -t (and sein, haben). Exam ear: a zoo announcement (penguin feeding at twenty past five, not three). Every line in English, then German; then all the German again."),
 "lines": L,
}

# target words: NO card first answered on the 4 am days 27–28 Dec (his last answer 27 Dec 06:35), so his most missed cards of the last 7 days (verheiratet skipped: CARE).
TARGETS = {
 "gefährlich": r"\b[Gg]efährlich\w*", "hat genommen": r"\bgenommen\b", "Na ja.": r"Na ja", "sich freuen": r"\bfreu\w*",
 "ist gefahren": r"\bgefahren\b", "schaffen": r"\b(schaff\w*|geschafft)\b", "etwa": r"\b[Ee]twa\b", "ist geblieben": r"\bgeblieben\b",
 "gehören": r"\bgehör\w*", "feiern": r"\b[Ff]eier[nt]\b", "reichen": r"\b[Rr]eich(en|t)\b", "ziehen": r"\b[Zz]ieh\w*",
 "davon": r"\bdavon\b", "dürfen": r"\b[Dd]ürf\w*", "natürlich": r"\b[Nn]atürlich\b", }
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
