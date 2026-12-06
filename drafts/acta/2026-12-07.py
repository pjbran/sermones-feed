# Ex Ōre Equī · Deutsch · Montag 7 Dezember 2026. Free voices (Jenny + Thorsten). English → German on every line, then all the German again.
# Level: week 2 = A1 to A2 (Perfekt, weil / dass, separable verbs, dative, comparatives). Grammar of the day (Monday): er / sie / es + -t (and ist, hat).
# Sources (read 7 Dec 2026, early morning, Canberra): Bureau of Meteorology place pages (Curtin, Holder, North Hobart), WillyWeather (West Beach) ·
# Resolve Political Monitor via SMH, ABC Insiders, InDaily, The Nightly, The New Daily, Nine via factrail (Australia) · The Spectator Australia (opinion) ·
# Air & Space Forces Magazine, Yahoo UK / Daily Beast, Al Jazeera, Express Tribune, Mangalorean, INSS, Denver Gazette (Iran) ·
# Yahoo, Kyiv Independent, Ukrinform (Ukraine) · Diario de Pontevedra, Telecinco / El Debate (Spain) · Yahoo / Parade (good news).
import json, re
L = []
def en(t): L.append(['en', t])
def p1(t): L.append(['p1', t])
def pl(e, t): L.append(['pl', e, t])
def spl(e, t): L.append(['spl', e, t])
def p1pl(e, t): L.append(['p1pl', e, t])

# ---------------- opening ----------------
spl("Hello, listeners. This is the news, straight from the horse's mouth.", "Hallo, liebe Hörer. Hier sind die Nachrichten, direkt vom Pferd.")
pl("Today is Monday, the seventh of December, 2026.", "Heute ist Montag, der siebte Dezember zweitausendsechsundzwanzig.")
pl("First the weather. Afterwards Australia: a new poll, and tomorrow the Reserve Bank decides.", "Zuerst das Wetter. Nachher Australien: eine neue Umfrage, und morgen entscheidet die Zentralbank.")
pl("Then an opinion, and the world: Iran and Ukraine.", "Dann eine Meinung und die Welt: der Iran und die Ukraine.")
pl("And at the end a good piece of news. With a man, a boat and a dog. Let's go!", "Und am Ende eine gute Nachricht. Mit einem Mann, einem Boot und einem Hund. Los geht's!")

# ---------------- weather ----------------
en("The weather. Canberra today: 17 to 27, showers likely, 80%. Tuesday: 7 to 28, mostly sunny.")
spl("The weather.", "Das Wetter.")
pl("Today in Canberra: a few clouds and probably showers. In the morning seventeen degrees, in the afternoon twenty-seven degrees.", "Heute in Canberra: ein paar Wolken und wahrscheinlich Schauer. Am Morgen siebzehn Grad, am Nachmittag siebenundzwanzig Grad.")
pl("The chance of rain is eighty per cent. The showers come mostly in the morning and early in the afternoon.", "Die Regenchance ist achtzig Prozent. Die Schauer kommen meistens am Morgen und am frühen Nachmittag.")
pl("The wind comes from the south-east: in the morning twenty to thirty kilometres an hour.", "Der Wind kommt aus dem Südosten: am Morgen zwanzig bis dreißig Kilometer pro Stunde.")
pl("Yesterday the grass ordered rain. Today the rain comes. Finally a delivery service is on time.", "Gestern hat das Gras Regen bestellt. Heute kommt der Regen. Endlich ist ein Lieferdienst pünktlich.")
pl("Tomorrow, Tuesday: seven to twenty-eight degrees and mostly sun. The chance of rain is zero per cent.", "Morgen, am Dienstag: sieben bis achtundzwanzig Grad und meistens Sonne. Die Regenchance ist null Prozent.")
pl("In Adelaide twenty-five degrees and mostly sun. In Hobart sixteen degrees and a shower or two.", "In Adelaide fünfundzwanzig Grad und meistens Sonne. In Hobart sechzehn Grad und ein oder zwei Schauer.")
pl("For Sydney, Melbourne, Brisbane, Perth and Darwin we unfortunately have no new numbers today.", "Für Sydney, Melbourne, Brisbane, Perth und Darwin haben wir heute leider keine neuen Zahlen.")

