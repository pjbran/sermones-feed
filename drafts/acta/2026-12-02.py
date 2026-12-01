# Ex Ōre Equī · Deutsch · Mittwoch 2 Dezember 2026. Free voices (Jenny + Thorsten). English → German on every line, then all the German again.
# Level: week 1 = A1 (main clauses, present tense; past only war/hatte). Grammar of the day (Wednesday): the past with sein (ist gelaufen, sind gefallen).
# Sources (read 2 Dec 2026, early morning, Canberra): Bureau of Meteorology place pages (Russell, Newtown, Hampton, Kedron, Como, Walkerville,
# Kingston, Berrimah) · ABC 1 Dec (house prices; Victoria results; Sandell; markets blog), Reuters via Yahoo Finance, AAP via Michael West and Yahoo,
# The Nightly, Daily Telegraph via Newsbeep, CommBank, ABS release calendar (Australia) · Iran International (WSJ report), Asharq Al-Awsat,
# Euronews, Yahoo News, Reuters via Investing.com, UPI (Iran, oil) · RTÉ, ARY News/Reuters, Breitbart (Spain) · LB.ua, ABC News/AP, Yahoo/Reuters
# (Ukraine) · Victoria News / Goldstream Gazette (good news, Canada).
import json, re
L = []
def en(t): L.append(['en', t])
def p1(t): L.append(['p1', t])
def pl(e, t): L.append(['pl', e, t])
def spl(e, t): L.append(['spl', e, t])
def p1pl(e, t): L.append(['p1pl', e, t])

# ---------------- opening ----------------
spl("Hello, listeners. This is the news, straight from the horse's mouth.", "Hallo, liebe Hörer. Hier sind die Nachrichten, direkt vom Pferd.")
pl("Today is Wednesday, the second of December, 2026.", "Heute ist Mittwoch, der zweite Dezember zweitausendsechsundzwanzig.")
pl("First the weather. After that Australia: house prices fall, and fast.", "Zuerst das Wetter. Danach Australien: Die Hauspreise fallen, und zwar schnell.")
pl("Then the world: Iran, Spain and Ukraine.", "Dann die Welt: der Iran, Spanien und die Ukraine.")
pl("Then a good piece of news, from Canada. After that the grammar of the day and the words of the day.", "Dann eine gute Nachricht, aus Kanada. Danach die Grammatik des Tages und die Wörter des Tages.")

# ---------------- weather ----------------
en("The weather. Canberra today: 12 to 30, mostly sunny, windy. Thursday: 14 to 34, mostly sunny.")
spl("The weather.", "Das Wetter.")
pl("Today in Canberra: a few clouds, but mostly sun.", "Heute in Canberra: ein paar Wolken, aber meistens Sonne.")
pl("In the morning twelve degrees, in the afternoon thirty degrees. It probably does not rain.", "Am Morgen zwölf Grad, am Nachmittag dreißig Grad. Es regnet wohl nicht.")
pl("The wind comes from the north-west: up to forty kilometres an hour. In the evening the wind becomes weak.", "Der Wind kommt aus dem Nordwesten: bis zu vierzig Kilometer pro Stunde. Am Abend wird der Wind schwach.")
pl("Tomorrow, Thursday, it gets hot: fourteen to thirty-four degrees. Mostly sun. Perhaps a shower, but probably not.", "Morgen, am Donnerstag, wird es heiß: vierzehn bis vierunddreißig Grad. Meistens Sonne. Vielleicht ein Schauer, aber wohl nicht.")
pl("Thirty-four degrees. A good day for shade. And for a hat with two holes for the ears.", "Vierunddreißig Grad. Ein guter Tag für Schatten. Und für einen Hut mit zwei Löchern für die Ohren.")
pl("In Sydney thirty-two degrees and mostly sun.", "In Sydney zweiunddreißig Grad und meistens Sonne.")
pl("In Melbourne thirty-one degrees, sun and a lot of wind.", "In Melbourne einunddreißig Grad, Sonne und viel Wind.")
pl("In Brisbane twenty-eight degrees and a few clouds.", "In Brisbane achtundzwanzig Grad und ein paar Wolken.")
pl("In Perth twenty-seven degrees and sun.", "In Perth siebenundzwanzig Grad und Sonne.")
pl("In Adelaide thirty-two degrees and sun.", "In Adelaide zweiunddreißig Grad und Sonne.")
pl("In Hobart twenty-one degrees and showers. Unfortunately.", "In Hobart einundzwanzig Grad und Schauer. Leider.")
pl("In Darwin thirty-six degrees. Perhaps a shower or two.", "In Darwin sechsunddreißig Grad. Vielleicht ein oder zwei Schauer.")

