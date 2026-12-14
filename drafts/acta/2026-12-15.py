# Ex Ōre Equī · Deutsch · Dienstag 15 Dezember 2026. Free voices (Jenny + Thorsten). English → German on every line, then all the German again.
# Level: from 11 Dec = A2 (wenn, relative clauses, werden future). Grammar of the day (Tuesday): the verb at the end after weil.
# Sources (read 15 Dec 2026, early morning, Canberra): Bureau of Meteorology (Canberra Central) + WillyWeather (Birchgrove, Hawthorn East,
# East Brisbane, West Beach, Mount Hawthorn) · The JC, SBS, AAP via Michael West, Euronews, Yahoo / AAP, ABC, The Nightly, AAP News, Forbes Australia
# (Australia) · The Spectator Australia (opinion) · Jerusalem Post, Al Jazeera, Marine Insight, WOL, BOE Report / Reuters, newscord (Iran, oil) ·
# AP via Springfield News-Sun, SCMP, Asharq Al-Awsat, CBS News (G20) · CBS News, Kyiv Independent, RBC-Ukraine, NewsLantern, ZMINA (Ukraine) ·
# History.com, AP via News On 6 (history) · Cambrian News, PA via Yahoo (good news).
import json, re
L = []
def en(t): L.append(['en', t])
def p1(t): L.append(['p1', t])
def pl(e, t): L.append(['pl', e, t])
def spl(e, t): L.append(['spl', e, t])
def p1pl(e, t): L.append(['p1pl', e, t])

# ---------------- opening ----------------
spl("Hello, listeners. This is the news, straight from the horse's mouth.", "Hallo, liebe Hörer. Hier sind die Nachrichten, direkt vom Pferd.")
pl("Today is Tuesday, the fifteenth of December, 2026.", "Heute ist Dienstag, der fünfzehnte Dezember zweitausendsechsundzwanzig.")
pl("First the weather. Then Australia: Bondi remembers. And an opinion.", "Zuerst das Wetter. Dann Australien: Bondi erinnert sich. Und eine Meinung.")
pl("Then the world, today in history, and a dog on a cliff. Let's go!", "Dann die Welt, Heute in der Geschichte und ein Hund an einer Klippe. Los geht's!")

# ---------------- weather ----------------
en("Weather. Canberra: 17 to 36, sunny, fire danger high, UV extreme. Wednesday 15 to 35.")
spl("The weather.", "Das Wetter.")
pl("Today in Canberra the sun shines. In the morning seventeen degrees, in the afternoon thirty-six degrees.", "Heute scheint in Canberra die Sonne. Am Morgen siebzehn Grad, am Nachmittag sechsunddreißig Grad.")
pl("In the morning the wind comes from the west and north-west: twenty-five to thirty-five kilometres an hour.", "Am Morgen kommt der Wind aus dem Westen und Nordwesten: fünfundzwanzig bis fünfunddreißig Kilometer pro Stunde.")
pl("The weather service warns: the fire danger is high. And the UV radiation is extreme.", "Der Wetterdienst warnt: Die Feuergefahr ist hoch. Und die UV-Strahlung ist extrem.")
pl("Today in the stable: the plan for the day. First: shade. Second: water. The rest does not matter.", "Heute im Stall: der Plan für den Tag. Erstens: Schatten. Zweitens: Wasser. Der Rest ist egal.")
pl("Tomorrow, Wednesday: fifteen to thirty-five degrees and a few clouds. Not exactly a dream either.", "Morgen, am Mittwoch: fünfzehn bis fünfunddreißig Grad und ein paar Wolken. Auch nicht gerade ein Traum.")
pl("In Sydney thirty-two degrees, and in the afternoon perhaps a thunderstorm.", "In Sydney zweiunddreißig Grad, und am Nachmittag vielleicht ein Gewitter.")
pl("In Melbourne twenty-two degrees and a few clouds. In Brisbane thirty-three degrees and sun.", "In Melbourne zweiundzwanzig Grad und ein paar Wolken. In Brisbane dreiunddreißig Grad und Sonne.")
pl("In Adelaide thirty-three degrees and sun. In Perth twenty-six degrees and a few clouds.", "In Adelaide dreiunddreißig Grad und Sonne. In Perth sechsundzwanzig Grad und ein paar Wolken.")
pl("At thirty-six degrees every chap wants only shade. Every mare too.", "Bei sechsunddreißig Grad will jeder Kerl nur Schatten. Jede Stute auch.")