# ---------------- Australia ----------------
en("Australia. Resolve poll: Labor's primary vote 25%, its lowest this term; the Coalition and One Nation 26%. Albanese: he will contest 2028. Budget update on Friday; Reserve Bank tomorrow.")
spl("Australia.", "Australien.")
pl("Yesterday: the government wants to save money. Today: a new poll, and Labor loses.", "Gestern: Die Regierung will Geld sparen. Heute: eine neue Umfrage, und Labor verliert.")
pl("The poll is from Resolve. It came out today at five o'clock in the morning, in the Sydney Morning Herald.", "Die Umfrage ist von Resolve. Sie ist heute um fünf Uhr am Morgen erschienen, im Sydney Morning Herald.")
pl("Labor gets only twenty-five per cent: three points less. That is its lowest number in this term.", "Labor bekommt nur fünfundzwanzig Prozent: drei Punkte weniger. Das ist die niedrigste Zahl in dieser Amtszeit.")
pl("The Coalition gets twenty-six per cent: four points more. And One Nation also gets twenty-six per cent.", "Die Koalition bekommt sechsundzwanzig Prozent: vier Punkte mehr. Und One Nation bekommt auch sechsundzwanzig Prozent.")
pl("Oh dear! Labor is now even behind the Coalition and behind One Nation.", "Oh je! Labor ist jetzt sogar hinter der Koalition und hinter One Nation.")
pl("And the prime minister? Thirty-three per cent say: he does his job well. Fifty-seven per cent say: badly.", "Und der Premierminister? Dreiunddreißig Prozent sagen: Er macht seine Arbeit gut. Siebenundfünfzig Prozent sagen: schlecht.")
pl("Three horses, almost equally fast. A photo finish! Oh, I see. The race is not until 2028.", "Drei Pferde, fast gleich schnell. Ein Fotofinish! Ach so. Das Rennen ist erst zweitausendachtundzwanzig.")
pl("On Sunday Albanese said on ABC television: I will stand again in 2028, yes. But I don't take it for granted.", "Am Sonntag hat Albanese im ABC-Fernsehen gesagt: Ich trete zweitausendachtundzwanzig wieder an, ja. Aber ich nehme es nicht als selbstverständlich.")
pl("The jockey wants to ride the next race too. Has anybody asked the horse?", "Der Jockey will auch das nächste Rennen reiten. Hat jemand das Pferd gefragt?")
pl("And the money? On Friday the eleventh of December, the budget update comes.", "Und das Geld? Am Freitag, dem elften Dezember, kommt das Budget-Update.")
pl("The broadcaster Nine reports: Treasurer Jim Chalmers plans over one hundred savings measures, for at least six billion dollars.", "Der Sender Nine berichtet: Finanzminister Jim Chalmers plant über hundert Sparmaßnahmen, für mindestens sechs Milliarden Dollar.")
pl("Jane Hume from the Coalition says: let's look behind the headlines and behind the spin of Jim Chalmers.", "Jane Hume von der Koalition sagt: Schauen wir hinter die Schlagzeilen und hinter den Spin von Jim Chalmers.")
pl("And tomorrow at half past two the Reserve Bank decides. The rate probably stays at four point eight five per cent. The markets say: a ninety-seven per cent chance.", "Und morgen um halb drei entscheidet die Zentralbank. Der Zins bleibt wohl bei vier Komma acht fünf Prozent. Die Märkte sagen: siebenundneunzig Prozent Chance.")
pl("Once more: Labor gets only twenty-five per cent. And tomorrow the Reserve Bank decides.", "Noch einmal: Labor bekommt nur fünfundzwanzig Prozent. Und morgen entscheidet die Zentralbank.")

