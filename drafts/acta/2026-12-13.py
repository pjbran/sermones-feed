# Ex Ōre Equī · Deutsch · Sonntag 13 Dezember 2026. Free voices (Jenny + Thorsten). English → German on every line, then all the German again.
# Level: from 11 Dec = A2 (wenn, relative clauses, werden future). Grammar of the day (Sunday): clock times.
# Sources (read 13 Dec 2026, early morning, Canberra): Bureau of Meteorology place pages (Canberra Central, Adelaide Airport, Brisbane Airport,
# Perth Airport, Port Melbourne, Melbourne Airport) + WillyWeather (Sydney, Hobart, Darwin) · Yahoo News / The Conversation, The Nightly,
# SMH via NewsBeep, G20 Research Group, Inside Canberra, InDaily, Express Gazette, Archyde (Australia) · The Spectator Australia (opinion) ·
# The Defense Post, HNGN, Iran International, mlq.ai, EnergyNow (Iran, Israel, oil) · president.gov.ua, Tribune India, Al Jazeera,
# Kyiv Independent, h.ua, Ukrinform (Ukraine) · Fox News, NBC (US) · NZHistory, Te Ara (history) · SMH via KhanList (good news).
import json, re
L = []
def en(t): L.append(['en', t])
def p1(t): L.append(['p1', t])
def pl(e, t): L.append(['pl', e, t])
def spl(e, t): L.append(['spl', e, t])
def p1pl(e, t): L.append(['p1pl', e, t])

# ---------------- opening ----------------
spl("Hello, listeners. This is the news, straight from the horse's mouth.", "Hallo, liebe Hörer. Hier sind die Nachrichten, direkt vom Pferd.")
pl("Today is Sunday, the thirteenth of December, 2026.", "Heute ist Sonntag, der dreizehnte Dezember zweitausendsechsundzwanzig.")
pl("First the weather. Then Australia: Albanese flies to the G20 in Miami. And an opinion.", "Zuerst das Wetter. Dann Australien: Albanese fliegt zum Gipfel nach Miami. Und eine Meinung.")
pl("Then the world, today in history, and a koala in a fire. Later comes the exam ear. Let's go!", "Dann die Welt, Heute in der Geschichte und ein Koala im Feuer. Nachher kommt der Hörtest. Los geht's!")

# ---------------- weather ----------------
en("Weather. Canberra: 15 to 39, fire danger high, UV extreme. Monday 19 to 38.")
spl("The weather.", "Das Wetter.")
pl("Today in Canberra the sun shines, because the sky is almost without clouds.", "Heute scheint in Canberra die Sonne, denn der Himmel ist fast ohne Wolken.")
pl("In the morning fifteen degrees, in the afternoon thirty-nine degrees. The chance of rain is five per cent.", "Am Morgen fünfzehn Grad, am Nachmittag neununddreißig Grad. Die Regenchance ist fünf Prozent.")
pl("Later, around midday, the wind comes from the north-west: fifteen to twenty-five kilometres an hour.", "Nachher, gegen Mittag, kommt der Wind aus dem Nordwesten: fünfzehn bis fünfundzwanzig Kilometer pro Stunde.")
pl("The weather service warns: the fire danger is high.", "Der Wetterdienst warnt: Die Feuergefahr ist hoch.")
pl("At thirty-nine degrees the grass is no longer green. It is crunchy. Like a biscuit, only without sugar.", "Bei neununddreißig Grad ist das Gras nicht mehr grün. Es ist knusprig. Wie ein Keks, nur ohne Zucker.")
pl("Tomorrow, Monday: nineteen to thirty-eight degrees, a few clouds, and in the afternoon perhaps a thunderstorm.", "Morgen, am Montag: neunzehn bis achtunddreißig Grad, ein paar Wolken, und am Nachmittag vielleicht ein Gewitter.")
pl("In Sydney thirty-two degrees and a few clouds. In Melbourne about thirty degrees, and in the afternoon probably rain.", "In Sydney zweiunddreißig Grad und ein paar Wolken. In Melbourne ungefähr dreißig Grad, und am Nachmittag wahrscheinlich Regen.")
pl("In Brisbane thirty-one degrees and sun. In Perth twenty-seven degrees and sun. In Adelaide thirty-two degrees and a few clouds.", "In Brisbane einunddreißig Grad und Sonne. In Perth siebenundzwanzig Grad und Sonne. In Adelaide zweiunddreißig Grad und ein paar Wolken.")
pl("In Hobart twenty-seven degrees and sun. And in Darwin, in the north, thirty-five degrees, and probably showers.", "In Hobart siebenundzwanzig Grad und Sonne. Und in Darwin, im Norden, fünfunddreißig Grad, und wahrscheinlich Schauer.")

