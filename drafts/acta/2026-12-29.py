# Ex Ōre Equī · Deutsch · Dienstag 29 Dezember 2026. Free voices (Jenny + Thorsten). English → German on every line, then all the German again.
# Level: from 11 Dec = A2 (wenn, relative clauses, werden future). Grammar of the day (Tuesday): weil + the verb at the end.
# Sources (read 29 Dec 2026, early morning, Canberra): see the job summary.
import json, re
L = []
def en(t): L.append(['en', t])
def p1(t): L.append(['p1', t])
def pl(e, t): L.append(['pl', e, t])
def spl(e, t): L.append(['spl', e, t])
def p1pl(e, t): L.append(['p1pl', e, t])

# ---------------- opening ----------------
spl("Hello, listeners. This is the news, straight from the horse's mouth.", "Hallo, liebe Hörer. Hier sind die Nachrichten, direkt vom Pferd.")
pl("Today is Tuesday, the twenty-ninth of December, 2026.", "Heute ist Dienstag, der neunundzwanzigste Dezember zweitausendsechsundzwanzig.")
pl("First the weather. Then Australia: the hackers, sport and an opinion.", "Zuerst das Wetter. Dann Australien: die Hacker, Sport und eine Meinung.")
pl("Then the world: Cuba, Iran and Ukraine. Then a hot stove, and a pool table.", "Dann die Welt: Kuba, der Iran und die Ukraine. Dann ein heißer Ofen und ein Billardtisch.")

# ---------------- weather ----------------
en("Weather. Canberra: 16 to 36, sunny. Melbourne 41, with storms.")
spl("The weather.", "Das Wetter.")
pl("In the morning sixteen degrees, in the afternoon thirty-six degrees. Sunny.", "Am Morgen sechzehn Grad, am Nachmittag sechsunddreißig Grad. Sonnig.")
pl("Chance of rain: only five per cent. The UV index: fourteen. That is extreme.", "Regen: nur fünf Prozent. Der UV-Index: vierzehn. Das ist extrem.")
pl("Sunscreen for a horse? Not needed. There is something better: a stable with a roof.", "Sonnencreme für ein Pferd? Nicht nötig. Es gibt etwas Besseres: einen Stall mit Dach.")
pl("Tomorrow, Wednesday: twenty to thirty-one degrees. Chance of rain: twenty per cent. So probably no rain.", "Morgen, am Mittwoch: zwanzig bis einunddreißig Grad. Regen: zwanzig Prozent. Also wahrscheinlich kein Regen.")
pl("In Sydney twenty-nine degrees, maybe a storm in the afternoon.", "In Sydney neunundzwanzig Grad, vielleicht ein Gewitter am Nachmittag.")
pl("In Melbourne forty-one degrees! And in the evening perhaps severe storms, with damaging wind.", "In Melbourne einundvierzig Grad! Und am Abend vielleicht schwere Gewitter, mit gefährlichem Wind.")
pl("The fire danger in Melbourne: extreme. In Adelaide thirty-three degrees.", "Die Feuergefahr in Melbourne: extrem. In Adelaide dreiunddreißig Grad.")

