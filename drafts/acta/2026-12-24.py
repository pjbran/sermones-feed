# Ex Ōre Equī · Deutsch · Donnerstag 24 Dezember 2026 (Heiligabend). Free voices (Jenny + Thorsten). English → German on every line, then all the German again.
# Level: from 11 Dec = A2 (wenn, relative clauses, werden future). Grammar of the day (Thursday): war / hatte.
# Sources (read 24 Dec 2026, early morning, Canberra): see the job summary.
import json, re
L = []
def en(t): L.append(['en', t])
def p1(t): L.append(['p1', t])
def pl(e, t): L.append(['pl', e, t])
def spl(e, t): L.append(['spl', e, t])
def p1pl(e, t): L.append(['p1pl', e, t])

# ---------------- opening ----------------
spl("Hello, listeners. This is the news, straight from the horse's mouth.", "Hallo, liebe Hörer. Hier sind die Nachrichten, direkt vom Pferd.")
pl("Today is Thursday, the twenty-fourth of December, 2026. Today is Christmas Eve.", "Heute ist Donnerstag, der vierundzwanzigste Dezember zweitausendsechsundzwanzig. Heute ist Heiligabend.")
pl("First the weather. Then Australia: the hackers, an opinion and cricket.", "Zuerst das Wetter. Dann Australien: die Hacker, eine Meinung und Kricket.")
pl("Then the world, a famous Christmas song, and presents from the sky.", "Dann die Welt, ein berühmtes Weihnachtslied und Geschenke vom Himmel.")

# ---------------- weather ----------------
en("Weather. Canberra: 11 to 19, showers. Christmas Day 10 to 23.")
spl("The weather.", "Das Wetter.")
pl("Yesterday we said: on Thursday it is cool. And that is right: today in Canberra it is cloudy, with showers.", "Gestern haben wir gesagt: Am Donnerstag ist es kühl. Und das stimmt: Heute ist es in Canberra bewölkt, mit Schauern.")
pl("In the morning eleven degrees, in the afternoon nineteen degrees. Rain: ninety per cent. The wind comes from the south.", "Am Morgen elf Grad, am Nachmittag neunzehn Grad. Regen: neunzig Prozent. Der Wind kommt aus dem Süden.")
pl("Tomorrow is Christmas Day. In Canberra ten to twenty-three degrees, partly cloudy. Rain: sixty per cent, mostly late in the afternoon and in the evening.", "Morgen ist der erste Weihnachtstag. In Canberra zehn bis dreiundzwanzig Grad, teilweise bewölkt. Regen: sechzig Prozent, vor allem am späten Nachmittag und am Abend.")
pl("In Sydney twenty-three degrees and showers, maybe a thunderstorm. In Melbourne twenty degrees, wind and a shower or two.", "In Sydney dreiundzwanzig Grad und Schauer, vielleicht ein Gewitter. In Melbourne zwanzig Grad, Wind und ein oder zwei Schauer.")
pl("In Adelaide twenty-three degrees and clouds. In Hobart twenty-one degrees and a little sun. In Darwin thirty-three degrees and showers.", "In Adelaide dreiundzwanzig Grad und Wolken. In Hobart einundzwanzig Grad und etwas Sonne. In Darwin dreiunddreißig Grad und Schauer.")
pl("Rain on Christmas Eve. Oh well. The grass is happy. And the horse? It has stayed in the paddock. Wet grass is still grass.", "Regen an Heiligabend. Na ja. Das Gras freut sich. Und das Pferd? Es ist auf der Weide geblieben. Nasses Gras ist auch Gras.")