# ---------------- Australia ----------------
en("Australia. Albanese flies to the G20 in Miami and misses the Bondi anniversary on Monday.")
spl("Australia.", "Australien.")
pl("Prime Minister Anthony Albanese flew to America on Saturday. The G20 summit is on Monday and Tuesday in Miami.", "Premierminister Anthony Albanese ist am Samstag nach Amerika geflogen. Der G-Zwanzig-Gipfel ist am Montag und Dienstag in Miami.")
pl("But Monday is the fourteenth of December. A year ago there was the attack on the Chanukah festival in Bondi.", "Aber Montag ist der vierzehnte Dezember. Vor einem Jahr war der Anschlag auf das Chanukka-Fest in Bondi.")
pl("On Monday Australia remembers the attack. There is a national day of remembrance. But the prime minister is not there, because he is at the summit in Miami.", "Am Montag erinnert sich Australien an den Anschlag. Es gibt einen nationalen Gedenktag. Aber der Premierminister ist nicht da, denn er ist beim Gipfel in Miami.")
pl("Julian Leeser from the Coalition has said: the Bondi attacks were our nine eleven.", "Julian Leeser von der Koalition hat gesagt: Die Anschläge von Bondi sind unser elfter September gewesen.")
pl("A formal meeting with Trump is not planned. Albanese comes back on Thursday afternoon. Before that he meets the Indian prime minister, Modi.", "Ein offizielles Treffen mit Trump ist nicht geplant. Albanese kommt am Donnerstagnachmittag zurück. Vorher trifft er den indischen Premierminister Modi.")
pl("And the budget update from Friday? The deficit over four years has become bigger.", "Und das Budget-Update vom Freitag? Das Defizit über vier Jahre ist größer geworden.")
pl("The economist Chris Richardson was asked: are the savings enough? His answer: no. Not even close.", "Man hat den Ökonomen Chris Richardson gefragt: Reichen die Einsparungen? Seine Antwort: Nein. Nicht einmal annähernd.")
pl("We have done the sums in the stable. With four hooves. It is not enough either.", "Wir haben im Stall nachgerechnet. Mit vier Hufen. Es reicht auch nicht.")
pl("And Woolworths? The online shop is still offline. An analyst estimates: Woolworths is losing about one hundred and twenty million dollars in sales a week. Woolworths is trying, but there is no restart date yet.", "Und Woolworths? Der Online-Shop ist immer noch offline. Ein Analyst schätzt: Woolworths verliert rund hundertzwanzig Millionen Dollar Umsatz pro Woche. Woolworths versucht es, aber es gibt noch kein Datum für den Neustart.")
pl("Once more: on Monday Australia remembers Bondi. Albanese is in Miami.", "Noch einmal: Am Montag erinnert sich Australien an Bondi. Albanese ist in Miami.")

# ---------------- opinion ----------------
en("Opinion: Peter Swan, The Spectator Australia: 'Unprint the money'.")
spl("Now: an opinion.", "Jetzt: eine Meinung.")
pl("This is the opinion of Peter Swan in The Spectator Australia. His article is called: unprint the money.", "Das ist die Meinung von Peter Swan im Spectator Australia. Sein Artikel heißt: Das Geld wieder entdrucken.")
pl("Swan says: from twenty twenty to twenty twenty-two the government had deficits of two hundred and fifty-one billion dollars. And the central bank bought bonds for two hundred and ninety-three billion: so it printed the money.", "Swan sagt: Von zweitausendzwanzig bis zweitausendzweiundzwanzig hatte die Regierung Defizite von zweihunderteinundfünfzig Milliarden Dollar. Und die Zentralbank hat Anleihen für zweihundertdreiundneunzig Milliarden gekauft: Sie hat also das Geld gedruckt.")
pl("Swan writes: inflation is a tax that no one legislates.", "Swan schreibt: Inflation ist eine Steuer, die niemand beschließt.")
pl("The central bank had money like hay. The problem: it made the hay itself. Out of nothing.", "Die Zentralbank hatte Geld wie Heu. Das Problem: Sie hat das Heu selbst gemacht. Aus nichts.")
pl("His idea: imagine, the central bank sells bonds for sixty billion dollars every year. And the government cuts its spending by sixty billion.", "Seine Idee: Stellen Sie sich vor, die Zentralbank verkauft jedes Jahr Anleihen für sechzig Milliarden Dollar. Und die Regierung kürzt ihre Ausgaben um sechzig Milliarden.")
pl("Then, Swan says, inflation will fall to about two per cent by the end of twenty twenty-eight.", "Dann, sagt Swan, wird die Inflation bis Ende zweitausendachtundzwanzig auf ungefähr zwei Prozent fallen.")
pl("Swan writes, roughly: the money was printed in two years. In a few more years it can disappear again.", "Swan schreibt sinngemäß: Man hat das Geld in zwei Jahren gedruckt. In ein paar Jahren kann es wieder verschwinden.")