# ---------------- Australia: hackers ----------------
en("Australia: the hackers, and a row.")
spl("Australia.", "Australien.")
pl("Yesterday we said: the hack at Bunnings is perhaps much bigger.", "Gestern haben wir gesagt: Der Hackerangriff bei Bunnings ist vielleicht viel größer.")
pl("Today: Bunnings has already written to customers again, on the twenty-sixth and on the twenty-seventh of December.", "Heute: Bunnings hat bereits wieder an Kunden geschrieben, am sechsundzwanzigsten und am siebenundzwanzigsten Dezember.")
pl("The news: perhaps hackers have illegally seen your data. But earlier, some of these customers heard: you are not affected.", "Die Nachricht: Vielleicht haben Hacker illegal Ihre Daten gesehen. Aber früher haben einige von diesen Kunden gehört: Sie sind nicht betroffen.")
pl("The firm WolfIQ counts: this month hackers broke into more than one hundred organisations. The hackers are everywhere.", "Die Firma WolfIQ zählt: In diesem Monat sind Hacker bei mehr als hundert Organisationen eingebrochen. Die Hacker sind überall.")
pl("Opposition leader Angus Taylor says: the government must urgently explain the shutdown.", "Oppositionsführer Angus Taylor sagt: Die Regierung muss den Shutdown dringend erklären.")
pl("But Minister Kristy McBain says: the opposition is spreading fear and panic. Taylor's words were reckless.", "Aber Ministerin Kristy McBain sagt: Die Opposition macht Angst und Panik. Taylors Worte waren verantwortungslos.")
pl("She does say: the Bunnings case really causes worry. But Yahoo writes: she hardly names concrete steps, except meetings.", "Sie sagt zwar: Der Fall Bunnings macht wirklich Sorgen. Aber Yahoo schreibt: Konkrete Schritte nennt sie kaum, außer Treffen.")
pl("Her advice: use passkeys and two-factor authentication.", "Ihr Rat: Passkeys und Zwei-Faktor-Authentifizierung benutzen.")
pl("A horse knows two factors as well. First: who are you? Second: where is the apple?", "Zwei Faktoren kennt ein Pferd auch. Erstens: Wer bist du? Zweitens: Wo ist der Apfel?")

# ---------------- sport ----------------
en("Sport: New Zealand leads. Tribeca LOYAL wins.")
spl("Sport.", "Sport.")
pl("Yesterday we said: Australia had two hundred and twenty-eight runs. New Zealand had one hundred and nine.", "Gestern haben wir gesagt: Australien hatte zweihundertachtundzwanzig Runs. Neuseeland hatte hundertneun.")
pl("Today: New Zealand has three hundred and forty-six runs, seven wickets are gone. That is already one hundred and eighteen runs more.", "Heute: Neuseeland hat dreihundertsechsundvierzig Runs, sieben Wickets sind weg. Das sind bereits hundertachtzehn Runs mehr.")
pl("Tom Blundell made one hundred and eleven runs and is still not out.", "Tom Blundell hat hundertelf Runs gemacht und ist immer noch nicht out.")
pl("It is his third Test hundred in Australia. That is a record for New Zealand.", "Das ist sein dritter Test-Hunderter in Australien. Das ist ein Rekord für Neuseeland.")
pl("About fifty-six thousand people were there in the stadium. Today day four begins.", "Etwa sechsundfünfzigtausend Menschen waren im Stadion dabei. Heute fängt der vierte Tag an.")
pl("Yesterday we also said: Tribeca LOYAL was in front, but InfoTrack was coming closer.", "Gestern haben wir auch gesagt: Tribeca LOYAL war vorne, aber InfoTrack kam näher.")
pl("Today: Tribeca LOYAL arrived first in Hobart, on Monday evening, shortly before seven o'clock.", "Heute: Tribeca LOYAL ist als Erste in Hobart angekommen, am Montagabend, kurz vor sieben Uhr.")
pl("The time: two days, five hours and forty-six minutes. About twelve nautical miles in front of InfoTrack.", "Die Zeit: zwei Tage, fünf Stunden und sechsundvierzig Minuten. Etwa zwölf Seemeilen vor InfoTrack.")
pl("Skipper Anthony Bell has already won three times. He says: if you win a yacht race, then like this.", "Skipper Anthony Bell hat bereits dreimal gewonnen. Er sagt: Wenn man ein Jachtrennen gewinnt, dann so.")
pl("A racehorse wins by a nose. Twelve nautical miles is a bit much. That is showing off.", "Ein Rennpferd gewinnt um eine Nasenlänge. Zwölf Seemeilen sind ein bisschen viel. Das ist Angeberei.")