# ---------------- Australia ----------------
en("Australia. Bondi remembers, one year on. Albanese in Miami: criticism at home. Woolworths: about $180m in lost sales.")
spl("Australia.", "Australien.")
pl("Yesterday we said: at six forty-two in the evening the country is silent. Today: the country was silent.", "Gestern haben wir gesagt: Um achtzehn Uhr zweiundvierzig schweigt das Land. Heute: Das Land hat geschwiegen.")
pl("On Monday evening the memorial ceremony was in front of the Bondi Pavilion. SBS says: almost a thousand people came.", "Am Montagabend war die Gedenkfeier vor dem Bondi Pavilion. SBS sagt: Fast tausend Menschen sind gekommen.")
pl("At six forty-two: a moment of silence, one minute long. At that time, a year ago, the first shots were fired.", "Um achtzehn Uhr zweiundvierzig: ein Augenblick der Stille, eine Minute lang. Um diese Zeit sind vor einem Jahr die ersten Schüsse gefallen.")
pl("The premier of New South Wales, Chris Minns, said: we cannot go back to normal. Normal was the thirteenth of December.", "Der Premier von New South Wales, Chris Minns, hat gesagt: Wir können nicht zurück zur Normalität. Normal war der dreizehnte Dezember.")
pl("Prime Minister Albanese was not there, because he is at the G20 summit in Miami. He sent a video.", "Premierminister Albanese war nicht da, weil er beim G-Zwanzig-Gipfel in Miami ist. Er hat ein Video geschickt.")
pl("Albanese says: a year now stands between us and the attack, but nothing can take us further from the pain.", "Albanese sagt: Ein Jahr steht jetzt zwischen uns und dem Anschlag, aber nichts kann uns weiter vom Schmerz wegbringen.")
pl("Opposition leader Angus Taylor says: these are not normal circumstances. His suggestion: send Marles or Wong to the summit.", "Oppositionsführer Angus Taylor sagt: Das sind keine normalen Umstände. Sein Vorschlag: Marles oder Wong zum Gipfel schicken.")
pl("The final report of the commission of inquiry into antisemitism comes on Friday, the eighteenth of December.", "Der Abschlussbericht von der Untersuchungskommission zum Antisemitismus kommt am Freitag, am achtzehnten Dezember.")
pl("Once more: Bondi remembered. A moment of silence at six forty-two in the evening.", "Noch einmal: Bondi hat sich erinnert. Ein Augenblick der Stille um achtzehn Uhr zweiundvierzig.")
pl("And in Miami? Albanese gave a press conference, but only a short one: less than fourteen minutes.", "Und in Miami? Albanese hat eine Pressekonferenz gegeben, aber nur eine kurze: weniger als vierzehn Minuten.")
pl("Only about half of the reporters could ask. Not the reporters from News Corp and The Nightly, says The Nightly.", "Nur ungefähr die Hälfte von den Reportern konnte fragen. Nicht die Reporter von News Corp und The Nightly, schreibt The Nightly.")
pl("Fourteen minutes. A horse needs longer for its breakfast. And it answers no questions.", "Vierzehn Minuten. Ein Pferd braucht länger für sein Frühstück. Und es beantwortet keine Fragen.")
pl("And Woolworths? The online shop is still offline, today too.", "Und Woolworths? Der Online-Shop ist weiter offline, auch heute.")
pl("Woolworths says: so far about one hundred and eighty million dollars of sales are missing.", "Woolworths sagt: Bis jetzt fehlen rund hundertachtzig Millionen Dollar Umsatz.")
pl("The stable also has an online shop: you neigh, and the hay comes. It has never been offline.", "Im Stall gibt es auch einen Online-Shop: Man wiehert, und das Heu kommt. Er war noch nie offline.")

