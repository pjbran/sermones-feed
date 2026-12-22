# Ex Ōre Equī · Deutsch · Mittwoch 23 Dezember 2026. Free voices (Jenny + Thorsten). English → German on every line, then all the German again.
# Level: from 11 Dec = A2 (wenn, relative clauses, werden future). Grammar of the day (Wednesday): the past with sein.
# Sources (read 23 Dec 2026, early morning, Canberra): see the job summary.
import json, re
L = []
def en(t): L.append(['en', t])
def p1(t): L.append(['p1', t])
def pl(e, t): L.append(['pl', e, t])
def spl(e, t): L.append(['spl', e, t])
def p1pl(e, t): L.append(['p1pl', e, t])

# ---------------- opening ----------------
spl("Hello, listeners. This is the news, straight from the horse's mouth.", "Hallo, liebe Hörer. Hier sind die Nachrichten, direkt vom Pferd.")
pl("Today is Wednesday, the twenty-third of December, 2026. Tomorrow is Christmas Eve.", "Heute ist Mittwoch, der dreiundzwanzigste Dezember zweitausendsechsundzwanzig. Morgen ist Heiligabend.")
pl("First the weather. Then Australia: hackers, an opinion and cricket.", "Zuerst das Wetter. Dann Australien: Hacker, eine Meinung und Kricket.")
pl("Then the world, history, and a little boy on a mountain.", "Dann die Welt, die Geschichte und ein kleiner Junge auf einem Berg.")

# ---------------- weather ----------------
en("Weather. Canberra: 18 to 28, storms. Thursday 10 to 18, showers.")
spl("The weather.", "Das Wetter.")
pl("Yesterday we said: tomorrow the heat is over. And that is right: today in Canberra it is cloudy, with rain and thunderstorms.", "Gestern haben wir gesagt: Morgen ist die Hitze vorbei. Und das stimmt: Heute ist es in Canberra bewölkt, mit Regen und Gewittern.")
pl("In the morning eighteen degrees, in the afternoon twenty-eight degrees. Rain: ninety-five per cent.", "Am Morgen achtzehn Grad, am Nachmittag achtundzwanzig Grad. Regen: fünfundneunzig Prozent.")
pl("The thunderstorm can be strong, with a lot of rain and strong wind. The wind comes from the north-west.", "Das Gewitter kann stark sein, mit viel Regen und starkem Wind. Der Wind kommt aus dem Nordwesten.")
pl("Tomorrow, Thursday, it is cool: ten to eighteen degrees. Rain: eighty per cent, but only showers.", "Morgen, am Donnerstag, ist es kühl: zehn bis achtzehn Grad. Regen: achtzig Prozent, aber nur Schauer.")
pl("In Sydney thirty-four degrees and a thunderstorm. In Melbourne only twenty-two degrees and rain.", "In Sydney vierunddreißig Grad und ein Gewitter. In Melbourne nur zweiundzwanzig Grad und Regen.")
pl("In Brisbane twenty-nine degrees and a thunderstorm. In Perth thirty-four degrees and sun.", "In Brisbane neunundzwanzig Grad und ein Gewitter. In Perth vierunddreißig Grad und Sonne.")
pl("In Adelaide twenty-one degrees and a shower or two. In Hobart twenty-four degrees and rain.", "In Adelaide einundzwanzig Grad und ein oder zwei Schauer. In Hobart vierundzwanzig Grad und Regen.")
pl("Anything else? Yes: for Darwin we have no new forecast today.", "Sonst noch etwas? Ja: Für Darwin haben wir heute keine neue Vorhersage.")
pl("A clever horse goes into the stable when there is a thunderstorm. A very clever horse already went yesterday. And it stayed there.", "Ein kluges Pferd geht bei Gewitter in den Stall. Ein sehr kluges Pferd ist schon gestern gegangen. Und es ist dort geblieben.")