# ---------------- opinion ----------------
en("Opinion: Michael de Percy, The Spectator Australia: Albo's Medicare card? Declined!")
spl("Now: an opinion.", "Jetzt: eine Meinung.")
pl("This is the opinion of Michael de Percy in The Spectator Australia. The title: Albo's mythical Medicare card? Declined!", "Das ist die Meinung von Michael de Percy in The Spectator Australia. Der Titel: Albos mythische Medicare-Karte? Abgelehnt!")
pl("He writes about hospitals in the country, in New South Wales. A family doctor quit. The ambulance took a long time. And a telehealth appointment cost the full price, without Medicare.", "Er schreibt über Krankenhäuser auf dem Land, in New South Wales. Ein Hausarzt hat gekündigt. Der Krankenwagen hat lange gebraucht. Und ein Termin per Video hat den vollen Preis gekostet, ohne Medicare.")
pl("He writes, in essence: if you are sick in the country, Albanese's promises do not help. They only work in Sydney.", "Er schreibt, sinngemäß: Wer auf dem Land krank ist, dem helfen Albaneses Versprechen nicht. Sie funktionieren nur in Sydney.")
pl("And: the sooner this undisciplined government is gone, the better for everyone.", "Und: Je früher diese undisziplinierte Regierung weg ist, desto besser für alle.")
pl("A horse has no Medicare card. The vet comes to the stable anyway. Sadly, so does the bill.", "Ein Pferd hat keine Medicare-Karte. Der Tierarzt kommt trotzdem in den Stall. Die Rechnung leider auch.")

# ---------------- Cuba ----------------
en("The world: the USA strikes Cuba.")
spl("The world. First, Cuba.", "Die Welt. Zuerst Kuba.")
pl("In the night to Monday, American F-35 jets attacked Cuba.", "In der Nacht auf Montag haben amerikanische F-fünfunddreißig-Jets Kuba angegriffen.")
pl("The target, says President Trump: a military facility and a shipyard in the port of Havana.", "Das Ziel, sagt Präsident Trump: eine Militäranlage und eine Schiffswerft im Hafen von Havanna.")
pl("Secretary of State Rubio says: it was a strike on the dangerous drone programme of the regime.", "Außenminister Rubio sagt: Das war ein Angriff auf das gefährliche Drohnenprogramm vom Regime.")
pl("At half past nine in the morning, in Florida, Trump spoke to the press. Rubio and Hegseth were there too.", "Um halb zehn am Morgen, in Florida, hat Trump mit der Presse gesprochen. Rubio und Hegseth waren auch dabei.")
pl("Trump says: a complete success. Cuban weapons could reach America in a few minutes.", "Trump sagt: ein völliger Erfolg. Kubanische Waffen könnten Amerika in wenigen Minuten erreichen.")
pl("And Hegseth says: any counter-attack will be followed by a very hard answer.", "Und Hegseth sagt: Auf jeden Gegenangriff folgt eine sehr harte Antwort.")
pl("Cuba's president, Díaz-Canel, says: one person is wounded. The attack was limited, but completely unjustified.", "Der Präsident von Kuba, Díaz-Canel, sagt: Eine Person ist verletzt. Der Angriff war begrenzt, aber völlig ungerechtfertigt.")
pl("Cuba has now cut its last diplomatic ties with the USA.", "Kuba hat jetzt die letzten diplomatischen Beziehungen zu den USA abgebrochen.")
pl("In the past, soldiers came on horses. Today F-35s come. Much faster, and no oats needed. Progress? For the horse, yes.", "Früher sind Soldaten auf Pferden gekommen. Heute kommen F-fünfunddreißig. Viel schneller, und kein Hafer nötig. Fortschritt? Für das Pferd schon.")

