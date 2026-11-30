# Ex Ōre Equī · Deutsch · Dienstag 1 Dezember 2026. Free voices (Jenny + Thorsten). English → German on every line, then all the German again.
# Level: week 1 = A1 (main clauses, present tense; past only war/hatte). Grammar of the day (Tuesday): the verb at the end after weil.
# Sources (read 1 Dec 2026, early morning, Canberra): Bureau of Meteorology place pages (Braddon, Newtown, Northcote, Moorooka, Como, O'Halloran Hill,
# Geilston Bay, Berrimah) · ABC 30 Nov, The Australia Today, The Nightly, Crikey, SBS, NC Review 1 Dec, Bush Letter, ABS release calendar (Australia) ·
# CP24/AP, CBS News, Yahoo News, Euronews, Political.org, RTÉ/Reuters, FinanceFeeds (Iran, oil) · Al Jazeera, The Brief, Newscord (Spain) ·
# Kyiv Independent, h.ua, Kyiv Post, WSLS/AP, RFE/RL (Ukraine) · Gujarat Samachar, Bhaskar Live (good news, India).
import json, re
L = []
def en(t): L.append(['en', t])
def p1(t): L.append(['p1', t])
def pl(e, t): L.append(['pl', e, t])
def spl(e, t): L.append(['spl', e, t])
def p1pl(e, t): L.append(['p1pl', e, t])

# ---------------- opening ----------------
spl("Hello, listeners. This is the news, straight from the horse's mouth.", "Hallo, liebe Hörer. Hier sind die Nachrichten, direkt vom Pferd.")
pl("Today is Tuesday, the first of December, 2026. Summer begins.", "Heute ist Dienstag, der erste Dezember zweitausendsechsundzwanzig. Der Sommer beginnt.")
pl("First the weather. After that Australia: the new premier in Victoria.", "Zuerst das Wetter. Danach Australien: die neue Premierin in Victoria.")
pl("Then the world: Iran, Spain and Ukraine.", "Dann die Welt: der Iran, Spanien und die Ukraine.")
pl("Then a good piece of news, from India. Afterwards the grammar of the day and the words of the day.", "Dann eine gute Nachricht, aus Indien. Danach die Grammatik des Tages und die Wörter des Tages.")

# ---------------- weather ----------------
en("The weather. Canberra today: 9 to 26, cloud clearing. Wednesday: 12 to 30, mostly sunny, windy in the morning.")
spl("The weather.", "Das Wetter.")
pl("Today is the first of December. In Australia summer begins. In Germany and Austria winter begins.", "Heute ist der erste Dezember. In Australien beginnt der Sommer. In Deutschland und Österreich beginnt der Winter.")
pl("Today in Canberra: first clouds, then sun. At midday the wind comes from the north-west.", "Heute in Canberra: zuerst Wolken, dann Sonne. Am Mittag kommt der Wind aus dem Nordwesten.")
pl("In the morning nine degrees, in the afternoon twenty-six degrees. It probably does not rain.", "Am Morgen neun Grad, am Nachmittag sechsundzwanzig Grad. Es regnet wohl nicht.")
pl("Tomorrow, Wednesday, it becomes warmer: twelve to thirty degrees. Mostly sun, and in the morning a lot of wind.", "Morgen, am Mittwoch, wird es wärmer: zwölf bis dreißig Grad. Meistens Sonne, und am Morgen viel Wind.")
pl("Sun, warmth and fresh grass. For the first day of summer that fits very well.", "Sonne, Wärme und frisches Gras. Für den ersten Sommertag passt das sehr gut.")
pl("In Sydney twenty-five degrees and clouds.", "In Sydney fünfundzwanzig Grad und Wolken.")
pl("In Melbourne twenty-seven degrees and sun. Yesterday: a jumper. Today the jumper stays in the wardrobe.", "In Melbourne siebenundzwanzig Grad und Sonne. Gestern: ein Pullover. Heute bleibt der Pullover im Schrank.")
pl("In Brisbane twenty-eight degrees. In the morning perhaps a shower.", "In Brisbane achtundzwanzig Grad. Am Morgen vielleicht ein Schauer.")
pl("In Perth twenty-nine degrees and mostly sun.", "In Perth neunundzwanzig Grad und meistens Sonne.")
pl("In Adelaide twenty-nine degrees and sun.", "In Adelaide neunundzwanzig Grad und Sonne.")
pl("In Hobart twenty-four degrees and some clouds.", "In Hobart vierundzwanzig Grad und ein paar Wolken.")
pl("In Darwin thirty-six degrees. Perhaps a shower.", "In Darwin sechsunddreißig Grad. Vielleicht ein Schauer.")