# ---------------- opinion ----------------
en("Opinion. Alan Moran in The Spectator Australia: 'Energy regulators remain blithely detached from reality.'")
spl("Now: an opinion.", "Jetzt: eine Meinung.")
pl("This is the opinion of Alan Moran in The Spectator Australia. His topic: electricity.", "Das ist die Meinung von Alan Moran im Spectator Australia. Sein Thema: der Strom.")
pl("The energy agency AEMC says: with fewer barriers for wind and sun, electricity is about one per cent cheaper in ten years. Otherwise it is about twenty per cent more expensive.", "Die Energiebehörde AEMC sagt: Mit weniger Hürden für Wind und Sonne ist der Strom in zehn Jahren etwa ein Prozent billiger. Sonst ist er etwa zwanzig Prozent teurer.")
pl("Moran says: that is fantasy. Since 2015 the share of wind and sun has risen from seven per cent to about a third.", "Moran sagt: Das ist Fantasie. Seit zweitausendfünfzehn ist der Anteil von Wind und Sonne von sieben Prozent auf etwa ein Drittel gestiegen.")
pl("And the electricity prices for households? They have risen by twenty-six per cent.", "Und die Strompreise für Haushalte? Sie sind um sechsundzwanzig Prozent gestiegen.")
pl("He writes: the election in Victoria put an end to these plans, in the whole country.", "Er schreibt: Die Wahl in Victoria hat diesen Plänen ein Ende gemacht, im ganzen Land.")
pl("Detached from reality. That is called blinkers. Good for the racetrack. For electricity prices not good at all.", "Losgelöst von der Realität. Das nennt man Scheuklappen. Gut für die Rennbahn. Für Strompreise gar nicht gut.")
pl("Is Moran right? What does your electricity bill say?", "Hat Moran recht? Was sagt Ihre Stromrechnung?")

# ---------------- Iran ----------------
en("Iran. Was the F-16 shot down by another American jet? The WSJ, CNN and CBS report a friendly-fire probe. Trump: 'nobody knows exactly what happened.' CIA: Iran will have no oil income by the end of the year.")
spl("The world. First, Iran.", "Die Welt. Zuerst der Iran.")
pl("Yesterday: an American fighter jet went down near Hormuz. Today: there is a new question.", "Gestern: Ein amerikanischer Kampfjet ist bei Hormus abgestürzt. Heute: Es gibt eine neue Frage.")
pl("The jet of the type F-16 belongs to the US Air Force. On Friday it went down off the coast of Oman. The pilot is safe.", "Der Jet vom Typ F-sechzehn gehört zur US-Luftwaffe. Am Freitag ist er vor der Küste von Oman abgestürzt. Der Pilot ist in Sicherheit.")
pl("Now the investigators are checking: did another American fighter jet shoot it down? By mistake?", "Jetzt prüfen die Ermittler: Hat ein anderer amerikanischer Kampfjet ihn abgeschossen? Aus Versehen?")
pl("That is not certain at all. An Iranian hit or a technical problem is possible too.", "Das ist noch gar nicht sicher. Auch ein iranischer Treffer oder ein technisches Problem ist möglich.")
pl("A jet hits a jet from its own team? On the pasture that happens too: a horse kicks the horse next door. Afterwards the whole herd looks at the sky. Nobody did it.", "Ein Jet trifft einen Jet aus dem eigenen Team? Auf der Weide passiert das auch: Ein Pferd tritt das Nachbarpferd. Danach schaut die ganze Herde in den Himmel. Keiner war es.")
pl("Trump tells Fox News: the pilot is in great shape. But what happened to the plane? Nobody knows exactly.", "Trump sagt Fox News: Dem Piloten geht es sehr gut. Aber was ist mit dem Flugzeug passiert? Das weiß niemand genau.")
pl("CIA chief John Ratcliffe says: at the end of December Iran gets no more money for oil. For the first time in forty-seven years.", "CIA-Chef John Ratcliffe sagt: Ende Dezember bekommt der Iran kein Geld mehr für Öl. Zum ersten Mal seit siebenundvierzig Jahren.")
pl("The Revolutionary Guard says: on Saturday evening five tankers exploded east of Hormuz. It names no ships. That is not confirmed.", "Die Revolutionsgarde sagt: Am Samstagabend sind fünf Tanker östlich von Hormus explodiert. Sie nennt keine Schiffe. Das ist nicht bestätigt.")
pl("Once more: did an American jet shoot down the other jet? The investigators are checking it. Bit by bit the truth comes out.", "Noch einmal: Hat ein amerikanischer Jet den anderen Jet abgeschossen? Die Ermittler prüfen es. Stück für Stück kommt die Wahrheit.")