# ---------------- Australia: hackers ----------------
en("Australia. Over Christmas, government websites go offline, because of the hackers.")
spl("Australia.", "Australien.")
pl("Yesterday we said: many cyber attacks; the national cabinet gives tips, but no new money.", "Gestern haben wir gesagt: Viele Cyberangriffe; das Nationale Kabinett gibt Tipps, aber kein neues Geld.")
pl("Today: over Christmas, many government agencies are taking some online services offline. The reason: the danger from hackers.", "Heute: Über Weihnachten nehmen viele Behörden einige Online-Dienste vom Netz. Der Grund: die Gefahr durch Hacker.")
pl("The regulator ASIC took its registers offline on Wednesday at five in the afternoon. They only come back on the fourth of January, at nine.", "Die Finanzaufsicht ASIC hat ihre Register am Mittwoch um fünf Uhr nachmittags vom Netz genommen. Sie kommen erst am vierten Januar um neun Uhr zurück.")
pl("BPAY and the ASIC website stayed online.", "BPAY und die Webseite von ASIC sind online geblieben.")
pl("The tax office ATO is also taking some services offline, from today to the fourth of January. But tax returns and payments online should keep working.", "Auch das Finanzamt ATO nimmt einige Dienste vom Netz, von heute bis zum vierten Januar. Aber Steuererklärungen und Zahlungen sollen online weiter funktionieren.")
pl("The ASD numbers show it: from the first of July to the twenty-first of December, one thousand and eighty-nine reports. Last year, same period: six hundred and thirty-nine.", "Die Zahlen vom ASD zeigen es: Vom ersten Juli bis zum einundzwanzigsten Dezember tausendneunundachtzig Meldungen. Letztes Jahr in der gleichen Zeit: sechshundertneununddreißig.")
pl("Minister Tony Burke has a worry: a second wave in the summer. The hackers will use the stolen data for scams, he says.", "Minister Tony Burke hat eine Sorge: eine zweite Welle im Sommer. Die Hacker werden die gestohlenen Daten für Betrug benutzen, sagt er.")
pl("And Woolworths? Hackers had access to the data of fourteen million customers. UBS estimates, says The Australian: about one billion dollars less in sales.", "Und Woolworths? Hacker hatten Zugriff auf die Daten von vierzehn Millionen Kunden. UBS schätzt, sagt The Australian: etwa eine Milliarde Dollar weniger Umsatz.")
pl("What can I get you?, asks the shop. Online: nothing, sorry. A stable is simpler: no website, and nobody steals data. Only apples. And everybody always knew who.", "Was darf es sein?, fragt der Laden. Online: leider nichts. Ein Stall ist einfacher: keine Webseite, und niemand stiehlt Daten. Nur Äpfel. Und jeder wusste immer, wer.")

# ---------------- opinion ----------------
en("Opinion: Damien Costas, The Spectator Australia.")
spl("Now: an opinion.", "Jetzt: eine Meinung.")
pl("This is the opinion of Damien Costas in The Spectator Australia. The title: you can't meme your way to a better Australia.", "Das ist die Meinung von Damien Costas in The Spectator Australia. Der Titel: Mit Memes kommt man nicht zu einem besseren Australien.")
pl("It starts with a video by Matt Canavan. Its words: life after Net Zero.", "Es beginnt mit einem Video von Matt Canavan. Die Worte dazu: Leben nach Net Zero.")
pl("The video shows old Australian films and TV: a culture that was more relaxed.", "Das Video zeigt alte australische Filme und Fernsehen: eine Kultur, die lockerer war.")
pl("Costas says: yes, something has been lost. But nostalgia alone is not enough.", "Costas sagt: Ja, etwas ist verloren gegangen. Aber Nostalgie allein reicht nicht.")
pl("The conservatives must name the principles: free speech, a fair go, reward for effort.", "Die Konservativen müssen die Prinzipien nennen: Meinungsfreiheit, faire Chancen, Lohn für Leistung.")
pl("He writes: nostalgia cannot save a nation. Principles, however, can.", "Er schreibt: Nostalgie kann eine Nation nicht retten. Prinzipien aber schon.")
pl("Nostalgia is like an old saddle. Oh well, nice to look at. But you cannot ride with it. For that you need a horse, and it wants oats, not memes.", "Nostalgie ist wie ein alter Sattel. Na ja, schön zum Anschauen. Aber reiten kann man damit nicht. Dafür braucht man ein Pferd, und das will Hafer, keine Memes.")

