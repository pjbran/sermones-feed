# Ex Ōre Equī · Deutsch · Dienstag 8 Dezember 2026. Free voices (Jenny + Thorsten). English → German on every line, then all the German again.
# Level: week 2 = A1 to A2 (Perfekt, weil / dass, separable verbs, dative, comparatives). Grammar of the day (Tuesday): the verb at the end after weil.
# Sources (read 8 Dec 2026, early morning, Canberra): Bureau of Meteorology place pages (Canberra Central, The Rocks, East Melbourne, Brisbane City,
# East Perth, Thebarton, North Hobart, Berrimah) · investingLive (Reuters poll), AAP, CommBank, The Nightly, Liberal Party, Ticker News (AFR/RedBridge), ABC (Australia) ·
# The Spectator Australia (opinion) · Gulf News, Al Jazeera, Just Security (WSJ / Politico), GMA, tafs.uz (Iran) · h.ua, Kyiv Independent, Euronews, Il Sole 24 Ore,
# Latin Times, GSM Global News (Ukraine) · Onmanorama (good news).
import json, re
L = []
def en(t): L.append(['en', t])
def p1(t): L.append(['p1', t])
def pl(e, t): L.append(['pl', e, t])
def spl(e, t): L.append(['spl', e, t])
def p1pl(e, t): L.append(['p1pl', e, t])

# ---------------- opening ----------------
spl("Hello, listeners. This is the news, straight from the horse's mouth.", "Hallo, liebe Hörer. Hier sind die Nachrichten, direkt vom Pferd.")
pl("Today is Tuesday, the eighth of December, 2026.", "Heute ist Dienstag, der achte Dezember zweitausendsechsundzwanzig.")
pl("First the weather. Then Australia: later today, at half past two, the Reserve Bank decides.", "Zuerst das Wetter. Dann Australien: Nachher, um halb drei, entscheidet die Zentralbank.")
pl("Then an opinion, and the world: Iran and Ukraine.", "Dann eine Meinung und die Welt: der Iran und die Ukraine.")
pl("And at the end a good piece of news. With a man, a car and a dog. Let's go!", "Und am Ende eine gute Nachricht. Mit einem Mann, einem Auto und einem Hund. Los geht's!")

# ---------------- weather ----------------
en("The weather. Canberra today: 7 to 27, mostly sunny, no rain. Wednesday: 10 to 27, sunny.")
spl("The weather.", "Das Wetter.")
pl("Today in Canberra: mostly sun. In the morning seven degrees, in the afternoon twenty-seven degrees.", "Heute in Canberra: meistens Sonne. Am Morgen sieben Grad, am Nachmittag siebenundzwanzig Grad.")
pl("The chance of rain is zero per cent.", "Die Regenchance ist null Prozent.")
pl("The wind comes from the north-west: at midday fifteen to twenty-five kilometres an hour.", "Der Wind kommt aus dem Nordwesten: am Mittag fünfzehn bis fünfundzwanzig Kilometer pro Stunde.")
pl("Seven degrees in the morning: in the stable every horse needs a blanket. Twenty-seven degrees in the afternoon: no blanket.", "Sieben Grad am Morgen: Im Stall braucht jedes Pferd eine Decke. Siebenundzwanzig Grad am Nachmittag: keine Decke.")
pl("And who takes the blankets off again? That is the big question today.", "Und wer nimmt die Decken wieder ab? Das ist heute die große Frage.")
pl("Tomorrow, Wednesday: ten to twenty-seven degrees and sun.", "Morgen, am Mittwoch: zehn bis siebenundzwanzig Grad und Sonne.")
pl("In Sydney twenty-four degrees and a few clouds. In Melbourne nineteen degrees and a few clouds.", "In Sydney vierundzwanzig Grad und ein paar Wolken. In Melbourne neunzehn Grad und ein paar Wolken.")
pl("In Brisbane twenty-seven degrees, clouds and perhaps showers. In the evening perhaps a storm.", "In Brisbane siebenundzwanzig Grad, Wolken und vielleicht Schauer. Am Abend vielleicht ein Gewitter.")
pl("In Perth thirty-seven degrees and perhaps a strong storm. In Adelaide twenty-eight degrees and mostly sun.", "In Perth siebenunddreißig Grad und vielleicht ein starkes Gewitter. In Adelaide achtundzwanzig Grad und meistens Sonne.")
pl("In Hobart sixteen degrees and showers. In Darwin thirty-five degrees, showers and a storm.", "In Hobart sechzehn Grad und Schauer. In Darwin fünfunddreißig Grad, Schauer und ein Gewitter.")

