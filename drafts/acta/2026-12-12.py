# Ex Ōre Equī · Deutsch · Samstag 12 Dezember 2026. Free voices (Jenny + Thorsten). English → German on every line, then all the German again.
# Level: from 11 Dec = A2 (wenn, relative clauses, werden future). Grammar of the day (Saturday): separable verbs.
# Sources (read 12 Dec 2026, early morning, Canberra): Bureau of Meteorology place pages (MS25 Canberra, Port Melbourne, New Town, Marrara) +
# WillyWeather (Brisbane Airport, Mount Hawthorn, West Beach) · FXStreet, SBS, The Brief, Crikey, The Nightly, Politico (via NewsBreak), Kalkine Media,
# Inside Retail (Australia) · The Spectator Australia (opinion) · Al Jazeera, TASS, IranWire, The National, Yahoo Finance, Daily Caller, Times of Israel (Iran, Israel) ·
# Ukrinform, Al Jazeera, Yahoo/Independent, Axios, Interfax-Ukraine, KSAT, US News America, PBS (Ukraine, US) · history.com, heritage.nf.ca, ETHW,
# Museum of the History of Science Oxford (history) · Australian Dog Lover (good news).
import json, re
L = []
def en(t): L.append(['en', t])
def p1(t): L.append(['p1', t])
def pl(e, t): L.append(['pl', e, t])
def spl(e, t): L.append(['spl', e, t])
def p1pl(e, t): L.append(['p1pl', e, t])

# ---------------- opening ----------------
spl("Hello, listeners. This is the news, straight from the horse's mouth.", "Hallo, liebe Hörer. Hier sind die Nachrichten, direkt vom Pferd.")
pl("Today is Saturday, the twelfth of December, 2026.", "Heute ist Samstag, der zwölfte Dezember zweitausendsechsundzwanzig.")
pl("First the weather. Then Australia: the budget update is here. And an opinion.", "Zuerst das Wetter. Dann Australien: Das Budget-Update ist da. Und eine Meinung.")
pl("Then the world: Iran, Israel and Ukraine. Trump talks with Putin on the phone.", "Dann die Welt: der Iran, Israel und die Ukraine. Trump telefoniert mit Putin.")
pl("Then today in history: a signal over the sea. And a man and his dog. Let's go!", "Dann Heute in der Geschichte: ein Signal über das Meer. Und ein Mann und sein Hund. Los geht's!")

# ---------------- weather ----------------
en("Weather. Canberra: 13 to 34, fire danger high. Sunday 15 to 39.")
spl("The weather.", "Das Wetter.")
pl("Today in Canberra early in the morning there is fog, then the sun shines. In the morning thirteen degrees, in the afternoon thirty-four degrees.", "Heute gibt es in Canberra früh am Morgen Nebel, dann scheint die Sonne. Am Morgen dreizehn Grad, am Nachmittag vierunddreißig Grad.")
pl("The chance of rain is five per cent. So: practically no rain.", "Die Regenchance ist fünf Prozent. Also: praktisch kein Regen.")
pl("At midday the wind comes from the west and north-west: fifteen to twenty-five kilometres an hour.", "Am Mittag kommt der Wind aus dem Westen und Nordwesten: fünfzehn bis fünfundzwanzig Kilometer pro Stunde.")
pl("The weather service warns: the fire danger is high.", "Der Wetterdienst warnt: Die Feuergefahr ist hoch.")
pl("Tomorrow, Sunday: fifteen to thirty-nine degrees. Thirty-nine!", "Morgen, am Sonntag: fünfzehn bis neununddreißig Grad. Neununddreißig!")
pl("At thirty-nine degrees every stable has three rules: no blanket, no rider, no questions.", "Bei neununddreißig Grad hat jeder Stall drei Regeln: keine Decke, kein Reiter, keine Fragen.")
pl("In Melbourne thirty degrees and a few clouds. In Brisbane thirty-one degrees and sun, but in the evening perhaps a thunderstorm.", "In Melbourne dreißig Grad und ein paar Wolken. In Brisbane einunddreißig Grad und Sonne, aber am Abend vielleicht ein Gewitter.")
pl("In Perth twenty-six degrees and a few clouds. In Adelaide thirty-six degrees and sun.", "In Perth sechsundzwanzig Grad und ein paar Wolken. In Adelaide sechsunddreißig Grad und Sonne.")
pl("In Hobart twenty-five degrees and clouds. And in Darwin, in the north, thirty-five degrees, and the chance of rain is seventy per cent.", "In Hobart fünfundzwanzig Grad und Wolken. Und in Darwin, im Norden, fünfunddreißig Grad, und die Regenchance ist siebzig Prozent.")