# ---------------- opinion ----------------
en("Opinion: Valerian Zaitsev, The Spectator Australia: 'The Bondi massacre, one year on'.")
spl("Now: an opinion.", "Jetzt: eine Meinung.")
pl("This is the opinion of Valerian Zaitsev in The Spectator Australia: The Bondi massacre, one year on.", "Das ist die Meinung von Valerian Zaitsev im Spectator Australia: Das Massaker von Bondi, ein Jahr danach.")
pl("The politicians answered with new laws: against hate speech, and stricter gun laws.", "Die Politiker haben mit neuen Gesetzen geantwortet: gegen Hassrede und für strengere Waffengesetze.")
pl("But for Zaitsev that is not real prevention. Without prevention, he thinks, the laws make little sense.", "Aber für Zaitsev ist das keine echte Prävention. Ohne Prävention, meint er, haben die Gesetze wenig Sinn.")
pl("And he writes: the politicians do not call Islamism by its name.", "Und er schreibt: Die Politiker nennen den Islamismus nicht beim Namen.")
pl("In substance he writes: armed guards at a candle ceremony are not a solution. They show the failure.", "Sinngemäß schreibt er: Bewaffnete Wachen bei einer Kerzenfeier sind keine Lösung. Sie zeigen das Versagen.")
pl("Every horse knows: a problem without a name does not go away.", "Jedes Pferd weiß: Ein Problem ohne Namen geht nicht weg.")

# ---------------- Iran ----------------
en("Iran: the navy claims three more tankers hit mines. CENTCOM: no ship has ever hit a mine in the traffic lanes. Brent about $85.")
spl("The world. First, Iran.", "Die Welt. Zuerst der Iran.")
pl("Yesterday we said: the Revolutionary Guard reports five tankers on mines. Today: Iran's navy reports three more.", "Gestern haben wir gesagt: Die Revolutionsgarde meldet fünf Tanker auf Minen. Heute: Die Marine vom Iran meldet noch drei.")
pl("The navy says: three more tankers have hit mines in the Strait of Hormuz, in the east, and they are burning.", "Die Marine sagt: Drei weitere Tanker sind in der Straße von Hormus auf Minen gelaufen, im Osten, und sie brennen.")
pl("They were in a forbidden area, says Iran. Again no names. Nobody can check it.", "Sie waren in einem verbotenen Gebiet, sagt der Iran. Wieder keine Namen. Niemand kann es prüfen.")
pl("First five, now three, always without names. The reason? Perhaps they are shy. Like a young horse in front of a puddle.", "Erst fünf, jetzt drei, immer ohne Namen. Der Grund? Vielleicht sind sie schüchtern. Wie ein junges Pferd vor einer Pfütze.")
pl("The Americans answer: no ship has ever hit a mine on the international shipping lanes. The main routes are free.", "Die Amerikaner antworten: Kein Schiff ist jemals auf den internationalen Schifffahrtswegen auf eine Mine gelaufen. Die Hauptrouten sind frei.")
pl("And the oil price? On Monday morning a barrel of Brent cost eighty-five dollars and sixty-eight cents. Later it was eighty-four dollars and eighty-nine cents.", "Und der Ölpreis? Am Montagmorgen hat ein Barrel Brent fünfundachtzig Dollar und achtundsechzig Cent gekostet. Später waren es vierundachtzig Dollar und neunundachtzig Cent.")
pl("Once more: Iran reports three tankers on mines. The Americans say: the routes are free.", "Noch einmal: Der Iran meldet drei Tanker auf Minen. Die Amerikaner sagen: Die Routen sind frei.")