# ---------------- Australia: hackers ----------------
en("Australia. The national cabinet on the hackers: tips, but no new money.")
spl("Australia.", "Australien.")
pl("Yesterday we said: today the national cabinet meets. The topic: the hackers. Now it has met, online.", "Gestern haben wir gesagt: Heute trifft sich das Nationale Kabinett. Das Thema: die Hacker. Jetzt hat es sich getroffen, online.")
pl("The numbers show it: from the first of July to the twenty-first of December, the agency ASD got one thousand and eighty-nine reports about cyber attacks.", "Die Zahlen zeigen es: Vom ersten Juli bis zum einundzwanzigsten Dezember hat die Behörde ASD tausendneunundachtzig Meldungen über Cyberangriffe bekommen.")
pl("Last year, in the same time: six hundred and thirty-nine.", "Letztes Jahr, in der gleichen Zeit: sechshundertneununddreißig.")
pl("Most of the time the hackers wanted one thing: they wanted to steal data.", "Meistens wollten die Hacker eine Sache: Sie wollten Daten stehlen.")
pl("And what did the leaders decide? They want to keep working together. A new law or new money: they did not announce any.", "Und was haben die Regierungschefs beschlossen? Sie wollen weiter zusammenarbeiten. Ein neues Gesetz oder neues Geld haben sie nicht angekündigt.")
pl("Anything else? Yes: tips for everybody. A long password, a second check when you log in, and updates.", "Sonst noch etwas? Ja: Tipps für alle. Ein langes Passwort, eine zweite Kontrolle beim Einloggen und Updates.")
pl("Opposition leader Angus Taylor already said on the eleventh of December: the government does not protect Australia from a tsunami of cyber attacks.", "Oppositionsführer Angus Taylor hat schon am elften Dezember gesagt: Die Regierung schützt Australien nicht vor einem Tsunami von Cyberangriffen.")
pl("And Woolworths? Shopping online only works again in the new year, says the company.", "Und Woolworths? Online einkaufen geht erst im neuen Jahr wieder, sagt die Firma.")
pl("The boss, Amanda Bardwell, says: we are deeply sorry, especially at this special time of the year.", "Die Chefin Amanda Bardwell sagt: Es tut uns sehr leid, gerade zu dieser besonderen Zeit im Jahr.")
pl("Tips for the stable: door shut, hide the oats, and never tell anybody your name. Not even the goat. But the goat knew it already, of course.", "Tipps für den Stall: Tür zu, den Hafer verstecken, und niemandem den Namen sagen. Auch nicht der Ziege. Aber die Ziege wusste ihn natürlich schon.")

# ---------------- opinion ----------------
en("Opinion: Brendon Knight, The Spectator Australia.")
spl("Now: an opinion.", "Jetzt: eine Meinung.")
pl("This is the opinion of Brendon Knight in The Spectator Australia. The title: Canberra has an algorithm for that.", "Das ist die Meinung von Brendon Knight in The Spectator Australia. Der Titel: Canberra hat einen Algorithmus dafür.")
pl("His argument: in two weeks hackers have stolen data from supermarkets, shops and government websites.", "Sein Argument: In zwei Wochen haben Hacker Daten von Supermärkten, Geschäften und Webseiten von der Regierung gestohlen.")
pl("And what does Canberra want now? Even more data from us. We are supposed to show our ID, our voice, our face. That is how the state wants to check our age.", "Und was will Canberra jetzt? Noch mehr Daten von uns. Wir sollen unseren Ausweis zeigen, unsere Stimme, unser Gesicht. So will der Staat unser Alter kontrollieren.")
pl("He writes, roughly: the country is losing data like a rusty bucket. And Canberra wants even more of it.", "Er schreibt sinngemäß: Das Land verliert Daten wie ein rostiger Eimer. Und Canberra will noch mehr davon.")
pl("His verdict: they do not call it censorship. But for him it is censorship.", "Sein Urteil: Sie nennen es nicht Zensur. Aber für ihn ist es Zensur.")
pl("There was once such a rusty bucket in a stable. The water ran out, and the horse stayed thirsty. The horse found the mistake at once: the bucket was empty.", "Es gab einmal so einen rostigen Eimer in einem Stall. Das Wasser lief heraus, und das Pferd ist durstig geblieben. Das Pferd hat den Fehler sofort gefunden: Der Eimer war leer.")