# ---------------- Australia ----------------
en("Australia. House prices fall 1.7% in November, the steepest slide on Cotality's records. Victoria: the Greens set to be the opposition.")
spl("Australia.", "Australien.")
pl("Today first the houses. House prices in Australia are falling, and they are falling fast.", "Heute zuerst die Häuser. Die Hauspreise in Australien fallen, und sie fallen schnell.")
pl("The firm Cotality says: in November minus one point seven per cent. In three months minus four point five per cent.", "Die Firma Cotality sagt: im November minus eins Komma sieben Prozent. In drei Monaten minus vier Komma fünf Prozent.")
pl("In one year minus five point eight per cent. Cotality says: that is the biggest fall in its numbers, and the numbers begin in the 1980s.", "In einem Jahr minus fünf Komma acht Prozent. Cotality sagt: Das ist der größte Rückgang in ihren Zahlen, und die Zahlen beginnen in den Achtzigerjahren.")
pl("The middle house price is now about eight hundred and sixty-eight thousand dollars. In April it was about nine hundred and forty-nine thousand.", "Der mittlere Hauspreis ist jetzt etwa achthundertachtundsechzigtausend Dollar. Im April war er etwa neunhundertneunundvierzigtausend.")
pl("That is almost eighty-one thousand dollars less. Minus eight point five per cent since April.", "Das sind fast einundachtzigtausend Dollar weniger. Minus acht Komma fünf Prozent seit April.")
pl("Is a house now good value? No. A bale of hay is good value. A house is never good value.", "Ist ein Haus jetzt günstig? Nein. Ein Ballen Heu ist günstig. Ein Haus ist nie günstig.")
pl("Why are prices falling? The Daily Telegraph says: the reasons are Labor's tax changes in the May budget and the high interest rates.", "Warum fallen die Preise? Die Zeitung Daily Telegraph sagt: Die Gründe sind die Steueränderungen von Labor im Mai-Budget und die hohen Zinsen.")
pl("The rate now stands at four point eight five per cent. Five rises this year.", "Der Zins liegt jetzt bei vier Komma acht fünf Prozent. Fünf Erhöhungen in diesem Jahr.")
pl("Minister Katy Gallagher says on the radio: the government does not set house prices.", "Ministerin Katy Gallagher sagt im Radio: Die Regierung bestimmt die Hauspreise nicht.")
pl("Treasurer Jim Chalmers' office says: you have to judge our reforms over the next few years, not the last few months.", "Das Büro von Finanzminister Jim Chalmers sagt: Man muss unsere Reformen über die nächsten Jahre beurteilen, nicht über die letzten Monate.")
pl("Gerard Burg from Cotality expects: another minus five to nine per cent.", "Gerard Burg von Cotality erwartet: noch einmal minus fünf bis neun Prozent.")
pl("Today at half past eleven new numbers on the economy come out. And on Tuesday, the eighth of December, the Reserve Bank decides on the rate.", "Heute um halb zwölf kommen neue Zahlen zur Wirtschaft. Und am Dienstag, dem achten Dezember, entscheidet die Zentralbank über den Zins.")
pl("The bank CBA says: the rate probably stays at four point eight five per cent.", "Die Bank CBA sagt: Der Zins bleibt wohl bei vier Komma acht fünf Prozent.")
pl("And Victoria? Yesterday: Jess Wilson is premier. Today the broadcaster ABC says: the Greens probably win Williamstown and then have eight seats.", "Und Victoria? Gestern: Jess Wilson ist Premierin. Heute sagt der Sender ABC: Die Grünen gewinnen wohl Williamstown und haben dann acht Sitze.")
pl("Labor has only three. So the Greens are to become the opposition, and Ellen Sandell the opposition leader. The first one from the Greens in a state.", "Labor hat nur drei. Also sollen die Grünen die Opposition werden, und Ellen Sandell die Oppositionsführerin. Die erste von den Grünen in einem Bundesstaat.")
pl("One Nation probably wins Lara. That is its first seat in Victoria's lower house.", "One Nation gewinnt wohl Lara. Das ist ihr erster Sitz im Unterhaus von Victoria.")
pl("A race with three horses: the Coalition in front, the Greens behind it, and Labor right at the end.", "Ein Rennen mit drei Pferden: die Koalition vorne, die Grünen dahinter und Labor ganz am Ende.")
pl("Once more: house prices fall fast, minus one point seven per cent in November. And in Victoria the Greens are to become the opposition.", "Noch einmal: Die Hauspreise fallen schnell, minus eins Komma sieben Prozent im November. Und in Victoria sollen die Grünen die Opposition werden.")

