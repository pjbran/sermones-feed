# Ex Ōre Equī · Deutsch · Donnerstag 10 Dezember 2026. Free voices (Jenny + Thorsten). English → German on every line, then all the German again.
# Level: week 2 = A1 to A2 (Perfekt, weil / dass, separable verbs, dative, comparatives). Grammar of the day (Thursday): war / hatte.
# Sources (read 10 Dec 2026, early morning, Canberra): Bureau of Meteorology place pages (Canberra Central, The Rocks, East Melbourne, Brisbane City,
# East Perth, North Adelaide, West Hobart; Darwin stale, left out) · SMH via Headtopics, CommBank, The Nightly, ABC, ABS, Woolworths Group, iTWire (Australia) ·
# The Spectator Australia (opinion) · The Defense Post, Xinhua, gCaptain, Business Recorder, ABC News, KVIA/CNN (Iran) ·
# Ukrinform, Kyiv Independent, News4Jax/AP, The Defense Post, UNN, Latin Times (Ukraine) · KOLD/Gray TV, Good News Network (good news).
import json, re
L = []
def en(t): L.append(['en', t])
def p1(t): L.append(['p1', t])
def pl(e, t): L.append(['pl', e, t])
def spl(e, t): L.append(['spl', e, t])
def p1pl(e, t): L.append(['p1pl', e, t])

# ---------------- opening ----------------
spl("Hello, listeners. This is the news, straight from the horse's mouth.", "Hallo, liebe Hörer. Hier sind die Nachrichten, direkt vom Pferd.")
pl("Today is Thursday, the tenth of December, 2026.", "Heute ist Donnerstag, der zehnte Dezember zweitausendsechsundzwanzig.")
pl("First the weather. Then Australia: tomorrow the budget update comes. And Woolworths has a problem with hackers.", "Zuerst das Wetter. Dann Australien: Morgen kommt das Budget-Update. Und Woolworths hat ein Problem mit Hackern.")
pl("Then an opinion, and the world: Iran and Ukraine.", "Dann eine Meinung und die Welt: der Iran und die Ukraine.")
pl("And at the end a good piece of news: a young man, a fire and a lot of courage. Let's go!", "Und am Ende eine gute Nachricht: ein junger Mann, ein Feuer und viel Mut. Los geht's!")

# ---------------- weather ----------------
en("The weather. Canberra today: 10 to 30, sunny, no rain. Friday: 13 to 34, sunny.")
spl("The weather.", "Das Wetter.")
pl("Today in Canberra: sun. In the morning ten degrees, in the afternoon thirty degrees.", "Heute in Canberra: Sonne. Am Morgen zehn Grad, am Nachmittag dreißig Grad.")
pl("The chance of rain is zero per cent.", "Die Regenchance ist null Prozent.")
pl("The wind comes from the north-west: fifteen to twenty-five kilometres an hour. Late in the evening it comes from the east.", "Der Wind kommt aus dem Nordwesten: fünfzehn bis fünfundzwanzig Kilometer pro Stunde. Spät am Abend kommt er aus dem Osten.")
pl("Tomorrow, Friday: thirteen to thirty-four degrees and sun.", "Morgen, am Freitag: dreizehn bis vierunddreißig Grad und Sonne.")
pl("Thirty-four degrees! Every clever animal on the paddock looks for the shade. The others simply run after the clever ones. That is also a strategy.", "Vierunddreißig Grad! Jedes kluge Tier auf der Weide sucht den Schatten. Die anderen laufen einfach den klugen Tieren hinterher. Das ist auch eine Strategie.")
pl("In Sydney twenty-seven degrees and sun. In Melbourne twenty-two degrees, clouds and perhaps a shower.", "In Sydney siebenundzwanzig Grad und Sonne. In Melbourne zweiundzwanzig Grad, Wolken und vielleicht ein Schauer.")
pl("In Brisbane thirty-four degrees and perhaps showers. In the afternoon perhaps storms, perhaps strong storms.", "In Brisbane vierunddreißig Grad und vielleicht Schauer. Am Nachmittag vielleicht Gewitter, vielleicht starke Gewitter.")
pl("In Perth twenty-six degrees, a few clouds, and early in the morning showers.", "In Perth sechsundzwanzig Grad, ein paar Wolken und früh am Morgen Schauer.")
pl("In Adelaide twenty-six degrees, and the clouds go away. In Hobart seventeen degrees, clouds and showers.", "In Adelaide sechsundzwanzig Grad, und die Wolken gehen weg. In Hobart siebzehn Grad, Wolken und Schauer.")
pl("Sun in Canberra, sun in Sydney: wonderful weather. But please: in the shade.", "Sonne in Canberra, Sonne in Sydney: wunderbares Wetter. Aber bitte: im Schatten.")