# ---------------- Australia: cricket ----------------
en("Cricket: the Boxing Day Test in Melbourne. Will Cummins play?")
spl("Sport.", "Sport.")
pl("Yesterday we said: New Zealand has won in Adelaide. New Zealand now leads the series one to nil.", "Gestern haben wir gesagt: Neuseeland hat in Adelaide gewonnen. Neuseeland führt jetzt in der Serie eins zu null.")
pl("Our mistake: Adelaide was already the second Test. The first Test, in Perth, was a draw.", "Ein Fehler von uns: Adelaide war schon der zweite Test. Der erste Test, in Perth, war unentschieden.")
pl("The third Test begins on the twenty-sixth of December in Melbourne, on Boxing Day.", "Der dritte Test beginnt am sechsundzwanzigsten Dezember in Melbourne, am Boxing Day.")
pl("Captain Pat Cummins had a small problem with his shoulder. But he expects that he will play in Melbourne.", "Kapitän Pat Cummins hatte ein kleines Problem mit der Schulter. Aber er rechnet damit, dass er in Melbourne spielt.")
pl("Cummins says: on Christmas Eve perhaps only two or three overs.", "Cummins sagt: An Heiligabend vielleicht nur zwei oder drei Overs.")
pl("And Mitchell Starc? He has a problem with his leg. He had to go for scans.", "Und Mitchell Starc? Er hat ein Problem mit dem Bein. Er musste zur Untersuchung.")
pl("Two or three overs on Christmas Eve, and then: off to bed! A horse knows that rule. Two or three apples, and then: off to bed! And then two or three more apples.", "Zwei oder drei Overs an Heiligabend, und dann: Ab ins Bett! Ein Pferd kennt die Regel. Zwei oder drei Äpfel, und dann: Ab ins Bett! Und dann noch zwei oder drei Äpfel.")

# ---------------- Iran ----------------
en("Iran: Eisenkot meets Trump today. Two more tankers, says Iran.")
spl("The world. First, Iran.", "Die Welt. Zuerst der Iran.")
pl("Yesterday we said: today Trump meets the Israeli prime minister Eisenkot, at four in the afternoon in Florida.", "Gestern haben wir gesagt: Heute trifft Trump den israelischen Premierminister Eisenkot, um vier Uhr nachmittags in Florida.")
pl("A small mistake: Reuters and Fox say five o'clock. For us that is today at nine in the morning.", "Ein kleiner Fehler: Reuters und Fox sagen fünf Uhr. Bei uns ist das heute um neun Uhr morgens.")
pl("Four o'clock or five o'clock? A horse comes at four and waits. That is called punctuality. Then it has taken the flowers off the table and eaten them.", "Vier Uhr oder fünf Uhr? Ein Pferd kommt um vier und wartet. Das nennt man Pünktlichkeit. Dann hat es die Blumen vom Tisch genommen und gefressen.")
pl("Eisenkot says: the main issue on the agenda is Iran.", "Eisenkot sagt: Das wichtigste Thema ist der Iran.")
pl("His office says: the biggest worry is four hundred and forty kilos of enriched uranium. Israeli officials say: that is enough for eleven bombs.", "Sein Büro sagt: Die größte Sorge sind vierhundertvierzig Kilo angereichertes Uran. Israelische Beamte sagen: Das reicht für elf Bomben.")
pl("And Netanyahu, the former prime minister, says on Fox: Eisenkot did not attack Iran, and so he lost a very valuable opportunity.", "Und Netanjahu, der frühere Premierminister, sagt bei Fox: Eisenkot hat den Iran nicht angegriffen und so eine sehr wertvolle Gelegenheit verpasst.")
pl("And at sea? Iran's Revolutionary Guard says: two more tankers have run onto mines. Names: none. That is not confirmed.", "Und auf dem Meer? Die iranische Revolutionsgarde sagt: Noch zwei Tanker sind auf Minen gelaufen. Namen: keine. Bestätigt ist das nicht.")
pl("Anything else? Yes, the oil. On Tuesday a barrel of Brent cost more than ninety dollars.", "Sonst noch etwas? Ja, das Öl. Am Dienstag hat ein Barrel Brent mehr als neunzig Dollar gekostet.")