# ---------------- Australia ----------------
en("Australia. The budget update: deficit $25.1bn this year, bigger deficits over four years.")
spl("Australia.", "Australien.")
pl("Yesterday we said: today the budget update comes. Today: it is here. And here are the details.", "Gestern haben wir gesagt: Heute kommt das Budget-Update. Heute: Es ist da. Und hier sind die Details.")
pl("This year the deficit is twenty-five point one billion dollars. In May it was thirty-one point five billion.", "In diesem Jahr ist das Defizit fünfundzwanzig Komma eins Milliarden Dollar. Im Mai waren es einunddreißig Komma fünf Milliarden.")
pl("But over four years the deficits are thirteen point five billion dollars bigger than in May.", "Aber über vier Jahre sind die Defizite dreizehn Komma fünf Milliarden Dollar größer als im Mai.")
pl("The debt of the state grows to one point two seven trillion dollars by the end of the decade.", "Die Schulden vom Staat wachsen bis zum Ende vom Jahrzehnt auf eins Komma zwei sieben Billionen Dollar.")
pl("Treasurer Jim Chalmers says: this is the biggest ever net saving in a budget update.", "Finanzminister Jim Chalmers sagt: Das ist die größte Netto-Einsparung in einem Budget-Update aller Zeiten.")
pl("The minister means thirteen point two billion dollars over four years. But this year only three hundred million. That is practically nothing.", "Der Minister meint dreizehn Komma zwei Milliarden Dollar über vier Jahre. Aber in diesem Jahr nur dreihundert Millionen. Das ist praktisch nichts.")
pl("The press writes: most of the savings come after the election in twenty twenty-eight.", "Die Presse schreibt: Die meisten Einsparungen kommen nach der Wahl zweitausendachtundzwanzig.")
pl("The biggest cuts: nine point three billion for roads and railways, and the government stops twenty-two projects. The disability scheme NDIS gets three point eight billion less.", "Die größten Kürzungen: neun Komma drei Milliarden für Straßen und Bahnen, und die Regierung stoppt zweiundzwanzig Projekte. Das Behindertenprogramm NDIS kriegt drei Komma acht Milliarden weniger.")
pl("How does the opposition react? Opposition leader Angus Taylor says: this is an absolute farce. The treasurer is cooking the books again.", "Wie reagiert die Opposition? Oppositionsführer Angus Taylor sagt: Das ist eine absolute Farce. Der Finanzminister frisiert schon wieder die Zahlen.")
pl("A sack of oats today is better than ten sacks after the election.", "Ein Sack Hafer heute ist besser als zehn Säcke nach der Wahl.")
pl("Once more: thirteen point two billion in savings, but bigger deficits.", "Noch einmal: dreizehn Komma zwei Milliarden Einsparungen, aber größere Defizite.")

# ---------------- cyber ----------------
en("Cyber: Woolworths online still down. Now Bunnings too.")
pl("And Woolworths? On Friday the website and the app were still closed.", "Und Woolworths? Am Freitag waren die Webseite und die App immer noch zu.")
pl("And now Bunnings too: hackers have the data of about seventy thousand customers and suppliers. Names, emails, phone numbers.", "Und jetzt auch Bunnings: Hacker haben die Daten von rund siebzigtausend Kunden und Lieferanten. Namen, E-Mails, Telefonnummern.")
pl("Woolworths, the post, the bank, now Bunnings. Tonight we lock our stable door. Twice.", "Woolworths, die Post, die Bank, jetzt Bunnings. Heute Abend schließen wir unsere Stalltür ab. Zweimal.")