# ---------------- Ukraine ----------------
en("Ukraine. 127 drones overnight to Sunday, 117 stopped. 13 dead and 62 hurt in a day. Zelensky in Britain, to Trump: 'Make him sit down at the negotiating table.'")
spl("Now Ukraine.", "Jetzt die Ukraine.")
pl("Yesterday: Zelensky asks for Patriot missiles. Today: Russia sends many drones again.", "Gestern: Selenskyj bittet um Patriot-Raketen. Heute: Russland schickt wieder viele Drohnen.")
pl("In the night to Sunday Russia sends one hundred and twenty-seven drones. Fifty-four of them are fast jet drones of the type Shahed.", "In der Nacht auf Sonntag schickt Russland hundertsiebenundzwanzig Drohnen. Vierundfünfzig davon sind schnelle Jet-Drohnen vom Typ Shahed.")
pl("The air force stops one hundred and seventeen drones. But there are hits in six places.", "Die Luftwaffe stoppt hundertsiebzehn Drohnen. Aber es gibt Treffer an sechs Orten.")
pl("Unfortunately there are dead again. In one day: thirteen dead and sixty-two injured in the whole of Ukraine.", "Leider gibt es wieder Tote. In einem Tag: dreizehn Tote und zweiundsechzig Verletzte in der ganzen Ukraine.")
pl("In Zaporizhzhia on Saturday a drone hit a crowd of people near a Christmas tree.", "In Saporischschja hat am Samstag eine Drohne eine Menschenmenge bei einem Weihnachtsbaum getroffen.")
pl("Zelensky says: some people call the Russians friends. But the Russians aim their weapons at children.", "Selenskyj sagt: Manche Leute nennen die Russen Freunde. Aber die Russen zielen mit ihren Waffen auf Kinder.")
pl("On the channel Newsmax he says to Trump: change your approach towards Putin. Bring him to the negotiating table.", "Beim Sender Newsmax sagt er zu Trump: Ändern Sie Ihren Kurs gegenüber Putin. Bringen Sie ihn an den Verhandlungstisch.")
pl("Bringing a horse to the water: easy. Getting a horse to drink: hard. Bringing Putin to the table: even harder.", "Ein Pferd zum Wasser bringen: leicht. Ein Pferd zum Trinken bringen: schwer. Putin an den Tisch bringen: noch schwerer.")
pl("Once more: Russia sends many drones again. Thirteen people have died in one day. And Zelensky says: bring Putin to the table.", "Noch einmal: Russland schickt wieder viele Drohnen. Dreizehn Menschen sind an einem Tag gestorben. Und Selenskyj sagt: Bringen Sie Putin an den Tisch.")


# ---------------- good news ----------------
en("Good news, from Oregon. Harry Blodgett, 86, and his one-eyed dog Sasha, rescued at sea, are together again.")
spl("And now, a good piece of news. From America.", "Und jetzt eine gute Nachricht. Aus Amerika.")
pl("This is Harry Blodgett. He is eighty-six years old and comes from Brownsville, in Oregon.", "Das ist Harry Blodgett. Er ist sechsundachtzig Jahre alt und kommt aus Brownsville, in Oregon.")
pl("The website Parade tells his story.", "Die Webseite Parade erzählt seine Geschichte.")
pl("Harry has a female dog. She is called Sasha and has only one eye.", "Harry hat eine Hündin. Sie heißt Sasha und hat nur ein Auge.")
pl("His boat is called Willow Wind. It is about ten metres long.", "Sein Boot heißt Willow Wind. Es ist etwa zehn Meter lang.")
pl("Harry and Sasha set sail from Astoria, in Oregon. The goal: Pago Pago, in American Samoa.", "Harry und Sasha sind von Astoria in Oregon losgesegelt. Das Ziel: Pago Pago, in Amerikanisch-Samoa.")
pl("On the twentieth of August people heard from Harry for the last time. After that: not a word.", "Am zwanzigsten August hat man das letzte Mal von Harry gehört. Danach: kein Wort.")
pl("Oh dear! On the twenty-fourth of October someone reports: Harry is overdue.", "Oh je! Am vierundzwanzigsten Oktober meldet man: Harry ist überfällig.")
pl("About three days later his emergency beacon sends a signal.", "Etwa drei Tage später schickt sein Notsender ein Signal.")
pl("A plane from the Coast Guard finds the boat, about seven hundred and forty kilometres off San Diego.", "Ein Flugzeug von der Küstenwache findet das Boot, etwa siebenhundertvierzig Kilometer vor San Diego.")
pl("The ship Grand Orion fetches Harry and Sasha on board. Unfortunately the boat stays in the sea.", "Das Schiff Grand Orion holt Harry und Sasha an Bord. Das Boot bleibt leider im Meer.")
pl("The next morning a helicopter fetches the two of them from the ship and brings them to San Diego.", "Am nächsten Morgen holt ein Hubschrauber die beiden vom Schiff und bringt sie nach San Diego.")
pl("Harry tells the station KVAL: I saw a light. It came into my cabin.", "Harry erzählt dem Sender KVAL: Ich habe ein Licht gesehen. Es ist in meine Kabine gekommen.")
pl("A dog with one eye on the sea. It sees only half the sea. But half the sea is also very big.", "Ein Hund mit einem Auge auf dem Meer. Er sieht nur das halbe Meer. Aber das halbe Meer ist auch sehr groß.")
pl("Harry even lost thirty-five pounds, that is about sixteen kilos. He goes to hospital in San Diego.", "Harry hat sogar fünfunddreißig Pfund verloren, das sind etwa sechzehn Kilo. Er kommt in San Diego ins Krankenhaus.")
pl("On the twenty-fifth of November Harry flies home. But Sasha stays in San Diego. She needs a health certificate for the flight, and she gets it from the vets.", "Am fünfundzwanzigsten November fliegt Harry nach Hause. Aber Sasha bleibt in San Diego. Sie braucht ein Gesundheitszeugnis für den Flug, und sie bekommt es von den Tierärzten.")
pl("On the second of December: arrival at Eugene Airport. Harry and Sasha see each other again, after about a week.", "Am zweiten Dezember: Ankunft am Flughafen Eugene. Harry und Sasha sehen sich wieder, nach etwa einer Woche.")
pl("Harry says: Sasha didn't have any problems at all.", "Harry erzählt: Sasha hatte gar keine Probleme.")
pl("The dog belongs to Harry. And Harry belongs to Sasha.", "Die Hündin gehört zu Harry. Und Harry gehört zu Sasha.")