# ---------------- Ukraine ----------------
en("Ukraine: free Kerch ferries five times a day; 154 drones. Zelensky calls Trump. The truce starts tomorrow.")
spl("Now Ukraine.", "Jetzt die Ukraine.")
pl("Yesterday we said: Moscow knows nothing about a longer ceasefire. Today: the first short ceasefire begins tomorrow.", "Gestern haben wir gesagt: Moskau weiß nichts von einem längeren Waffenstillstand. Heute: Der erste kurze Waffenstillstand beginnt morgen.")
pl("It runs from one minute past midnight, Moscow time, on the twenty-fourth of December, to one minute past midnight on the twenty-sixth.", "Er geht von null Uhr eins, Moskauer Zeit, am vierundzwanzigsten Dezember bis null Uhr eins am sechsundzwanzigsten.")
pl("Forty-eight hours of rest. Then the village blacksmith rests too: two days, no horseshoes. An old horse knew that already. It lay down in the straw for two days.", "Achtundvierzig Stunden Pause. Dann macht auch der Schmied im Dorf Pause: zwei Tage, keine Hufeisen. Ein altes Pferd kannte das schon. Es hat sich zwei Tage ins Stroh gelegt.")
pl("But Zelensky is worried: Russia is preparing missile attacks before the ceasefire, he says.", "Aber Selenskyj macht sich Sorgen: Russland bereitet vor dem Waffenstillstand Raketenangriffe vor, sagt er.")
pl("In the night to Tuesday Russia sent one hundred and fifty-four drones. By eight in the morning the air defence had stopped one hundred and fourteen of them.", "In der Nacht zum Dienstag hat Russland hundertvierundfünfzig Drohnen geschickt. Bis acht Uhr morgens hat die Luftabwehr hundertvierzehn davon gestoppt.")
pl("In one day at least eight people died, and forty were hurt. The region of Zaporizhzhia alone was under fire seven hundred and fifty-six times.", "An einem Tag sind mindestens acht Menschen gestorben, und vierzig waren verletzt. Allein die Region Saporischschja war siebenhundertsechsundfünfzigmal unter Beschuss.")
pl("On Tuesday Zelensky called Trump. The topics: air defence and prisoners.", "Am Dienstag hat Selenskyj Trump angerufen. Die Themen: die Luftabwehr und die Gefangenen.")
pl("Zelensky writes: we are firmly counting on bringing another seven hundred Ukrainians home soon.", "Selenskyj schreibt: Wir rechnen fest damit, dass wir bald noch einmal siebenhundert Ukrainer nach Hause holen.")
pl("And Crimea? Free ferries went across the Kerch Strait five times a day, says Meduza.", "Und die Krim? Kostenlose Fähren sind fünfmal am Tag über die Straße von Kertsch gefahren, sagt Meduza.")

# ---------------- today in history ----------------
en("Today in history: 23 December 1986, Voyager flies around the world.")
spl("Today in history.", "Heute in der Geschichte.")
pl("The twenty-third of December 1986. California, Edwards Air Force Base. A very light plane landed. It was called Voyager.", "Der dreiundzwanzigste Dezember neunzehnhundertsechsundachtzig. Kalifornien, Edwards Air Force Base. Ein sehr leichtes Flugzeug ist gelandet. Es hieß Voyager.")
pl("On board were a pilot and a woman pilot: Dick Rutan and Jeana Yeager. They took off on the fourteenth of December, from the same base.", "An Bord waren ein Pilot und eine Pilotin: Dick Rutan und Jeana Yeager. Sie sind am vierzehnten Dezember losgeflogen, von der gleichen Basis.")
pl("For just over nine days they flew around the whole world. Without a stop and without filling up. The plane never had to land. Nobody had done that before.", "Etwas mehr als neun Tage sind sie um die ganze Welt geflogen. Ohne Pause und ohne Tanken. Das Flugzeug musste nie landen. Das hatte vorher noch niemand geschafft.")
pl("Dick Rutan said: this thing flies like a turkey vulture.", "Dick Rutan hat gesagt: Das Ding fliegt wie ein Truthahngeier.")
pl("Nine days without a stop and without filling up. A horse cannot even do nine hours without hay. It tried once. After two hours it went into the stable.", "Neun Tage ohne Pause und ohne Tanken. Ein Pferd schafft nicht einmal neun Stunden ohne Heu. Es hat es einmal versucht. Nach zwei Stunden ist es in den Stall gegangen.")