# ---------------- opinion ----------------
en("Opinion: John Humphreys, The Spectator Australia.")
spl("Now: an opinion.", "Jetzt: eine Meinung.")
pl("This is the opinion of John Humphreys in The Spectator Australia. His article is called: putting the government on a diet.", "Das ist die Meinung von John Humphreys im Spectator Australia. Sein Artikel heißt: Die Regierung auf Diät setzen.")
pl("Humphreys warns: the government should stop new spending. Our view: the state is always hungry. So are we, by the way.", "Humphreys warnt: Die Regierung soll neue Ausgaben stoppen. Unsere Meinung: Der Staat ist immer hungrig. Wir übrigens auch.")
pl("In his article he counts: in under two years about five hundred and sixty new spending measures.", "In seinem Artikel zählt er: In weniger als zwei Jahren rund fünfhundertsechzig neue Ausgaben.")
pl("They cost twenty-five point seven billion dollars this year alone. Without them the May deficit would be only about five point seven billion.", "Sie kosten allein in diesem Jahr fünfundzwanzig Komma sieben Milliarden Dollar. Ohne sie wäre das Defizit vom Mai nur rund fünf Komma sieben Milliarden.")
pl("Humphreys writes: this is not a slash and burn suggestion.", "Humphreys schreibt: Das ist kein Vorschlag zum Kahlschlag.")
pl("But: history suggests that politicians find it impossible.", "Aber: Die Geschichte zeigt, dass Politiker das unmöglich finden.")
pl("A diet that only starts after the election. And after Easter. And after the next election. Every horse knows this diet.", "Eine Diät, die erst nach der Wahl anfängt. Und nach Ostern. Und nach der nächsten Wahl. Jedes Pferd kennt diese Diät.")

# ---------------- Iran + Israel ----------------
en("Iran: a new Hormuz ban from 1 January. Brent about $85.")
spl("The world. First, Iran.", "Die Welt. Zuerst der Iran.")
pl("Yesterday we said: the blockade has stopped thirty-five billion dollars of oil sales. Today: Iran announces a new ban.", "Gestern haben wir gesagt: Die Blockade hat fünfunddreißig Milliarden Dollar Ölverkäufe gestoppt. Heute: Der Iran meldet ein neues Verbot.")
pl("From the first of January Iran wants to bar ships that dock in Israeli ports from the Strait of Hormuz. For up to twenty-four months.", "Ab dem ersten Januar will der Iran Schiffe, die in israelischen Häfen anlegen, aus der Straße von Hormus ausschließen. Bis zu vierundzwanzig Monate lang.")
pl("On Friday the USA and Israel had not reacted yet.", "Am Freitag haben die USA und Israel noch nicht reagiert.")
pl("And the Revolutionary Guard says: two tankers hit mines and are burning. Nobody has officially confirmed that. No names, no details.", "Und die Revolutionsgarde sagt: Zwei Tanker sind auf Minen gelaufen und brennen. Das hat niemand offiziell bestätigt. Keine Namen, keine Details.")
pl("Two tankers burn, says the Guard. Which ones? A secret. Very practical.", "Zwei Tanker brennen, sagt die Garde. Welche? Ein Geheimnis. Sehr praktisch.")
pl("And Israel has a new prime minister: Gadi Eisenkot. Netanyahu wants to bring the new government down quickly.", "Und Israel hat einen neuen Ministerpräsidenten: Gadi Eisenkot. Netanjahu will die neue Regierung schnell stürzen.")
pl("The oil price reacts: on Friday a barrel of Brent cost about eighty-five dollars. That is five per cent less.", "Der Ölpreis reagiert: Am Freitag hat ein Barrel Brent rund fünfundachtzig Dollar gekostet. Das ist fünf Prozent weniger.")
pl("The oil price falls. The price of a sack of oats, sadly, does not.", "Der Ölpreis fällt. Der Preis für einen Sack Hafer leider nicht.")
pl("Once more: Iran wants to bar ships that dock in Israel.", "Noch einmal: Der Iran will Schiffe ausschließen, die in Israel anlegen.")