# ---------------- Iran ----------------
en("Iran. Iran claims a third tanker hit a mine (unverified). Iran now targets tugboats too. A third US carrier in the region.")
spl("The world. First, Iran.", "Die Welt. Zuerst der Iran.")
pl("Yesterday: an American plane destroys a sea drone. Today: Iran says: again a tanker runs onto a mine.", "Gestern: Ein amerikanisches Flugzeug zerstört eine Seedrohne. Heute: Der Iran sagt: Wieder läuft ein Tanker auf eine Mine.")
pl("The Revolutionary Guard says: the tanker is burning, north of Musandam, in Oman. That is already the third tanker.", "Die Revolutionsgarde sagt: Der Tanker brennt, nördlich von Musandam, in Oman. Das ist schon der dritte Tanker.")
pl("Which tanker? Iran gives no name. That is not confirmed.", "Welcher Tanker? Einen Namen nennt der Iran nicht. Das ist nicht bestätigt.")
pl("Iran says: the tanker is travelling on a route without permission.", "Der Iran sagt: Der Tanker fährt auf einer Route ohne Erlaubnis.")
pl("A permission for the sea? With a stamp? And who signs it? The fish?", "Eine Erlaubnis für das Meer? Mit Stempel? Und wer unterschreibt sie? Die Fische?")
pl("The Wall Street Journal reports: Iran now also attacks tugboats. Iran's authority for the strait puts twenty-six service ships on its black list.", "Das Wall Street Journal berichtet: Der Iran greift jetzt auch Schlepper an. Die iranische Behörde für die Straße von Hormus setzt sechsundzwanzig Dienstschiffe auf ihre schwarze Liste.")
pl("Before: eighteen thousand dollars a day for a tugboat. Now: one hundred and twenty thousand dollars.", "Früher: achtzehntausend Dollar am Tag für einen Schlepper. Jetzt: hundertzwanzigtausend Dollar.")
pl("For one hundred and twenty thousand dollars you get a whole meadow full of grass. With a view.", "Für hundertzwanzigtausend Dollar bekommt man eine ganze Wiese voll Gras. Mit Aussicht.")
pl("And the talks? Foreign minister Araghchi says: no new development. Unfortunately.", "Und die Gespräche? Außenminister Araghtschi sagt: keine neue Entwicklung. Leider.")
pl("But Iran's offer still stands. Iran offers: the USA ends the blockade, and then the strait is open in two days.", "Aber das Angebot vom Iran gilt noch. Der Iran bietet an: Die USA beenden die Blockade, und dann ist die Straße in zwei Tagen offen.")
pl("And the USA sends a third aircraft carrier into the region: the USS Theodore Roosevelt.", "Und die USA schicken einen dritten Flugzeugträger in die Region: die USS Theodore Roosevelt.")
pl("An aircraft carrier needs a harbour. A horse needs no harbour. Only oats.", "Ein Flugzeugträger braucht einen Hafen. Ein Pferd braucht keinen Hafen. Nur Hafer.")
pl("And oil? On Tuesday at midday in New York a barrel of Brent costs ninety-four dollars and twenty-eight cents. Plus more than four per cent.", "Und das Öl? Am Dienstagmittag in New York kostet ein Barrel Brent vierundneunzig Dollar und achtundzwanzig Cent. Plus mehr als vier Prozent.")
pl("Once more: Iran says: a third tanker on a mine. A tugboat now costs one hundred and twenty thousand dollars a day. And Iran's offer still stands.", "Noch einmal: Der Iran sagt: ein dritter Tanker auf einer Mine. Ein Schlepper kostet jetzt hundertzwanzigtausend Dollar am Tag. Und das Angebot vom Iran gilt noch.")