# ---------------- good news ----------------
en("Good news: a boy of six, alone on a mountain for a freezing night.")
spl("And now, a good piece of news.", "Und jetzt eine gute Nachricht.")
pl("Arizona, in the USA, on the fifth of December. Genghis Ahmed, six years old, went hiking with his family in the mountains near Tucson.", "Arizona, in den USA, am fünften Dezember. Genghis Ahmed, sechs Jahre alt, ist mit seiner Familie in den Bergen bei Tucson gewandert.")
pl("Suddenly he was gone. He only had a tracksuit on.", "Plötzlich war er weg. Er hatte nur einen Jogginganzug an.")
pl("More than fifty people searched for him, also with a helicopter. In the night it was below zero. A big worry.", "Mehr als fünfzig Menschen haben ihn gesucht, auch mit einem Hubschrauber. In der Nacht war es unter null Grad. Eine große Sorge.")
pl("Genghis stayed alone on the mountain for the night. He walked about three kilometres uphill.", "Genghis ist in der Nacht allein auf dem Berg geblieben. Er lief rund drei Kilometer bergauf.")
pl("About two hours later Nicola Baker from the rescue team found him. He was standing on a rock and smiling.", "Etwa zwei Stunden später hat Nicola Baker vom Rettungsteam ihn gefunden. Er stand auf einem Felsen und lächelte.")
pl("Nicola Baker says: it was just really surreal.", "Nicola Baker sagt: Es war einfach total surreal.")
pl("A horse always finds the way home. At least when there are oats at home. And then: off to bed! For Genghis too, of course.", "Ein Pferd findet immer den Weg nach Hause. Jedenfalls, wenn zu Hause Hafer ist. Und dann: Ab ins Bett! Für Genghis natürlich auch.")

# ---------------- grammar of the day: the past with sein ----------------
spl("The grammar of the day.", "Die Grammatik des Tages.")
en("Pattern of the day: verbs of moving and staying make the past with sein: ist gegangen, ist gefahren, ist geblieben.")
pl("The very clever horse went into the stable yesterday.", "Das sehr kluge Pferd ist gestern in den Stall gegangen.")
pl("Voyager flew around the world in nine days.", "Voyager ist in neun Tagen um die Welt geflogen.")
pl("The plane landed in California.", "Das Flugzeug ist in Kalifornien gelandet.")
pl("Genghis stayed alone on the mountain.", "Genghis ist allein auf dem Berg geblieben.")
pl("Free ferries went across the water five times a day.", "Kostenlose Fähren sind fünfmal am Tag über das Wasser gefahren.")
pl("The water ran out of the rusty bucket.", "Das Wasser ist aus dem rostigen Eimer gelaufen.")
pl("Next comes the exam ear. See you in a moment!", "Danach kommt der Hörtest. Bis gleich!")

# ---------------- Hörtest (exam ear) ----------------
spl("The exam ear.", "Der Hörtest.")
en("Exam ear. German only, one time. A phone message from a bakery. Listen for the time.")
pl("Listen carefully. Afterwards comes a question. Let's go!", "Hören Sie gut zu. Nachher kommt eine Frage. Los geht's!")
p1("Hallo, Frau Schmidt, hier ist die Bäckerei Bauer.")
p1("Ihr Weihnachtsstollen ist leider noch nicht fertig.")
p1("Sie können ihn morgen abholen, aber nicht um acht Uhr, sondern erst um Viertel nach zehn.")
p1("Der Stollen kostet vierzehn Euro neunzig. Sie können bar oder mit Karte bezahlen.")
p1("Vielen Dank und frohe Weihnachten!")
pl("Question: when can Mrs Schmidt pick up the stollen?", "Frage: Wann kann Frau Schmidt den Stollen abholen?")
pl("Answer: tomorrow at a quarter past ten, not at eight. Were you right?", "Antwort: morgen um Viertel nach zehn, nicht um acht. Hatten Sie recht?")