# ---------------- grammar of the day: er / sie / es + -t ----------------
spl("The grammar of the day.", "Die Grammatik des Tages.")
en("Pattern of the day: with he, she or it, the verb ends in -t: er sagt, sie bleibt, es regnet. And sein becomes ist, haben becomes hat.")
pl("Labor gets only twenty-five per cent.", "Labor bekommt nur fünfundzwanzig Prozent.")
pl("Tomorrow at half past two the Reserve Bank decides.", "Morgen um halb drei entscheidet die Zentralbank.")
pl("Russia sends many drones again.", "Russland schickt wieder viele Drohnen.")
pl("Harry is eighty-six. He has a dog.", "Harry ist sechsundachtzig. Er hat einen Hund.")
pl("Sasha stays in San Diego. She needs a health certificate.", "Sasha bleibt in San Diego. Sie braucht ein Gesundheitszeugnis.")
pl("In Canberra it is probably raining today.", "In Canberra regnet es heute wahrscheinlich.")

# ---------------- Hörtest (exam ear) ----------------
spl("The exam ear.", "Der Hörtest.")
en("Exam ear. German only, one time. An announcement at an airport. Listen for the time.")
pl("Listen carefully. Afterwards comes a question. Let's go!", "Hören Sie gut zu. Nachher kommt eine Frage. Los geht's!")
p1("Achtung, eine Information für alle Fluggäste und Abholer.")
p1("Der Flug aus Melbourne hat leider Verspätung.")
p1("Die Ankunft ist erst um Viertel nach drei, nicht um halb drei.")
p1("Bitte warten Sie am Ausgang B.")
p1("In unserem Café bieten wir heute ein Stück Kuchen und einen Kaffee für nur sechs Dollar fünfzig an.")
p1("Vielen Dank für Ihre Geduld.")
pl("Question: when is the arrival of the flight from Melbourne?", "Frage: Wann ist die Ankunft vom Flug aus Melbourne?")
pl("Answer: not until a quarter past three, not at half past two. A quarter past three: that is fifteen fifteen. Were you right?", "Antwort: erst um Viertel nach drei, nicht um halb drei. Viertel nach drei: Das ist fünfzehn Uhr fünfzehn. Hatten Sie recht?")

# ---------------- recap ----------------
spl("In short.", "Kurz gesagt.")
pl("Labor gets only twenty-five per cent. Albanese stands again in 2028.", "Labor bekommt nur fünfundzwanzig Prozent. Albanese tritt zweitausendachtundzwanzig wieder an.")
pl("Tomorrow at half past two the Reserve Bank decides. And on Friday the budget update comes.", "Morgen um halb drei entscheidet die Zentralbank. Und am Freitag kommt das Budget-Update.")
pl("Did an American jet shoot down the other jet? The investigators are checking it.", "Hat ein amerikanischer Jet den anderen Jet abgeschossen? Die Ermittler prüfen es.")
pl("Russia sends many drones again. Thirteen people have died in one day.", "Russland schickt wieder viele Drohnen. Dreizehn Menschen sind an einem Tag gestorben.")
pl("And Harry and Sasha are together again. Sasha didn't have any problems at all.", "Und Harry und Sasha sind wieder zusammen. Sasha hatte gar keine Probleme.")