# ---------------- Australia ----------------
en("Australia. The budget update comes tomorrow: more than 6 billion dollars in savings. Chalmers: 'There's no question that we have to cut.'")
spl("Australia.", "Australien.")
pl("Yesterday we said: the rate stays the same, and on Friday the budget update comes. Today: the update comes tomorrow, and the topic is savings.", "Gestern haben wir gesagt: Der Zins bleibt gleich, und am Freitag kommt das Budget-Update. Heute: Das Update kommt morgen, und das Thema sind Einsparungen.")
pl("Reports say: in the update there are more than six billion dollars in savings.", "Berichte sagen: Im Update sind mehr als sechs Milliarden Dollar Einsparungen.")
pl("Treasurer Jim Chalmers says: no question: we must cut.", "Finanzminister Jim Chalmers sagt: Keine Frage: Wir müssen kürzen.")
pl("The government is concentrating on savings. The reason: in the next four years taxes bring in about fourteen billion dollars less than expected in May.", "Die Regierung konzentriert sich auf Einsparungen. Der Grund: In den nächsten vier Jahren bringen die Steuern rund vierzehn Milliarden Dollar weniger ein als im Mai erwartet.")
pl("Fewer oats in the stable? That is not fair. That is a scandal.", "Weniger Hafer im Stall? Das ist nicht fair. Das ist ein Skandal.")
pl("The Commonwealth Bank expects a deficit of about twenty-five billion dollars this year.", "Die Commonwealth Bank erwartet in diesem Jahr ein Defizit von etwa fünfundzwanzig Milliarden Dollar.")
pl("Its chief economist Luke Yeaman says: the treasurer does not want to cut too hard, because that raises the risk of a recession.", "Ihr Chefökonom Luke Yeaman sagt: Der Finanzminister will nicht zu hart kürzen, denn das erhöht das Risiko für eine Rezession.")
pl("Opposition leader Angus Taylor says: Jim Chalmers is hopeless. We should take his place.", "Oppositionsführer Angus Taylor sagt: Jim Chalmers ist hoffnungslos. Wir sollten an seine Stelle treten.")
pl("Shadow treasurer Tim Wilson says: Chalmers has surrendered to inflation and unemployment.", "Schatten-Finanzminister Tim Wilson sagt: Chalmers hat vor der Inflation und der Arbeitslosigkeit kapituliert.")
pl("A shadow minister: at thirty-four degrees, that is a good job.", "Ein Schatten-Minister: Bei vierunddreißig Grad ist das ein guter Job.")
pl("Once more: tomorrow the budget update comes, with more than six billion dollars in savings. The test is tomorrow, and the test costs nerves.", "Noch einmal: Morgen kommt das Budget-Update, mit mehr als sechs Milliarden Dollar Einsparungen. Der Test ist morgen, und der Test kostet Nerven.")

# ---------------- Woolworths ----------------
en("Woolworths: a second cyber incident in less than a week. Online shopping is shut; the shops are open.")
pl("And another topic: Woolworths has a problem. A second cyber incident in less than a week.", "Und noch ein Thema: Woolworths hat ein Problem. Ein zweiter Cyber-Vorfall in weniger als einer Woche.")
pl("Online shopping at Woolworths, BIG W and Milkrun is completely closed. Orders get their money back.", "Das Online-Shopping bei Woolworths, BIG W und Milkrun ist komplett geschlossen. Für Bestellungen gibt es Geld zurück.")
pl("For the customers that costs nerves. But no panic: the shops are open.", "Für die Kunden kostet das Nerven. Aber keine Panik: Die Geschäfte sind offen.")
pl("The first attack was on the fourth of December. It hit a database with about fourteen million customer records: names, dates of birth, addresses.", "Der erste Angriff war am vierten Dezember. Er hat eine Datenbank mit rund vierzehn Millionen Kundendaten getroffen: Namen, Geburtsdaten, Adressen.")
pl("Now stolen data is on the dark web. A seller claims: ten point three million records.", "Jetzt sind gestohlene Daten im Darknet. Ein Verkäufer behauptet: zehn Komma drei Millionen Datensätze.")
pl("A horse never steals data. Only carrots. And it never gives them back.", "Ein Pferd stiehlt nie Daten. Nur Karotten. Und es gibt sie nie zurück.")