# ---------------- Australia: cricket ----------------
en("Cricket: Starc is out of the Boxing Day Test.")
spl("Sport.", "Sport.")
pl("Yesterday we said: Mitchell Starc had to go for scans. Today: he is out of the Boxing Day Test in Melbourne.", "Gestern haben wir gesagt: Mitchell Starc musste zur Untersuchung. Heute: Er fällt für den Boxing-Day-Test in Melbourne aus.")
pl("The reason: an injury to his right hamstring. So his run ends: thirty-four Tests in a row.", "Der Grund: eine Verletzung am rechten Oberschenkel. So endet seine Serie: vierunddreißig Tests hintereinander.")
pl("Thirty-four in a row? A horse manages that too: thirty-four breakfasts in a row. And it never had to go for scans.", "Vierunddreißig hintereinander? Das schafft ein Pferd auch: vierunddreißig Frühstücke hintereinander. Und es musste nie zur Untersuchung.")

# ---------------- Iran ----------------
en("Iran: Trump meets Eisenkot. Nothing immediate against Iran. Oil falls.")
spl("The world. First, Iran.", "Die Welt. Zuerst der Iran.")
pl("Yesterday we said: Trump meets the Israeli prime minister Eisenkot in Florida. The meeting was on Tuesday.", "Gestern haben wir gesagt: Trump trifft den israelischen Premierminister Eisenkot in Florida. Das Treffen war am Dienstag.")
pl("The meeting at Mar-a-Lago was about two hours long.", "Das Treffen in Mar-a-Lago war etwa zwei Stunden lang.")
pl("Trump says: we are not looking for anything immediate. Iran is doing very poorly.", "Trump sagt: Wir wollen nichts sofort. Dem Iran geht es sehr schlecht.")
pl("And: Iran had better behave. If Tehran does not virtually surrender, he will decide in January.", "Und: Der Iran soll sich besser benehmen. Wenn Teheran nicht praktisch kapituliert, will er im Januar entscheiden.")
pl("Eisenkot's present for Trump: an olive tree, made from the metal of Hamas rockets.", "Das Geschenk von Eisenkot für Trump: ein Olivenbaum aus dem Metall von Hamas-Raketen.")
pl("An olive tree made of metal. Oh well. A horse would rather have a real tree. Or at least a real apple.", "Ein Olivenbaum aus Metall. Na ja. Ein Pferd hätte lieber einen echten Baum. Oder wenigstens einen echten Apfel.")
pl("And at sea? Iran's Revolutionary Guard says: on Wednesday three tankers ran onto mines and exploded. That is not confirmed.", "Und auf dem Meer? Die iranische Revolutionsgarde sagt: Am Mittwoch sind drei Tanker auf Minen gelaufen und explodiert. Bestätigt ist das nicht.")
pl("And the oil? On Wednesday at midday in New York a barrel of Brent cost ninety-one dollars seventeen. That is almost three per cent less.", "Und das Öl? Am Mittwochmittag in New York hat ein Barrel Brent einundneunzig Dollar siebzehn gekostet. Das sind fast drei Prozent weniger.")
pl("An analyst says, roughly: because of Trump the worry about oil is now smaller.", "Ein Analyst sagt sinngemäß: Wegen Trump ist die Sorge um das Öl jetzt kleiner.")

# ---------------- USA: Eastwood ----------------
en("USA: Clint Eastwood is dead, at 96.")
spl("Now the USA.", "Jetzt die USA.")
pl("A big star has passed away: Clint Eastwood is dead. He was ninety-six years old.", "Ein großer Star ist von uns gegangen: Clint Eastwood ist tot. Er war sechsundneunzig Jahre alt.")
pl("He died at his ranch in Carmel, in California. A natural death, reports CBS.", "Er ist auf seiner Ranch in Carmel gestorben, in Kalifornien. Ein natürlicher Tod, meldet CBS.")
pl("He was a big film star, and he won Oscars.", "Er war ein großer Filmstar, und er hat Oscars gewonnen.")
pl("Many horses carried him through his westerns. A horse never forgets a good rider.", "Viele Pferde haben ihn durch seine Western getragen. Ein Pferd vergisst einen guten Reiter nie.")