# ---------------- Iran ----------------
en("Iran: the Hormuz ban, and oil at its lowest since August: Brent $84.77.")
spl("The world. First, Iran.", "Die Welt. Zuerst der Iran.")
pl("Yesterday we said: Iran wants to bar ships that dock in Israel. Today: the details.", "Gestern haben wir gesagt: Der Iran will Schiffe ausschließen, die in Israel anlegen. Heute: die Details.")
pl("Iran's strait authority writes: from the first of January these ships may not sail through the Strait of Hormuz for twenty-four months.", "Die iranische Meerengen-Behörde schreibt: Ab dem ersten Januar dürfen diese Schiffe vierundzwanzig Monate lang nicht durch die Straße von Hormus fahren.")
pl("And the Revolutionary Guard warns: tankers that switch off their signal and disappear from the radar run a serious risk: mines.", "Und die Revolutionsgarde warnt: Tanker, die ihr Signal ausschalten und vom Radar verschwinden, gehen ein ernstes Risiko ein: Minen.")
pl("But the American military says: the main routes remain clear. It has destroyed Iranian drones that lay mines.", "Aber das amerikanische Militär sagt: Die Hauptrouten sind weiter frei. Es hat iranische Drohnen zerstört, die Minen legen.")
pl("And in Israel Gadi Eisenkot has become prime minister.", "Und in Israel ist Gadi Eisenkot Ministerpräsident geworden.")
pl("And the oil price? On Friday it fell. A barrel of Brent cost eighty-four dollars and seventy-seven cents at the close. That is six per cent less, the lowest price since August.", "Und der Ölpreis? Am Freitag ist er gefallen. Ein Barrel Brent hat zum Schluss vierundachtzig Dollar und siebenundsiebzig Cent gekostet. Das sind sechs Prozent weniger, der niedrigste Preis seit August.")
pl("An analyst says: the markets are pricing in the possibility of peace, not peace itself.", "Eine Analystin sagt: Die Märkte preisen die Möglichkeit von Frieden ein, nicht den Frieden selbst.")
pl("Like at the racetrack: the horse is not at the finish yet, but everybody is already cheering.", "Wie auf der Rennbahn: Das Pferd ist noch nicht im Ziel, aber alle jubeln schon.")
pl("Once more: Iran threatens a ban for two years. The oil price falls.", "Noch einmal: Der Iran droht mit einem Verbot für zwei Jahre. Der Ölpreis fällt.")