# ---------------- Iran ----------------
en("Iran: a letter with a WhatsApp number.")
spl("Now Iran.", "Jetzt der Iran.")
pl("Yesterday we said: Iran says four more tankers have run onto mines.", "Gestern haben wir gesagt: Der Iran sagt: Noch vier Tanker sind auf Minen gelaufen.")
pl("Today: the British agency UKMTO reports: an unknown projectile hit a tanker, east of Kumzar, in Oman.", "Heute: Die britische Behörde UKMTO meldet: Ein unbekanntes Geschoss hat einen Tanker getroffen, östlich von Kumzar, im Oman.")
pl("The ship sails on, under its own power.", "Das Schiff fährt weiter, aus eigener Kraft.")
pl("And the Revolutionary Guard says: two more tankers. One exploded, one ran onto a mine and caught fire. Again, that is not confirmed.", "Und die Revolutionsgarde sagt: Noch zwei Tanker. Einer ist explodiert, einer ist auf eine Mine gelaufen und hat Feuer gefangen. Bestätigt ist das wieder nicht.")
pl("And there is a letter. The news site Axios reports: Vance and Bessent wrote to Iran, already at the start of December.", "Und es gibt einen Brief. Die Nachrichtenseite Axios meldet: Vance und Bessent haben an den Iran geschrieben, bereits Anfang Dezember.")
pl("With the letter came a WhatsApp number. The message: direct contact within a few days. And the sanctions and the blockade stay, for now.", "Mit dem Brief kam eine WhatsApp-Nummer. Die Botschaft: direkter Kontakt in wenigen Tagen. Und die Sanktionen und die Blockade bleiben erst einmal.")
pl("Iran's foreign ministry answers: is this negotiation? This is not diplomacy.", "Das iranische Außenministerium antwortet: Ist das eine Verhandlung? Das ist keine Diplomatie.")
pl("Trump says: they do want to talk, but every time they break the promise. He will decide in the new year.", "Trump sagt: Sie wollen zwar reden, aber jedes Mal brechen sie das Versprechen. Er entscheidet im neuen Jahr.")
pl("A horse never answers messages. It simply waits until somebody comes with oats.", "Ein Pferd antwortet nie auf Nachrichten. Es wartet einfach, bis jemand mit Hafer kommt.")
pl("And oil? A barrel of Brent costs about ninety-one dollars.", "Und das Öl? Ein Barrel Brent kostet etwa einundneunzig Dollar.")

# ---------------- Ukraine ----------------
en("Ukraine: a warning, and a prisoner swap.")
spl("Now Ukraine.", "Jetzt die Ukraine.")
pl("Yesterday we said: Putin speaks of a certain chemistry with Trump. But Russia keeps attacking.", "Gestern haben wir gesagt: Putin spricht von einer gewissen Chemie mit Trump. Aber Russland greift weiter an.")
pl("Today: in the night to Monday Russia sent one hundred and ninety-seven drones. Ukraine stopped one hundred and sixty-five.", "Heute: In der Nacht auf Montag hat Russland hundertsiebenundneunzig Drohnen geschickt. Die Ukraine hat hundertfünfundsechzig gestoppt.")
pl("The Kyiv Independent counts: in one day at least ten people died, sixty-six are injured.", "Der Kyiv Independent zählt: An einem Tag sind mindestens zehn Menschen gestorben, sechsundsechzig sind verletzt.")
pl("And Ukraine's military intelligence warns: Russia is preparing a big attack, with about seventy missiles.", "Und der ukrainische Militärgeheimdienst warnt: Russland plant einen großen Angriff, mit etwa siebzig Raketen.")
pl("The next ceasefire: from the thirty-first of December at one minute past eight in the morning, our time in Canberra.", "Der nächste Waffenstillstand: ab dem einunddreißigsten Dezember um acht Uhr eins am Morgen, bei uns in Canberra.")
pl("And one piece of good news: on the thirtieth of December about seven hundred Ukrainian prisoners are to come home.", "Und eine gute Nachricht: Am dreißigsten Dezember sollen etwa siebenhundert ukrainische Gefangene nach Hause kommen.")
pl("A horse always finds the way home, even in the dark. Only the way to work it sometimes forgets.", "Ein Pferd findet den Weg nach Hause immer, auch im Dunkeln. Nur den Weg zur Arbeit vergisst es manchmal.")