# ---------------- Australia ----------------
en("Australia. Reserve Bank at 2:30 pm: all 35 economists expect a hold at 4.85%. New AFR poll: One Nation 28, Labor 25, Coalition 25.")
spl("Australia.", "Australien.")
pl("Yesterday: in the Resolve poll Labor gets only twenty-five per cent. Today: a second poll, and later today the Reserve Bank decides.", "Gestern: In der Umfrage von Resolve bekommt Labor nur fünfundzwanzig Prozent. Heute: eine zweite Umfrage, und nachher entscheidet die Zentralbank.")
pl("First the Reserve Bank. The decision does not come until half past two in the afternoon.", "Zuerst die Zentralbank. Die Entscheidung kommt erst um halb drei am Nachmittag.")
pl("The rate is at four point eight five per cent. The rate was last this high eighteen years ago.", "Der Zins liegt bei vier Komma acht fünf Prozent. So hoch war der Zins zuletzt vor achtzehn Jahren.")
pl("This year the Reserve Bank has raised the rate five times, piece by piece.", "In diesem Jahr hat die Zentralbank den Zins fünfmal erhöht, Stück für Stück.")
pl("Five times up, not once down. Always uphill: at the end every horse is tired. And every borrower too.", "Fünfmal hoch, keinmal runter. Immer nur bergauf: Da ist am Ende jedes Pferd müde. Und jeder Kreditnehmer auch.")
pl("The news agency Reuters asked thirty-five economists. All thirty-five expect: the rate stays the same.", "Die Nachrichtenagentur Reuters hat fünfunddreißig Ökonomen gefragt. Alle fünfunddreißig erwarten: Der Zins bleibt gleich.")
pl("And a rate cut? Eighteen of thirty say: the first cut does not come until the third quarter of 2027.", "Und eine Zinssenkung? Achtzehn von dreißig sagen: Die erste Senkung kommt erst im dritten Quartal zweitausendsiebenundzwanzig.")
pl("Inflation is at four point nine per cent. And unemployment too: four point nine per cent. It was last this high five years ago.", "Die Inflation liegt bei vier Komma neun Prozent. Und die Arbeitslosigkeit auch: vier Komma neun Prozent. So hoch war sie zuletzt vor fünf Jahren.")
pl("Opposition leader Angus Taylor says: this is an economic crisis. It needs a strong plan.", "Oppositionsführer Angus Taylor sagt: Das ist eine Wirtschaftskrise. Sie braucht einen starken Plan.")
pl("He wants to scrap Labor's taxes, waste and red tape.", "Er will die Steuern, die Verschwendung und die Bürokratie von Labor streichen.")
pl("Tim Wilson from the Coalition says: inflation is part of the plan. Labor built the economy like this: it feeds Labor's spending addiction.", "Tim Wilson von der Koalition sagt: Die Inflation gehört zum Plan. Labor hat die Wirtschaft so gebaut: Sie füttert die Ausgabensucht von Labor.")
pl("And the new poll? In the Financial Review One Nation gets twenty-eight per cent. Labor and the Coalition each get twenty-five per cent.", "Und die neue Umfrage? In der Financial Review bekommt One Nation achtundzwanzig Prozent. Labor und die Koalition bekommen je fünfundzwanzig Prozent.")
pl("Oh dear! For Labor that is a record low.", "Oh je! Für Labor ist das ein Rekordtief.")
pl("The view from the very back of the race: a lot of dust and a horse's backside.", "Die Aussicht ganz hinten im Rennen: viel Staub und ein Pferdehintern.")
pl("Minister Murray Watt says: the election is not until 2028. That gives us a chance from next year.", "Minister Murray Watt sagt: Die Wahl ist erst zweitausendachtundzwanzig. Das gibt uns ab nächstem Jahr eine Chance.")
pl("Oh, I see. So: patience.", "Ach so. Also: Geduld.")
pl("Once more: later today, at half past two, the Reserve Bank decides. All thirty-five economists expect: the rate stays the same.", "Noch einmal: Nachher, um halb drei, entscheidet die Zentralbank. Alle fünfunddreißig Ökonomen erwarten: Der Zins bleibt gleich.")