# ---------------- Ukraine ----------------
en("Ukraine: a big Russian attack before the truce. The truce begins this morning.")
spl("Now Ukraine.", "Jetzt die Ukraine.")
pl("Yesterday we said: the first short ceasefire begins tomorrow. Today: it begins this morning, at one minute past eight, our time in Canberra.", "Gestern haben wir gesagt: Der erste kurze Waffenstillstand beginnt morgen. Heute: Er beginnt heute Morgen um acht Uhr eins, bei uns in Canberra.")
pl("Kremlin spokesman Peskov says, roughly: Russia keeps the ceasefire, if Ukraine keeps it too. Otherwise Russia will answer, massively and at once.", "Kremlsprecher Peskow sagt sinngemäß: Russland hält den Waffenstillstand, wenn die Ukraine ihn auch hält. Sonst wird Russland antworten, massiv und sofort.")
pl("Forty-eight hours of rest. A horse knows what to do with them: hay, sleep, hay. In that order.", "Achtundvierzig Stunden Ruhe. Ein Pferd weiß, was man damit macht: Heu, Schlaf, Heu. In dieser Reihenfolge.")
pl("But before the ceasefire Russia attacked once more.", "Aber vor dem Waffenstillstand hat Russland noch einmal angegriffen.")
pl("Zelensky says: thirty-six ballistic missiles, forty other missiles and more than two hundred and forty drones.", "Selenskyj sagt: sechsunddreißig ballistische Raketen, vierzig andere Raketen und mehr als zweihundertvierzig Drohnen.")
pl("Against ballistic missiles defence is difficult, says Zelensky. His worry: there are too few interceptor missiles.", "Gegen ballistische Raketen ist die Abwehr schwer, sagt Selenskyj. Seine Sorge: Es gibt zu wenige Abfangraketen.")
pl("Seventeen people died, reports AP: seven in Kyiv, seven in Zaporizhzhia, among them a mother and her two daughters.", "Siebzehn Menschen sind gestorben, meldet AP: sieben in Kiew, sieben in Saporischschja, darunter eine Mutter und ihre zwei Töchter.")
pl("In Kyiv more than three hundred and thirty thousand people had no electricity.", "In Kiew hatten mehr als dreihundertdreißigtausend Menschen keinen Strom.")
pl("Zelensky says: Putin cannot celebrate Christmas without destruction and deaths.", "Selenskyj sagt: Putin kann Weihnachten nicht ohne Zerstörung und Tote feiern.")

# ---------------- today in history ----------------
en("Today in history: 24 December 1818, Silent Night is sung for the first time.")
spl("Today in history.", "Heute in der Geschichte.")
pl("The twenty-fourth of December 1818. Austria, the village of Oberndorf near Salzburg. Christmas Eve in the church of Saint Nicholas.", "Der vierundzwanzigste Dezember achtzehnhundertachtzehn. Österreich, das Dorf Oberndorf bei Salzburg. Heiligabend in der Kirche Sankt Nikolaus.")
pl("That evening two men sang a new song for the first time: Silent night, holy night.", "An diesem Abend haben zwei Männer zum ersten Mal ein neues Lied gesungen: Stille Nacht, heilige Nacht.")
pl("The words were by Joseph Mohr, an assistant priest. He wrote the poem back in 1816.", "Der Text war von Joseph Mohr, einem Hilfspriester. Das Gedicht hat er schon achtzehnhundertsechzehn geschrieben.")
pl("The music was by Franz Xaver Gruber. He was a teacher and organist in the next village, Arnsdorf.", "Die Musik war von Franz Xaver Gruber. Er war Lehrer und Organist im Nachbardorf Arnsdorf.")
pl("On that day Mohr asked the organist Gruber for a melody, for two voices and a guitar. Gruber managed it: in the evening the song was ready.", "An diesem Tag hat Mohr den Organisten Gruber um eine Melodie gebeten, für zwei Stimmen und eine Gitarre. Gruber hat es geschafft: Am Abend war das Lied fertig.")
pl("Mohr sang and had the guitar.", "Mohr hat gesungen und hatte die Gitarre.")
pl("Singing families from Tyrol took the song with them. The Rainer family went with it to America.", "Sängerfamilien aus Tirol haben das Lied mitgenommen. Die Familie Rainer ist damit nach Amerika gefahren.")
pl("Today the song exists in about three hundred languages. It went around the whole world. In 1818 nobody knew that yet.", "Heute gibt es das Lied in etwa dreihundert Sprachen. Es ist um die ganze Welt gegangen. Das wusste achtzehnhundertachtzehn noch niemand.")
pl("Christmas begins in a stable. For once the most important building in the world is in the middle of the story.", "Weihnachten beginnt in einem Stall. Endlich steht einmal das wichtigste Gebäude auf der Welt im Mittelpunkt.")