# ---------------- Ukraine + US ----------------
en("Ukraine. Zelensky says yes to Trump's holiday ceasefire. America: no shutdown.")
spl("Now Ukraine.", "Jetzt die Ukraine.")
pl("Yesterday we said: Trump says: Putin accepts a ceasefire at New Year. Today: Zelensky says yes.", "Gestern haben wir gesagt: Trump sagt: Putin akzeptiert einen Waffenstillstand an Neujahr. Heute: Selenskyj sagt Ja.")
pl("Before that Trump had talked with Putin. Then Zelensky talked with Trump on the phone, more than fifty minutes.", "Vorher hat Trump mit Putin gesprochen. Dann hat Selenskyj mit Trump telefoniert, mehr als fünfzig Minuten.")
pl("Zelensky says: the American President proposed a ceasefire, and Ukraine supports it.", "Selenskyj sagt: Der amerikanische Präsident hat einen Waffenstillstand vorgeschlagen, und die Ukraine unterstützt ihn.")
pl("And: a Christmas truce can be the beginning of peace.", "Und: Eine Waffenruhe an Weihnachten kann der Anfang vom Frieden sein.")
pl("The plan: a peaceful break from the thirty-first of December to the second of January, and again from the sixth to the eighth of January.", "Der Plan: eine friedliche Pause vom einunddreißigsten Dezember bis zum zweiten Januar, und noch einmal vom sechsten bis zum achten Januar.")
pl("A peaceful Christmas, like in a stable on the holy night. By the way, there was also a donkey there. We say nothing more.", "Ein friedliches Weihnachten, wie in einem Stall in der Heiligen Nacht. Da war übrigens auch ein Esel. Wir sagen nichts weiter.")
pl("The risk: the war comes back after the break. Zelensky says: we would really like not to have to go back to war after this truce.", "Das Risiko: Nach der Pause kommt der Krieg zurück. Selenskyj sagt: Wir möchten nach dieser Waffenruhe wirklich nicht wieder in den Krieg zurückmüssen.")
pl("And the prisoner swap: one thousand seven hundred and two from each side. Zelensky says: the largest exchange of this war. We expect it soon.", "Und der Gefangenenaustausch: eintausendsiebenhundertzwei von jeder Seite. Selenskyj sagt: der größte Austausch in diesem Krieg. Wir erwarten ihn bald.")
pl("But on Friday Russia hit a bus and a minibus in Zaporizhzhia. In the Zaporizhzhia region twenty-seven people died in one day, and there are seventy-one injured.", "Aber am Freitag hat Russland in Saporischschja einen Bus und einen Kleinbus getroffen. In der Region Saporischschja sind an einem Tag siebenundzwanzig Menschen gestorben, und es gibt einundsiebzig Verletzte.")
pl("And America? On Friday night the Senate voted yes, eighty-two to fourteen, and on Saturday Trump signed the law. He says: there'll be no shutdown. The money for the government lasts until the nineteenth of March.", "Und Amerika? Am Freitagabend hat der Senat mit zweiundachtzig zu vierzehn Stimmen zugestimmt, und am Samstag hat Trump das Gesetz unterschrieben. Er sagt: Es wird keinen Shutdown geben. Das Geld für die Regierung reicht bis zum neunzehnten März.")
pl("So the government stays open. The stable stays open too. Who asked? Nobody. But now you know.", "Die Regierung bleibt also offen. Der Stall bleibt auch offen. Wer hat gefragt? Niemand. Aber jetzt wissen Sie es.")
pl("Once more: Zelensky says yes to a ceasefire.", "Noch einmal: Selenskyj sagt Ja zu einem Waffenstillstand.")

# ---------------- today in history ----------------
en("Today in history: Abel Tasman sights New Zealand, 13 December 1642.")
spl("Today in history.", "Heute in der Geschichte.")
pl("The thirteenth of December, sixteen hundred and forty-two. Imagine: two small Dutch ships and a hundred and ten men. The captain is Abel Tasman.", "Der dreizehnte Dezember sechzehnhundertzweiundvierzig. Stellen Sie sich vor: zwei kleine holländische Schiffe und hundertzehn Männer. Der Kapitän ist Abel Tasman.")
pl("A hundred and ten men, two ships, no horse on board. That explains a lot.", "Hundertzehn Männer, zwei Schiffe, kein Pferd an Bord. Das erklärt vieles.")
pl("Around twelve o'clock noon Tasman sees a large land, high up: mountains. Today they are called the Southern Alps. That is New Zealand, probably near Punakaiki.", "Gegen zwölf Uhr mittags sieht Tasman ein großes Land, hoch oben: Berge. Heute heißen sie die Südalpen. Das ist Neuseeland, wahrscheinlich bei Punakaiki.")
pl("Tasman was the first European who saw New Zealand. He calls it Staten Landt.", "Tasman ist der erste Europäer gewesen, der Neuseeland gesehen hat. Er nennt es Staten Landt.")
pl("On the nineteenth of December, in Golden Bay, a Māori canoe rams a Dutch boat. Four Dutch sailors die.", "Am neunzehnten Dezember, in der Golden Bay, rammt ein Kanu von den Māori ein holländisches Boot. Vier holländische Seeleute sterben.")
pl("Later he tries to get water, but he never goes ashore in New Zealand.", "Später versucht er noch, Wasser zu holen, aber er geht in Neuseeland nie an Land.")
pl("Once more: in sixteen hundred and forty-two Abel Tasman was the first European who saw New Zealand.", "Noch einmal: Sechzehnhundertzweiundvierzig ist Abel Tasman der erste Europäer gewesen, der Neuseeland gesehen hat.")