# ---------------- Australia ----------------
en("Australia. Jess Wilson is sworn in as Victoria's 51st premier. The royal commission into the CFMEU is to be widened. Labor still has no leader. Angus Taylor: Albanese is next.")
spl("Australia.", "Australien.")
pl("Yesterday: the count goes on, and Labor has no leader. Today: Jess Wilson is premier, officially.", "Gestern: Die Zählung geht weiter, und Labor hat keinen Chef. Heute: Jess Wilson ist Premierin, offiziell.")
pl("On Monday morning the governor, Margaret Gardner, swears her in. She is the fifty-first premier of Victoria.", "Am Montagmorgen vereidigt die Gouverneurin Margaret Gardner sie. Sie ist die einundfünfzigste Premierin von Victoria.")
pl("She is also treasurer. Danny O'Brien from the Nationals becomes her deputy.", "Sie ist auch Finanzministerin. Danny O'Brien von den Nationals wird ihr Stellvertreter.")
pl("Jess Wilson says: in that moment I had tears in my eyes.", "Jess Wilson sagt: In dem Moment hatte ich Tränen in den Augen.")
pl("Now she sits in the premier's armchair, and she has a lot on her plate.", "Jetzt sitzt sie im Sessel von der Premierin, und sie hat viel auf dem Teller.")
pl("First: a big train project, the Suburban Rail Loop, for thirty-five billion dollars. She wants to pause it and review it, within one hundred days.", "Erstens: ein großes Zugprojekt, der Suburban Rail Loop, für fünfunddreißig Milliarden Dollar. Sie will es pausieren und prüfen, innerhalb von hundert Tagen.")
pl("Second: three thousand more police officers. Third: she wants to scrap Labor's laws on working from home.", "Zweitens: dreitausend Polizisten mehr. Drittens: Sie will die Gesetze von Labor über die Arbeit von zu Hause streichen.")
pl("And the commission of inquiry into the construction union CFMEU is to get bigger: for all unions. Wilson says: it must go to the heart of the corruption under the Labor government.", "Und die Untersuchungskommission zur Baugewerkschaft CFMEU soll größer werden: für alle Gewerkschaften. Wilson sagt: Sie muss zum Kern von der Korruption unter der Labor-Regierung gehen.")
pl("The parliament is to meet before Christmas: for new laws on bail and sentences.", "Das Parlament soll vor Weihnachten zusammenkommen: für neue Gesetze über Kaution und Strafen.")
pl("And the count? On Monday at seven forty-three the broadcaster ABC says: Coalition fifty-eight, Greens seven, Labor three. Twenty seats are still open.", "Und die Zählung? Am Montag um sieben Uhr dreiundvierzig sagt der Sender ABC: Koalition achtundfünfzig, Grüne sieben, Labor drei. Zwanzig Sitze sind noch offen.")
pl("The Liberals even win Mill Park, Yan Yean and Kalkallo. These seats now belong to the Liberals.", "Die Liberalen gewinnen sogar Mill Park, Yan Yean und Kalkallo. Diese Sitze gehören jetzt den Liberalen.")
pl("Tanya Plibersek from Labor says: Labor is totally on the floor.", "Tanya Plibersek von Labor sagt: Labor ist total am Boden.")
pl("Labor still has no leader. Reports say: perhaps Gabrielle Williams.", "Labor hat noch keinen Chef. Berichte sagen: vielleicht Gabrielle Williams.")
pl("Labor is looking for a leader for the sofa. Perhaps the party decides with a vote. Perhaps with rock, paper, scissors.", "Labor sucht einen Chef für das Sofa. Vielleicht entscheidet die Partei mit einer Wahl. Vielleicht mit Schere, Stein, Papier.")
pl("And who becomes the opposition? Labor with three seats, or the Greens with seven? That is still open.", "Und wer wird die Opposition? Labor mit drei Sitzen oder die Grünen mit sieben? Das ist noch offen.")
pl("Ellen Sandell from the Greens says: we are ready. The Greens are already the real opposition.", "Ellen Sandell von den Grünen sagt: Wir sind bereit. Die Grünen sind schon die echte Opposition.")
pl("And Canberra? Angus Taylor says: this is a strong condemnation of a rotten Labor government. And next it is Albanese's turn.", "Und Canberra? Angus Taylor sagt: Das ist eine starke Verurteilung von einer maroden Labor-Regierung. Und als Nächstes ist Albanese dran.")
pl("That was the first race. The big race is still to come.", "Das war das erste Rennen. Das große Rennen kommt noch.")
pl("Once more: Jess Wilson is the new premier, and Labor still has no leader.", "Noch einmal: Jess Wilson ist die neue Premierin, und Labor hat noch keinen Chef.")

