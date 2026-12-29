# Ex Ōre Equī · Deutsch · Mittwoch 30 Dezember 2026. Free voices (Jenny + Thorsten). English → German on every line, then all the German again.
# Level: from 11 Dec = A2 (wenn, relative clauses, werden future). Grammar of the day (Wednesday): the past with sein.
# Sources (read 30 Dec 2026, early morning, Canberra): see the job summary.
import json, re
L = []
def en(t): L.append(['en', t])
def p1(t): L.append(['p1', t])
def pl(e, t): L.append(['pl', e, t])
def spl(e, t): L.append(['spl', e, t])
def p1pl(e, t): L.append(['p1pl', e, t])

# ---------------- opening ----------------
spl("Hello, listeners. This is the news, straight from the horse's mouth.", "Hallo, liebe Hörer. Hier sind die Nachrichten, direkt vom Pferd.")
pl("Today is Wednesday, the thirtieth of December, 2026.", "Heute ist Mittwoch, der dreißigste Dezember zweitausendsechsundzwanzig.")
pl("First the weather. Then Australia, sport and an opinion. Then the world.", "Zuerst das Wetter. Dann Australien, Sport und eine Meinung. Dann die Welt.")

# ---------------- weather ----------------
en("Weather. Canberra: 20 to 31. Tomorrow rain.")
spl("The weather.", "Das Wetter.")
pl("In Canberra in the morning twenty degrees, in the afternoon thirty-one degrees. Partly cloudy.", "In Canberra am Morgen zwanzig Grad, am Nachmittag einunddreißig Grad. Teilweise bewölkt.")
pl("Maybe a thunderstorm. On top of that, the UV index: thirteen. That is extreme.", "Vielleicht ein Gewitter. Dazu der UV-Index: dreizehn. Das ist extrem.")
pl("Sunscreen, a hat, water: take all that stuff with you.", "Sonnencreme, Hut, Wasser: Nehmen Sie das ganze Zeug mit.")
pl("Tomorrow is New Year's Eve. And the weather changes: only thirteen to twenty-three degrees.", "Morgen ist Silvester. Und das Wetter ändert sich: nur dreizehn bis dreiundzwanzig Grad.")
pl("We expect rain: eighty per cent, especially in the afternoon and in the evening.", "Wir erwarten Regen: achtzig Prozent, besonders am Nachmittag und am Abend.")
pl("Rain on New Year's Eve? A horse finds that a good idea. Then maybe there are fewer fireworks.", "Regen an Silvester? Ein Pferd findet das eine gute Idee. Dann gibt es vielleicht weniger Feuerwerk.")
pl("In Sydney it is hot today: thirty-four degrees. In the west of Sydney it is especially hot.", "In Sydney ist es heute heiß: vierunddreißig Grad. Im Westen von Sydney ist es besonders heiß.")
pl("Yesterday it was very hot in Melbourne: forty-one degrees. Today only twenty, with showers.", "Gestern war es in Melbourne sehr heiß: einundvierzig Grad. Heute nur zwanzig, mit Schauern.")
pl("From forty-one to twenty in one day. A horse does not change its mind that fast. Only when somebody comes with an apple.", "Von einundvierzig auf zwanzig an einem Tag. Ein Pferd ändert seine Meinung nicht so schnell. Nur wenn jemand mit einem Apfel kommt.")
pl("Perth thirty degrees and sunny, but with strong wind.", "Perth dreißig Grad und sonnig, aber mit starkem Wind.")