# ---------------- today in history ----------------
en("Today in history: Charles Goodyear is born, 29 December 1800.")
spl("Today in history.", "Heute in der Geschichte.")
pl("The twenty-ninth of December 1800. In New Haven, in America, Charles Goodyear is born.", "Der neunundzwanzigste Dezember achtzehnhundert. In New Haven, in Amerika, kommt Charles Goodyear auf die Welt.")
pl("His story is the story of rubber. In 1839 rubber with sulphur falls onto a hot stove. By accident.", "Seine Geschichte ist die Geschichte vom Gummi. Achtzehnhundertneununddreißig fällt Gummi mit Schwefel auf einen heißen Ofen. Aus Versehen.")
pl("The rubber does not melt. It becomes very tough. Goodyear calls it vulcanisation.", "Der Gummi schmilzt nicht. Er wird sehr fest. Goodyear nennt das Vulkanisation.")
pl("He had no money and was in debtors' prison more than once. Nevertheless he carried on.", "Er hatte kein Geld und war mehr als einmal im Gefängnis, wegen Schulden. Trotzdem hat er weitergemacht.")
pl("And the tyre company Goodyear? It only has his name. Goodyear himself had nothing to do with it.", "Und die Reifenfirma Goodyear? Sie hat nur seinen Namen. Goodyear selbst hatte nichts damit zu tun.")
pl("A horse, by the way, has four horseshoes and not a single tyre. It has never had a flat.", "Ein Pferd hat übrigens vier Hufeisen und keinen einzigen Reifen. Eine Panne hatte es noch nie.")

# ---------------- good news ----------------
en("Good news: from the lottery to world champion.")
spl("And now, a good piece of news.", "Und jetzt eine gute Nachricht.")
pl("Neil Jones is sixty-two and comes from Stoke-on-Trent, in England.", "Neil Jones ist zweiundsechzig und kommt aus Stoke-on-Trent, in England.")
pl("Sixteen years ago he had less than twenty dollars. Then he won the lottery with a partner: two point four million.", "Vor sechzehn Jahren hatte er weniger als zwanzig Dollar. Dann hat er mit einem Partner im Lotto gewonnen: zwei Komma vier Millionen.")
pl("A lot of money. And what does he buy? His own pool table.", "Eine Menge Geld. Und was kauft er? Einen eigenen Billardtisch.")
pl("A horse does not play pool. Too many balls, and you cannot eat a single one.", "Ein Pferd spielt kein Billard. Zu viele Kugeln, und man kann keine einzige essen.")
pl("On the twenty-eighth of October England won the world final in South Africa. Neil Jones was there.", "Am achtundzwanzigsten Oktober hat England das Weltfinale in Südafrika gewonnen. Neil Jones war dabei.")
pl("England was behind, three to seven. Nevertheless England won.", "England lag hinten, drei zu sieben. Trotzdem hat England gewonnen.")
pl("He is glad and says: you can't buy this victory. And the medal is for his late father.", "Er ist froh und sagt: Diesen Sieg kann man nicht kaufen. Und die Medaille ist für seinen verstorbenen Vater.")

# ---------------- grammar of the day: weil + verb at the end ----------------
spl("The grammar of the day.", "Die Grammatik des Tages.")
en("Pattern of the day: after weil, because, the verb goes to the end.")
pl("Customers are unsure, because Bunnings first wrote something else to them.", "Die Kunden sind unsicher, weil Bunnings ihnen zuerst etwas anderes geschrieben hat.")
pl("New Zealand is in front, because Tom Blundell made one hundred and eleven runs.", "Neuseeland ist vorne, weil Tom Blundell hundertelf Runs gemacht hat.")
pl("The USA attacked Cuba, because Cuba has a dangerous drone programme, says Rubio.", "Die USA haben Kuba angegriffen, weil Kuba ein gefährliches Drohnenprogramm hat, sagt Rubio.")
pl("Iran does not want to talk, because the sanctions and the blockade are still there, says Tehran.", "Der Iran will nicht reden, weil die Sanktionen und die Blockade noch da sind, sagt Teheran.")