# ---------------- recap ----------------
spl("In short.", "Kurz gesagt.")
pl("Many cyber attacks: the national cabinet gives tips, but no new money.", "Viele Cyberangriffe: Das Nationale Kabinett gibt Tipps, aber kein neues Geld.")
pl("Today Eisenkot meets Trump. The main issue is Iran.", "Heute trifft Eisenkot Trump. Das wichtigste Thema ist der Iran.")
pl("Tomorrow the first short ceasefire in Ukraine begins.", "Morgen beginnt in der Ukraine der erste kurze Waffenstillstand.")
pl("In 1986 Voyager flew around the world. And Genghis is at home again. Luckily!", "Neunzehnhundertsechsundachtzig ist Voyager um die Welt geflogen. Und Genghis ist wieder zu Hause. Zum Glück!")

# ---------------- words of the day ----------------
spl("The words of the day. Let's go!", "Die Wörter des Tages. Los geht's!")
pl("has gone (in a vehicle, on a boat)", "ist gefahren")
pl("Free ferries went across the water five times a day.", "Kostenlose Fähren sind fünfmal am Tag über das Wasser gefahren.")
pl("has taken", "hat genommen")
pl("Then it has taken the flowers off the table.", "Dann hat es die Blumen vom Tisch genommen.")
pl("had to", "musste")
pl("He had to go for scans.", "Er musste zur Untersuchung.")
pl("knew (a fact)", "wusste")
pl("But the goat knew it already, of course.", "Aber die Ziege wusste ihn natürlich schon.")
pl("knew (a person or a place)", "kannte")
pl("An old horse knew that already.", "Ein altes Pferd kannte das schon.")
pl("was called", "hieß")
pl("The plane was called Voyager.", "Das Flugzeug hieß Voyager.")
pl("ran", "lief")
pl("The water ran out.", "Das Wasser lief heraus.")
pl("to show", "zeigen")
pl("We are to show our ID.", "Wir sollen unseren Ausweis zeigen.")
pl("to steal", "stehlen")
pl("They wanted to steal data.", "Sie wollten Daten stehlen.")
pl("Off to bed!", "Ab ins Bett!")
pl("Two or three apples, and then: off to bed!", "Zwei oder drei Äpfel, und dann: Ab ins Bett!")

# ---------------- close ----------------
pl("That was the news, straight from the horse's mouth. Goodbye, listeners. See you tomorrow.", "Das waren die Nachrichten, direkt vom Pferd. Auf Wiederhören, liebe Hörer. Bis morgen.")
p1pl("Now everything again, in German only.", "Jetzt alles noch einmal, nur auf Deutsch.")