# ---------------- Australia: Albanese and Cuba ----------------
en("Australia: Albanese and Cuba.")
spl("Australia.", "Australien.")
pl("Yesterday we said: American jets attacked Cuba. Today: Australia answers.", "Gestern haben wir gesagt: Amerikanische Jets haben Kuba angegriffen. Heute: Australien antwortet.")
pl("Prime Minister Albanese writes on X: Australia does not support a military escalation in Cuba.", "Premierminister Albanese schreibt auf X: Australien unterstützt keine militärische Eskalation in Kuba.")
pl("And: we do not want to see another war.", "Und: Wir wollen nicht noch einen Krieg sehen.")
pl("On top of that he says, in essence: regime change from outside very rarely works.", "Außerdem sagt er sinngemäß: Ein Regimewechsel von außen funktioniert sehr selten.")
pl("For Cuba the advice is now: do not travel. Nine Australians in Cuba are safe.", "Für Kuba gilt jetzt: nicht reisen. Neun Australier in Kuba sind in Sicherheit.")
pl("Once more: Albanese does not support the escalation in Cuba.", "Nochmal: Albanese unterstützt die Eskalation in Kuba nicht.")

# ---------------- Australia: hackers ----------------
en("And the hackers.")
pl("And on top of that, the hackers. Labor MP Patrick Gorman says: customers will vote with their feet.", "Und dazu die Hacker. Der Labor-Abgeordnete Patrick Gorman sagt: Die Kunden werden mit den Füßen abstimmen.")
pl("Voting with the feet? A horse has four legs. So a horse has four votes. At least.", "Mit den Füßen abstimmen? Ein Pferd hat vier Beine. Also hat ein Pferd vier Stimmen. Mindestens.")
pl("At Woolworths it is about the data of fourteen million customers. At Australia Post, about five million.", "Bei Woolworths geht es um die Daten von vierzehn Millionen Kunden. Bei Australia Post um etwa fünf Millionen.")

# ---------------- sport ----------------
en("Sport: a hot day at the MCG.")
spl("Sport.", "Sport.")
pl("New Zealand made three hundred and seventy-four. That is one hundred and forty-six more than Australia.", "Neuseeland hat dreihundertvierundsiebzig Runs gemacht. Das sind hundertsechsundvierzig mehr als Australien.")
pl("Travis Head made forty-four, on his thirty-third birthday. Then he was out.", "Travis Head hat vierundvierzig Runs gemacht, an seinem dreiunddreißigsten Geburtstag. Dann war er out.")
pl("Out on your birthday. Damn! A horse at least gets a carrot on its birthday.", "Out am Geburtstag. Mist! Ein Pferd bekommt zum Geburtstag wenigstens eine Karotte.")
pl("Now Australia has two hundred and thirty-three runs, four wickets are gone. That is eighty-seven more.", "Jetzt hat Australien zweihundertdreiunddreißig Runs, vier Wickets sind weg. Das sind siebenundachtzig mehr.")
pl("Steve Smith is still not out: sixty-four runs. It was hot: about forty degrees.", "Steve Smith ist immer noch nicht out: vierundsechzig Runs. Es war heiß: etwa vierzig Grad.")
pl("Smith says: a bit of a grind. So: hard work.", "Smith sagt: ein bisschen mühsam. Also: harte Arbeit.")
pl("Today is the fifth and last day, from ten o'clock.", "Heute ist der fünfte und letzte Tag, ab zehn Uhr.")
pl("What can we expect? Everything is still possible.", "Was können wir erwarten? Alles ist noch möglich.")

# ---------------- opinion ----------------
en("Opinion: Michael de Percy, The Spectator Australia.")
spl("Now: an opinion.", "Jetzt: eine Meinung.")
pl("This is the opinion of Michael de Percy in The Spectator Australia. The title: No new wars, says Albanese.", "Das ist die Meinung von Michael de Percy in The Spectator Australia. Der Titel: Keine neuen Kriege, sagt Albanese.")
pl("He writes about how close Cuba is: it is only about one hundred and forty-five kilometres from Key West, in Florida.", "Er schreibt darüber, wie nah Kuba ist: Es liegt nur etwa hundertfünfundvierzig Kilometer von Key West entfernt, in Florida.")
pl("And for the future he warns, in essence: Albanese might even encourage our enemies to start the wars first.", "Und für die Zukunft warnt er, sinngemäß: Albanese ermutigt vielleicht sogar unsere Feinde, die Kriege zuerst anzufangen.")
pl("A horse does not want any new wars either. The old wars were bad enough, especially for the cavalry.", "Ein Pferd will auch keine neuen Kriege. Die alten Kriege waren schon schlimm genug, besonders für die Kavallerie.")