# ---------------- Hörtest (exam ear) ----------------
spl("The exam ear.", "Der Hörtest.")
en("Exam ear. German only, one time. A message from a doctor's practice. Listen for the day and the time.")
pl("Listen carefully. Afterwards comes a question. Let's go!", "Hören Sie gut zu. Nachher kommt eine Frage. Los geht's!")
p1("Guten Tag, hier ist die Praxis von Doktor Weber.")
p1("Wir haben bis zum dritten Januar Urlaub. Die Praxis ist geschlossen.")
p1("Am Montag, dem vierten Januar, sind wir wieder für Sie da, aber erst um halb zehn, nicht um acht Uhr.")
p1("Sind Sie sehr krank? Dann rufen Sie bitte die Nummer eins eins sechs, eins eins sieben an. Vielen Dank und gute Besserung!")
pl("Question: when is the practice open again?", "Frage: Wann ist die Praxis wieder offen?")
pl("Answer: on Monday, the fourth of January, at half past nine, not at eight. Did you manage it?", "Antwort: am Montag, dem vierten Januar, um halb zehn, nicht um acht. Haben Sie es geschafft?")

# ---------------- recap ----------------
spl("In short.", "Kurz gesagt.")
pl("Bunnings has already written to customers again. The hackers are everywhere.", "Bunnings hat bereits wieder an Kunden geschrieben. Die Hacker sind überall.")
pl("New Zealand leads by one hundred and eighteen runs. Tribeca LOYAL is first in Hobart.", "Neuseeland liegt hundertachtzehn Runs vorne. Tribeca LOYAL ist als Erste in Hobart.")
pl("The USA attacked Cuba. Trump says: a complete success.", "Die USA haben Kuba angegriffen. Trump sagt: ein völliger Erfolg.")
pl("Iran answers the letter: this is not diplomacy.", "Der Iran antwortet auf den Brief: Das ist keine Diplomatie.")
pl("Ukraine warns of a big attack. And about seven hundred prisoners are to come home.", "Die Ukraine warnt vor einem großen Angriff. Und etwa siebenhundert Gefangene sollen nach Hause kommen.")
pl("And Neil Jones: from the lottery to world champion.", "Und Neil Jones: vom Lotto zum Weltmeister.")

# ---------------- words of the day ----------------
spl("The words of the day. Let's go!", "Die Wörter des Tages. Los geht's!")
pl("already", "bereits")
pl("Skipper Anthony Bell has already won three times.", "Skipper Anthony Bell hat bereits dreimal gewonnen.")
pl("everywhere", "überall")
pl("The hackers are everywhere.", "Die Hacker sind überall.")
pl("nevertheless, anyway", "trotzdem")
pl("England was behind. Nevertheless England won.", "England lag hinten. Trotzdem hat England gewonnen.")
pl("admittedly, it's true (… but …)", "zwar")
pl("They do want to talk, but every time they break the promise.", "Sie wollen zwar reden, aber jedes Mal brechen sie das Versprechen.")
pl("sick, ill", "krank")
pl("If you are sick in the country, Albanese's promises do not help.", "Wer auf dem Land krank ist, dem helfen Albaneses Versprechen nicht.")
pl("probably", "wahrscheinlich")
pl("Tomorrow probably no rain.", "Morgen wahrscheinlich kein Regen.")
pl("the ship", "das Schiff")
pl("The ship sails on.", "Das Schiff fährt weiter.")
pl("the fire", "das Feuer")
pl("A tanker caught fire, says the Revolutionary Guard.", "Ein Tanker hat Feuer gefangen, sagt die Revolutionsgarde.")
pl("glad", "froh")
pl("Neil Jones is glad, because England won.", "Neil Jones ist froh, weil England gewonnen hat.")
pl("own", "eigen")
pl("He buys his own pool table.", "Er kauft einen eigenen Billardtisch.")