# ---------------- Iran ----------------
en("Iran. A US aircraft destroys an Iranian sea drone in Hormuz 'before any sea mines were laid'. Iran's Revolutionary Guard claims three tankers hit mines (unverified). Bessent: the rial is worthless, 'just like in Weimar Germany'. Over 3 million rial to the dollar.")
spl("The world. First, Iran.", "Die Welt. Zuerst der Iran.")
pl("Yesterday: Iran says: first our demands, then the strait. Today: Araghchi says: nothing new in the talks with Washington.", "Gestern: Der Iran sagt: zuerst unsere Forderungen, dann die Straße. Heute: Araghtschi sagt: Nichts Neues in den Gesprächen mit Washington.")
pl("In the Strait of Hormuz an American plane destroys an Iranian boat without people: a sea drone.", "In der Straße von Hormus zerstört ein amerikanisches Flugzeug ein iranisches Boot ohne Menschen: eine Seedrohne.")
pl("The Americans say: the boat does not lay a single mine. The plane is faster.", "Die Amerikaner sagen: Das Boot legt keine einzige Mine. Das Flugzeug ist schneller.")
pl("The Revolutionary Guard of Iran says: three tankers run onto mines. Which tankers? Whom do they belong to? Iran does not say.", "Die Revolutionsgarde vom Iran sagt: Drei Tanker laufen auf Minen. Welche Tanker? Wem gehören sie? Das sagt der Iran nicht.")
pl("That is not confirmed.", "Das ist nicht bestätigt.")
pl("Somewhere in the water there are perhaps more mines. Where? Nobody knows that.", "Irgendwo im Wasser liegen vielleicht noch mehr Minen. Wo? Das weiß niemand.")
pl("The firm Kpler says: only thirty-one per cent of February's ships now go through the strait.", "Die Firma Kpler sagt: Nur einunddreißig Prozent von den Schiffen vom Februar fahren jetzt durch die Straße.")
pl("The Strait of Hormuz now has opening hours. Unfortunately nobody knows them.", "Die Straße von Hormus hat jetzt Öffnungszeiten. Leider kennt sie niemand.")
pl("And the money in Iran? On Sunday one dollar costs more than three million rial. Inflation in October: eighty-eight point seven per cent.", "Und das Geld im Iran? Am Sonntag kostet ein Dollar mehr als drei Millionen Rial. Die Inflation im Oktober: achtundachtzig Komma sieben Prozent.")
pl("Scott Bessent, the American treasury secretary, says: the money of the Iranians is worthless, just like in the Weimar Republic.", "Scott Bessent, der amerikanische Finanzminister, sagt: Das Geld von den Iranern ist wertlos, genau wie in der Weimarer Republik.")
pl("The rial is in the cellar. Or already under the cellar floor.", "Der Rial ist im Keller. Oder schon unter dem Boden vom Keller.")
pl("And for one dollar? Not even a bale of hay.", "Und für einen Dollar? Nicht einmal einen Ballen Heu.")
pl("Once more: an American plane destroys a sea drone, the strait has opening hours, and the rial is in the cellar.", "Noch einmal: Ein amerikanisches Flugzeug zerstört eine Seedrohne, die Straße hat Öffnungszeiten, und der Rial ist im Keller.")