# ---------------- Cuba ----------------
en("The world: Cuba at the UN.")
spl("The world. First, Cuba.", "Die Welt. Zuerst Kuba.")
pl("On Tuesday the UN Security Council met, in New York, at ten in the morning, New York time.", "Am Dienstag hat sich der UN-Sicherheitsrat getroffen, in New York, um zehn Uhr morgens, New Yorker Zeit.")
pl("UN chief Guterres says: I condemn these strikes as a violation of international law.", "UN-Chef Guterres sagt: Ich verurteile diese Angriffe als Verstoß gegen das Völkerrecht.")
pl("But the American ambassador, Mike Waltz, says, in essence: Trump protected the American homeland from a growing military threat.", "Aber der amerikanische Botschafter, Mike Waltz, sagt sinngemäß: Trump hat die amerikanische Heimat vor einer wachsenden militärischen Gefahr geschützt.")
pl("Trump says: every bomb hit its target. We flew right over the island. And: this is phase one, not the end.", "Trump sagt: Jede Bombe hat ihr Ziel getroffen. Wir sind direkt über die Insel geflogen. Und: Das ist Phase eins, nicht das Ende.")
pl("And Cuba? Cuba is very angry about it. Cuba says: we have no weapons programme. And the American diplomats must leave.", "Und Kuba? Kuba ist darüber sehr böse. Kuba sagt: Wir haben kein Waffenprogramm. Und die amerikanischen Diplomaten müssen gehen.")
pl("Putin speaks on the phone with Cuba's president and promises strong solidarity.", "Putin telefoniert mit dem Präsidenten von Kuba und verspricht starke Solidarität.")
pl("Iran is angry too: illegal and unjustified, says Foreign Minister Araghchi.", "Auch der Iran ist böse: illegal und ungerechtfertigt, sagt Außenminister Araghchi.")
pl("On top of that: Trump invited fourteen leaders from the region to an evening dinner at Mar-a-Lago. Seven did not come.", "Außerdem: Trump hat vierzehn Staatschefs aus der Region zu einem Essen am Abend nach Mar-a-Lago eingeladen. Sieben sind nicht gekommen.")
pl("Seven guests do not come to dinner. A horse does not understand that. You do not say no to a meal. Whatever stuff is on the table.", "Sieben Gäste kommen nicht zum Essen. Das versteht ein Pferd nicht. Zu einem Essen sagt man nicht nein. Egal, welches Zeug auf dem Tisch steht.")
pl("Once more: the UN chief condemns the strikes. Trump says: phase one.", "Nochmal: Der UN-Chef verurteilt die Angriffe. Trump sagt: Phase eins.")

# ---------------- Iran ----------------
en("Iran: one yard from a deal, says Trump.")
spl("Now Iran.", "Jetzt der Iran.")
pl("Trump writes: Iran desperately wants a deal.", "Trump schreibt: Der Iran will unbedingt einen Deal.")
pl("He writes: we are on the one-yard line with Iran. From American football: very close to the goal.", "Er schreibt: Wir stehen mit dem Iran an der Ein-Yard-Linie. Aus dem American Football: ganz nah am Ziel.")
pl("But the problem is the quarrel between Democrats and Republicans, he says. Only a little unity, and the war would end immediately.", "Aber das Problem ist der Streit zwischen Demokraten und Republikanern, sagt er. Nur ein bisschen Einigkeit, und der Krieg wäre sofort zu Ende.")
pl("One yard is short. A horse needs only half a step for it. But a horse must also want to.", "Ein Yard ist kurz. Ein Pferd braucht dafür nur einen halben Schritt. Aber ein Pferd muss auch wollen.")
pl("What does Iran say about it? No direct talks until the sanctions and the blockade end.", "Was sagt der Iran darüber? Keine direkten Gespräche, bis die Sanktionen und die Blockade zu Ende sind.")
pl("And at sea? On Monday unknown projectiles hit two tankers, off Oman. One sailor is injured.", "Und auf dem Meer? Am Montag haben unbekannte Geschosse zwei Tanker getroffen, vor dem Oman. Ein Seemann ist verletzt.")
pl("The Revolutionary Guard says again: three tankers ran onto mines. That is not confirmed.", "Die Revolutionsgarde sagt wieder: Drei Tanker sind auf Minen gelaufen. Bestätigt ist das nicht.")
pl("And the future? Trump decides in the new year. A barrel of Brent costs about ninety dollars.", "Und die Zukunft? Trump entscheidet im neuen Jahr. Ein Barrel Brent kostet etwa neunzig Dollar.")