# ---------------- opinion ----------------
en("Opinion. Louise Clegg in The Spectator Australia: 'Jess wins bigly.'")
spl("Now: an opinion.", "Jetzt: eine Meinung.")
pl("This is the opinion of Louise Clegg in The Spectator Australia. Her topic: the election in Victoria.", "Das ist die Meinung von Louise Clegg im Spectator Australia. Ihr Thema: die Wahl in Victoria.")
pl("Her title: Jess wins bigly. In German: Jess wins really big.", "Ihr Titel: Jess wins bigly. Auf Deutsch: Jess gewinnt ganz groß.")
pl("She writes: Labor governed in Victoria for twelve years. She calls this government corrupt and incompetent.", "Sie schreibt: Labor hat zwölf Jahre lang in Victoria regiert. Sie nennt diese Regierung korrupt und inkompetent.")
pl("For her it was always certain: the Liberals win, and they win big.", "Für sie war das immer sicher: Die Liberalen gewinnen, und sie gewinnen groß.")
pl("She sees a movement in the West: back to faith, family, prosperity and borders.", "Sie sieht eine Bewegung im Westen: zurück zu Glauben, Familie, Wohlstand und Grenzen.")
pl("Her conclusion: the times suit the Liberals again.", "Ihr Schluss: Die Zeiten passen wieder zu den Liberalen.")
pl("Victoria was only a heat. A win in a heat is not a cup yet.", "Victoria war nur ein Vorlauf. Ein Sieg im Vorlauf ist noch kein Pokal.")
pl("Is Clegg right? The voters will tell us. But not until 2028.", "Hat Clegg recht? Das sagen uns die Wähler. Aber erst zweitausendachtundzwanzig.")

# ---------------- Iran ----------------
en("Iran. It was friendly fire: CENTCOM says another US aircraft targeted the F-16 by mistake.")
spl("The world. First, Iran.", "Die Welt. Zuerst der Iran.")
pl("Yesterday: did one American jet shoot down the other jet? The investigators are checking. Today: it is true.", "Gestern: Hat ein amerikanischer Jet den anderen Jet abgeschossen? Die Ermittler prüfen es. Heute: Es stimmt.")
pl("CENTCOM confirmed on Sunday: another American aircraft aimed wrongly.", "CENTCOM hat am Sonntag bestätigt: Ein anderes amerikanisches Flugzeug hat falsch gezielt.")
pl("On the fourth of December the pilot had to get out with the ejection seat. He is safe.", "Am vierten Dezember musste der Pilot mit dem Schleudersitz aussteigen. Er ist in Sicherheit.")
pl("Oh, I see! No Iranian hit, no technical problem. A mistake from their own stable.", "Ach so! Kein iranischer Treffer, kein technisches Problem. Ein Fehler aus dem eigenen Stall.")
pl("The Wall Street Journal and Politico report: the Pentagon no longer wants to use the term friendly fire.", "Das Wall Street Journal und Politico berichten: Das Pentagon will das Wort „friendly fire“ nicht mehr benutzen.")
pl("So the Pentagon strikes a piece out of the dictionary. Friendly fire: that was never friendly. And not peaceful at all.", "Das Pentagon streicht also ein Stück aus dem Wörterbuch. Freundliches Feuer: Das war nie freundlich. Und gar nicht friedlich.")
pl("Iran's army says: on Sunday a tanker in the Gulf of Oman hit a mine. It caught fire and has stopped.", "Die iranische Armee sagt: Am Sonntag hat ein Tanker im Golf von Oman eine Mine getroffen. Er hat Feuer gefangen und steht still.")
pl("On Monday the British agency UKMTO reports: an unknown projectile hit a tanker in the Strait of Hormuz. The crew is safe.", "Am Montag meldet die britische Behörde UKMTO: Ein unbekanntes Geschoss hat einen Tanker in der Straße von Hormus getroffen. Die Besatzung ist in Sicherheit.")
pl("Iran's nuclear chief Mohammad Eslami says: the Supreme Leader Mojtaba Khamenei has given no permission for nuclear talks.", "Der iranische Atomchef Mohammad Eslami sagt: Der Oberste Führer Mojtaba Khamenei hat keine Erlaubnis für Atomgespräche gegeben.")
pl("On Monday a barrel of Brent cost ninety-three dollars and seventy-three cents. That is one dollar ten more.", "Am Montag hat ein Barrel Brent dreiundneunzig Dollar und dreiundsiebzig Cent gekostet. Das ist ein Dollar zehn mehr.")
pl("Once more: it is true. An American aircraft hit the American jet.", "Noch einmal: Es stimmt. Ein amerikanisches Flugzeug hat den amerikanischen Jet getroffen.")