# ---------------- Spain ----------------
en("Spain. Coalition talks begin between the People's Party and Vox. The new parliament meets on 23 December.")
spl("Now Spain.", "Jetzt Spanien.")
pl("Yesterday: the People's Party wins, Vox is strong, and Sánchez throws in the towel. Today: the talks begin.", "Gestern: Die Volkspartei gewinnt, Vox ist stark, und Sánchez wirft das Handtuch. Heute: Die Gespräche beginnen.")
pl("The People's Party has one hundred and thirty-four seats, Vox fifty-two. Together they have a majority: one hundred and eighty-six of three hundred and fifty.", "Die Volkspartei hat hundertvierunddreißig Sitze, Vox zweiundfünfzig. Zusammen haben sie eine Mehrheit: hundertsechsundachtzig von dreihundertfünfzig.")
pl("Santiago Abascal from Vox says: there are many possible formulas.", "Santiago Abascal von Vox sagt: Es gibt viele mögliche Formeln.")
pl("Perhaps Vox goes into the government. Perhaps Vox only helps from outside.", "Vielleicht geht Vox in die Regierung. Vielleicht hilft Vox nur von außen.")
pl("Abascal wants: Spaniards first, fewer rules for the economy, lower taxes, and remigration.", "Abascal will: Spanier zuerst, weniger Regeln für die Wirtschaft, weniger Steuern und Remigration.")
pl("Two horses, one carriage. Who pulls? Who sits? And who holds the reins? That is the question in Madrid.", "Zwei Pferde, ein Wagen. Wer zieht? Wer sitzt? Und wer hält die Zügel? Das ist die Frage in Madrid.")
pl("On the twenty-third of December the new parliament meets. After that King Felipe names a candidate.", "Am dreiundzwanzigsten Dezember kommt das neue Parlament zusammen. Danach nennt König Felipe einen Kandidaten.")
pl("Pedro Sánchez stays head of government for now, but only as caretaker.", "Pedro Sánchez bleibt erst einmal Regierungschef, aber nur geschäftsführend.")
pl("And the world? Donald Trump says: Sánchez's leadership is a disaster.", "Und die Welt? Donald Trump sagt: Die Führung von Sánchez ist eine Katastrophe.")
pl("Once more: in Spain the talks begin. Abascal says: there are many possible formulas. And on the twenty-third of December the parliament meets.", "Noch einmal: In Spanien beginnen die Gespräche. Abascal sagt: Es gibt viele mögliche Formeln. Und am dreiundzwanzigsten Dezember kommt das Parlament zusammen.")