# ---------------- Ukraine ----------------
en("Ukraine: 1,400 prisoners go home.")
spl("Now Ukraine.", "Jetzt die Ukraine.")
pl("Yesterday we said: about seven hundred prisoners are to come home. Today: it is seven hundred for seven hundred. Today and tomorrow, in Belarus.", "Gestern haben wir gesagt: Etwa siebenhundert Gefangene sollen nach Hause kommen. Heute: Es sind siebenhundert gegen siebenhundert. Heute und morgen, in Belarus.")
pl("Seven hundred for seven hundred: that is fair. A horse swaps differently: it gives nothing and takes the sugar.", "Siebenhundert gegen siebenhundert: Das ist fair. Ein Pferd tauscht anders: Es gibt nichts und nimmt den Zucker.")
pl("The Ukrainian politician David Arakhamia says: another seven hundred heroes can celebrate the New Year at home.", "Der ukrainische Politiker David Arachamija sagt: Noch siebenhundert Helden können das neue Jahr zu Hause feiern.")
pl("But Russia keeps attacking. In Zaporizhzhia three people died, the police say. Eight are injured.", "Aber Russland greift weiter an. In Saporischschja sind drei Menschen gestorben, sagt die Polizei. Acht sind verletzt.")
pl("On top of that, Zelensky warns again: Russia has prepared about seventy missiles.", "Außerdem warnt Selenskyj wieder: Russland hat etwa siebzig Raketen vorbereitet.")
pl("The next ceasefire: from tomorrow morning at one minute past eight, our time in Canberra.", "Der nächste Waffenstillstand: ab morgen früh um acht Uhr eins, bei uns in Canberra.")
pl("Trump expects: both sides keep their promises.", "Trump erwartet: Beide Seiten halten ihre Versprechen.")
pl("Once more: seven hundred for seven hundred, today and tomorrow.", "Nochmal: siebenhundert gegen siebenhundert, heute und morgen.")

# ---------------- today in history ----------------
en("Today in history: the Soviet Union, 1922.")
spl("Today in history.", "Heute in der Geschichte.")
pl("On the thirtieth of December 1922, the Soviet Union came into being, in Moscow.", "Am dreißigsten Dezember neunzehnhundertzweiundzwanzig ist in Moskau die Sowjetunion entstanden.")
pl("Back then there were four republics: Russia, Ukraine, Belarus and Transcaucasia.", "Damals waren es vier Republiken: Russland, die Ukraine, Belarus und Transkaukasien.")
pl("Two thousand two hundred and fifteen delegates came to Moscow.", "Zweitausendzweihundertfünfzehn Delegierte sind nach Moskau gekommen.")
pl("Lenin was honorary chairman, but he was too ill. He did not come.", "Lenin war Ehrenvorsitzender, aber er war zu krank. Er ist nicht gekommen.")
pl("Stalin presented the treaty. He said, in essence: approve it at once and unanimously, as is usual with the communists.", "Stalin hat den Vertrag vorgestellt. Er hat gesagt, sinngemäß: sofort und einstimmig zustimmen, wie bei den Kommunisten üblich.")
pl("Unanimously means: all votes in favour. With horses it is just the same: when the oats come, everybody agrees at once.", "Einstimmig heißt: alle Stimmen dafür. Bei Pferden ist es genauso: Wenn der Hafer kommt, sind sofort alle einverstanden.")
pl("Later there were fifteen republics. After sixty-nine years, in 1991, the Soviet Union was over.", "Später waren es fünfzehn Republiken. Nach neunundsechzig Jahren, neunzehnhunderteinundneunzig, war die Sowjetunion zu Ende.")