# ---------------- good news ----------------
en("Good news: koalas escape a bushfire in Sydney's south-west.")
spl("And now, a good piece of news. From Sydney.", "Und jetzt eine gute Nachricht. Aus Sydney.")
pl("In the south-west of Sydney, near Campbelltown, there is a bushfire. More than eight hundred hectares have burned.", "Im Südwesten von Sydney, bei Campbelltown, gibt es ein Buschfeuer. Mehr als achthundert Hektar haben gebrannt.")
pl("On Thursday a koala fell from a tree in the fire. A photographer says: he was lost and confused.", "Am Donnerstag ist ein Koala im Feuer von einem Baum gefallen. Ein Fotograf sagt: Er war verloren und verwirrt.")
pl("But the koala saves itself: along a fence and up a tree. Before that, the firefighters put out the flames.", "Aber der Koala rettet sich: an einem Zaun entlang und auf einen Baum. Vorher hat die Feuerwehr die Flammen gelöscht.")
pl("The koala was in the fire, but the vets find no burns.", "Der Koala ist im Feuer gewesen, aber die Tierärzte finden keine Verbrennungen.")
pl("A koala falls from a tree and does not have a scratch. A jockey falls from a horse and talks about it for three weeks.", "Ein Koala fällt vom Baum und hat keinen Kratzer. Ein Jockey fällt vom Pferd und redet drei Wochen davon.")
pl("A helper runs to the fire. He tries to help a koala. Now a mother and her baby are back in the wild, safe and peaceful.", "Ein Helfer läuft zum Feuer. Er versucht, einem Koala zu helfen. Jetzt sind eine Mutter und ihr Baby wieder in der Natur, sicher und friedlich.")
pl("On Friday morning the group WIRES rescues a koala baby. It was separated from its mother.", "Am Freitagmorgen rettet die Gruppe WIRES ein Koala-Baby. Es war von seiner Mutter getrennt.")
pl("Once more: in the fire near Sydney helpers rescue koalas.", "Noch einmal: Im Feuer bei Sydney retten Helfer Koalas.")

# ---------------- grammar of the day: clock times ----------------
spl("The grammar of the day.", "Die Grammatik des Tages.")
en("Pattern of the day: clock times. Half past is 'halb' plus the NEXT hour: halb eins = 12:30.")
pl("The forecast for Canberra comes at seven past five. (5:07)", "Die Vorhersage für Canberra kommt um sieben nach fünf.")
pl("Around twelve o'clock the wind comes from the north-west.", "Gegen zwölf Uhr kommt der Wind aus dem Nordwesten.")
pl("The first vote in the Senate was at twelve thirty-five in the afternoon, American time. (12:35)", "Die erste Abstimmung im Senat war um fünf nach halb eins mittags, amerikanische Zeit.")
pl("When it is nine o'clock in the evening in Canberra, it is five o'clock in the morning in Miami.", "Wenn es in Canberra neun Uhr abends ist, ist es in Miami fünf Uhr morgens.")

# ---------------- Hörtest (exam ear) ----------------
spl("The exam ear.", "Der Hörtest.")
en("Exam ear. German only, one time. An announcement at a wildlife park. Listen for the time.")
pl("Listen carefully. Afterwards comes a question. Let's go!", "Hören Sie gut zu. Nachher kommt eine Frage. Los geht's!")
p1("Liebe Besucher, herzlich willkommen im Tierpark! Heute ist es sehr heiß.")
p1("Bitte trinken Sie genug Wasser. Wasser gibt es kostenlos am Eingang.")
p1("Achtung: Die Koala-Fütterung ist heute nicht um halb drei, sondern schon um Viertel nach zwei.")
p1("Die Fütterung ist hinter dem Café. Der Tierpark schließt heute um fünf Uhr.")
pl("Question: when is the koala feeding today?", "Frage: Wann ist die Koala-Fütterung heute?")
pl("Answer: at a quarter past two. Not at half past two. And the park closes at five o'clock. Were you right?", "Antwort: um Viertel nach zwei. Nicht um halb drei. Und der Tierpark schließt um fünf Uhr. Hatten Sie recht?")