# ---------------- Ukraine (short) ----------------
en("Ukraine. 105 drones overnight; one killed in Zaporizhzhia.")
spl("Now Ukraine.", "Jetzt die Ukraine.")
pl("Yesterday: one hundred and thirty-nine drones. Today: drones again.", "Gestern: hundertneununddreißig Drohnen. Heute: wieder Drohnen.")
pl("In the night to Tuesday Russia sends one hundred and five drones. They come from six o'clock in the evening. By eight o'clock in the morning the air force stops seventy-six.", "In der Nacht auf Dienstag schickt Russland hundertfünf Drohnen. Sie kommen ab sechs Uhr am Abend. Bis acht Uhr am Morgen stoppt die Luftwaffe sechsundsiebzig.")
pl("In Zaporizhzhia a house partly collapses. One person dies, four are injured.", "In Saporischschja stürzt ein Haus zum Teil ein. Ein Mensch stirbt, vier sind verletzt.")
pl("In Odesa two people are injured, also a child. In nine regions there are power cuts.", "In Odessa sind zwei Menschen verletzt, auch ein Kind. In neun Regionen gibt es Stromausfälle.")
pl("Zelensky warns: perhaps missiles come. Please take care of yourselves.", "Selenskyj warnt: Vielleicht kommen Raketen. Bitte passen Sie auf sich auf.")
pl("And peace? Unfortunately still no date for talks, and no date for the prisoner exchange.", "Und der Frieden? Leider noch kein Termin für Gespräche und kein Termin für den Austausch von Gefangenen.")
pl("Once more: one hundred and five drones, one dead in Zaporizhzhia, and still no date.", "Noch einmal: hundertfünf Drohnen, ein Toter in Saporischschja und noch kein Termin.")

# ---------------- good news ----------------
en("Good news. Ernie the rescue dog survives eight nights lost in a Canadian forest.")
spl("And now, a good piece of news. From Canada.", "Und jetzt eine gute Nachricht. Aus Kanada.")
pl("Ernie is a dog, a spitz mix. He comes from South Korea, from an animal shelter.", "Ernie ist ein Hund, ein Spitz-Mischling. Er kommt aus Südkorea, aus einem Tierheim.")
pl("In July Jess Madry fetches him to her home. She lives near Victoria, in Canada.", "Im Juli holt Jess Madry ihn zu sich nach Hause. Sie wohnt bei Victoria, in Kanada.")
pl("On the evening of the thirteenth of November a much bigger dog attacks Ernie.", "Am Abend vom dreizehnten November greift ein viel größerer Hund Ernie an.")
pl("Ernie runs away: across a road, in front of a car, and into a forest.", "Ernie läuft weg: über eine Straße, vor einem Auto, und in einen Wald.")
pl("Eight nights long. And in the area there is also a big cougar.", "Acht Nächte lang. Und in der Gegend ist auch ein großer Puma unterwegs.")
pl("The group ROAM offers help. Its volunteers search every day: with signs, with drones and with a trap with a camera.", "Die Gruppe ROAM bietet Hilfe an. Die Helfer suchen jeden Tag: mit Schildern, mit Drohnen und mit einer Falle mit Kamera.")
pl("Drones? Here drones look for something good, for once.", "Drohnen? Hier suchen Drohnen einmal etwas Gutes.")
pl("On the twenty-first of November: there he is, near the Cedar Building.", "Am einundzwanzigsten November: Da ist er, beim Cedar Building.")
pl("Jess Madry sits on the ground, with a roast chicken. Almost two hours long. Then Ernie comes.", "Jess Madry sitzt auf dem Boden, mit einem Brathähnchen. Fast zwei Stunden lang. Dann kommt Ernie.")
pl("Two hours and a whole chicken? For me an apple is enough. And five minutes.", "Zwei Stunden und ein ganzes Hähnchen? Bei mir reicht ein Apfel. Und fünf Minuten.")
pl("Ernie is hungry and thirsty, and he has a big wound. An animal hospital helps. The bill: about eight thousand dollars.", "Ernie hat Hunger und Durst, und er hat eine große Wunde. Eine Tierklinik hilft. Die Rechnung: etwa achttausend Dollar.")
pl("Now Ernie is back with Jess Madry, and she is happy. She says: he is crazy about me, and I am crazy about him.", "Jetzt ist Ernie zurück bei Jess Madry, und sie ist glücklich. Sie sagt: Er ist verrückt nach mir, und ich bin verrückt nach ihm.")
pl("Once more: after eight nights in the forest Ernie is back. Jess Madry fetches him home, and she is happy.", "Noch einmal: Nach acht Nächten im Wald ist Ernie zurück. Jess Madry holt ihn nach Hause, und sie ist glücklich.")