# ---------------- good news ----------------
en("Good news: a graduate at 99.")
spl("And now, a good piece of news.", "Und jetzt eine gute Nachricht.")
pl("Ed Cerni is ninety-nine years old. In Orlando, in Florida, he has finished his university degree.", "Ed Cerni ist neunundneunzig Jahre alt. In Orlando, in Florida, hat er seinen Uni-Abschluss gemacht.")
pl("Now he is the oldest graduate in the history of his university, UCF.", "Jetzt ist er der älteste Absolvent in der Geschichte von seiner Uni, der UCF.")
pl("Back then his life was hard. His father died when he was thirteen. After the eighth class he left school.", "Damals war sein Leben hart. Sein Vater ist gestorben, als er dreizehn war. Nach der achten Klasse ist er von der Schule gegangen.")
pl("The letter from the university came on his ninety-ninth birthday.", "Der Brief von der Uni ist an seinem neunundneunzigsten Geburtstag gekommen.")
pl("In 2024 he broke his hip. He says, and you may laugh: one in five people over fifty with a broken hip dies within a year. I think I'm doing OK.", "Zweitausendvierundzwanzig hat er sich die Hüfte gebrochen. Er sagt, und man darf lachen: Einer von fünf Menschen über fünfzig mit gebrochener Hüfte stirbt innerhalb von einem Jahr. Ich glaube, mir geht es ganz gut.")
pl("His message: it is never too late to learn.", "Seine Botschaft: Es ist nie zu spät zum Lernen.")
pl("People often say: in old age you learn nothing new. Wrong. An old horse learns at once where the food is now.", "Man sagt oft: Im Alter lernt man nichts Neues. Falsch. Ein altes Pferd lernt sofort, wo jetzt das Futter steht.")

# ---------------- grammar of the day: the past with sein ----------------
spl("The grammar of the day.", "Die Grammatik des Tages.")
en("Pattern of the day: verbs of movement make the past with sein: ist gekommen, ist gegangen.")
pl("Two thousand two hundred and fifteen delegates came to Moscow.", "Zweitausendzweihundertfünfzehn Delegierte sind nach Moskau gekommen.")
pl("Seven leaders did not come to dinner.", "Sieben Staatschefs sind nicht zum Essen gekommen.")
pl("We flew right over the island, says Trump.", "Wir sind direkt über die Insel geflogen, sagt Trump.")
pl("Three tankers ran onto mines, says the Revolutionary Guard.", "Drei Tanker sind auf Minen gelaufen, sagt die Revolutionsgarde.")
pl("After the eighth class he left school.", "Nach der achten Klasse ist er von der Schule gegangen.")
pl("The letter came on his ninety-ninth birthday.", "Der Brief ist an seinem neunundneunzigsten Geburtstag gekommen.")

# ---------------- Hörtest (exam ear) ----------------
spl("The exam ear.", "Der Hörtest.")
en("Exam ear. German only, one time. Listen for the price.")
pl("Listen carefully. Afterwards comes a question. Let's go!", "Hören Sie gut zu. Nachher kommt eine Frage. Los geht's!")
p1("Und jetzt ein Tipp für Silvester!")
p1("Im Restaurant Sonne gibt es morgen eine große Party, mit Musik und Essen.")
p1("Die Party beginnt um halb acht. Um Mitternacht gibt es ein Feuerwerk auf der Terrasse.")
p1("Eine Karte kostet fünfundvierzig Euro, mit Essen. Kinder unter zwölf Jahren zahlen nur fünfzehn Euro.")
p1("Rufen Sie uns an oder kommen Sie einfach vorbei. Wir freuen uns auf Sie!")
pl("Question: how much does a child pay?", "Frage: Wie viel zahlt ein Kind?")
pl("Answer: fifteen euros. Forty-five euros is for the adults. Did you hear it?", "Antwort: fünfzehn Euro. Fünfundvierzig Euro zahlen die Erwachsenen. Haben Sie es gehört?")