# ---------------- good news ----------------
en("Good news: presents from the sky for about 60 Pacific islands. Australia was there.")
spl("And now, a good piece of news.", "Und jetzt eine gute Nachricht.")
pl("In the Pacific there has been a Christmas tradition since 1952: Operation Christmas Drop.", "Im Pazifik gibt es seit neunzehnhundertzweiundfünfzig eine Weihnachtstradition: die Operation Christmas Drop.")
pl("This year was a record: three hundred parcels with food, presents and other things.", "Dieses Jahr war ein Rekord: dreihundert Pakete mit Essen, Geschenken und anderen Sachen.")
pl("The planes brought them to about sixty islands. The islands belong to Micronesia, the Marshall Islands and Palau.", "Die Flugzeuge haben sie zu etwa sechzig Inseln gebracht. Die Inseln gehören zu Mikronesien, den Marshallinseln und Palau.")
pl("The planes took off from Guam: four from the USA and two from Australia.", "Die Flugzeuge sind von Guam gestartet: vier aus den USA und zwei aus Australien.")
pl("Each parcel weighed about two hundred kilos. Inside: rice, fishing line, toys, books and clothes.", "Jedes Paket war etwa zweihundert Kilo schwer. Darin: Reis, Angelschnur, Spielzeug, Bücher und Kleidung.")
pl("More than forty thousand people got something. A crew member says: the people on the island waved to us, and we waved back.", "Mehr als vierzigtausend Menschen haben etwas bekommen. Ein Soldat aus der Besatzung sagt: Die Menschen auf der Insel haben uns zugewinkt, und wir haben zurückgewinkt.")
pl("Santa has never travelled with horses. Always reindeer. A horse has asked every year: why? Nobody knew an answer. And this year planes brought the presents. Again no horses. Oh well.", "Der Weihnachtsmann ist noch nie mit Pferden gefahren. Immer nur Rentiere. Ein Pferd hat jedes Jahr gefragt: Warum? Niemand wusste eine Antwort. Und dieses Jahr haben Flugzeuge die Geschenke gebracht. Wieder keine Pferde. Na ja.")

# ---------------- grammar of the day: war / hatte ----------------
spl("The grammar of the day.", "Die Grammatik des Tages.")
en("Pattern of the day: the simple past of sein and haben: war, waren, hatte, hatten.")
pl("The meeting at Mar-a-Lago was about two hours long.", "Das Treffen in Mar-a-Lago war etwa zwei Stunden lang.")
pl("Clint Eastwood was ninety-six years old.", "Clint Eastwood war sechsundneunzig Jahre alt.")
pl("Mohr had the guitar.", "Mohr hatte die Gitarre.")
pl("In Kyiv many people had no electricity.", "In Kiew hatten viele Menschen keinen Strom.")
pl("Each parcel was about two hundred kilos heavy.", "Jedes Paket war etwa zweihundert Kilo schwer.")
pl("Starc had a problem with his leg.", "Starc hatte ein Problem mit dem Bein.")
pl("Next comes the exam ear. See you in a moment!", "Danach kommt der Hörtest. Bis gleich!")