# ---------------- grammar of the day: the past with sein ----------------
spl("The grammar of the day.", "Die Grammatik des Tages.")
en("Pattern of the day: for the past, verbs of movement and change take sein, not haben: Ernie ist gelaufen. Die Preise sind gefallen.")
pl("House prices fell by one point seven per cent in November.", "Die Hauspreise sind im November um eins Komma sieben Prozent gefallen.")
pl("Ernie ran across a road.", "Ernie ist über eine Straße gelaufen.")
pl("He stayed in the forest for eight nights.", "Er ist acht Nächte im Wald geblieben.")
pl("Then he came out of the forest, and Jess Madry was happy.", "Dann ist er aus dem Wald gekommen, und Jess Madry war glücklich.")
pl("Iran says: a tanker ran onto a mine.", "Der Iran sagt: Ein Tanker ist auf eine Mine gelaufen.")
pl("Vox grew: from thirty-three to fifty-two seats.", "Vox ist gewachsen: von dreiunddreißig auf zweiundfünfzig Sitze.")

# ---------------- recap ----------------
spl("In short.", "Kurz gesagt.")
pl("House prices fall fast: minus one point seven per cent in November. Is a house now good value? No. Never.", "Die Hauspreise fallen schnell: minus eins Komma sieben Prozent im November. Ist ein Haus jetzt günstig? Nein. Nie.")
pl("The rate probably stays at four point eight five per cent. On the eighth of December the Reserve Bank decides.", "Der Zins bleibt wohl bei vier Komma acht fünf Prozent. Am achten Dezember entscheidet die Zentralbank.")
pl("In Victoria the Greens are to become the opposition. Labor is right at the end, with three seats.", "In Victoria sollen die Grünen die Opposition werden. Labor ist ganz am Ende, mit drei Sitzen.")
pl("Iran says: a third tanker on a mine. But Iran's offer still stands.", "Der Iran sagt: ein dritter Tanker auf einer Mine. Aber das Angebot vom Iran gilt noch.")
pl("In Spain the talks begin. Sánchez stays for now, but only as caretaker.", "In Spanien beginnen die Gespräche. Sánchez bleibt erst einmal, aber nur geschäftsführend.")
pl("And Ernie is back, and Jess Madry is happy.", "Und Ernie ist zurück, und Jess Madry ist glücklich.")

spl("The words of the day.", "Die Wörter des Tages.")
pl("good value, inexpensive", "günstig")
pl("Is a house now good value? No.", "Ist ein Haus jetzt günstig? Nein.")
pl("the offer", "das Angebot")
pl("Iran's offer still stands.", "Das Angebot vom Iran gilt noch.")
pl("to offer", "anbieten")
pl("Iran offers: the strait is open in two days.", "Der Iran bietet an: Die Straße ist in zwei Tagen offen.")
pl("to stay", "bleiben")
pl("The rate probably stays at four point eight five per cent.", "Der Zins bleibt wohl bei vier Komma acht fünf Prozent.")
pl("to send", "schicken")
pl("The USA sends a third aircraft carrier.", "Die USA schicken einen dritten Flugzeugträger.")
pl("almost", "fast")
pl("Almost two hours long.", "Fast zwei Stunden lang.")
pl("to fetch", "holen")
pl("In July Jess Madry fetches him to her home.", "Im Juli holt Jess Madry ihn zu sich nach Hause.")
pl("back", "zurück")
pl("Ernie is back.", "Ernie ist zurück.")
pl("happy", "glücklich")
pl("Jess Madry is happy.", "Jess Madry ist glücklich.")
pl("the end", "das Ende")
pl("Labor is right at the end.", "Labor ist ganz am Ende.")