# ---------------- opinion ----------------
en("Opinion. Rowan Dean in The Spectator Australia: 'Angus Taylor said the unsayable.'")
spl("Now: an opinion.", "Jetzt: eine Meinung.")
pl("This is the opinion of Rowan Dean in The Spectator Australia. He is the editor. His article is called: Angus Taylor said the unsayable.", "Das ist die Meinung von Rowan Dean im Spectator Australia. Er ist der Chefredakteur. Sein Artikel heißt: Angus Taylor hat das Unsagbare gesagt.")
pl("The scene: Bondi, on Sunday, the sixth of December. A memorial event with the title We are One.", "Die Szene: Bondi, am Sonntag, dem sechsten Dezember. Eine Gedenkfeier mit dem Titel We are One.")
pl("There Taylor gave a speech. His topic: hatred of Jews in Australia.", "Dort hat Taylor eine Rede gehalten. Sein Thema: Judenhass in Australien.")
pl("Taylor said: the antisemitic marches will end.", "Taylor hat gesagt: Die antisemitischen Märsche hören auf.")
pl("And: the hate preachers get thrown out – and they stay out.", "Und: Die Hassprediger fliegen raus – und sie bleiben draußen.")
pl("Dean writes: full marks to Angus Taylor. He goes much further than any other leader of the Coalition.", "Dean schreibt: Volle Punktzahl für Angus Taylor. Er geht viel weiter als jeder andere Chef von der Koalition.")
pl("Dean also criticises Labor and the royal commission: they do not call Islamist evil by its name.", "Dean kritisiert auch Labor und die königliche Kommission: Sie nennen das islamistische Böse nicht beim Namen.")
pl("Full marks: on the racetrack that almost never happens. There is only first, second, and the horse with the lovely character.", "Volle Punktzahl: Auf der Rennbahn gibt es das fast nie. Dort gibt es nur einen Ersten, einen Zweiten und das Pferd mit dem schönen Charakter.")

# ---------------- Iran ----------------
en("Iran. Qatar blames Iran for the attack on its gas tanker.")
spl("The world. First, Iran.", "Die Welt. Zuerst der Iran.")
pl("Yesterday we said: Iran has no oil on the water. Today: Qatar is angry with Iran.", "Gestern haben wir gesagt: Der Iran hat kein Öl auf dem Wasser. Heute: Katar ist wütend auf den Iran.")
pl("On Monday a projectile hit the Qatari gas tanker Umm Slal. Nobody in the crew is hurt, not the captain either.", "Am Montag hat ein Geschoss den katarischen Gastanker Umm Slal getroffen. Niemand von der Besatzung ist verletzt, auch nicht der Kapitän.")
pl("On Wednesday Qatar's foreign ministry said: Iran is to blame. That is a grave escalation.", "Am Mittwoch hat das Außenministerium von Katar gesagt: Der Iran ist schuld. Das ist eine schwere Eskalation.")
pl("Every captain in the Gulf now knows the risk. He looks at the water twice. A horse looks once – and drinks.", "Jeder Kapitän im Golf kennt jetzt das Risiko. Er schaut zweimal auf das Wasser. Ein Pferd schaut einmal – und trinkt.")
pl("Iran's navy says: the Strait of Hormuz will not open again. First Iran must reach its goals and demands.", "Die Marine vom Iran sagt: Die Straße von Hormus öffnet nicht wieder. Zuerst muss der Iran seine Ziele und Forderungen erreichen.")
pl("The Americans say something else. CENTCOM says: in recent months about four thousand five hundred ships have gone through Hormuz, under American protection.", "Die Amerikaner sagen etwas anderes. Das CENTCOM sagt: In den letzten Monaten sind rund viertausendfünfhundert Schiffe durch Hormus gefahren, unter amerikanischem Schutz.")
pl("US Treasury Secretary Scott Bessent says: the pressure speeds up Iran's economic collapse.", "US-Finanzminister Scott Bessent sagt: Der Druck beschleunigt den wirtschaftlichen Zusammenbruch vom Iran.")
pl("On Wednesday afternoon in London a barrel of Brent cost ninety-one dollars and ten cents.", "Am Mittwochnachmittag in London hat ein Barrel Brent einundneunzig Dollar und zehn Cent gekostet.")
pl("Once more: Qatar says Iran is to blame for the attack on Qatar's tanker. And the Americans say: four thousand five hundred ships under American protection.", "Noch einmal: Katar sagt, der Iran ist schuld am Angriff auf den Tanker von Katar. Und die Amerikaner sagen: viertausendfünfhundert Schiffe unter amerikanischem Schutz.")