# ---------------- recap ----------------
spl("In short.", "Kurz gesagt.")
pl("Tomorrow is New Year's Eve, and the weather changes: rain.", "Morgen ist Silvester, und das Wetter ändert sich: Regen.")
pl("Albanese does not support the escalation in Cuba. The nine Australians in Cuba are safe.", "Albanese unterstützt die Eskalation in Kuba nicht. Die neun Australier in Kuba sind in Sicherheit.")
pl("Woolworths: fourteen million customers.", "Woolworths: vierzehn Millionen Kunden.")
pl("The UN chief condemns the strikes on Cuba. Cuba is angry, and Putin promises strong solidarity.", "Der UN-Chef verurteilt die Angriffe auf Kuba. Kuba ist böse, und Putin verspricht starke Solidarität.")
pl("Trump says: we are on the one-yard line with Iran. One sailor is injured.", "Trump sagt: Wir stehen mit dem Iran an der Ein-Yard-Linie. Ein Seemann ist verletzt.")
pl("Seven hundred for seven hundred: the prisoners come home, today and tomorrow.", "Siebenhundert gegen siebenhundert: Die Gefangenen kommen nach Hause, heute und morgen.")

# ---------------- words of the day ----------------
spl("The words of the day. Let's go!", "Die Wörter des Tages. Los geht's!")
pl("damn! (mild)", "Mist!")
pl("Out on your birthday. Damn!", "Out am Geburtstag. Mist!")
pl("back then, at that time", "damals")
pl("Back then his life was hard.", "Damals war sein Leben hart.")
pl("on top, with it", "dazu")
pl("And on top of that, the hackers.", "Und dazu die Hacker.")
pl("the stuff", "das Zeug")
pl("Take all that stuff with you.", "Nehmen Sie das ganze Zeug mit.")
pl("the voice; the vote", "die Stimme")
pl("A horse has four legs. So it has four votes.", "Ein Pferd hat vier Beine. Also hat es vier Stimmen.")
pl("to laugh", "lachen")
pl("He says, and you may laugh: I think I'm doing OK.", "Er sagt, und man darf lachen: Ich glaube, mir geht es ganz gut.")
pl("the class", "die Klasse")
pl("After the eighth class he left school.", "Nach der achten Klasse ist er von der Schule gegangen.")
pl("the future", "die Zukunft")
pl("And the future? Trump decides in the new year.", "Und die Zukunft? Trump entscheidet im neuen Jahr.")
pl("the safety, the security", "die Sicherheit")
pl("Nine Australians in Cuba are safe.", "Neun Australier in Kuba sind in Sicherheit.")

# ---------------- close ----------------
pl("That was the news, straight from the horse's mouth. Goodbye, listeners. See you tomorrow.", "Das waren die Nachrichten, direkt vom Pferd. Auf Wiederhören, liebe Hörer. Bis morgen.")
p1pl("Now everything again, in German only.", "Jetzt alles noch einmal, nur auf Deutsch.")