# ---------------- Spain ----------------
en("Spain swings right. Feijóo's People's Party wins Sunday's snap election with about 134 of 350 seats; Vox 52, up 19; together about 186, a majority. Turnout 79.5%. Sánchez quits as Socialist leader.")
spl("Now Spain.", "Jetzt Spanien.")
pl("On Sunday Spain votes. It is a snap election.", "Am Sonntag wählt Spanien. Es ist eine Neuwahl.")
pl("The winner is the People's Party, the conservatives, with Alberto Núñez Feijóo. It has about one hundred and thirty-four seats.", "Der Gewinner ist die Volkspartei, die Konservativen, mit Alberto Núñez Feijóo. Sie hat etwa hundertvierunddreißig Sitze.")
pl("The Socialists of Pedro Sánchez have one hundred and sixteen.", "Die Sozialisten von Pedro Sánchez haben hundertsechzehn.")
pl("And Vox, the party on the far right, even wins nineteen seats more. Now it has fifty-two.", "Und Vox, die Partei ganz rechts, gewinnt sogar neunzehn Sitze mehr. Jetzt hat sie zweiundfünfzig.")
pl("The parliament has three hundred and fifty seats. For a majority you need one hundred and seventy-six.", "Das Parlament hat dreihundertfünfzig Sitze. Für eine Mehrheit braucht man hundertsechsundsiebzig.")
pl("The People's Party and Vox together: about one hundred and eighty-six. Does that fit? Yes, that fits.", "Die Volkspartei und Vox zusammen: etwa hundertsechsundachtzig. Passt das? Ja, das passt.")
pl("Turnout is seventy-nine point five per cent. It was last this high in 1982.", "Die Wahlbeteiligung liegt bei neunundsiebzig Komma fünf Prozent. So hoch war sie zuletzt neunzehnhundertzweiundachtzig.")
pl("Santiago Abascal from Vox says: mission complete!", "Santiago Abascal von Vox sagt: Mission erfüllt!")
pl("Feijóo says: he wants to try. He wants to govern for everyone.", "Feijóo sagt: Er will es versuchen. Er will für alle regieren.")
pl("Spain has famous horses, the Andalusians. Do they vote too? No. They have no hands for the ballot paper. Only hooves.", "Spanien hat berühmte Pferde, die Andalusier. Wählen sie auch? Nein. Sie haben keine Hände für den Wahlzettel. Nur Hufe.")
pl("And Pedro Sánchez? On Monday he says he is quitting, as leader of the Socialists and as an MP.", "Und Pedro Sánchez? Am Montag sagt er: Er hört auf, als Chef von den Sozialisten und als Abgeordneter.")
pl("He says: the progressive bloc was not strong enough.", "Er sagt: Der progressive Block war nicht stark genug.")
pl("Pedro Sánchez throws in the towel.", "Pedro Sánchez wirft das Handtuch.")
pl("Once more: in Spain the right wins, Vox even wins nineteen seats more, and Sánchez throws in the towel.", "Noch einmal: In Spanien gewinnt die Rechte, Vox gewinnt sogar neunzehn Sitze mehr, und Sánchez wirft das Handtuch.")

# ---------------- Ukraine ----------------
en("Ukraine. 139 drones overnight into Monday, 104 downed. In one day 5 dead, 57 hurt. Power cuts in nine regions. EU and NATO officials in Kyiv. Still no date for the prisoner swap.")
spl("Now Ukraine.", "Jetzt die Ukraine.")
pl("Yesterday: many people have no light. Today: again drones, and again no light.", "Gestern: Viele Leute haben kein Licht. Heute: wieder Drohnen, und wieder kein Licht.")
pl("In the night to Monday Russia sends one hundred and thirty-nine drones. The air force stops one hundred and four.", "In der Nacht auf Montag schickt Russland hundertneununddreißig Drohnen. Die Luftwaffe stoppt hundertvier.")
pl("In one day five people die. Fifty-seven are injured, also seven children.", "An einem Tag sterben fünf Menschen. Siebenundfünfzig sind verletzt, auch sieben Kinder.")
pl("On Monday morning some people in nine regions have no power.", "Am Montagmorgen haben manche Leute in neun Regionen keinen Strom.")
pl("Guests from the EU and from NATO are in Kyiv. They do not tour the city. They talk about security.", "Gäste von der EU und von der NATO sind in Kiew. Sie besichtigen die Stadt nicht. Sie sprechen über Sicherheit.")
pl("Also there: a general from NATO. A general without a horse? That is normal today. Unfortunately.", "Auch dabei: ein General von der NATO. Ein General ohne Pferd? Das ist heute normal. Leider.")
pl("And the exchange of prisoners? Unfortunately still no date.", "Und der Austausch von Gefangenen? Leider immer noch kein Termin.")
pl("Once more: one hundred and thirty-nine drones, no power in nine regions, and still no date.", "Noch einmal: hundertneununddreißig Drohnen, kein Strom in neun Regionen, und immer noch kein Termin.")