# ---------------- Ukraine ----------------
en("Ukraine. 76 drones overnight. The Americans hope for a prisoner swap before Christmas.")
spl("Now Ukraine.", "Jetzt die Ukraine.")
pl("Yesterday we said: Budanov hopes for a big prisoner swap. Today: the Americans hope for it too, before Christmas.", "Gestern haben wir gesagt: Budanow hofft auf einen großen Gefangenenaustausch. Heute: Auch die Amerikaner hoffen darauf, vor Weihnachten.")
pl("In the night to Wednesday Russia sent seventy-six drones, and missiles too: Iskander, S-400 and Zircon.", "In der Nacht auf Mittwoch hat Russland sechsundsiebzig Drohnen geschickt, und dazu Raketen: Iskander, S-vierhundert und Zirkon.")
pl("By half past seven in the morning the air force stops fifty drones. But there are hits in twenty-four places.", "Bis halb acht am Morgen stoppt die Luftwaffe fünfzig Drohnen. Aber es gibt Treffer an vierundzwanzig Orten.")
pl("In one day: four dead and forty-one injured in Ukraine.", "An einem Tag: vier Tote und einundvierzig Verletzte in der Ukraine.")
pl("On Tuesday Jared Kushner spoke with the Kremlin. He says: we hope for a big prisoner swap between Russia and Ukraine before Christmas.", "Am Dienstag hat Jared Kushner mit dem Kreml gesprochen. Er sagt: Wir hoffen auf einen großen Gefangenenaustausch zwischen Russland und der Ukraine vor Weihnachten.")
pl("CIA director John Ratcliffe says: at the front it is almost a strategic stalemate.", "CIA-Direktor John Ratcliffe sagt: An der Front ist es fast ein strategisches Patt.")
pl("Stalemate: nobody goes forwards, nobody goes back. On the paddock that has another name: lunch break.", "Patt: Keiner geht vorwärts, keiner geht zurück. Auf der Weide hat das einen anderen Namen: Mittagspause.")
pl("Today at twelve o'clock Moscow time Putin gives his big annual press conference. In Canberra that is at eight o'clock in the evening.", "Heute um zwölf Uhr Moskauer Zeit gibt Putin seine große Jahrespressekonferenz. In Canberra ist das um acht Uhr am Abend.")
pl("Once more: the Americans hope for a prisoner swap before Christmas. And the attacks go on.", "Noch einmal: Die Amerikaner hoffen auf einen Gefangenenaustausch vor Weihnachten. Und die Angriffe gehen weiter.")

# ---------------- good news ----------------
en("Good news, from Tennessee. A teenager runs back into his burning house and saves his family.")
spl("And now, a good piece of news. From America.", "Und jetzt eine gute Nachricht. Aus Amerika.")
pl("This is Quentin Ward. He is in his last year at a high school in Clarksville, in Tennessee.", "Das ist Quentin Ward. Er ist im letzten Schuljahr an einer Highschool in Clarksville, in Tennessee.")
pl("The scene: a Monday at the end of November, before Thanksgiving. Quentin is playing a video game.", "Die Szene: ein Montag Ende November, vor Thanksgiving. Quentin spielt ein Videospiel.")
pl("He hears his brothers upstairs. He thinks: they are fighting. He runs upstairs.", "Er hört seine Brüder oben. Er denkt: Die streiten. Er rennt nach oben.")
pl("But it is not a fight. The house is on fire.", "Aber es ist kein Streit. Das Haus brennt.")
pl("His brothers and sisters are still inside. Quentin does not run away. He runs forwards, back into the burning house.", "Seine Geschwister sind noch drinnen. Quentin rennt nicht weg. Er rennt vorwärts, zurück ins brennende Haus.")
pl("A horse has four legs and runs away from fire. Quentin has only two, and he runs back in. That is courage.", "Ein Pferd hat vier Beine und rennt vor dem Feuer weg. Quentin hat nur zwei, und er rennt zurück hinein. Das ist Mut.")
pl("The whole family gets out, and the pets too. Then Quentin and a brother fight the fire.", "Die ganze Familie kommt raus, und die Haustiere auch. Dann kämpfen Quentin und ein Bruder gegen das Feuer.")
pl("Quentin has bad burns on his hands. He was in hospital for about a week.", "Quentin hat schwere Verbrennungen an den Händen. Er war etwa eine Woche im Krankenhaus.")
pl("He says: I looked at my hands, and they were all black and all bloody.", "Er sagt: Ich habe auf meine Hände geschaut, und sie waren ganz schwarz und ganz blutig.")
pl("The family was in hospital at Thanksgiving. Now people are donating money for the family.", "Die Familie war an Thanksgiving im Krankenhaus. Jetzt spenden Leute Geld für die Familie.")
pl("His mother says: we are so, so thankful and grateful.", "Seine Mutter sagt: Wir sind so, so dankbar.")
pl("A hero with strong nerves? Yes. And a wonderful brother.", "Ein Held mit starken Nerven? Ja. Und ein wunderbarer Bruder.")
pl("Once more: Quentin went back into the fire and saved his family.", "Noch einmal: Quentin ist zurück ins Feuer gegangen und hat seine Familie gerettet.")