# ---------------- Ukraine ----------------
en("Ukraine. 114 drones overnight, 88 stopped. Zelensky in London: 'America can stop this war.'")
spl("Now Ukraine.", "Jetzt die Ukraine.")
pl("Yesterday: Russia sends many drones again. Today: the attacks go on.", "Gestern: Russland schickt wieder viele Drohnen. Heute: Die Angriffe gehen weiter.")
pl("In the night to Monday Russia sends one hundred and fourteen drones. Seventy-eight of them are drones of the Shahed type.", "In der Nacht auf Montag schickt Russland hundertvierzehn Drohnen. Achtundsiebzig davon sind Drohnen vom Typ Shahed.")
pl("The air force stops eighty-eight drones. But there are hits in nineteen places.", "Die Luftwaffe stoppt achtundachtzig Drohnen. Aber es gibt Treffer an neunzehn Orten.")
pl("In one day: seven dead and forty-seven injured in the whole of Ukraine.", "An einem Tag: sieben Tote und siebenundvierzig Verletzte in der ganzen Ukraine.")
pl("In Izium a glide bomb kills two people. Eleven people are injured, among them five children.", "In Isjum tötet eine Gleitbombe zwei Menschen. Elf Menschen sind verletzt, darunter fünf Kinder.")
pl("In Poltava a power line is broken. About two thousand people have no electricity.", "In Poltawa ist eine Stromleitung kaputt. Etwa zweitausend Menschen haben keinen Strom.")
pl("On Monday Zelensky is in London. He says: America can stop this war – with pressure on the aggressor.", "Am Montag ist Selenskyj in London. Er sagt: Amerika kann diesen Krieg stoppen – mit Druck auf den Angreifer.")
pl("Witkoff, Kushner and the Europeans have a format for talks ready. But there is no date yet. Nothing is certain.", "Witkoff, Kushner und die Europäer haben ein Format für Gespräche fertig. Aber ein Datum gibt es noch nicht. Nichts ist sicher.")
pl("Kremlin spokesman Peskov says: Moscow has officially agreed to nothing at all yet.", "Kreml-Sprecher Peskow sagt: Moskau hat offiziell noch gar nichts zugesagt.")
pl("A race without a start: the horses stand in the box and wait. And wait.", "Ein Rennen ohne Start: Die Pferde stehen in der Startbox und warten. Und warten.")
pl("When does the war stop? Nobody knows. A peaceful end is still far away.", "Wann hört der Krieg auf? Das weiß niemand. Ein friedliches Ende ist noch weit weg.")
pl("Once more: the attacks go on. And Zelensky says: America can stop this war.", "Noch einmal: Die Angriffe gehen weiter. Und Selenskyj sagt: Amerika kann diesen Krieg stoppen.")