# ---------------- recap ----------------
spl("In short.", "Kurz gesagt.")
pl("On Monday Australia remembers Bondi. Albanese is at the G20 in Miami.", "Am Montag erinnert sich Australien an Bondi. Albanese ist beim Gipfel in Miami.")
pl("Peter Swan says: the central bank printed the money. Now it must disappear again.", "Peter Swan sagt: Die Zentralbank hat das Geld gedruckt. Jetzt muss es wieder verschwinden.")
pl("Iran threatens a ban for two years. Oil has become cheaper, because the markets hope for peace.", "Der Iran droht mit einem Verbot für zwei Jahre. Öl ist billiger geworden, denn die Märkte hoffen auf Frieden.")
pl("Zelensky says yes to a ceasefire at Christmas. In America there is no shutdown.", "Selenskyj sagt Ja zu einem Waffenstillstand an Weihnachten. In Amerika gibt es keinen Shutdown.")
pl("And near Sydney helpers rescue koalas from the fire.", "Und bei Sydney retten Helfer Koalas aus dem Feuer.")

# ---------------- words of the day ----------------
spl("The words of the day. Let's go!", "Die Wörter des Tages. Los geht's!")
pl("to rescue, to save", "retten")
pl("On Friday morning the group WIRES rescues a koala baby.", "Am Freitagmorgen rettet die Gruppe WIRES ein Koala-Baby.")
pl("to lose", "verlieren")
pl("Woolworths is losing about one hundred and twenty million dollars a week.", "Woolworths verliert rund hundertzwanzig Millionen Dollar pro Woche.")
pl("to fall", "fallen")
pl("A koala falls from a tree and does not have a scratch.", "Ein Koala fällt vom Baum und hat keinen Kratzer.")
pl("to disappear", "verschwinden")
pl("Tankers that disappear from the radar run a serious risk.", "Tanker, die vom Radar verschwinden, gehen ein ernstes Risiko ein.")
pl("to imagine", "sich vorstellen")
pl("Imagine: two small ships and a hundred and ten men.", "Stellen Sie sich vor: zwei kleine Schiffe und hundertzehn Männer.")

# ---------------- close ----------------
pl("That was the news, straight from the horse's mouth. Goodbye, listeners. See you tomorrow.", "Das waren die Nachrichten, direkt vom Pferd. Auf Wiederhören, liebe Hörer. Bis morgen.")
p1pl("Now everything again, in German only.", "Jetzt alles noch einmal, nur auf Deutsch.")