# ---------------- good news ----------------
en("Good news. A man missing for 27 years is found on a train in India and meets his son again (Gujarat Samachar).")
spl("And now, a good piece of news. From India.", "Und jetzt eine gute Nachricht. Aus Indien.")
pl("Ashok Kumar Motilal is seventy-six years old. He comes from a village in Rajasthan, in India.", "Ashok Kumar Motilal ist sechsundsiebzig Jahre alt. Er kommt aus einem Dorf in Rajasthan, in Indien.")
pl("In 1999 he leaves his home. Where is he? Nobody knows that. For twenty-seven years.", "Im Jahr neunzehnhundertneunundneunzig verlässt er sein Zuhause. Wo ist er? Das weiß niemand. Siebenundzwanzig Jahre lang.")
pl("On Sunday, the twenty-ninth of November, he talks in a video call with the head of his village.", "Am Sonntag, dem neunundzwanzigsten November, spricht er in einem Videoanruf mit dem Chef von seinem Dorf.")
pl("A relative is a policeman in Mumbai. He sends a photo to the railway police in Ahmedabad.", "Ein Verwandter ist Polizist in Mumbai. Er schickt ein Foto an die Bahnpolizei in Ahmedabad.")
pl("The phone of the old man is in a train: in the Rajkot–Rewa Express.", "Das Handy vom alten Mann ist in einem Zug: im Rajkot-Rewa-Express.")
pl("The train stops in Ahmedabad, on platform seven. The police look, with the photo in the hand. There he is!", "Der Zug hält in Ahmedabad, auf Gleis sieben. Die Polizei sucht, mit dem Foto in der Hand. Da ist er!")
pl("A horse always finds the way home. This man needs twenty-seven years and a train for it.", "Ein Pferd findet immer den Weg nach Hause. Dieser Mann braucht dafür siebenundzwanzig Jahre und einen Zug.")
pl("On Monday, at twenty past five in the morning, his son Sandeep Kumar comes.", "Am Montag, um zwanzig nach fünf am Morgen, kommt sein Sohn Sandeep Kumar.")
pl("Father and son hug and cry.", "Vater und Sohn umarmen sich und weinen.")
pl("The police officers are moved too.", "Auch die Polizisten sind gerührt.")
pl("Once more: after twenty-seven years the police find a man in a train, and father and son cry.", "Noch einmal: Nach siebenundzwanzig Jahren findet die Polizei einen Mann im Zug, und Vater und Sohn weinen.")

# ---------------- grammar of the day: weil + verb at the end ----------------
spl("The grammar of the day.", "Die Grammatik des Tages.")
en("Pattern of the day: weil means because. After weil the verb goes to the very end: weil die Inflation sehr hoch ist.")
pl("Jess Wilson has a lot on her plate, because she is also treasurer.", "Jess Wilson hat viel auf dem Teller, weil sie auch Finanzministerin ist.")
pl("Labor has no leader, because Ben Carroll loses his seat.", "Labor hat keinen Chef, weil Ben Carroll seinen Sitz verliert.")
pl("The rial is in the cellar, because inflation is very high.", "Der Rial ist im Keller, weil die Inflation sehr hoch ist.")
pl("Pedro Sánchez throws in the towel, because the Socialists lose.", "Pedro Sánchez wirft das Handtuch, weil die Sozialisten verlieren.")
pl("Many people in Ukraine have no light, because Russia attacks the power stations.", "Viele Leute in der Ukraine haben kein Licht, weil Russland die Kraftwerke angreift.")
pl("Father and son cry, because they see each other again after twenty-seven years.", "Vater und Sohn weinen, weil sie sich nach siebenundzwanzig Jahren wiedersehen.")