# ---------------- grammar of the day: war / hatte ----------------
spl("The grammar of the day.", "Die Grammatik des Tages.")
en("Pattern of the day: the past of sein and haben: war and hatte.")
pl("In October unemployment was at four point nine per cent.", "Im Oktober war die Arbeitslosigkeit bei vier Komma neun Prozent.")
pl("Woolworths had two cyber incidents in less than a week.", "Woolworths hatte zwei Cyber-Vorfälle in weniger als einer Woche.")
pl("The scene was Bondi, on Sunday.", "Die Szene war Bondi, am Sonntag.")
pl("The tankers under American protection had, together, more than two billion barrels of oil on board.", "Die Tanker unter amerikanischem Schutz hatten zusammen mehr als zwei Milliarden Barrel Öl an Bord.")
pl("Quentin had bad burns on his hands. He was in hospital for a week.", "Quentin hatte schwere Verbrennungen an den Händen. Er war eine Woche im Krankenhaus.")
pl("Yesterday the weather was wonderful.", "Gestern war das Wetter wunderbar.")

# ---------------- Hörtest (exam ear) ----------------
spl("The exam ear.", "Der Hörtest.")
en("Exam ear. German only, one time. An announcement at a swimming pool. Listen for the price.")
pl("Listen carefully. Afterwards comes a question. Let's go!", "Hören Sie gut zu. Nachher kommt eine Frage. Los geht's!")
p1("Liebe Gäste, willkommen im Freibad!")
p1("Heute ist es heiß: dreißig Grad. Das Freibad ist bis acht Uhr am Abend offen.")
p1("Der Eintritt kostet für Erwachsene sieben Dollar fünfzig, für Kinder vier Dollar.")
p1("Bitte trinken Sie viel Wasser, und suchen Sie mittags den Schatten.")
p1("Ein Eis am Kiosk kostet heute nur zwei Dollar. Keine Panik: Wir haben genug für alle!")
pl("Question: how much does entry cost for adults?", "Frage: Wie viel kostet der Eintritt für Erwachsene?")
pl("Answer: seven dollars fifty. Not four dollars: that is the price for children. Were you right?", "Antwort: sieben Dollar fünfzig. Nicht vier Dollar: Das ist der Preis für Kinder. Hatten Sie recht?")

# ---------------- recap ----------------
spl("In short.", "Kurz gesagt.")
pl("Tomorrow the budget update comes. The government is concentrating on savings: more than six billion dollars.", "Morgen kommt das Budget-Update. Die Regierung konzentriert sich auf Einsparungen: mehr als sechs Milliarden Dollar.")
pl("Online shopping at Woolworths is completely closed. Stolen data is on the dark web.", "Das Online-Shopping bei Woolworths ist komplett geschlossen. Gestohlene Daten sind im Darknet.")
pl("Qatar says: Iran is to blame for the attack on the tanker.", "Katar sagt: Der Iran ist schuld am Angriff auf den Tanker.")
pl("The Americans hope for a prisoner swap before Christmas.", "Die Amerikaner hoffen auf einen Gefangenenaustausch vor Weihnachten.")
pl("And Quentin Ward went back into the fire and saved his family.", "Und Quentin Ward ist zurück ins Feuer gegangen und hat seine Familie gerettet.")