# ---------------- words of the day ----------------
spl("The words of the day. Let's go!", "Die Wörter des Tages. Los geht's!")
pl("to belong", "gehören")
pl("The dog belongs to Harry. And Harry belongs to Sasha.", "Die Hündin gehört zu Harry. Und Harry gehört zu Sasha.")
pl("Oh, I see!", "Ach so!")
pl("Oh, I see. The race is not until 2028.", "Ach so. Das Rennen ist erst zweitausendachtundzwanzig.")
pl("to fetch", "holen")
pl("The ship Grand Orion fetches Harry and Sasha on board.", "Das Schiff Grand Orion holt Harry und Sasha an Bord.")
pl("Oh dear!", "Oh je!")
pl("Oh dear! Labor is now even behind the Coalition and behind One Nation.", "Oh je! Labor ist jetzt sogar hinter der Koalition und hinter One Nation.")
pl("to offer", "anbieten")
pl("In our café we offer a piece of cake and a coffee.", "In unserem Café bieten wir ein Stück Kuchen und einen Kaffee an.")
pl("even", "sogar")
pl("Harry even lost thirty-five pounds.", "Harry hat sogar fünfunddreißig Pfund verloren.")
pl("to be right", "recht haben")
pl("Is Moran right?", "Hat Moran recht?")
pl("later, afterwards", "nachher")
pl("Afterwards comes a question.", "Nachher kommt eine Frage.")
pl("the arrival", "die Ankunft")
pl("On the second of December: arrival at Eugene Airport.", "Am zweiten Dezember: Ankunft am Flughafen Eugene.")

# ---------------- close ----------------
pl("We thank you for listening. Have a nice Monday.", "Wir danken Ihnen fürs Zuhören. Einen schönen Montag noch.")
pl("That was the news, straight from the horse's mouth. Goodbye, listeners. See you tomorrow.", "Das waren die Nachrichten, direkt vom Pferd. Auf Wiederhören, liebe Hörer. Bis morgen.")
p1pl("Now everything again, in German only.", "Jetzt alles noch einmal, nur auf Deutsch.")