# ---------------- close ----------------
pl("That was the news, straight from the horse's mouth. Goodbye, listeners. See you tomorrow.", "Das waren die Nachrichten, direkt vom Pferd. Auf Wiederhören, liebe Hörer. Bis morgen.")
p1pl("Now everything again, in German only.", "Jetzt alles noch einmal, nur auf Deutsch.")

JOB = "jobs/0102-news-2026-12-02.json"
job = {
 "type": "news", "lang": "de", "voice_de": "de_DE-thorsten-medium", "speed_de": 1.0,
 "date": "2026-12-02", "music": "v5",
 "title": "Ex Ōre Equī · Deutsch · Mittwoch (Wed 2 Dec 2026)",
 "summary": ("Canberra: 12–30°, partly cloudy / mostly sunny, 5% rain, NW 25–40 km/h, light in the evening. Thursday 14–34°, mostly sunny, slight chance of a shower. "
             "Sydney 32 (mostly sunny), Melbourne 31 (mostly sunny, N 30–45 km/h), Brisbane 28 (partly cloudy), Perth 27 (sunny), Adelaide 32 (sunny), Hobart 21 (showers), Darwin 36 (a shower or two). "
             "Australia: Cotality November index: national values −1.7% in Nov, −4.5% in the quarter, −5.8% in the year, 8.5% below the April peak (median ~$948,551 → ~$867,835, ~$81,000 off); "
             "largest downturn in its records back to the mid-1980s; Brisbane −3.0%, Perth −2.5%, Sydney −2.0%, Melbourne −0.9%; ~113,600 sales in 3 months, −28%; "
             "Gerard Burg expects a further 5–9% fall; Tim Lawless: 'little evidence the market is approaching a floor'; cash rate 4.85% after five hikes in 2026; "
             "Daily Telegraph / The Nightly blame Labor's May-budget negative gearing and CGT changes plus the rate rises; Gallagher: 'the Government doesn't set prices on housing'; "
             "Chalmers' office: 'our reforms should be judged over the next few years, not the last few months'; ABS September-quarter GDP 11:30 am today; RBA 8 Dec, CBA expects a hold at 4.85%. "
             "Victoria: ABC projection 1 Dec: Coalition 63, Greens 8 (Williamstown), Labor 3, One Nation 1 (Lara, its first lower-house seat); the Greens projected to be the opposition, Ellen Sandell the first Greens opposition leader in any state; "
             "Albanese: 'We will examine any lessons that are there for us going forward.' "
             "Iran: IRGC navy claims a third tanker hit a mine and caught fire north of Musandam on an 'unauthorised' route (unverified, no ship named); WSJ: Iran widening attacks to tugboats, "
             "the Persian Gulf Strait Authority added 26 service vessels to its banned list, tug day-rates $18,000 → $120,000; Kpler: regional exports 9.5m b/d in the week to 25 Nov, ~55% of pre-war; "
             "Araghchi: 'no new development', offer to reopen the strait within two days if the US lifts its blockade stands; Qatar (Al Hashmi): 'ongoing communications among all parties'; "
             "Trump to Axios: has not cleared Netanyahu to strike Iran; USS Theodore Roosevelt the third carrier in the region; Brent $94.28 (+4.25%) at 12:27 pm EST Tue (Reuters). "
             "Spain: PP 134, PSOE 116, Vox 52; PP+Vox majority (176 needed of 350); Abascal confirms talks: 'There are many possible formulas'; demands 'Spaniards first… deregulation of our economy, tax cuts and, of course, remigration'; "
             "analyst Eduardo Bayón: Vox could ask for about a third of ministries; PP: no mass amnesties, points system; new lower house meets 23 Dec, then King Felipe nominates a candidate; Sánchez caretaker PM; "
             "Trump: Sánchez's leadership 'a DISASTER'; Le Pen: 'a patriotic wave is sweeping across Europe'; Netanyahu: 'a new era in Spanish-Israeli relations'. "
             "Ukraine: 105 drones from 18:00 Mon, 76 downed or suppressed by 08:00 Tue; Zaporizhzhia 1 killed, 4 wounded (building partly collapsed); Odesa 2 wounded incl. a child; power cuts in 9 regions; "
             "Zelensky: 'Please take care of yourselves and respond to missile alerts'; no new talks date, no POW swap news. "
             "Good news: Ernie, a spitz-mix rescue dog from South Korea (Adopt Korean Rescue), adopted in July by Jess Madry (West Shore, near Victoria, BC); attacked by a bigger dog on 13 Nov, ran across Sooke Road into the grounds of Royal Roads University, Colwood; "
             "8 nights missing, a cougar in the area; ROAM volunteers searched daily with signs, drones and a camera trap; found 21 Nov near the Cedar Building after nearly two hours with a rotisserie chicken; "
             "starving, dehydrated, an infected wound; WAVES Veterinary Hospital; vet bills ~$8,000 covered by ROAM, ~$2,500 donated; 'He's obsessed with me, and I'm obsessed with him.' "
             "Grammar of the day: the past with sein (ist gelaufen, sind gefallen). Every line in English, then German; then all the German again. "
             "Sources: Bureau of Meteorology; ABC; Reuters/Yahoo Finance; AAP; The Nightly; Daily Telegraph; CommBank; ABS; Iran International (WSJ); Asharq Al-Awsat; Euronews; Yahoo News; Investing.com/Reuters; UPI; "
             "RTÉ; ARY News/Reuters; Breitbart; LB.ua; ABC News/AP; Victoria News / Goldstream Gazette."),
 "lines": L,
}