# ---------------- words of the day ----------------
spl("The words of the day. Let's go!", "Die Wörter des Tages. Los geht's!")
pl("the shade, the shadow", "der Schatten")
pl("Every clever animal looks for the shade.", "Jedes kluge Tier sucht den Schatten.")
pl("the risk", "das Risiko")
pl("Every captain in the Gulf knows the risk.", "Jeder Kapitän im Golf kennt das Risiko.")
pl("to concentrate", "sich konzentrieren")
pl("The government is concentrating on savings.", "Die Regierung konzentriert sich auf Einsparungen.")
pl("to steal", "stehlen")
pl("A horse never steals data. Only carrots.", "Ein Pferd stiehlt nie Daten. Nur Karotten.")
pl("completely", "komplett")
pl("Online shopping is completely closed.", "Das Online-Shopping ist komplett geschlossen.")
pl("the panic", "die Panik")
pl("No panic: the shops are open.", "Keine Panik: Die Geschäfte sind offen.")
pl("the test", "der Test")
pl("The test is tomorrow.", "Der Test ist morgen.")
pl("the director", "der Direktor")
pl("CIA director John Ratcliffe says: almost a stalemate.", "CIA-Direktor John Ratcliffe sagt: fast ein Patt.")
pl("forwards", "vorwärts")
pl("Quentin runs forwards, back into the house.", "Quentin rennt vorwärts, zurück ins Haus.")
pl("fair", "fair")
pl("Fewer oats? That is not fair.", "Weniger Hafer? Das ist nicht fair.")

# ---------------- close ----------------
pl("That was the news, straight from the horse's mouth. Goodbye, listeners. See you tomorrow.", "Das waren die Nachrichten, direkt vom Pferd. Auf Wiederhören, liebe Hörer. Bis morgen.")
p1pl("Now everything again, in German only.", "Jetzt alles noch einmal, nur auf Deutsch.")