# ---------------- Ukraine + Trump/Putin + US ----------------
en("Ukraine. Trump: Putin agrees to a holiday ceasefire and a prisoner swap.")
spl("Now Ukraine.", "Jetzt die Ukraine.")
pl("Yesterday we said: Putin says: we have the initiative. Today: Trump talks with Putin on the phone.", "Gestern haben wir gesagt: Putin sagt: Wir haben die Initiative. Heute: Trump telefoniert mit Putin.")
pl("They talk for forty-five minutes. Then Trump writes: Putin agreed to a holiday ceasefire, from the thirty-first of December to the second of January.", "Sie sprechen fünfundvierzig Minuten. Dann schreibt Trump: Putin hat einen Feiertags-Waffenstillstand akzeptiert, vom einunddreißigsten Dezember bis zum zweiten Januar.")
pl("And Trump also writes: a prisoner swap, three thousand four hundred and four prisoners, one thousand seven hundred and two from each side.", "Und Trump schreibt auch: ein Gefangenenaustausch, dreitausendvierhundertvier Gefangene, eintausendsiebenhundertzwei von jeder Seite.")
pl("Putin's adviser, Ushakov, says: the swap is perhaps on the fifteenth and sixteenth of December. But Ukraine has not officially confirmed the details. Nothing is definite yet.", "Der Berater von Putin, Uschakow, sagt: Der Austausch ist vielleicht am fünfzehnten und sechzehnten Dezember. Aber die Ukraine hat die Details nicht offiziell bestätigt. Noch ist nichts definitiv.")
pl("Forty-five minutes on the phone. A horse says everything in one second: it neighs. Sadly nobody understands it.", "Fünfundvierzig Minuten am Telefon. Ein Pferd sagt alles in einer Sekunde: Es wiehert. Leider versteht es niemand.")
pl("And the night before? Russia sent thirty-six missiles and a hundred and fifty-eight drones. The air force stopped thirty-four missiles and a hundred and thirty drones.", "Und die Nacht davor? Russland hat sechsunddreißig Raketen und hundertachtundfünfzig Drohnen geschickt. Die Luftwaffe hat vierunddreißig Raketen und hundertdreißig Drohnen gestoppt.")
pl("Six people died: in the Kyiv region, in Dnipro, and in Sumy, in the north. In Kherson a power station is burning.", "Sechs Menschen sind gestorben: in der Region Kiew, in Dnipro und in Sumy, im Norden. In Cherson brennt ein Kraftwerk.")
pl("Zelensky warns: Russia believes that the winter can help it.", "Selenskyj warnt: Russland glaubt, dass der Winter ihm helfen kann.")
pl("In America the Senate voted in a first vote: eighty-five to fourteen. The money for the government will probably last until the nineteenth of March. That is not official yet.", "In Amerika hat der Senat in einer ersten Abstimmung fünfundachtzig zu vierzehn gestimmt. Das Geld für die Regierung reicht wohl bis zum neunzehnten März. Das ist noch nicht offiziell.")
pl("Once more: Trump says: Putin accepts a ceasefire at New Year.", "Noch einmal: Trump sagt: Putin akzeptiert einen Waffenstillstand an Neujahr.")

# ---------------- today in history ----------------
en("Today in history: Marconi's signal across the Atlantic, 1901.")
spl("Today in history.", "Heute in der Geschichte.")
pl("The twelfth of December, nineteen hundred and one. Guglielmo Marconi is twenty-seven years old. He is Italian.", "Der zwölfte Dezember neunzehnhunderteins. Guglielmo Marconi ist siebenundzwanzig Jahre alt. Er ist Italiener.")
pl("He wants to send a signal over the Atlantic, without a wire. From Cornwall in England to Newfoundland, in the north of America.", "Er will ein Signal über den Atlantik schicken, ohne Kabel. Von Cornwall in England nach Neufundland, im Norden von Amerika.")
pl("Many people say: impossible. The Earth is round.", "Viele Leute sagen: unmöglich. Die Erde ist rund.")
pl("On Signal Hill the wind is strong. The balloon does not work. A kite flies away. The second kite holds the aerial wire, a hundred and fifty metres long.", "Auf dem Signal Hill ist der Wind stark. Mit dem Ballon klappt es nicht. Ein Drachen fliegt weg. Der zweite Drachen hält den Antennendraht, hundertfünfzig Meter lang.")
pl("At half past twelve Marconi listens carefully. And he hears it: three short dots. That is the letter S, in Morse code.", "Um halb eins hört Marconi genau zu. Und er hört es: drei kurze Punkte. Das ist der Buchstabe S, im Morsecode.")
pl("Three dots. No hello, no how are you. Very British. But he is Italian.", "Drei Punkte. Kein Hallo, kein Wie geht's. Sehr britisch. Aber er ist Italiener.")
pl("For many people that is like magic. But it is not magic. It is radio.", "Für viele Leute ist das wie Magie. Aber es ist keine Magie. Es ist Radio.")
pl("Once more: in nineteen hundred and one the first radio signal crossed the Atlantic.", "Noch einmal: Neunzehnhunderteins ist das erste Funksignal über den Atlantik gekommen.")