# target words: cards first answered 30 Nov – 1 Dec = 8 (sogar, gehören, irgendwo, passen, besichtigen = yesterday's targets; falls = above the
# week-1 ceiling), so filled up to 15 with his most missed cards of the last 7 days that fit today's stories.
TARGETS = {
 "vielleicht": r"\bvielleicht\b", "beginnen": r"\bbeginn\w*", "anbieten": r"\b(an)?biet\w*", "das Angebot": r"\bAngebot\b",
 "noch": r"\bnoch\b", "günstig": r"\bgünstig\w*", "leider": r"\bleider\b", "bleiben": r"\b(ge)?blieb\w*|\bbleib\w*",
 "schicken": r"\bschick\w*", "fast": r"\bfast\b", "zurück": r"\bzurück\b", "glücklich": r"\bglücklich\w*",
 "holen": r"\bhol(t|en|e)\b", "das Ende": r"\bEnde\b", "danach": r"\bdanach\b",
}

if __name__ == "__main__":
    json.dump(job, open(JOB, "w"), ensure_ascii=False, indent=1)
    de = [r[-1] for k, *r in L if k != 'en']
    w = sum(len(t.split()) for t in de)
    ew = sum(len(r[0].split()) for k, *r in L)
    bad = [t for t in de if re.search(r'\d', t)]
    print(len(L), 'lines ·', len(de), 'German lines ·', w, 'German words ·', ew, 'English words · digits:', bad)
    print('est. minutes ≈', round((2 * w + ew) * 0.0062, 1))
    txt = "\n".join(de)
    low = []
    for k, rx in TARGETS.items():
        n = len(re.findall(rx, txt, re.I))
        print(f"  {k}: {n}", end=';')
        if n < 3: low.append(k)
    print("\nTARGETS UNDER 3:", low)