# ---------------- recap ----------------
spl("In short.", "Kurz gesagt.")
pl("In Victoria Jess Wilson is now premier. She sits in the armchair and has a lot on her plate.", "In Victoria ist Jess Wilson jetzt Premierin. Sie sitzt im Sessel und hat viel auf dem Teller.")
pl("The Liberals even win Mill Park, Yan Yean and Kalkallo. Labor is on the floor and is looking for a leader for the sofa.", "Die Liberalen gewinnen sogar Mill Park, Yan Yean und Kalkallo. Labor ist am Boden und sucht einen Chef für das Sofa.")
pl("In Hormuz an American plane destroys a sea drone. Somewhere in the water there are perhaps more mines.", "In Hormus zerstört ein amerikanisches Flugzeug eine Seedrohne. Irgendwo im Wasser liegen vielleicht noch mehr Minen.")
pl("In Ukraine five people die. Guests from the EU and NATO do not tour Kyiv. They talk about security.", "In der Ukraine sterben fünf Menschen. Gäste von der EU und von der NATO besichtigen Kiew nicht. Sie sprechen über Sicherheit.")

spl("The words of the day.", "Die Wörter des Tages.")
pl("even", "sogar")
pl("The Liberals even win Kalkallo.", "Die Liberalen gewinnen sogar Kalkallo.")
pl("to belong to", "gehören")
pl("These seats now belong to the Liberals.", "Diese Sitze gehören jetzt den Liberalen.")
pl("somewhere", "irgendwo")
pl("Somewhere in the water there are perhaps mines.", "Irgendwo im Wasser liegen vielleicht Minen.")
pl("to fit", "passen")
pl("Does that fit? Yes, that fits.", "Passt das? Ja, das passt.")
pl("the opening hours", "die Öffnungszeiten")
pl("The strait now has opening hours.", "Die Straße hat jetzt Öffnungszeiten.")
pl("to tour, to visit a sight", "besichtigen")
pl("They do not tour the city.", "Sie besichtigen die Stadt nicht.")
pl("the armchair", "der Sessel")
pl("She sits in the premier's armchair.", "Sie sitzt im Sessel von der Premierin.")
pl("the sofa", "das Sofa")
pl("Labor is looking for a leader for the sofa.", "Labor sucht einen Chef für das Sofa.")
pl("the cellar", "der Keller")
pl("The rial is in the cellar.", "Der Rial ist im Keller.")
pl("the towel", "das Handtuch")
pl("Pedro Sánchez throws in the towel.", "Pedro Sánchez wirft das Handtuch.")

# ---------------- close ----------------
pl("That was the news, straight from the horse's mouth. Goodbye, listeners. See you tomorrow.", "Das waren die Nachrichten, direkt vom Pferd. Auf Wiederhören, liebe Hörer. Bis morgen.")
p1pl("Now everything again, in German only.", "Jetzt alles noch einmal, nur auf Deutsch.")