JOB = "jobs/0107-news-2026-12-07.json"
job = {
 "type": "news", "lang": "de", "voice_de": "de_DE-thorsten-medium", "speed_de": 1.0,
 "date": "2026-12-07", "music": "v5",
 "title": "Ex Ōre Equī · Deutsch · Montag (Mon 7 Dec 2026)",
 "summary": ("Canberra: 17–27°, partly cloudy, 80% chance of showers (0–5 mm, mostly morning and early afternoon), S–SE 20–30 km/h then E–SE 15–25 km/h, fire danger Moderate. Tuesday 7–28°, mostly sunny, 0% rain. "
             "Adelaide 25 (mostly sunny), Hobart 16 (a shower or two); other capitals left out (stale forecast pages). "
             "Australia: Resolve Political Monitor (SMH, 5 am Mon 7 Dec, fieldwork 1–5 Dec): Labor primary 25% (−3, lowest this term), Coalition 26% (+4), One Nation 26%; Albanese 33% good / 57% poor, Taylor 42/31, Hanson 47/40; preferred PM Albanese 28, Hanson 26, Taylor 23; "
             "Albanese on ABC Insiders: 'I'll contest the 2028 election – yes – but I don't take it for granted'; MYEFO Friday 11 Dec: 100+ savings measures, at least $6bn net (Nine); Butler: 'careful not to slash and burn'; Hume: 'Let's look through the headlines and the spin that Jim Chalmers would like to put on this'; "
             "RBA Tue 8 Dec 2:30 pm, cash rate 4.85%, markets 97% chance of a hold after five hikes this year. "
             "Opinion: Alan Moran, 'Energy regulators remain blithely detached from reality' (The Spectator Australia, 5 Dec): AEMC sees real prices −1% over a decade without barriers to renewables, +20% with them; wind and solar ~7% → about a third since 2015 while household prices rose 26%; "
             "'The Victorian election result put paid to this nationwide'; 'This has contributed to the economic disaster we are facing with high and rising energy prices.' "
             "Iran: friendly-fire probe into the F-16 lost off Oman on Fri 4 Dec (WSJ, CNN, CBS; Air & Space Forces Magazine); hostile fire or mechanical failure not ruled out; US official to CNN: 'Near fratricide incidents have been common in the Strait of Hormuz'; Trump to Fox: pilot in 'great shape', 'nobody knows exactly what happened with the plane'; "
             "Trump: 'If you shoot enough every once in a while, you hit something'; Iran's account changed (Mehr missile claim withdrawn; Khatam al-Anbiya: another US F-16); Ratcliffe: 'no oil income by the end of the year for the first time in 47 years', 'They are going to run out of rope eventually'; "
             "IRGC claims five tankers exploded east of Hormuz Saturday evening (no ships named, unverified); CENTCOM: second Iranian mine-laying sea drone destroyed in a week, 4,000+ ships transited under US protection; Araghchi: 'at any moment things can go out of control'. "
             "Ukraine: night to Sun 6 Dec: 127 drones (54 jet Shaheds), 117 downed or jammed, hits at 6 locations; 13 killed, 62 injured in a day (Zaporizhzhia region 5 / 40; drone strike on a crowd near a Christmas tree on Sat 5 Dec); "
             "Zelensky: 'While some people call the Russians friends, they are aiming their weapons at children'; ~1,750 drones, 1,600+ glide bombs, 82 missiles this week; Zelensky in the UK, visits Ukrainian pilots; to Newsmax: 'change the approach to Putin. Make him sit down at the negotiating table'; 48 PURL Patriots still on Hegseth's desk. "
             "Spain: Feijóo: investiture before 6 January 'muy difícil'; the pact 'se publicará cuando se firme'; El Debate (unconfirmed): PP offers Vox four ministries and a vice-presidency. "
             "Good news: Harry Blodgett (86, Brownsville, Oregon) and his one-eyed dog Sasha: 32-ft Willow Wind, Astoria → Pago Pago; last heard 20 Aug, reported overdue 24 Oct, beacon ~3 days later, found ~460 miles off San Diego, taken aboard the Grand Orion, helicopter to San Diego; lost 35 lb; home 25 Nov; Sasha reunited with him at Eugene Airport on 2 Dec; "
             "'I saw this light coming into my cabin'; 'She didn't have any problems at all'; neighbour Margaret Enders: 'We're looking for the next place for him to live.' "
             "Grammar of the day: er / sie / es + -t. Exam ear: an airport announcement. Every line in English, then German; then all the German again. "
             "Sources: Bureau of Meteorology; WillyWeather; Sydney Morning Herald (Resolve); ABC Insiders; InDaily; The Nightly; The New Daily; Nine; The Spectator Australia; Air & Space Forces Magazine; Yahoo UK / Daily Beast; Al Jazeera; Express Tribune; Mangalorean; INSS; Denver Gazette; "
             "Yahoo; Kyiv Independent; Ukrinform; Diario de Pontevedra; Telecinco / El Debate; Yahoo / Parade."),
 "lines": L,
}

# target words: NO card first answered on the 4 am days 6–7 Dec (his last answer 6 Dec 06:47), so his most missed cards of the last 7 days (recipe fallback).
# Skipped: heiraten (care rule), falls, Noch einmal bitte, nachher kept, Herzlichen Glückwunsch / Gute Besserung (no natural place), Sessel, Geschirr, Geschenk, hinlegen (no place).
TARGETS = {
 "gehören": r"\bgehör\w*\b", "Ach so!": r"\bAch so\b", "holen": r"\b(hol\w*|geholt)\b", "Oh je!": r"\bOh je\b", "das Stück": r"\bStück\b",
 "anbieten": r"\b(biete\w*|anbieten|angeboten)\b", "schicken": r"\b(schick\w*|geschickt)\b", "nachher": r"\bnachher\b", "erst": r"\berst\b",
 "sogar": r"\bsogar\b", "bleiben": r"\b(bleib\w*|geblieben)\b", "bekommen": r"\bbekomm\w*\b", "erzählen": r"\b(erzähl\w*)\b",
 "recht haben": r"\brecht\b", "gar nicht": r"\bgar (nicht|keine\w*)\b", "leider": r"\bleider\b", "das Viertel": r"\bViertel\b", "die Ankunft": r"\bAnkunft\b",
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