# ---------------- G20 ----------------
en("The G20, day one: Trump: 'a very successful two days'. Xi warns against protectionism. Probably no joint declaration.")
spl("Now the summit in Miami.", "Jetzt der Gipfel in Miami.")
pl("Yesterday we said: the G20 summit in Miami begins. Today: the first day.", "Gestern haben wir gesagt: Der G-Zwanzig-Gipfel in Miami beginnt. Heute: der erste Tag.")
pl("Trump says: these will be two very successful days. A success? We will know that tomorrow.", "Trump sagt: Das werden zwei sehr erfolgreiche Tage. Ein Erfolg? Das wissen wir morgen.")
pl("Xi Jinping warns against protectionism.", "Xi Jinping warnt vor Protektionismus.")
pl("Trump says: we look forward to working with China on the refineries. Is China now a partner? He does not say.", "Trump sagt: Wir freuen uns auf die Arbeit mit China bei den Raffinerien. Ist China jetzt ein Partner? Das sagt er nicht.")
pl("Partners in the stable: two horses, one cart, and neither wants to go left.", "Partner im Stall: zwei Pferde, ein Wagen, und keiner will nach links.")
pl("Russia's foreign minister, Lavrov, is there himself. But at the family photo he was missing.", "Der Außenminister von Russland, Lawrow, ist selbst da. Aber beim Familienfoto hat er gefehlt.")
pl("A family photo, and one is missing. In the stable one is always missing: the pony. And the pony is everyone's darling.", "Ein Familienfoto, und einer fehlt. Im Stall fehlt auch immer einer: das Pony. Und das Pony ist der Liebling von allen.")

# ---------------- Ukraine ----------------
en("Ukraine: Russia announces pauses in its strikes at Christmas and New Year. The prisoner swap: 1,702 for 1,702.")
spl("Now Ukraine.", "Jetzt die Ukraine.")
pl("Yesterday we said: Trump puts pressure on Zelensky. Today: Russia promises pauses.", "Gestern haben wir gesagt: Trump macht Druck auf Selenskyj. Heute: Russland verspricht Pausen.")
pl("Russia's defence ministry says: no attacks from the twenty-fourth to the twenty-sixth of December, from the thirty-first of December to the second of January, and from the sixth to the eighth of January.", "Das Verteidigungsministerium von Russland sagt: keine Angriffe vom vierundzwanzigsten bis zum sechsundzwanzigsten Dezember, vom einunddreißigsten Dezember bis zum zweiten Januar und vom sechsten bis zum achten Januar.")
pl("The plan: a complete ceasefire on the whole front.", "Der Plan: ein kompletter Waffenstillstand an der ganzen Front.")
pl("A ceasefire with a timetable. Breaks always make sense, says every horse. And the rest of the year? The plan says nothing about it.", "Ein Waffenstillstand mit Stundenplan. Pausen haben immer Sinn, sagt jedes Pferd. Und der Rest vom Jahr? Davon steht nichts im Plan.")
pl("Peace at Christmas: is that a dream? Perhaps a first step.", "Frieden an Weihnachten: Ist das ein Traum? Vielleicht ein erster Schritt.")
pl("The prisoner exchange is to be today and tomorrow, in Belarus: one thousand seven hundred and two from each side.", "Der Gefangenenaustausch soll heute und morgen sein, in Belarus: eintausendsiebenhundertzwei von jeder Seite.")
pl("But the war goes on. In the night to Monday Russia sent one hundred and twenty-three drones. The air defence stopped ninety-three of them.", "Aber der Krieg geht weiter. In der Nacht auf Montag hat Russland hundertdreiundzwanzig Drohnen geschickt. Die Luftabwehr hat dreiundneunzig davon gestoppt.")
pl("In Dnipro an attack hit a locomotive. One person died.", "In Dnipro hat ein Angriff eine Lokomotive getroffen. Ein Mensch ist gestorben.")
pl("Once more: Russia promises pauses at Christmas and New Year. The prisoner exchange is to be today and tomorrow.", "Noch einmal: Russland verspricht Pausen an Weihnachten und Neujahr. Der Gefangenenaustausch soll heute und morgen sein.")