# ---------------- good news ----------------
en("Good news, from India. A lost dog called Happy, found after two weeks.")
spl("And now, a good piece of news. From India.", "Und jetzt eine gute Nachricht. Aus Indien.")
pl("This is Happy. He is a dog, two years old, golden-cream.", "Das ist Happy. Er ist ein Hund, zwei Jahre alt, goldfarben.")
pl("Happy belongs to Sandeep. Sandeep is a teacher at a language school in Kochi, in Kerala.", "Happy gehört Sandeep. Sandeep ist Lehrer an einer Sprachschule in Kochi, in Kerala.")
pl("Two years ago Sandeep's mother found Happy on the street, in Delhi.", "Vor zwei Jahren hat die Mutter von Sandeep Happy auf der Straße gefunden, in Delhi.")
pl("In November Sandeep is bringing Happy to his home. Three months before, his mother died.", "Im November bringt Sandeep Happy zu sich nach Hause. Drei Monate vorher ist seine Mutter gestorben.")
pl("On the twenty-second of November, at about seven o'clock in the morning: oh dear! The car comes off the road and lands in a pond.", "Am zweiundzwanzigsten November, um etwa sieben Uhr am Morgen: Oh je! Das Auto kommt von der Straße ab und landet in einem Teich.")
pl("Happy is frightened and runs away.", "Happy hat Angst und läuft weg.")
pl("Sandeep searches for many days. He finds nothing. A newspaper tells the story too.", "Sandeep sucht viele Tage. Er findet nichts. Eine Zeitung erzählt die Geschichte auch.")
pl("About two weeks later Sandeep comes back. He sleeps in a guest house, about nine kilometres from the crash site.", "Etwa zwei Wochen später kommt Sandeep zurück. Er schläft in einer Pension, etwa neun Kilometer vom Unfallort.")
pl("He already wants to stop the search.", "Er will schon mit der Suche aufhören.")
pl("Then the security guard tells him: near the kitchen there is an injured dog.", "Da erzählt ihm der Wachmann: Bei der Küche ist ein verletzter Hund.")
pl("The newspaper tells it: and there he was. It was Happy!", "Die Zeitung erzählt: Und da war er. Es war Happy!")
pl("Nine kilometres, alone and injured. For a racehorse a short stretch. For a dog a very long one.", "Neun Kilometer, allein und verletzt. Für ein Rennpferd ein kleines Stück. Für einen Hund ein ganz großes.")
pl("The search lasted about two weeks. Sandeep is very glad. And Happy? He is surely glad too.", "Die Suche hat etwa zwei Wochen gedauert. Sandeep freut sich sehr. Und Happy? Der freut sich sicher auch.")

# ---------------- grammar of the day: weil + verb at the end ----------------
spl("The grammar of the day.", "Die Grammatik des Tages.")
en("Pattern of the day: after weil (because), the verb goes to the end: ... weil die Leitung kaputt ist.")
pl("This morning Canberra needs a jacket, because it is only seven degrees.", "Heute Morgen braucht Canberra eine Jacke, weil es nur sieben Grad sind.")
pl("Many borrowers are worried, because the rate is so high.", "Viele Kreditnehmer haben Sorgen, weil der Zins so hoch ist.")
pl("The pilot got out of the jet, because an American aircraft aimed wrongly.", "Der Pilot ist aus dem Jet ausgestiegen, weil ein amerikanisches Flugzeug falsch gezielt hat.")
pl("Two thousand people in Poltava have no electricity, because a power line is broken.", "Zweitausend Menschen in Poltawa haben keinen Strom, weil eine Stromleitung kaputt ist.")
pl("Happy ran away, because he was frightened.", "Happy ist weggelaufen, weil er Angst hatte.")
pl("Sandeep is glad, because Happy is back again.", "Sandeep freut sich, weil Happy wieder da ist.")

# ---------------- Hörtest (exam ear) ----------------
spl("The exam ear.", "Der Hörtest.")
en("Exam ear. German only, one time. Traffic news on the radio. Listen for the time.")
pl("Listen carefully. Afterwards comes a question. Let's go!", "Hören Sie gut zu. Nachher kommt eine Frage. Los geht's!")
p1("Radio Canberra. Hier ist der Verkehr, um Viertel nach sieben.")
p1("Auf der Northbourne Avenue gibt es einen Unfall. Der Stau dauert etwa eine Stunde.")
p1("Die Straßenbahn fährt heute erst ab halb zehn.")
p1("Ein Bus fährt für die Straßenbahn, alle zehn Minuten. Eine Fahrt kostet zwei Dollar achtzig.")
p1("Fahren Sie bitte zwanzig Minuten vorher los. Und gute Fahrt!")
pl("Question: from when does the tram run today?", "Frage: Ab wann fährt die Straßenbahn heute?")
pl("Answer: not until half past nine. Half past nine: that is nine thirty. Were you right?", "Antwort: erst ab halb zehn. Halb zehn: Das ist neun Uhr dreißig. Hatten Sie recht?")