# ---------------- good news ----------------
en("Good news: Denis and his dog Roughy, Melbourne.")
spl("And now, a good piece of news. From Melbourne.", "Und jetzt eine gute Nachricht. Aus Melbourne.")
pl("This is Denis. He lives in Melbourne. And this is Roughy, his cattle dog, black and brown.", "Das ist Denis. Er wohnt in Melbourne. Und das ist Roughy, sein Hütehund, schwarz und braun.")
pl("Roughy has the name of a football star: Jarryd Roughead. Denis lost his home, and in his new room dogs were not allowed.", "Roughy hat den Namen von einem Football-Star: Jarryd Roughead. Denis hat seine Wohnung verloren, und in seinem neuen Zimmer waren Hunde verboten.")
pl("The charity Pets of the Homeless helped. A foster carer, Justine, looked after Roughy. Denis visited him every month.", "Die Hilfsorganisation Pets of the Homeless hat geholfen. Eine Pflegerin, Justine, hat sich um Roughy gekümmert. Denis hat ihn jeden Monat besucht.")
pl("In December Denis moves into a new home. And dogs are allowed there.", "Im Dezember zieht Denis in eine neue Wohnung ein. Und dort sind Hunde erlaubt.")
pl("On Monday, after nearly a year, Roughy came home. Denis says: he's not just my dog, he's my family.", "Am Montag, nach fast einem Jahr, ist Roughy nach Hause gekommen. Denis sagt: Er ist nicht nur mein Hund, er ist meine Familie.")
pl("A dog with the name of a football star. A horse with the name of a football star? We know none. Not yet.", "Ein Hund mit dem Namen von einem Football-Star. Ein Pferd mit dem Namen von einem Football-Star? Kennen wir keins. Noch nicht.")
pl("Once more: Denis and Roughy are together again, just before Christmas.", "Noch einmal: Denis und Roughy sind wieder zusammen, kurz vor Weihnachten.")

# ---------------- grammar of the day: separable verbs ----------------
spl("The grammar of the day.", "Die Grammatik des Tages.")
en("Pattern of the day: separable verbs: the small front part goes to the end of the sentence.")
pl("The swap perhaps takes place on the fifteenth and sixteenth of December. (stattfinden)", "Der Austausch findet vielleicht am fünfzehnten und sechzehnten Dezember statt.")
pl("The ceasefire starts on the thirty-first of December. (anfangen)", "Der Waffenstillstand fängt am einunddreißigsten Dezember an.")
pl("From January Iran bars some ships. (ausschließen)", "Ab Januar schließt der Iran manche Schiffe aus.")
pl("Woolworths does not open its online shop again yet. (aufmachen)", "Woolworths macht den Online-Shop noch nicht wieder auf.")
pl("Tonight we lock the stable door. (abschließen)", "Heute Abend schließen wir die Stalltür ab.")
pl("A kite flies away. (wegfliegen)", "Ein Drachen fliegt weg.")
pl("Marconi listens carefully. (zuhören)", "Marconi hört genau zu.")
pl("Denis moves into a new home. (einziehen)", "Denis zieht in eine neue Wohnung ein.")

# ---------------- Hörtest (exam ear) ----------------
spl("The exam ear.", "Der Hörtest.")
en("Exam ear. German only, one time. A radio spot. Listen for the price.")
pl("Listen carefully. Afterwards comes a question. Let's go!", "Hören Sie gut zu. Nachher kommt eine Frage. Los geht's!")
p1("Achtung, liebe Hörer! Der Weihnachtsmarkt am Rathausplatz macht am Freitag auf.")
p1("Er ist jeden Tag von vier Uhr bis halb zehn offen.")
p1("Am Samstag um sechs Uhr kommt der Nikolaus und bringt Schokolade für die Kinder mit.")
p1("Ein Becher Glühwein kostet vier Euro fünfzig, ein Kinderpunsch drei Euro.")
p1("Der Eintritt ist frei. Wir freuen uns auf Sie!")
pl("Question: how much does a cup of mulled wine cost?", "Frage: Wie viel kostet ein Becher Glühwein?")
pl("Answer: four euros fifty. The children's punch costs three euros, and the entry is free. Were you right?", "Antwort: vier Euro fünfzig. Der Kinderpunsch kostet drei Euro, und der Eintritt ist frei. Hatten Sie recht?")