JOB = "jobs/0113-news-2026-12-13.json"
job = {
 "type": "news", "lang": "de", "voice_de": "de_DE-thorsten-medium", "speed_de": 1.0,
 "date": "2026-12-13", "music": "v5",
 "title": "Ex Ōre Equī · Deutsch · Sonntag (Sun 13 Dec 2026)",
 "summary": ("Canberra: 15–39°, mostly sunny, 5% rain, NW 15–25 km/h around midday, SE late evening, fire danger High, UV 14 Extreme (BOM, issued 5:07 am). Monday 19–38°, partly cloudy, chance of an afternoon storm. "
             "Sydney 32 (partly cloudy), Melbourne ~30 (showers likely, Sat issue), Brisbane 31 (mostly sunny, Sat issue), Perth 27 (sunny, Sat issue), Adelaide 32 (partly cloudy), Hobart 27 (mostly sunny), Darwin 35 (showers likely). "
             "Australia: Albanese left Sat 12 Dec for the G20 in Miami (14–15 Dec), back Thu afternoon, misses the first anniversary of the Bondi Chanukah attack (Mon 14 Dec, National Day of Remembrance); bilateral with Modi, no formal bilateral with Trump; "
             "Julian Leeser: 'The Bondi attacks were our 9/11', 'You cannot imagine George W. Bush being away for the first anniversary of September 11'; Taylor: the anniversary 'enormously important'. "
             "MYEFO: four-year deficits ~$13.4bn worse; Chris Richardson on whether the savings are enough: 'No. Not even close.' Woolworths online still down Sat, analyst estimate ~A$120m lost revenue a week. "
             "Opinion: Peter Swan, 'Unprint the money' (The Spectator Australia): 2020–22 deficits $251bn, RBA bought $293bn of Commonwealth bonds; 'Inflation is a tax that no one legislates and no one admits to levying'; "
             "inflation 4.9%; plan: RBA sells $60bn of bonds a year while Canberra cuts spending by the same, inflation ~2% by end 2028; 'The money was printed in two years. It can be unprinted in a few more.' "
             "Iran: Persian Gulf Strait Authority: ships calling at Israeli ports from 1 Jan 2027 'will not be permitted to pass through the Strait of Hormuz for 24 months'; Ali Vaez (ICG): 'The 24-month horizon is the message'; "
             "IRGC: tankers that switch off transponders face 'a serious risk' of mines (claims of two tankers on mines unverified); CENTCOM: main routes 'remain clear', 4,000+ ships under US protection; "
             "Eisenkot's party: he would back a joint Israeli-American operation if ordered; Brent closed Fri $84.77 (−6.0%), lowest since August; Priyanka Sachdeva (Phillip Nova): 'pricing in the possibility of peace, not peace itself'. "
             "Ukraine: Zelensky–Trump call Fri, 'more than 50 minutes'; 'The American President proposed a ceasefire, and Ukraine supports it', 'A Christmas truce can be the beginning of peace', "
             "'We would really like to avoid having to return to war after this truce'; truce 31 Dec–2 Jan and 6–8 Jan, 24–26 Dec being considered (Trump); swap 1,702 each, 'the largest exchange of this war… We expect to carry it out soon'; "
             "Fri: strikes on a bus and a minibus in Zaporizhzhia, Zaporizhzhia region 27 dead / 71 hurt in a day (Kyiv Independent); night to Sat 12 Dec 151 drones, 134 downed. "
             "US: Senate passed the stopgap 82–14 Fri night; Trump signed Sat 12 Dec: 'There'll be no shutdown'; funding to 19 March 2027. "
             "Today in history: 13 Dec 1642, Abel Tasman (Heemskerck, Zeehaen, 110 men, left Batavia 14 Aug 1642) sights the Southern Alps near Punakaiki towards noon, names it Staten Landt; 19 Dec Golden Bay clash, four Dutch dead; no landing in NZ (NZHistory, Te Ara). "
             "Good news: koalas escape the St Helens Park fire (Sydney's south-west, 800+ ha): Thu 10 Dec a koala that fell from a tree escapes along a fence and up a tree, vets find no burns; Ricardo Carlo Lonza; a mother and joey safe in the wild; "
             "Fri morning WIRES rescues a joey separated from its mother (Camden wildlife hospital); RFS deputy captain Chris Wright: 'This is going to be a long campaign' (SMH, 11 Dec). "
             "Grammar of the day: clock times. Exam ear: a wildlife park announcement. Every line in English, then German; then all the German again. "
             "Sources: Bureau of Meteorology; WillyWeather; Yahoo News; The Nightly; SMH; G20 Research Group; Inside Canberra; InDaily; Express Gazette; Archyde; The Spectator Australia; The Defense Post; HNGN; Iran International; mlq.ai; EnergyNow; "
             "president.gov.ua; Tribune India; Al Jazeera; Kyiv Independent; h.ua; Ukrinform; Fox News; NBC; NZHistory; Te Ara."),
 "lines": L,
}

# target words: NO card first answered on the 4 am days 12–13 Dec (his last answer 12 Dec 15:41), so his 15 most missed cards of the last 7 days.
TARGETS = {
 "verlieren": r"\b(verlier\w*|verliert|verloren)\b", "retten": r"\b(rett(e|en|et|est|t)|gerettet)\b", "ist gewesen": r"\bgewesen\b",
 "verschwinden": r"\b(verschwind\w*|verschwunden)\b", "sich vorstellen": r"\b(stell\w*|vorstellen)\b[^.:]*\bvor\b|\bvorstellen\b",
 "nachher": r"\bnachher\b", "das Risiko": r"\brisiko\b", "fallen": r"\b(f[aä]llt|fallen|gefallen)\b",
 "sich erinnern": r"\berinner\w*\b", "vorher": r"\bvorher\b", "reichen": r"\b(reich(t|en|e)|gereicht)\b",
 "friedlich": r"\bfriedlich\w*", "denn": r"\bdenn\b", "versuchen": r"\b(versuch\w*)\b", "ist geworden": r"\bgeworden\b", }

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