# ---------------- recap ----------------
spl("In short.", "Kurz gesagt.")
pl("Later today, at half past two, the Reserve Bank decides. All thirty-five economists expect: the rate stays the same.", "Nachher, um halb drei, entscheidet die Zentralbank. Alle fünfunddreißig Ökonomen erwarten: Der Zins bleibt gleich.")
pl("It is true: an American aircraft hit the American jet.", "Es stimmt: Ein amerikanisches Flugzeug hat den amerikanischen Jet getroffen.")
pl("In Ukraine the attacks go on. Seven people died in one day.", "In der Ukraine gehen die Angriffe weiter. Sieben Menschen sind an einem Tag gestorben.")
pl("And Sandeep found Happy again, after two weeks. Sandeep is glad.", "Und Sandeep hat Happy wiedergefunden, nach zwei Wochen. Sandeep freut sich.")

# ---------------- words of the day ----------------
spl("The words of the day. Let's go!", "Die Wörter des Tages. Los geht's!")
pl("to belong", "gehören")
pl("Happy belongs to Sandeep.", "Happy gehört Sandeep.")
pl("to be correct, to be true", "stimmen")
pl("It is true.", "Es stimmt.")
pl("not until, only", "erst")
pl("The election is not until 2028.", "Die Wahl ist erst zweitausendachtundzwanzig.")
pl("to last, to take time", "dauern")
pl("The search lasted about two weeks.", "Die Suche hat etwa zwei Wochen gedauert.")
pl("before, beforehand", "vorher")
pl("Three months before, his mother died.", "Drei Monate vorher ist seine Mutter gestorben.")
pl("to stop", "aufhören")
pl("When does the war stop?", "Wann hört der Krieg auf?")
pl("Oh dear!", "Oh je!")
pl("Oh dear! For Labor that is a record low.", "Oh je! Für Labor ist das ein Rekordtief.")
pl("Oh, I see!", "Ach so!")
pl("Oh, I see! No Iranian hit, no technical problem.", "Ach so! Kein iranischer Treffer, kein technisches Problem.")
pl("not at all", "gar nicht")
pl("Friendly fire: that was never friendly. And not peaceful at all.", "Freundliches Feuer: Das war nie freundlich. Und gar nicht friedlich.")
pl("to be right", "recht haben")
pl("Is Clegg right?", "Hat Clegg recht?")

# ---------------- close ----------------
pl("We thank you for listening. Have a nice Tuesday.", "Wir danken Ihnen fürs Zuhören. Einen schönen Dienstag noch.")
pl("That was the news, straight from the horse's mouth. Goodbye, listeners. See you tomorrow.", "Das waren die Nachrichten, direkt vom Pferd. Auf Wiederhören, liebe Hörer. Bis morgen.")
p1pl("Now everything again, in German only.", "Jetzt alles noch einmal, nur auf Deutsch.")