JOB = "jobs/0123-news-2026-12-23.json"
job = {
 "type": "news", "lang": "de", "voice_de": "de_DE-thorsten-medium", "speed_de": 1.0,
 "date": "2026-12-23", "music": "v5",
 "title": "Ex Ōre Equī · Deutsch · Mittwoch (Wed 23 Dec 2026)",
 "summary": ("Canberra: 18–28°, cloudy, 95% rain, thunderstorm likely and possibly severe, damaging winds and heavy rain, NW winds; Thursday 10–18°, 80% showers (BOM Griffith/Lyons place pages, issued 5:00 am Wed). "
             "Sydney 34 (storm), Melbourne 22 (rain), Brisbane 29 (storm), Perth 34 (sunny), Adelaide 21 (shower or two), Hobart 24 (rain) (BOM place pages, 23 Dec issue); Darwin: no fresh issue. "
             "Australia: virtual National Cabinet 22 Dec 'committed to continue to coordinate our ongoing response', no new laws or money, public advice (passkeys/passphrases, MFA, updates, backups; cyber.gov.au); ASD 1,089 domestic cyber incident reports 1 Jul–21 Dec vs 639 a year earlier, most involved data theft (pm.gov.au communique, 22 Dec); Taylor 11 Dec: government failing to protect Australia from a 'tsunami of cyber-attacks' (The News); Woolworths online not before the new year, Bardwell 'We are deeply sorry for the frustration this has caused you at this special time of year' (Woolworths ASX update, 16 Dec). "
             "Opinion: Brendon Knight, 'Canberra has an algorithm for that' (The Spectator Australia, Flat White, 23 Dec): a fortnight of breaches at supermarkets, retailers and government portals, 'Canberra\'s answer to a country leaking data like a rusted bucket is to demand even more of it', Canberra wants more data (ID, voiceprints, facial scans) for age/ID checks; fewer branches and less cash; Digital Duty of Care fines tied to global turnover; 'They don't call it censorship, of course.' "
             "Cricket: Adelaide was the 2nd Test (Perth drawn), NZ lead 1-0, 3rd Test MCG from 26 Dec; Cummins (minor shoulder problem) expects to play: 'Christmas Eve might only be for two or three overs'; Starc hamstring scans (cricket.com.au, 19–20 Dec). "
             "Iran: Eisenkot meets Trump at Mar-a-Lago, 5 pm ET per Reuters/Fox (9 am Wed Canberra; we said 4 pm yesterday); 'The main issue on the agenda is Iran'; PM's office: regime change 'not a goal that can be achieved with an air campaign alone', priority 440 kg of enriched uranium, enough for 11 bombs per Israeli officials (Times of Israel, 21 Dec); Netanyahu on Fox: Eisenkot 'lost a very valuable window of opportunity' by declining to strike Iran (Reuters via Yahoo, 22 Dec); IRGC Navy claims two more tankers hit mines, no names (OilPrice, 22 Dec); traffic ~80% below pre-war (Gulf News/JMIC, 20 Dec); Brent above $90 Tue (Quartz, 22 Dec). "
             "Ukraine: free Kerch ferries five times a day; 154 drones from 6 pm 21 Dec, 114 down by 8 am 22 Dec (Ukrinform); at least 8 dead and 40 hurt in a day, Zaporizhzhia region hit 756 times (Hromadske, 22 Dec); truce 00:01 Moscow time 24 Dec to 00:01 26 Dec, Zelensky warns of missile strikes before it, 'We would like this ceasefire not to be followed by a return to war' (The Independent, 22 Dec); Zelensky called Trump 22 Dec: air defence, POWs, 'We are very much counting on bringing another 700 Ukrainians home in the near future' (Kyiv Independent via Yahoo); free Kerch ferries five times a day (Meduza, 22 Dec). "
             "Today in history: 23 Dec 1986, Rutan Voyager (Dick Rutan, Jeana Yeager) lands at Edwards AFB after the first nonstop, unrefuelled flight around the world, off 14 Dec from the same base, just over nine days; >3x its weight in fuel; engine stop ~450 miles out, 8,500 → 5,000 ft; ~23,000 watched; 'This thing flies like a turkey vulture' (history.com, Wikipedia, HistoryNet). "
             "Good news: Genghis Ahmed, 6, separated from his family on a hike in the Santa Catalina Mountains near Tucson (5 Dec), sweatsuit only, 50+ searchers and a helicopter, below freezing, walked ~2 miles uphill, next day a homeowner heard a child calling, about two hours later found by Nicola Baker (SARA) on a rock, smiling; mild dehydration; 'It was just really surreal'; parents: 'We are endlessly grateful to everyone who helped bring Genghis home' (Good News Network, 22 Dec). "
             "Grammar of the day: the past with sein. Exam ear: a phone message from a bakery. Every line in English, then German; then all the German again."),
 "lines": L,
}

# target words: NO card first answered on the 4 am days 22–23 Dec (his last answer 22 Dec 06:11, reviews only), so his most missed cards of the last 7 days.
TARGETS = {
 "ist gegangen": r"\bgegangen\b", "ist geblieben": r"\bgeblieben\b", "ist gefahren": r"\bgefahren\b", "hat genommen": r"\bgenommen\b",
 "musste": r"\bmusste\b", "hatte": r"\bhatte\b", "wusste": r"\bwusste\b", "hieß": r"\bhieß\b", "lief": r"\blief\b",
 "die Sorge": r"\bsorgen?\b", "stehlen": r"\b(stehlen|stiehlt|stahl|gestohlen)\b", "zeigen": r"\b(zeigen|zeigt|gezeigt)\b",
 "Sonst noch etwas?": r"\bsonst noch etwas\b", "Ab ins Bett!": r"\bab ins bett\b", "der Fehler": r"\bfehler\b", "kannte": r"\bkannte\b", }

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