# ---------------- today in history ----------------
en("Today in history: 15 December 2001: the Leaning Tower of Pisa opens again after eleven years.")
spl("Today in history.", "Heute in der Geschichte.")
pl("The fifteenth of December 2001. In Pisa, in Italy, the Leaning Tower opens again.", "Der fünfzehnte Dezember zweitausendeins. In Pisa, in Italien, öffnet der Schiefe Turm wieder.")
pl("For eleven years the tower was closed, since 1990. The reason: it was too crooked.", "Elf Jahre war der Turm geschlossen, seit neunzehnhundertneunzig. Der Grund: Er war zu schief.")
pl("In 1994 an attempt went wrong: the tower almost fell over. A mistake, almost an accident.", "Neunzehnhundertvierundneunzig ist ein Versuch schiefgegangen: Der Turm ist fast umgefallen. Ein Fehler, fast ein Unfall.")
pl("Then the new plan: they took earth away from under the foundations.", "Dann der neue Plan: Man hat Erde unter dem Fundament weggenommen.")
pl("The work cost twenty-seven million dollars. A success.", "Die Arbeit hat siebenundzwanzig Millionen Dollar gekostet. Ein Erfolg.")
pl("A horse that stands crooked needs only a new horseshoe. A few dollars at the blacksmith. We are only saying.", "Ein Pferd, das schief steht, braucht nur ein neues Hufeisen. Ein paar Dollar beim Schmied. Wir sagen es nur.")
pl("The head of the project, Michele Jamiolkowski, said: the tower has recovered, but like old people it needs treatment.", "Der Chef vom Projekt, Michele Jamiolkowski, hat gesagt: Der Turm hat sich erholt, aber wie alte Menschen braucht er Behandlung.")
pl("An old body needs care. Every horse knows that. And oats help too.", "Ein alter Körper braucht Pflege. Das weiß jedes Pferd. Und Hafer hilft auch.")
pl("Once more: in 2001 the Leaning Tower opens again. It is a treasure for Italy and a darling of tourists.", "Noch einmal: Zweitausendeins öffnet der Schiefe Turm wieder. Er ist ein Schatz für Italien und ein Liebling von den Touristen.")

# ---------------- good news ----------------
en("Good news: Luna the spaniel fell about 90 metres down a cliff in Wales. On Monday she met her lifeboat rescuers again.")
spl("And now, a good piece of news. From Wales.", "Und jetzt eine gute Nachricht. Aus Wales.")
pl("Luna is a spaniel from Northampton, in England.", "Luna ist eine Spaniel-Hündin aus Northampton, in England.")
pl("In August she fell down a cliff in Wales, near Aberystwyth: about ninety metres.", "Im August ist sie in Wales, bei Aberystwyth, eine Klippe hinuntergefallen: rund neunzig Meter.")
pl("A bad accident. Luna was on a rocky beach for more than ten hours, the whole night.", "Ein schlimmer Unfall. Luna war mehr als zehn Stunden an einem Strand mit Felsen, die ganze Nacht.")
pl("Then a fisherman saw her. At that moment the rescue began.", "Dann hat ein Fischer sie gesehen. In diesem Augenblick hat die Rettung begonnen.")
pl("With blankets and dog treats the volunteers of the RNLI got Luna on board the lifeboat.", "Mit Decken und Leckerlis haben die Freiwilligen von der RNLI Luna ins Rettungsboot geholt.")
pl("Her body was badly hurt: the pelvis broken, one leg broken four times. Luna had great pain.", "Ihr Körper war schwer verletzt: das Becken gebrochen, ein Bein viermal gebrochen. Luna hatte große Schmerzen.")
pl("People donated four thousand five hundred pounds for the vet. The rest goes to the rescuers.", "Leute haben viertausendfünfhundert Pfund für den Tierarzt gespendet. Der Rest geht an die Retter.")
pl("On Monday her owner, Kevin Burdon, came back with Luna. He wanted to say thank you.", "Am Montag ist ihr Besitzer, Kevin Burdon, mit Luna zurückgekommen. Er wollte Danke sagen.")
pl("The crew gave Luna a Christmas jumper. A jumper for a dog! A horse only gets a blanket. The horse says nothing. It only thinks.", "Die Crew hat Luna einen Weihnachtspullover geschenkt. Ein Pullover für einen Hund! Ein Pferd bekommt nur eine Decke. Das Pferd sagt nichts. Es denkt nur.")
pl("Kevin Burdon says: the care that the crew gave Luna was just incredible.", "Kevin Burdon sagt: Die Fürsorge von der Crew für Luna war einfach unglaublich.")