JOB = "jobs/0108-news-2026-12-08.json"
job = {
 "type": "news", "lang": "de", "voice_de": "de_DE-thorsten-medium", "speed_de": 1.0,
 "date": "2026-12-08", "music": "v5",
 "title": "Ex Ōre Equī · Deutsch · Dienstag (Tue 8 Dec 2026)",
 "summary": ("Canberra: 7–27°, mostly sunny, 0% rain, light winds then NW 15–25 km/h at midday. Wednesday 10–27°, sunny. "
             "Sydney 24 (partly cloudy), Melbourne 19 (partly cloudy), Brisbane 27 (showers, evening storm possible), Perth 37 (possible severe storm), Adelaide 28 (mostly sunny), Hobart 16 (showers), Darwin 35 (showers, storm). "
             "Australia: RBA decides Tue 8 Dec 2:30 pm; cash rate 4.85% (18-year high) after five hikes in 2026; Reuters poll: all 35 economists expect a hold, 18 of 30 see the first cut in Q3 2027; "
             "Sally Tindall (Canstar): 'no indicator we're on the road to cash rate relief'; inflation 4.9% (Oct), unemployment 4.9% (five-year high); "
             "Taylor: 'This is an economic crisis, and it needs a strong plan and that's why axing Labor's taxes, waste and red tape is key'; Tim Wilson: 'Inflation is a design feature of the economy Labor built to feed their spending addiction'; "
             "Butler: 'We'll save more than we spend in the budget update' (MYEFO Fri 11 Dec); AFR/RedBridge/Accent poll (7 Dec): One Nation 28, Labor 25 (record low), Coalition 25, Greens 16; "
             "Murray Watt: 'Given the election is not until 2028, that gives us an opportunity from next year.' "
             "Opinion: Louise Clegg, 'Jess wins bigly' (The Spectator Australia, 5 Dec): 'The Liberals were always going to win, and win big'; 12 years of Labor in Victoria; a Western swing back to faith, family, prosperity and borders; One Nation's weaknesses; 'the times once again suit the Liberals.' "
             "Iran: CENTCOM (Sun 6 Dec): the F-16 pilot 'conducted an emergency ejection on Dec. 4 due to incorrect targeting' by another US aircraft; Pentagon (Parnell, via WSJ / Politico): the Department of War 'will retire the term friendly fire'; "
             "Iran's army: a tanker in the western Sea of Oman hit a mine, caught fire and stopped (Sun); IRGC: a second tanker (no names; unverified); UKMTO (Mon 7 Dec): a tanker in the Strait struck by an unknown projectile, crew safe; "
             "Eslami: Khamenei 'has not given any permission regarding nuclear negotiations'; Brent $93.73 (+$1.10) Mon 7 Dec. "
             "Ukraine: night to Mon 7 Dec: 114 drones (78 Shaheds), 88 downed or suppressed, hits at 19 locations; 7 killed, 47 injured in a day; Izium glide bomb 2 dead, 11 hurt incl. 5 children; Poltava power line, ~2,000 without power; "
             "Zelensky in London: 'America can stop this war – if it puts pressure on the aggressor'; four-way talks format ready, no date; Peskov: Moscow has not 'officially agreed to anything'; Budanov hopes for a 1,000+ POW swap by the end of the week. "
             "Good news: Happy, a two-year-old golden-cream dog, ran off after Sandeep's car left the highway near Puthucode (Palakkad, Kerala) and went into a pond at ~7 am on 22 Nov; found about two weeks later near a lodge kitchen in Kazhchaparambu, ~9 km away; 'there he was. It was Happy!' (Onmanorama, 7 Dec). "
             "Grammar of the day: weil + the verb at the end. Exam ear: radio traffic news. Every line in English, then German; then all the German again. "
             "Sources: Bureau of Meteorology; investingLive (Reuters poll); AAP; CommBank; The Nightly; Liberal Party; Ticker News (AFR/RedBridge); ABC; The Spectator Australia; Gulf News; Al Jazeera; Just Security; GMA; tafs.uz; "
             "h.ua; Kyiv Independent; Euronews; Il Sole 24 Ore; Latin Times; GSM Global News; Onmanorama."),
 "lines": L,
}

# target words: NO card first answered on the 4 am days 7–8 Dec (his last answer 7 Dec 16:19), so his most missed cards of the last 7 days (recipe fallback).
# Skipped: heiraten (care rule), falls (ceiling), holen / bekommen-only lines kept small, Geschirr, Geschenk, hinlegen, Sessel, Boden (no place).
TARGETS = {
 "gehören": r"\bgehör\w*\b", "Oh je!": r"\bOh je\b", "nachher": r"\bnachher\b", "erst": r"\berst\b", "bekommen": r"\bbekomm\w*\b",
 "erzählen": r"\berzähl\w*\b", "Ach so!": r"\bAch so\b", "sich freuen": r"\bfreu\w*\b", "gar nicht": r"\bgar (nicht|nichts|keine\w*)\b",
 "recht haben": r"\brecht\b", "das Stück": r"\bStück\b", "stimmen": r"\bstimm\w*\b", "friedlich": r"\bfriedlich\w*\b", "weiter": r"\bweiter\b",
 "dauern": r"\b(dauer\w*|gedauert)\b", "aufhören": r"\b(aufhören|hört\w* .{0,40}auf)\b", "sicher": r"\bsicher\b", "vorher": r"\bvorher\b",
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