# ---------------- recap ----------------
spl("In short.", "Kurz gesagt.")
pl("The budget update is here: thirteen point two billion in savings, but bigger deficits. Taylor says: a farce.", "Das Budget-Update ist da: dreizehn Komma zwei Milliarden Einsparungen, aber größere Defizite. Taylor sagt: eine Farce.")
pl("Iran wants to bar ships that dock in Israel. The oil price falls to about eighty-five dollars.", "Der Iran will Schiffe ausschließen, die in Israel anlegen. Der Ölpreis fällt auf rund fünfundachtzig Dollar.")
pl("Trump says: Putin accepts a ceasefire at New Year. Nothing is definite yet.", "Trump sagt: Putin akzeptiert einen Waffenstillstand an Neujahr. Noch ist nichts definitiv.")
pl("And Roughy is home again, with Denis.", "Und Roughy ist wieder zu Hause, bei Denis.")

# ---------------- words of the day ----------------
spl("The words of the day. Let's go!", "Die Wörter des Tages. Los geht's!")
pl("the signal", "das Signal")
pl("He wants to send a signal over the Atlantic.", "Er will ein Signal über den Atlantik schicken.")
pl("the magic", "die Magie")
pl("For many people that is like magic.", "Für viele Leute ist das wie Magie.")
pl("to react", "reagieren")
pl("How does the opposition react?", "Wie reagiert die Opposition?")
pl("to accept", "akzeptieren")
pl("The opposition does not accept the numbers.", "Die Opposition akzeptiert die Zahlen nicht.")
pl("to warn", "warnen")
pl("The weather service warns: the fire danger is high.", "Der Wetterdienst warnt: Die Feuergefahr ist hoch.")
pl("to burn", "brennen")
pl("In Kherson a power station is burning.", "In Cherson brennt ein Kraftwerk.")
pl("the article", "der Artikel")
pl("His article is called: putting the government on a diet.", "Sein Artikel heißt: Die Regierung auf Diät setzen.")
pl("hungry", "hungrig")
pl("The state is always hungry.", "Der Staat ist immer hungrig.")
pl("definitely, final", "definitiv")
pl("Nothing is definite yet.", "Noch ist nichts definitiv.")
pl("officially", "offiziell")
pl("Nobody has officially confirmed that.", "Das hat niemand offiziell bestätigt.")

# ---------------- close ----------------
pl("That was the news, straight from the horse's mouth. Goodbye, listeners. See you tomorrow.", "Das waren die Nachrichten, direkt vom Pferd. Auf Wiederhören, liebe Hörer. Bis morgen.")
p1pl("Now everything again, in German only.", "Jetzt alles noch einmal, nur auf Deutsch.")