# ---------------- Hörtest (exam ear) ----------------
spl("The exam ear.", "Der Hörtest.")
en("Exam ear. German only, one time. An announcement in a church. Listen for the time.")
pl("Listen carefully. Afterwards comes a question. Let's go!", "Hören Sie gut zu. Nachher kommt eine Frage. Los geht's!")
p1("Liebe Gäste, herzlich willkommen in der Kirche Sankt Nikolaus.")
p1("Bitte beachten Sie: Das Weihnachtskonzert heute Abend beginnt nicht um sechs Uhr, sondern erst um halb sieben.")
p1("Der Eintritt ist frei. Nach dem Konzert gibt es Tee und Plätzchen für zwei Euro.")
p1("Zum Schluss singen wir alle zusammen Stille Nacht. Frohe Weihnachten!")
pl("Question: when does the Christmas concert begin?", "Frage: Wann beginnt das Weihnachtskonzert?")
pl("Answer: at half past six, not at six. Were you right?", "Antwort: um halb sieben, nicht um sechs. Hatten Sie recht?")

# ---------------- recap ----------------
spl("In short.", "Kurz gesagt.")
pl("Over Christmas many agencies have taken some online services offline. The reason: the hackers.", "Über Weihnachten haben viele Behörden einige Online-Dienste vom Netz genommen. Der Grund: die Hacker.")
pl("Damien Costas says: nostalgia cannot save a nation. Principles can.", "Damien Costas sagt: Nostalgie kann eine Nation nicht retten. Prinzipien schon.")
pl("Trump says about Iran: nothing immediate. The oil price falls.", "Trump sagt zum Iran: nichts sofort. Der Ölpreis fällt.")
pl("In 1818 two men sang Silent Night for the first time. And this year presents fell from the sky. Merry Christmas!", "Achtzehnhundertachtzehn haben zwei Männer Stille Nacht zum ersten Mal gesungen. Und dieses Jahr sind Geschenke vom Himmel gefallen. Frohe Weihnachten!")

# ---------------- words of the day ----------------
spl("The words of the day. Let's go!", "Die Wörter des Tages. Los geht's!")
pl("has stayed", "ist geblieben")
pl("BPAY and the ASIC website stayed online.", "BPAY und die Webseite von ASIC sind online geblieben.")
pl("has gone (in a vehicle, on a ship)", "ist gefahren")
pl("The Rainer family went all the way to America with the song.", "Die Familie Rainer ist mit dem Lied bis nach Amerika gefahren.")
pl("has taken", "hat genommen")
pl("ASIC has taken its registers offline.", "ASIC hat ihre Register vom Netz genommen.")
pl("has brought", "hat gebracht")
pl("The planes brought the parcels to about sixty islands.", "Die Flugzeuge haben die Pakete zu etwa sechzig Inseln gebracht.")
pl("to steal", "stehlen")
pl("Nobody steals data in a stable. Only apples.", "Im Stall stiehlt niemand Daten. Nur Äpfel.")
pl("to show", "zeigen")
pl("The video shows old Australian films.", "Das Video zeigt alte australische Filme.")
pl("should, to be supposed to", "sollen")
pl("Iran had better behave.", "Der Iran soll sich besser benehmen.")
pl("to belong", "gehören")
pl("The song belongs to Christmas.", "Das Lied gehört zu Weihnachten.")
pl("What can I get you?", "Was darf es sein?")
pl("What can I get you?, asks the shop. Online: nothing, sorry.", "Was darf es sein?, fragt der Laden. Online: leider nichts.")
pl("had to", "musste")
pl("Starc had to go for scans.", "Starc musste zur Untersuchung.")
pl("to manage, to get done", "schaffen")
pl("Gruber managed it: in the evening the song was ready.", "Gruber hat es geschafft: Am Abend war das Lied fertig.")