# ---------------- grammar of the day: weil + verb at the end ----------------
spl("The grammar of the day.", "Die Grammatik des Tages.")
en("Pattern of the day: after weil (because), the verb goes to the end: weil er zu schief war.")
pl("The tower was closed, because it was too crooked.", "Der Turm war geschlossen, weil er zu schief war.")
pl("Albanese was not in Bondi, because he was at the summit in Miami.", "Albanese war nicht in Bondi, weil er beim Gipfel in Miami war.")
pl("Many reporters could not ask, because the press conference was so short.", "Viele Reporter konnten nicht fragen, weil die Pressekonferenz so kurz war.")
pl("The tankers are burning, says Iran, because they hit mines.", "Die Tanker brennen, sagt der Iran, weil sie auf Minen gelaufen sind.")
pl("The mare stands in the shade, because it is hot.", "Die Stute steht im Schatten, weil es heiß ist.")
pl("Luna had great pain, because one leg was broken four times.", "Luna hatte große Schmerzen, weil ein Bein viermal gebrochen war.")

# ---------------- Hörtest (exam ear) ----------------
spl("The exam ear.", "Der Hörtest.")
en("Exam ear. German only, one time. An announcement in a tower. Listen for the time.")
pl("Listen carefully. Afterwards comes a question. Let's go!", "Hören Sie gut zu. Nachher kommt eine Frage. Los geht's!")
p1("Liebe Besucher, eine Durchsage. Leider gibt es einen Fehler in unserem Programm.")
p1("Die Führung auf den Turm beginnt heute nicht um elf Uhr, sondern um zwanzig nach elf.")
p1("Der Grund: Der Aufzug ist kaputt, und unser Turmführer, Herr Rossi, kommt zu Fuß. Er ist ein netter Kerl, aber nicht schnell.")
p1("Der Eintritt kostet achtzehn Euro. Bitte warten Sie am Eingang. Unser Turm ist ein Schatz. Einen Augenblick Geduld, bitte!")
pl("Question: when does the tour begin?", "Frage: Wann beginnt die Führung?")
pl("Answer: at twenty past eleven. Not at eleven. And the ticket costs eighteen euros. Were you right?", "Antwort: um zwanzig nach elf. Nicht um elf. Und der Eintritt kostet achtzehn Euro. Hatten Sie recht?")

# ---------------- recap ----------------
spl("In short.", "Kurz gesagt.")
pl("Bondi remembered: a moment of silence at six forty-two in the evening.", "Bondi hat sich erinnert: ein Augenblick der Stille um achtzehn Uhr zweiundvierzig.")
pl("Iran reports three tankers on mines. CENTCOM says: the routes are free.", "Der Iran meldet drei Tanker auf Minen. CENTCOM sagt: Die Routen sind frei.")
pl("Trump says: two very successful days. Xi warns against protectionism.", "Trump sagt: zwei sehr erfolgreiche Tage. Xi warnt vor Protektionismus.")
pl("Russia promises pauses at Christmas and New Year.", "Russland verspricht Pausen an Weihnachten und Neujahr.")
pl("Luna has seen her rescuers again.", "Luna hat ihre Retter wiedergesehen.")

# ---------------- words of the day ----------------
spl("The words of the day. Let's go!", "Die Wörter des Tages. Los geht's!")
pl("the reason", "der Grund")
pl("the plan", "der Plan")
pl("The plan: a complete ceasefire on the whole front.", "Der Plan: ein kompletter Waffenstillstand an der ganzen Front.")
pl("the mistake", "der Fehler")
pl("the moment", "der Augenblick")
pl("the accident", "der Unfall")
pl("the pain", "der Schmerz")
pl("the success", "der Erfolg")
pl("the treasure; also: sweetheart", "der Schatz")
pl("the dream", "der Traum")
pl("the partner", "der Partner")
pl("the body", "der Körper")
pl("the fellow, the chap", "der Kerl")
pl("the sense, the point", "der Sinn")
pl("darling; also: the favourite", "der Liebling")