JOB = "jobs/0112-news-2026-12-12.json"
job = {
 "type": "news", "lang": "de", "voice_de": "de_DE-thorsten-medium", "speed_de": 1.0,
 "date": "2026-12-12", "music": "v5",
 "title": "Ex Ōre Equī · Deutsch · Samstag (Sat 12 Dec 2026)",
 "summary": ("Canberra: 13–34°, fog early then mostly sunny, 5% rain, W–NW 15–25 km/h around midday, fire danger High (BOM, issued 4:28 am). Sunday 15–39°, mostly sunny. "
             "Melbourne 30 (partly cloudy), Brisbane 31 (mostly sunny, storm chance late), Perth 26 (partly cloudy), Adelaide 36 (sunny), Hobart 25 (cloudy), Darwin 35 (70% showers). Sydney left out (no 12 Dec issue found). "
             "Australia: MYEFO (Fri 11 Dec): 2026-27 deficit $25.1bn (May $31.5bn); four-year deficits $13.5bn worse than May; peak $46.6bn in 2028-29; gross debt to $1.27 trillion by the end of the decade; "
             "net savings $13.2bn over four years, only $300m this year; most savings after the 2028 election (Politico); cuts: infrastructure $9.3bn (22 projects), NDIS $3.8bn, home batteries $3.2bn, consultants $2bn; "
             "Chalmers: 'the biggest ever net save delivered in a mid-year update'; Taylor: 'an absolute farce, this is another attempt from the Treasurer to cook the books' (The Nightly). "
             "Woolworths online still offline Fri, Slater and Gordon examining a class action; Bunnings breach ~70,000 customers and suppliers. "
             "Opinion: John Humphreys, 'Putting the government on a diet' (The Spectator Australia, 11 Dec): ~560 new spending measures in under two years cost $25.7bn in 2026-27; without them the $31.5bn deficit ~$5.7bn; "
             "'This is not a slash and burn suggestion'; 'history suggests that politicians find it impossible'. "
             "Iran: Iran's strait authority (Fri): from 1 Jan 2027 ships calling at Israeli ports barred from Hormuz for up to 24 months, Israel-linked ships barred outright; no US/Israeli response at publication (Al Jazeera); "
             "IRGC: two tankers hit mines and caught fire, no ships named (unverified; JMIC: not confirmed); House war-powers resolution 213–208 Thu (concurrent, not binding); "
             "Eisenkot sworn in as PM Thu night, Netanyahu vows to topple the government; Brent ~$85.50 (−5.2%) Fri morning US time. "
             "Ukraine: Trump after a 45-minute call with Putin (Fri): 'He agreed to a Holiday Ceasefire from December 31st through January 2nd', second pause 6–8 Jan, swap of 3,404 prisoners (1,702 each); "
             "Ushakov: swap tentatively 15–16 Dec; Ukrainian officials had not confirmed (Axios, Interfax-Ukraine); night to Thu 11 Dec: 3 ballistic + 33 Kh-101 missiles and 158 drones, 34 missiles and 130 drones downed (Ukrinform); "
             "6 dead (Kyiv region 2, Dnipro 2, Sumy 2), Kherson thermal plant hit and on fire (Al Jazeera); Zelensky: 'Russia believes winter can help it'. "
             "US: Senate 85–14 Fri on the House stopgap (to 19 March); final passage not confirmed at writing. "
             "Today in history: 12 Dec 1901 Marconi receives the Morse letter S (three dots) at Signal Hill, St John's, Newfoundland, sent from Poldhu, Cornwall; balloon failed, a kite blew away, a second kite held ~500 ft of aerial; "
             "signals at 12:30, 1:10 and 2:20; doubters: the Earth's curve limits signals to ~200 miles; Nobel Prize 1909 (history.com, heritage.nf.ca, ETHW, MHS Oxford). "
             "Good news: Denis and his cattle dog Roughy (named after Jarryd Roughead), Melbourne; Pets of the Homeless Safe Shelter, foster carer Justine, monthly visits; pet-friendly home in December; reunited Mon 7 Dec after nearly a year; "
             "'He's not just my dog, he's my family' (Australian Dog Lover, 9 Dec). "
             "Grammar of the day: separable verbs. Exam ear: a radio spot for a Christmas market. Every line in English, then German; then all the German again. "
             "Sources: Bureau of Meteorology; WillyWeather; FXStreet; SBS; The Brief; Crikey; The Nightly; Politico; Kalkine Media; Inside Retail; The Spectator Australia; Al Jazeera; TASS; IranWire; The National; Yahoo Finance; "
             "Daily Caller; Times of Israel; Ukrinform; Axios; Interfax-Ukraine; KSAT; US News America; PBS; history.com; heritage.nf.ca; ETHW; MHS Oxford; Australian Dog Lover."),
 "lines": L,
}

# target words: cards first answered on the 4 am days 11–12 Dec (75, all on 11 Dec, mostly cognates). 20 that fit today's stories.
TARGETS = {
 "das Signal": r"\bsignal\w*", "die Magie": r"\bmagie\b", "reagieren": r"\b(reagier\w*)\b", "akzeptieren": r"\bakzeptier\w*",
 "warnen": r"\b(warn(e|en|t|st)|gewarnt)\b", "brennen": r"\b(brenn\w*|gebrannt)\b", "der Sack": r"\b(sack|säcke)\b",
 "hungrig": r"\bhungrig\w*", "definitiv": r"\bdefinitiv\w*", "offiziell": r"\boffiziell\w*", "stoppen": r"\b(stopp\w*|gestoppt)\b",
 "der Staat": r"\b(staat|staates|staaten)\b|\bvom staat\b", "praktisch": r"\bpraktisch\w*", "das Detail": r"\bdetails?\b",
 "der Norden": r"\bnorden\b", "der Artikel": r"\bartikel\b", }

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