JOB = "jobs/0110-news-2026-12-10.json"
job = {
 "type": "news", "lang": "de", "voice_de": "de_DE-thorsten-medium", "speed_de": 1.0,
 "date": "2026-12-10", "music": "v5",
 "title": "Ex Ōre Equī · Deutsch · Donnerstag (Thu 10 Dec 2026)",
 "summary": ("Canberra: 10–30°, sunny, 0% rain, NW 15–25 km/h, turning E 15–20 late in the evening. Friday 13–34°, sunny. "
             "Sydney 27 (sunny), Melbourne 22 (cloudy, a shower possible), Brisbane 34 (showers and storms possible, may be severe), Perth 26 (partly cloudy, early showers), Adelaide 26 (cloud clearing), Hobart 17 (cloudy, showers). Darwin left out (stale forecast). "
             "Australia: MYEFO Fri 11 Dec: more than $6bn in savings, 100+ measures, about six worth over $1bn each (SMH); Chalmers: 'There's no question that we have to cut.'; "
             "possible cuts: delayed infrastructure, EV tax breaks, the home battery subsidy; tax receipts ~$14bn lower than the May budget forecast over four years; "
             "CBA expects a 2026-27 deficit of ~$25bn, Luke Yeaman: 'The Treasurer won't want to cut too hard and add to the risk of a recession'; "
             "Taylor: 'Jim Chalmers is hopeless. He should be replaced by us.'; Tim Wilson: Chalmers 'has surrendered to inflation and unemployment'; McKenzie: the test is whether they 'bank more savings than they spend'; "
             "October unemployment 4.9% (November figures 17 Dec). Woolworths: second cyber incident in under a week, online shopping shut for Woolworths, BIG W and Milkrun, orders refunded, stores open; "
             "first breach 4 Dec, ~14m customer records (names, dates of birth, addresses, Everyday Rewards numbers), card and bank details not affected; stolen data surfaces on the dark web, a seller claims 10.3m records; "
             "CEO Amanda Bardwell: no ransom demanded; Michelle Rowland: 'the propensity of these attacks is ongoing and it's a global problem'. "
             "Opinion: Rowan Dean, 'Angus Taylor said the unsayable' (The Spectator Australia, Flat White, 9 Dec): Taylor at the Bondi 'We are One' commemoration (6 Dec): 'The antisemitic marches will end.' "
             "'The hate preachers will be booted out – and kept out.'; stop Iranian-backed influence; Dean: 'Full marks to Angus Taylor going much further than any other Coalition leader'; Labor and the royal commission do not name Islamist evil; the media looked more at Pauline Hanson in the crowd. "
             "Iran: Qatar's foreign ministry (Wed 9 Dec) blames Iran for the attack on the LNG tanker Umm Slal (Mon 7 Dec), a 'grave escalation', Qatar 'reserves the right' to protect its security; Nakilat: no crew hurt; "
             "IRGC/army: 3 more 'violating' tankers exploded on mines Tue (unverified); Iran's navy: the strait 'will never reopen until Iran's objectives and demands are met'; "
             "CENTCOM (Wed): ~4,500 merchant ships through Hormuz 'in recent months' under US protection, tankers with 2bn+ barrels of crude; two-day forum in London, 100+ participants, Rear Adm. Adan Cruz (director of strategy, plans and policy); "
             "Bessent: pressure is 'accelerating Iran's economic collapse'; Iran: public-sector shutdown amid gas shortages (CNN); Brent $91.10 Wed 14:10 GMT. "
             "Ukraine: night to Wed 9 Dec: 76 drones + Iskander-M, S-400 and Zircon missiles, 50 drones down by 07:30, hits at 24 locations; 4 killed, 41 injured in a day; Chernivtsi Oblast fires at 6 places; hourly outages Thu 10 Dec; "
             "Kushner and Witkoff spoke with Ushakov (Tue 8 Dec): 'to finalize a large-scale prisoner exchange between Russia and Ukraine, which we hope to accomplish before Christmas'; a peace deal 'an incredibly difficult challenge'; "
             "Ratcliffe: 'virtually a strategic stalemate'; Putin's annual press conference Thu 10 Dec, noon Moscow time (8 pm Canberra). "
             "Good news: Quentin Ward, a high-school senior in Clarksville, Tennessee, ran back into his burning home (the Monday before Thanksgiving) and got his siblings out; the whole family and the pets escaped; he and a brother fought the fire; "
             "severe burns on his hands, about a week in hospital; 'I was just looking at my hands and it was all black and all bloody'; his mother Alissa Good was at Monroe Carell Jr. Children's Hospital with another son due for surgery; "
             "Thanksgiving in hospital; a GoFundMe; 'we're just so, so thankful and grateful.' "
             "Grammar of the day: war / hatte. Exam ear: a swimming-pool announcement. Every line in English, then German; then all the German again. "
             "Sources: Bureau of Meteorology; SMH (via Headtopics); CommBank; The Nightly; ABC; ABS; Woolworths Group; iTWire; The Spectator Australia; The Defense Post; Xinhua; gCaptain; Business Recorder; ABC News (US); KVIA/CNN; "
             "Ukrinform; Kyiv Independent; News4Jax/AP; UNN; Latin Times; KOLD/Gray TV; Good News Network."),
 "lines": L,
}

# target words: cards first answered on the 4 am days 9–10 Dec (25, all on 9 Dec; none yet on 10 Dec). The 30 with the most wrong answers, then the newest.
# Skipped (no natural place / clash / length): die Karriere, küssen, das Pfund, der Mond, das Labor (clashes with the party name), das Video, der Prinz, der Club.
TARGETS = {
 "das Risiko": r"\bRisiko\b", "der Schatten": r"\bSchatten\b", "die Szene": r"\bSzene\b", "sich konzentrieren": r"konzentrier",
 "stehlen": r"(stehl|stiehl|gestohlen)", "komplett": r"\bkomplett\b", "der Kapitän": r"\bKapitän\b", "der Test": r"\bTest\b",
 "der Amerikaner": r"\bAmerikaner\b", "fair": r"\bfair\b", "vorwärts": r"\bvorwärts\b", "das Thema": r"\bThema\b",
 "die Panik": r"\bPanik\b", "der Nerv": r"\bNerv\w*\b", "der Direktor": r"Direktor\b", "rund": r"\brund\b", "wunderbar": r"\bwunderbar\w*\b",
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
        n = len(re.findall(rx, txt, re.I))
        print(f"  {k}: {n}", end=';')
        if n < 3: low.append(k)
    print("\nTARGETS UNDER 3:", low)
    if low: raise SystemExit("target words under 3")