# ---------------- close ----------------
pl("That was the news, straight from the horse's mouth. Goodbye, listeners. See you tomorrow.", "Das waren die Nachrichten, direkt vom Pferd. Auf Wiederhören, liebe Hörer. Bis morgen.")
p1pl("Now everything again, in German only.", "Jetzt alles noch einmal, nur auf Deutsch.")

JOB = "jobs/0132-news-2026-12-29.json"
job = {
 "type": "news", "lang": "de", "voice_de": "de_DE-thorsten-medium", "speed_de": 1.0,
 "date": "2026-12-29", "music": "v5",
 "title": "Ex Ōre Equī · Deutsch · Dienstag (Tue 29 Dec 2026)",
 "summary": ("Canberra: 16–36°, sunny, 5% chance of rain (0 mm), UV 14 (extreme), light winds, NW 15–25 km/h midday; Wed 30 Dec 20–31°, slight chance of a morning shower, 20% (BOM Bruce, issued 2:00 pm Mon 28 Dec). "
             "Sydney 21–29, mostly sunny, slight chance of an afternoon shower or storm (BOM Haymarket, 4:13 am Tue); Melbourne 25–41, chance of late-afternoon and evening storms, possibly severe with damaging winds, fire danger extreme (BOM South Wharf, 6:26 pm Mon); Adelaide 25–33, partly cloudy, fire danger extreme in the Mount Lofty Ranges (BOM Thebarton, 4:33 am Tue); Darwin 27–35, partly cloudy, chance of showers (WillyWeather Berrimah, 3:37 am Tue); Brisbane, Perth, Hobart left out (no fresh issue). "
             "Australia: Bunnings emailed online customers on 26 and 27 Dec that their data 'may have been illegally accessed'; some had earlier been told they were not affected; first found 9 Dec (~70,000), further access 14 Dec; names, emails, addresses, phone numbers, order details, Flybuys numbers; no passwords or cards (ABC 28 Dec). WolfIQ: more than 100 organisations breached this month. Emergency Management Minister Kristy McBain (28 Dec) accused the Coalition of stoking 'fear and panic', called Taylor's Christmas Eve comments 'reckless', said the Bunnings breach was 'really concerning and distressing for customers', urged passkeys and multi-factor authentication; Yahoo: she struggled to name concrete actions beyond meetings. Taylor: the government must 'urgently explain the extraordinary scale of the shutdown'; Australians 'deserve to know what is happening, why it is happening and what the government is doing about it' (Yahoo/AAP 28 Dec). "
             "Sport: 3rd Test, MCG, day 3 stumps: NZ 7-346, lead by 118 (Australia 228); Tom Blundell 111*, his 3rd Test hundred in Australia, the most by a New Zealander; dropped on 75 (Carey) and 87; crowd about 56,000; a NZ win gives them the Trans-Tasman Trophy for the first time in 33 years (ABC News/AP, Sky Sports 28 Dec). Sydney to Hobart: Tribeca LOYAL (skipper Anthony Bell, three-time winner) line honours Mon 28 Dec in 2d 5h 46m 28s (~6:46 pm AEDT from the 1 pm Boxing Day start), about 12 nm ahead of InfoTrack; Bell: 'If you're going to win a yacht race, that's the way to win.' (AP via ABC News, Al Jazeera 28 Dec). "
             "Opinion: Michael de Percy, 'Albo's mythical Medicare card? Declined!' (The Spectator Australia, Flat White, 28 Dec): two weeks dealing with NSW regional hospitals; a GP resigned, long ambulance waits, telehealth at full price with no Medicare rebate; Albanese's Medicare promises only work in Sydney; 'The sooner this undisciplined government is ejected from power, the better for everyone.' "
             "Cuba: overnight into Mon 28 Dec US F-35s under Southern Command struck a 'Military Facility and Naval Shipyard in the Port of Havana' (Trump, Truth Social); Rubio: 'a targeted and successful strike on the dangerous drone program developed by the regime in Cuba'; Trump at Mar-a-Lago 9:30 am ET with Rubio, Hegseth, Gen. Caine: 'a complete success in every facet', Cuban weapons could reach US shores 'in a matter of minutes'; Hegseth: 'any retaliation will be met with overwhelming force'; Díaz-Canel: 1 wounded, 'a limited but completely unjustified attack'; FM Rodríguez cut Cuba's remaining diplomatic ties with the US; China and Russia condemned the strikes (USA Today via Yahoo, Daily Signal, Al Jazeera, Reuters via ABC, 28 Dec). "
             "Iran: UKMTO: an outbound tanker struck by an 'unknown projectile' east of Kumzar, Oman, continued under its own power (Middle East Eye 28 Dec; 8am.media). IRGC Navy claims two more tankers exploded / hit a mine and caught fire (Tasnim 28 Dec; unverified). Axios / Channel 12: a letter from Vance and Bessent dated 5 Dec, delivered ~10 Dec with a WhatsApp number via an Emirati envoy: 'There needs to be direct contact within days if the two sides hope to avoid escalation', 'no immediate, upfront relief on the sanctions or blockade'; Foreign Ministry spokesman Baghaei: 'Is this negotiation? This is not diplomacy.' Trump: 'They do want to talk, but every time you talk to them, they break the promise'; he will decide next steps in the new year (Daily Caller / Reuters 28 Dec). Brent $91.1 Mon morning Asia, $90.75 at 05:55 UTC (HDFC Sky, Finscans). "
             "Ukraine: night to 28 Dec 197 drones, 165 downed or jammed (Air Force via Ukrinform); at least 10 killed, 66 injured in a day (Kyiv Independent); military intelligence chief Ivashchenko: Russia preparing a strike of about 70 missiles on energy, water and transport within about 48 hours (Kyiv Independent); next truce 11:01 pm Kyiv 30 Dec (8:01 am Canberra 31 Dec) to 11:01 pm 1 Jan; Lavrov on a permanent ceasefire: 'We will not consent to this.' (Boston Report); Arakhamia: about 700 Ukrainian POWs to return on 30 Dec (Ukrinform). "
             "Today in history: Charles Goodyear born 29 Dec 1800, New Haven; 1839 Woburn: rubber with sulphur on a hot stove by accident, became tough, 'vulcanization'; jailed for debt more than once; died 1 July 1860 with debts of ~$200,000; Goodyear Tire & Rubber founded 1898 by Frank Seiberling, named after him, Goodyear had nothing to do with it (Wikipedia, Lemelson-MIT). "
             "Good news: Neil Jones, 62, Stoke-on-Trent: 16 years ago had less than $20, won '2.4 million' in the UK National Lottery with his partner, bought a pool table; on 28 Oct helped England win the WPA Blackball World Finals in South Africa against South Africa, after trailing 7-3; practises ~10 hours a week; 'You can't buy this victory'; 'This medal is for him' (his late father) (Good News Network 26 Dec). "
             "Grammar of the day: weil + the verb at the end. Exam ear: a doctor's practice phone message (open again Mon 4 Jan at half past nine, not eight). Every line in English, then German; then all the German again."),
 "lines": L,
}

# target words: the cards he first answered on the 4 am days 28–29 Dec (27 cards; his last answer 28 Dec 22:14); 16 used.
TARGETS = {
 "die Nachricht": r"\bNachricht\w*", "das Schiff": r"\bSchiff\b", "das Feuer": r"\bFeuer\b", "die Geschichte": r"\bGeschichte\b",
 "wahrscheinlich": r"\b[Ww]ahrscheinlich\b", "bereits": r"\b[Bb]ereits\b", "überall": r"\b[Üü]berall\b", "trotzdem": r"\b[Tt]rotzdem\b",
 "früher": r"\b[Ff]rüher\b", "zwar": r"\bzwar\b", "völlig": r"\b[Vv]öllig\w*", "froh": r"\bfroh\b",
 "eigen": r"\b[Ee]igen\w*", "dabei": r"\bdabei\b", "direkt": r"\b[Dd]irekt\w*", "krank": r"\bkrank\b", }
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