JOB = "jobs/0101-news-2026-12-01.json"
job = {
 "type": "news", "lang": "de", "voice_de": "de_DE-thorsten-medium", "speed_de": 1.0,
 "date": "2026-12-01", "music": "v5",
 "title": "Ex Ōre Equī · Deutsch · Dienstag (Tue 1 Dec 2026)",
 "summary": ("Canberra: 9–26°, cloud clearing, 5% rain, light winds, N–NW 15–25 km/h around midday. Wednesday 12–30°, mostly sunny, NW 25–40 km/h in the morning. "
             "Sydney 25 (cloudy), Melbourne 27 (sunny), Brisbane 28 (partly cloudy, a morning shower possible), Perth 29 (mostly sunny), Adelaide 29 (sunny), Hobart 24 (partly cloudy), Darwin 36 (possible shower). First day of summer. "
             "Australia: Jess Wilson sworn in Mon 30 Nov by Governor Margaret Gardner as Victoria's 51st premier, also treasurer; Nationals leader Danny O'Brien deputy premier; "
             "'I felt the tears welling up in my eyes in that moment'; priorities: pause and review the $35b Suburban Rail Loop within 100 days, 3,000 more police, drop Labor's work-from-home laws; "
             "Big Build/CFMEU royal commission to be widened to all unions, 'go to the heart of the corruption under the Labor government'; parliament before Christmas for bail and youth-sentencing laws. "
             "ABC projection 7:43 am Mon: Coalition 58, Greens 7, Labor 3, 20 in doubt; Liberals won Mill Park, Yan Yean and Kalkallo; Labor no leader (reports: Gabrielle Williams); "
             "Sandell: 'We are ready… the Greens have already been the real opposition'; Plibersek: Labor 'absolutely smashed'; Taylor: 'a strong condemnation of a rotten Labor government', voters 'coming next for Albanese'. "
             "ABS balance of payments 11:30 am today; RBA 2:30 pm Tue 8 Dec. "
             "Iran: CENTCOM: a US aircraft destroyed an IRGC sea drone in Hormuz 'before any sea mines were laid'; IRGC claims three tankers hit mines (unverified, no ships named); "
             "Araghchi: 'no new developments in negotiations with Washington', two-day plan stands; Kpler: Hormuz transits 31% of February's level; "
             "rial above 3 million per dollar on Sunday (Bonbast), October inflation 88.7%; Bessent: worthless currency 'just like in Weimar Germany'; Brent (Jan) ~$96.37 intraday Mon, November the first monthly loss since June (Reuters). "
             "Spain: PP (Feijóo) wins Sunday's snap election, ~134 of 350 seats (counts 132–134); PSOE 116; Vox 52 (+19); PP+Vox ~186 (majority 176); turnout 79.5%, highest since 1982; left of PSOE 31 → 17; "
             "Abascal 'Mission complete!'; Feijóo 'We are going to try to govern for everyone', prefers a PP minority government backed by Vox; Sánchez quits as PSOE leader and MP: 'progressive bloc has not been strong enough'. "
             "Ukraine: night to 30 Nov 139 drones, 104 downed or suppressed; past day 5 killed, 57 injured incl. 7 children; a drone struck 7 km from the Polish border (Dorohusk), Poland: drones 'did not enter Polish airspace'; "
             "power cuts for some customers in 9 regions Mon morning; temperatures can fall to −30°C; EU team (Björn Seibert) and NATO's Gen. Grynkewich in Kyiv on security guarantees; Peskov: no arrangements yet on the timing of the next meeting; no POW swap date. "
             "Good news: Ashok Kumar Motilal, 76, of Kali Pahadi, Rajasthan, missing since 1999, traced after a video call with his village head on 29 Nov; a relative (police, Mumbai) sent the photo to railway police in Ahmedabad; "
             "his phone traced to the Rajkot–Rewa Express; found on platform 7, Ahmedabad Junction; son Sandeep Kumar arrived ~5:20 am Mon 30 Nov; they 'embraced and wept'. "
             "Grammar of the day: weil + the verb at the end. Every line in English, then German; then all the German again. "
             "Sources: Bureau of Meteorology; ABC; The Australia Today; The Nightly; Crikey; SBS; NC Review; Bush Letter; ABS; CP24/AP; CBS News; Yahoo News; Euronews; Political.org; RTÉ/Reuters; FinanceFeeds; "
             "Al Jazeera; The Brief; Newscord; Kyiv Independent; h.ua; Kyiv Post; WSLS/AP; RFE/RL; Gujarat Samachar; Bhaskar Live."),
 "lines": L,
}

# target words (cards first answered 29–30 Nov, 42 candidates; yesterday's 15 left out; household nouns, family words, Ferien, falls (above the
# week-1 ceiling), Möbel, Spiegel, Fernseher, Ofen, Müll, Österreich (only once), Nudeln skipped: no natural place / care rule / length)
TARGETS = {
 "sogar": r"\bsogar\b", "gehören": r"\b(gehör\w*)\b", "irgendwo": r"\birgendwo\b", "passen": r"\b(pass\w*)\b",
 "die Öffnungszeiten": r"\bÖffnungszeiten\b", "besichtigen": r"\bbesichtig\w*", "der Sessel": r"\bSessel\b",
 "das Sofa": r"\bSofa\b", "der Boden": r"\bBoden\b", "der Keller": r"\bKeller\b", "das Handtuch": r"\bHandtuch\b",
 "der Teller": r"\bTeller\b",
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