JOB = "jobs/0133-news-2026-12-30.json"
job = {
 "type": "news", "lang": "de", "voice_de": "de_DE-thorsten-medium", "speed_de": 1.0,
 "date": "2026-12-30", "music": "v5",
 "title": "Ex Ōre Equī · Deutsch · Mittwoch (Wed 30 Dec 2026)",
 "summary": ("Canberra: 20–31°, partly cloudy, slight chance of a shower, thunderstorm possible, 20% chance of rain (0 mm), UV 13 (extreme), NW 20–30 km/h; Thu 31 Dec (New Year's Eve) 13–23°, high chance of showers, most likely afternoon and evening, 80%, 1–10 mm (BOM Canberra City, issued 3:46 am Wed 30 Dec). "
             "Sydney max 34, possible shower or storm (BOM Mascot, 4:17 am Wed); severe heatwave warning for Sydney and much of NSW through Wed, western Sydney hotter (Sydney Times 29 Dec); Melbourne 41 on Tue, Wed 16–20, showers (BOM South Wharf, 6:37 pm Tue); Adelaide 14–21, showers (BOM North Adelaide, 6:07 pm Tue); Hobart 15–19, a shower or two (BOM North Hobart, 9:45 pm Tue); Perth 15–30, sunny, E–SE winds 25–40 km/h (BOM Mount Hawthorn, 2:18 am Wed); Darwin 26–35, possible storm (BOM Darwin Harbour, 3:48 am Wed). Brisbane left out (no fresh issue). "
             "Australia and Cuba: Albanese on X (28 Dec): 'Australia does not support military escalation in Cuba', 'We do not want to see another war'; 'Regime change very rarely comes about successfully from outside intervention'; Australia was not given advance warning; acting Defence Minister Pat Conroy: 'We do not support military escalation', the US an 'indispensable ally'; DFAT moved Cuba to 'Do not travel'; a group of 9 Australians in Cuba reported safe (ABC live 29 Dec). "
             "Cyber: Labor MP Patrick Gorman (28 Dec, published 29 Dec): 'customers are going to vote with their feet and start giving some pretty firm feedback to businesses'; McBain: Taylor's conduct 'a little bit reckless', the Coalition 'spreading fear and panic'; Taylor demanded a list of the Commonwealth services affected (The Nightly). Woolworths: 14 million customers' data; Australia Post about 5 million customers (IBTimes AU); Woolworths online back 'in the new year' in stages; ASIC online registers back 9 am 4 Jan (breachhelp.au). "
             "Sport: 3rd Test, MCG, day 4 (29 Dec): NZ 374 all out, lead 146 (Australia 228); Blundell 112, c Carey b Green; Australia 4-233, lead 87; Head 44 (b Jamieson) on his 33rd birthday; Steve Smith 64*, Inglis 30*; about 40°C; Smith: 'Oh, a bit of a grind'; day 5 from 10 am AEDT 30 Dec, all three results possible; NZ lead the 4-Test series 1-0 (ABC, cricket.com.au, Devdiscourse 29 Dec). "
             "Opinion: Michael de Percy, 'No new wars, says Albanese' (The Spectator Australia, Flat White, 29 Dec): Cuba 'sits roughly 145km from Key West'; 'Even modest drones or missiles in that range can threaten shipping, infrastructure, or a US base on the island itself'; 'Labor turns on our major ally'; 'the UN has become a vehicle for taunting liberal democracies'; last line: 'he just might embolden our enemies to start them first.' "
             "Cuba: UN Security Council emergency session Tue 29 Dec 10 am ET, requested by Cuba, backed by Russia and China; Guterres: 'I condemn these strikes as a violation of international law'; US Ambassador Mike Waltz: Trump 'acted to protect the American homeland from a growing offensive military threat', timed to 'deliberately avoid any civilian casualties, or even Cuban military casualties'; Trump: 32 precision bombs, 'Every bomb hit its target... we flew right over the island' (Fox interview); 'phase 1', 'not the end'; Cuba ordered US diplomats out, denies having any weapons program (AP); Putin in a call with Díaz-Canel expressed 'strong solidarity' (Kremlin via CBS); Iran FM Araghchi: 'illegal and unjustified'; 'Shield of the Americas' dinner at Mar-a-Lago Tue evening: 7 of 14 invited regional leaders skipped it (Latin Times) (CBS, PBS, The Hill, AP via WSLS, Tribune India, 29 Dec). "
             "Iran: Trump on Truth Social 29 Dec: Iran is 'desperate to make a deal'; 'We are on the one yard line with Iran'; with 'even a minor sign of Unity' the war 'would end, IMMEDIATELY!' (blaming Democrat–GOP disunity) (Times of Israel); Baghaei: no direct talks until sanctions are lifted and the naval blockade ends (West Hawaii Today/AP 29 Dec); Mon 28 Dec UKMTO: 2 outbound tankers hit by unknown projectiles, 9 nm east of Kumzar and 7 nm north of Khasab (Oman), 1 crew member injured on the first (Reuters via Arab News); Qatar's Nakilat: LNG carrier Bu Samra hit by 'unidentified objects', no injuries (Arab Times); CENTCOM: US aircraft destroyed an Iranian sea drone 'suspected of attempting to lay mines'; IRGC claims 3 tankers hit mines (Iran International, unverified); Trump to decide next steps in the new year (Reuters 28 Dec); Brent $90.07 at 11:38 GMT Tue (Reuters via Business Recorder). "
             "Ukraine: 700 for 700 POW swap on 30 and 31 Dec in Belarus; Trump on Truth Social: 'This will complete the LARGEST Prisoner Exchange of this terrible War', 'Now, let's END THE WAR!' (Daily Caller); Arakhamia: 'Another 700 heroes will be able to celebrate the New Year at home'; night to 29 Dec 169 drones, 130 downed (Air Force via Kyiv Post); Zaporizhzhia: police 3 killed, 8 wounded (Al Jazeera); Zelensky 29 Dec: Russia 'preparing another massive strike', 'prepared around 70 missiles' (AP); truce 11:01 pm Kyiv 30 Dec (8:01 am Canberra 31 Dec) to 1 Jan; Trump expects both sides to 'fully honor their agreed commitments'. "
             "Today in history: USSR founded 30 Dec 1922 at the First All-Union Congress of Soviets in Moscow; 4 republics (RSFSR, Ukrainian SSR, Belarusian SSR, Transcaucasian SFSR); 2,215 delegates; Lenin honorary chairman, too ill to attend; Stalin presented the Declaration and Treaty, asked delegates to approve it 'immediately and unanimously as it is usually done by the communists' (Pravda 31 Dec 1922); Izvestiia 1 Jan 1923: 'a New Year's Gift to the World Proletariat'; later 15 republics; dissolved Dec 1991 after 69 years (Wikipedia, History.com, Library of Congress blog). "
             "Good news: Ed Cerni, 99, WWII Navy veteran, oldest graduate in UCF's history (Orlando); father died when he was 13, left school after eighth grade; joined the Navy March 1945 as an aviation electrician's mate; associate's degree in engineering at 54; acceptance letter on his 99th birthday, needed two courses; broke his hip in 2024: 'Did you know one in five people over the age of 50 who break their hip dies within a year? I think I'm doing OK.'; about 8,000 people in the arena; 'It's never too late to learn.' (Good News Network 28 Dec). "
             "Grammar of the day: the past with sein. Exam ear: a radio tip for a New Year's Eve party (children 15 euros, adults 45). Every line in English, then German; then all the German again."),
 "lines": L,
}

# target words: the cards he first answered on the 4 am days 29–30 Dec (22 cards, scene 69 + dazu; his last answer 29 Dec 06:34); 'still' skipped (no natural place).
TARGETS = {
 "verletzen": r"\bverletz\w*", "erwarten": r"\b[Ee]rwart\w*", "außerdem": r"\b[Aa]ußerdem\b", "nochmal": r"\b[Nn]ochmal\b",
 "böse": r"\bböse\b", "Mist!": r"\bMist\b", "damals": r"\b[Dd]amals\b", "besonders": r"\b[Bb]esonders\b",
 "ändern": r"\b[äÄ]nder\w*", "hart": r"\bhart\w*", "dazu": r"\b[Dd]azu\b", "das Zeug": r"\bZeug\b",
 "die Sicherheit": r"\bSicherheit\b", "die Stimme": r"\bStimme\w*", "lachen": r"\blachen\b", "stark": r"\bstark\w*",
 "die Klasse": r"\bKlasse\b", "die Zukunft": r"\bZukunft\b", "die Million": r"\bMillion\w*", "heiß": r"\bheiß\b",
 "darüber": r"\b[Dd]arüber\b", }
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