# ---------------- close ----------------
pl("That was the news, straight from the horse's mouth. Goodbye, listeners. See you tomorrow.", "Das waren die Nachrichten, direkt vom Pferd. Auf Wiederhören, liebe Hörer. Bis morgen.")
p1pl("Now everything again, in German only.", "Jetzt alles noch einmal, nur auf Deutsch.")

JOB = "jobs/0115-news-2026-12-15.json"
job = {
 "type": "news", "lang": "de", "voice_de": "de_DE-thorsten-medium", "speed_de": 1.0,
 "date": "2026-12-15", "music": "v5",
 "title": "Ex Ōre Equī · Deutsch · Dienstag (Tue 15 Dec 2026)",
 "summary": ("Canberra: 17–36°, sunny, rain 10%, W–NW 25–35 km/h in the morning, easterly 15–20 km/h late evening, fire danger High, UV 13 Extreme (BOM, issued 5:22 am). Wednesday 15–35°, partly cloudy. "
             "Sydney 32 (partly cloudy, afternoon/evening showers, possible storm), Melbourne 22 (partly cloudy), Brisbane 33 (sunny), Adelaide 33 (sunny), Perth 26 (partly cloudy) (WillyWeather, BOM text); Hobart and Darwin: no fresh page. "
             "Australia: 'A Moment for Bondi' outside Bondi Pavilion Mon evening, close to 1,000 (SBS, The JC; AAP 'thousands'); minute's silence 6:42 pm, the time of the first shots; Rabbi Yossi Friedman read the names; Amy Shark sang. Minns: 'We can't go back to normal. Normal was December 13'. "
             "Albanese (video): 'A year now stands between us and the attack, but nothing can take us further from the pain.' Taylor: 'these are not normal circumstances', suggested Marles or Wong could go to the G20. Albanese's Miami press conference under 14 minutes, about half the travelling media, News Corp and The Nightly skipped (The Nightly); "
             "Albanese: 'The meetings today were important, and the G20 being hosted by our best friend and ally'; met Altman, Amodei, Pichai on AI and the cyber wave. Royal commission final report Fri 18 Dec; Marles: respond 'quickly'. "
             "Woolworths online still offline Tue (ABC); ASX update Mon: ~$180m sales hit (8–13 Dec); shares closed $37.32, −4.72%; Bardwell: 'we sincerely apologise for this' (Forbes Australia). "
             "Opinion: Valerian Zaitsev, 'The Bondi massacre, one year on' (The Spectator Australia, Flat White, 14 Dec): threat level still 'probable'; leaders answered with new laws (hate speech, guns) instead of prevention; Islamism not named; armed guards at a candle lighting 'are not a solution. They are an admission of failure' (paraphrased in the episode). "
             "Iran: Iran's navy (Tasnim, via Reuters, Mon) claims three more tankers hit mines and caught fire in a restricted area in the eastern Strait of Hormuz, radar off, no names (unverified); CENTCOM: 'NO ships have ever hit sea mines while transiting internationally recognized traffic lanes', primary routes 'remain clear today'; "
             "UKMTO: tanker hit by an unidentified projectile off Limah, Oman, fire, no casualties; IRGC claims a strike on Ali Al Salem air base, Kuwait (US no comment; Kuwait condemns); Trump (Sun, Doral): 'we may go offensive and just finish it all up'; Araghchi: 'Iran cannot be sanctioned or blockaded'; Brent Mon $85.68 at 03:59 GMT (Reuters via BOE Report), later $84.89 at 11:55 am ET. "
             "G20 day one (Mon US, Trump National Doral): Trump: 'It'll be a very successful two days', 'We look forward to working with China on the refineries', 'Zelenskyy is not a member of the G20'; Xi arrived last, warned against 'protectionism', 'keep global industrial and supply chains stable and unimpeded'; no joint declaration expected (SCMP); Lavrov in person, skipped the family photo; Trump–Xi dinner Tue (US). "
             "Ukraine: Russia's defence ministry: no artillery, missile, air or drone strikes 24–26 Dec, 31 Dec–2 Jan, 6–8 Jan, 'a complete ceasefire along the entire line of contact'; Zelensky: Ukraine 'ready to ensure' it; Trump: the war kills '25,000 people a month' (CBS); POW swap 1,702 each 15–16 Dec in Belarus (Ushakov, Kyiv Independent); "
             "night to Mon 14 Dec: 123 drones, 93 downed; Dnipro electric locomotive hit, 1 killed; at least 9 hurt (Dnipro, Zaporizhzhia, Uman) (ZMINA). "
             "Today in history: 15 Dec 2001, the Leaning Tower of Pisa reopens after closing in 1990; 1994 attempt almost toppled it; soil removed under the foundations, steel cables; ~44 cm (17 in) straighter, back to 1838; $27m; ~56 m; built 1173–1360; 293 steps; first 10 visitors free; Jamiolkowski: 'The tower has recovered, but like elderly people it needs treatment' (History.com, AP). "
             "Good news: Luna, a spaniel from Northampton, fell ~300 ft down Constitution Hill near Aberystwyth on 14 Aug; 10+ hours on a rocky beach overnight; a fisherman spotted her; RNLI volunteers coaxed her aboard with blankets, a plastic box and dog treats; broken pelvis, a leg broken in four places, surgery; £4,500 raised for vet bills, the rest to Aberystwyth RNLI; "
             "Mon 14 Dec owner Kevin Burdon brought her back to thank the crew, who gave her a festive RNLI dog jumper; Burdon: 'The care and compassion given to Luna by the crew was just incredible'; Seren James-Williams: 'Never did we think we'd be seeing Luna again' (Cambrian News, PA via Yahoo). "
             "Grammar of the day: weil + the verb at the end. Exam ear: an announcement in a tower. Every line in English, then German; then all the German again. "
             "Sources: Bureau of Meteorology; WillyWeather; The JC; SBS; AAP via Michael West; Euronews; Yahoo / AAP; ABC; The Nightly; AAP News; Forbes Australia; The Spectator Australia; Jerusalem Post; Al Jazeera; Marine Insight; WOL; BOE Report / Reuters; newscord; "
             "AP via Springfield News-Sun; SCMP; Asharq Al-Awsat; CBS News; Kyiv Independent; RBC-Ukraine; NewsLantern; ZMINA; History.com; AP via News On 6; Cambrian News; PA via Yahoo."),
 "lines": L,
}

# target words: cards first answered on the 4 am day 14 Dec after yesterday's run = 25 nouns (scenes 64–74, 97); his last answer 14 Dec 20:42.
# yesterday's 16 (scene 63) left out; Typ, Kumpel, Pilot, Clown, Papa, Arsch, Idiot, Ball, Tod skipped (no natural place / register / care).
TARGETS = {
 "der Grund": r"\bgr(u|ü)nde?\b", "der Plan": r"\bpl(an|äne)\b", "der Fehler": r"\bfehler\w*\b", "der Rest": r"\brest\b",
 "der Sinn": r"\bsinn\b", "der Traum": r"\btr(au|äu)me?\b", "der Augenblick": r"\baugenblick\w*\b", "der Partner": r"\bpartner\w*\b",
 "der Unfall": r"\bunf(a|ä)lle?\b", "der Erfolg": r"\berfolge?s?\b", "der Schmerz": r"\bschmerz(en)?\b", "der Körper": r"\bkörper\b",
 "der Reporter": r"\breporter\w*\b", "der Schatz": r"\bschatz\b", "der Liebling": r"\bliebling\w*\b", "der Kerl": r"\bkerle?\b", }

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