# ---------------- close ----------------
pl("That was the news, straight from the horse's mouth. Goodbye, listeners. See you tomorrow.", "Das waren die Nachrichten, direkt vom Pferd. Auf Wiederhören, liebe Hörer. Bis morgen.")
p1pl("Now everything again, in German only.", "Jetzt alles noch einmal, nur auf Deutsch.")

JOB = "jobs/0124-news-2026-12-24.json"
job = {
 "type": "news", "lang": "de", "voice_de": "de_DE-thorsten-medium", "speed_de": 1.0,
 "date": "2026-12-24", "music": "v5",
 "title": "Ex Ōre Equī · Deutsch · Donnerstag (Thu 24 Dec 2026)",
 "summary": ("Canberra: 11–19°, cloudy, 90% showers (1–9 mm), becoming less likely in the afternoon, S winds 20–30 km/h, UV 12 extreme; Christmas Day 10–23°, partly cloudy, 60% showers late afternoon/evening (BOM Bruce place page, issued 5:00 am Thu). "
             "Sydney 23 (showers, possible storm), Melbourne 20 (shower or two, windy), Adelaide 23 (cloudy), Hobart 21 (partly cloudy), Darwin 33 (showers) (BOM place pages, 24 Dec issue); Brisbane 31 (storm) and Perth 39 (sunny) from the 23 Dec issue. "
             "Australia: agencies go offline over Christmas: ASIC registers/portals 'from 5pm (AEDT) Wednesday until 9am on 4 January', no late fees, BPAY, asic.gov.au and Moneysmart stay up; ATO some services 24 Dec–4 Jan (ABR, online TFN), lodgement and payment should stay available, 'Our systems remain secure'; also Foreign Investment portal, AusTender (SBS 23 Dec; ABC 23 Dec; Bloomberg via The Star); ASD chief Abigail Bradshaw: 'They are prioritising security over system availability in accordance with government advice'; Tony Burke (ABC AM): a second wave over summer, stolen data used 'for a series of scams'; ASD 1,089 reports 1 Jul–21 Dec vs 639 (PM national cabinet statement 22 Dec); Coalition reshuffle 22 Dec: Andrew Hastie shadow home affairs + cyber security, Taylor 'these changes make cybersecurity and artificial intelligence a clear priority' (ABC 22 Dec); Woolworths: online shopping returns 'in stages' next year (Bardwell), 14 million customers' data accessed, UBS ~$1bn lost sales as reported by The Australian (Yahoo Finance 22 Dec). "
             "Opinion: Damien Costas, 'You can't meme your way to a better Australia' (The Spectator Australia, Flat White, 24 Dec): Matt Canavan's video 'Life after Net Zero', classic Aussie films/TV, a more carefree culture; something has been lost but nostalgia is not enough; name the principles (free speech, the fair go, reward for effort); 'Nostalgia cannot save a nation. Principles, however, can.'; 'A highlights reel is not a political philosophy.' "
             "Cricket: Starc out of the Boxing Day Test (right hamstring), ends a run of 34 straight Tests (cricket.com.au 21 Dec); Cummins and Hazlewood 'pulled up with no issues', session at the MCG on Thursday, Boland 'a certainty to play' (AAP via Yahoo 23 Dec); NZ lead 1-0. "
             "Iran: Eisenkot–Trump at Mar-a-Lago Tue 22 Dec, about 2 hours; Trump: 'We're not looking for anything immediate. Iran is doing very poorly.', 'Iran better behave themselves', 'a tremendous victory', decides in January if Tehran does not 'virtually surrender'; Eisenkot: 'It is a true honor to be here with President Trump, the best friend of Israel', gift: an olive tree made from Hamas rocket metal (Times of Israel 23 Dec; Axios 23 Dec); IRGC: 3 tankers exploded after hitting mines early Wed 23 Dec, unverified (Tert.am 23 Dec); Brent settled $93.90 Tue, $91.17 at 12:05 pm ET Wed (−2.91%); analyst: Trump ruling out action 'has calmed immediate supply panic' (Reuters via Korea Times 23 Dec). "
             "USA: Clint Eastwood dies at 96, natural causes, at his ranch in Carmel, 'Oscar-winning icon of cinema'; the westerns are well known (CBS 22 Dec). "
             "Ukraine: truce from 23:01 Kyiv time 23 Dec (= 00:01 Moscow 24 Dec = 8:01 am Canberra) for 48 h (Kyiv Independent 23 Dec); Peskov: 'It will come into effect on the Russian side, and if the Ukrainian side adheres to the ceasefire, the ceasefire will hold'; any breach answered 'on a large scale and without delay' (AP via PBS; Reuters via AOL); before it: Zelensky '36 ballistic missiles, 40 cruise and air-launched missiles, and more than 240 attack drones'; Air Force: 36 Kh-101 + 4 Kh-69 + 243 drones launched, 33 + 4 + 201 down (Ukranews); AP: 17 dead (Kyiv 7, Zaporizhzhia 7 incl. a mother and her daughters 11 and 13, Dnipro 1, region 2); Zelensky: Putin 'cannot celebrate Christmas without destruction and deaths' (PBS), ballistic defence 'difficult due to the shortage of interceptors' (TIME); >330,000 in Kyiv without power, Sobyanin: 94 drones downed near Moscow (Moscow Times 23 Dec); ~700 more POWs sought by the end of December, no new swap confirmed (h.ua 23 Dec). "
             "Today in history: 24 Dec 1818, 'Stille Nacht' first performed at St Nicholas, Oberndorf near Salzburg; words Joseph Mohr (assistant priest, 1816), melody Franz Xaver Gruber (schoolmaster and organist, Arnsdorf); asked that day for a melody 'for two voices, accompanied by a guitar'; Mohr tenor + guitar, Gruber bass; Tyrolean singing families (Strasser, Rainer, who took it to the US) spread it; ~300 languages (stillenacht.at, History Today, Wikipedia). "
             "Good news: Operation Christmas Drop (since 1952) dropped a record 300 bundles to about 60 Pacific islands (GNN 63, Stripes 60; FSM, Marshall Islands, Palau) from Andersen AFB, Guam; four US C-130Js alongside an Australian C-130J and C-130H; bundles ~440 lb (~200 kg) with rice, fishing line, school supplies, toys, books, clothing; 40,000+ residents; Tech. Sgt. Devyn Freeze: 'We were able to see islanders on the island waving to us and we were able to wave back'; Bruce Best, HF radio for at least four decades: 'I'm just Santa's little helper on the radio' (Good News Network 23 Dec; Stars and Stripes 9 Dec). "
             "Grammar of the day: war / hatte. Exam ear: an announcement in a church. Every line in English, then German; then all the German again."),
 "lines": L,
}

# target words: NO card first answered on the 4 am days 23–24 Dec (his last answer 23 Dec 13:31), so his most missed cards of the last 7 days.
TARGETS = {
 "ist gegangen": r"\bgegangen\b", "ist geblieben": r"\bgeblieben\b", "ist gefahren": r"\bgefahren\b", "hat genommen": r"\bgenommen\b",
 "hat gebracht": r"\bgebracht\b", "musste": r"\bmusste\b", "hatte": r"\bhatte\b", "wusste": r"\bwusste\b",
 "die Sorge": r"\bsorgen?\b", "stehlen": r"\b(stehlen|stiehlt|stahl|gestohlen\w*)\b", "zeigen": r"\b(zeigen|zeigt|gezeigt)\b",
 "sollen": r"\b(sollen|soll|sollst|sollt)\b", "gehören": r"\b(gehören|gehört|gehörte)\b", "schaffen": r"\b(schaffen|schafft|geschafft|schaffte)\b",
 "Was darf es sein?": r"\bwas darf es sein\b", "Na ja.": r"\bna ja\b", }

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
