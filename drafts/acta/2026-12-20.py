# Ex Ōre Equī · Deutsch · Sonntag 20 Dezember 2026. Free voices (Jenny + Thorsten). English → German on every line, then all the German again.
# Level: from 11 Dec = A2 (wenn, relative clauses, werden future). Grammar of the day (Sunday): clock times.
# Sources (read 20 Dec 2026, early morning, Canberra): see the job summary.
import json, re
L = []
def en(t): L.append(['en', t])
def p1(t): L.append(['p1', t])
def pl(e, t): L.append(['pl', e, t])
def spl(e, t): L.append(['spl', e, t])
def p1pl(e, t): L.append(['p1pl', e, t])

# ---------------- opening ----------------
spl("Hello, listeners. This is the news, straight from the horse's mouth.", "Hallo, liebe Hörer. Hier sind die Nachrichten, direkt vom Pferd.")
pl("Today is Sunday, the twentieth of December, 2026. In five days it is Christmas.", "Heute ist Sonntag, der zwanzigste Dezember zweitausendsechsundzwanzig. In fünf Tagen ist Weihnachten.")
pl("First the weather. Then Australia: petrol for the next crisis, and an opinion about a very small animal.", "Zuerst das Wetter. Dann Australien: Benzin für die nächste Krise und eine Meinung über ein sehr kleines Tier.")
pl("Then the world, history, and a woman who disappears in the sand.", "Dann die Welt, die Geschichte und eine Frau, die im Sand verschwindet.")

# ---------------- weather ----------------
en("Weather. Canberra: 11 to 31, no rain. Monday 13 to 34.")
spl("The weather.", "Das Wetter.")
pl("Today in Canberra: partly cloudy. In the morning eleven degrees, in the afternoon thirty-one degrees and sun.", "Heute in Canberra: teils bewölkt. Am Morgen elf Grad, am Nachmittag einunddreißig Grad und Sonne.")
pl("Rain: zero per cent. In the evening comes a wind from the east.", "Regen: null Prozent. Am Abend kommt Wind aus Osten.")
pl("Tomorrow, Monday: thirteen to thirty-four degrees. The heat is coming back.", "Morgen, am Montag: dreizehn bis vierunddreißig Grad. Die Hitze kommt zurück.")
pl("In Sydney twenty-six degrees, partly cloudy, perhaps showers. In Melbourne twenty-six degrees, partly cloudy.", "In Sydney sechsundzwanzig Grad, teils bewölkt, vielleicht Schauer. In Melbourne sechsundzwanzig Grad, teils bewölkt.")
pl("In Brisbane twenty-six degrees and rain. In Perth thirty-one degrees, perhaps a thunderstorm.", "In Brisbane sechsundzwanzig Grad und Regen. In Perth einunddreißig Grad, vielleicht ein Gewitter.")
pl("In Adelaide thirty-three degrees and sun. In Hobart twenty-four degrees and sun. In Darwin thirty-three degrees and thunderstorms.", "In Adelaide dreiunddreißig Grad und Sonne. In Hobart vierundzwanzig Grad und Sonne. In Darwin dreiunddreißig Grad und Gewitter.")
pl("And in Canberra, perhaps fog early in the morning. The grass disappears, and the horse looks for it everywhere. Just a moment! There it is. It is at the bottom. As always.", "Und in Canberra früh am Morgen vielleicht Nebel. Das Gras verschwindet, und das Pferd sucht es überall. Moment mal! Da ist es. Es ist unten. Wie immer.")

# ---------------- Australia: fuel ----------------
en("Australia. New fuel rules: Labor wants 30 days of petrol, the Coalition 60.")
spl("Australia.", "Australien.")
pl("How long will the petrol last in Australia if no ship comes any more? Today: forty-one days.", "Wie lange reicht das Benzin in Australien, wenn kein Schiff mehr kommt? Heute: einundvierzig Tage.")
pl("The energy minister, Chris Bowen, says: the companies must keep more petrol and diesel in the country.", "Der Energieminister Chris Bowen sagt: Die Firmen müssen mehr Benzin und Diesel im Land halten.")
pl("When the war in Iran began, the government relaxed the rules. From the first of February the old rules apply again.", "Als der Krieg im Iran angefangen hat, hat die Regierung die Regeln gelockert. Ab dem ersten Februar gelten wieder die alten Regeln.")
pl("And from the first of July the companies must keep petrol for thirty days. That is three days more than before.", "Und ab dem ersten Juli müssen die Firmen Benzin für dreißig Tage halten. Das sind drei Tage mehr als vorher.")
pl("Is that enough? The opposition says no. It would rather have sixty days. And the international recommendation? Ninety.", "Reicht das? Die Opposition sagt nein. Sie möchte lieber sechzig Tage. Und die internationale Empfehlung? Neunzig.")
pl("Australia once had more refineries. Since 2013 four of them have closed. Only two are left, in Geelong and Brisbane.", "Australien hatte früher mehr Raffinerien. Seit zweitausenddreizehn haben vier davon geschlossen. Nur zwei sind noch da, in Geelong und Brisbane.")
pl("Bowen says: today we have more fuel than at the start of the war. That is good for Christmas.", "Bowen sagt: Heute haben wir mehr Kraftstoff als am Anfang vom Krieg. Das ist gut für Weihnachten.")
pl("So no worry about the holiday: thirty-eight ships with fuel are on the way. A litre of petrol costs about one dollar ninety-two.", "Also keine Sorge um den Urlaub: Achtunddreißig Schiffe mit Kraftstoff sind unterwegs. Ein Liter Benzin kostet rund einen Dollar zweiundneunzig.")
pl("In the stable there is a reserve too: hay for ninety days. After three days it has disappeared. The horse knows nothing about it.", "Im Stall gibt es auch eine Reserve: Heu für neunzig Tage. Nach drei Tagen ist sie verschwunden. Das Pferd weiß nichts davon.")

# ---------------- opinion ----------------
en("Opinion: Michael Toby in the Spectator Australia: 'Green tape and the Golden Sun Moth'.")
spl("Now: an opinion.", "Jetzt: eine Meinung.")
pl("This is the opinion of Michael Toby in the Spectator Australia. The title: Green tape and the golden sun moth.", "Das ist die Meinung von Michael Toby im Spectator Australia. Der Titel: Grüne Bürokratie und die goldene Sonnenmotte.")
pl("Imagine: a moth that lives only one to four days. It has no mouth and cannot eat.", "Stellen Sie sich vor: eine Motte, die nur ein bis vier Tage lebt. Sie hat keinen Mund und kann nicht fressen.")
pl("It lives in the grass near Melbourne, exactly where people want to build cheap houses. And it is protected.", "Sie lebt im Gras bei Melbourne, genau dort, wo man günstige Häuser bauen will. Und sie ist geschützt.")
pl("Anyone who wants to build must look for the moth beforehand. That is possible for two weeks a year at most.", "Wer bauen will, muss vorher die Motte suchen. Das geht höchstens zwei Wochen im Jahr.")
pl("And if somebody finds it? Then the company must build somewhere else, or keep land free for the moth.", "Und wenn jemand sie findet? Dann muss die Firma woanders bauen oder Land für die Motte freihalten.")
pl("A building company estimates: because of the moth, every house in one project costs ten thousand dollars more.", "Eine Baufirma schätzt: Wegen der Motte kostet jedes Haus in einem Projekt zehntausend Dollar mehr.")
pl("Toby thinks: in the end, the people who want to buy their first house lose. He hopes that the new government in Victoria will help them.", "Toby meint: Am Ende verlieren die Menschen, die ihr erstes Haus kaufen wollen. Er hofft, dass die neue Regierung in Victoria ihnen hilft.")
pl("Just a moment! An animal that eats nothing gets a whole field full of grass. An animal that eats only grass gets a fence. The horse would like to speak to the minister.", "Moment mal! Ein Tier, das nichts frisst, bekommt eine ganze Wiese voll Gras. Ein Tier, das nur Gras frisst, bekommt einen Zaun. Das Pferd möchte bitte mit dem Minister sprechen.")

# ---------------- Iran ----------------
en("Iran: the Revolutionary Guard claims four burning tankers. Then the wind closes the Strait of Hormuz.")
spl("The world. First, Iran.", "Die Welt. Zuerst der Iran.")
pl("Yesterday we said: Iran shows a video with mines. Today: the Revolutionary Guard reports four burning tankers.", "Gestern haben wir gesagt: Der Iran zeigt ein Video mit Minen. Heute: Die Revolutionsgarde meldet vier brennende Tanker.")
pl("It says: in the Strait of Hormuz the tankers were pumping oil onto other ships. Then there were explosions.", "Sie sagt: In der Straße von Hormus haben die Tanker Öl auf andere Schiffe gepumpt. Dann hat es Explosionen gegeben.")
pl("Is that true? The news agency Reuters could not confirm it.", "Ist das wahr? Die Nachrichtenagentur Reuters konnte es nicht bestätigen.")
pl("And all the mines? The agency AFP has read about two hundred reports about incidents at sea. Not one of them talks about a mine hit.", "Und die vielen Minen? Die Agentur AFP hat rund zweihundert Berichte über Vorfälle auf See gelesen. Keiner davon spricht von einem Minentreffer.")
pl("On Saturday Iran also closed the strait, until Sunday morning. The reason this time: strong wind.", "Am Samstag hat der Iran auch die Straße von Hormus geschlossen, bis Sonntagmorgen. Der Grund war diesmal: starker Wind.")
pl("Just a moment! Drones, rockets, a video. And in the end the wind does it. The horse has always said: the wind is the boss. And it never gives an interview.", "Moment mal! Drohnen, Raketen, ein Video. Und am Ende macht es der Wind. Das Pferd hat es immer gesagt: Der Wind ist der Chef. Und er gibt nie ein Interview.")
pl("The oil price: on Friday Brent cost ninety dollars and two cents at the end. In one week the price rose by over six per cent.", "Der Ölpreis: Brent hat am Freitag zum Schluss neunzig Dollar und zwei Cent gekostet. In einer Woche ist der Preis um über sechs Prozent gestiegen.")
pl("But Iran is losing a lot of money. The bank JPMorgan says: by sea, Iran now sells almost no oil.", "Aber der Iran verliert viel Geld. Die Bank JPMorgan sagt: Über das Meer verkauft der Iran fast kein Öl mehr.")
pl("And in Berlin eight foreign ministers met. Germany's foreign minister, Johann Wadephul, says: they are looking for a diplomatic way with Iran. Good luck!", "Und in Berlin haben sich acht Außenminister getroffen. Der deutsche Außenminister Johann Wadephul sagt: Sie suchen einen diplomatischen Weg mit dem Iran. Viel Glück!")

# ---------------- Ukraine ----------------
en("Ukraine: Zelensky wants one long ceasefire, from 24 December to 8 January.")
spl("Now Ukraine.", "Jetzt die Ukraine.")
pl("Yesterday we said: at the holidays there are to be ceasefires. Today: Zelensky would rather have one long one than three short ones.", "Gestern haben wir gesagt: An den Feiertagen soll es Waffenstillstände geben. Heute: Selenskyj möchte lieber einen langen als drei kurze.")
pl("It is to last from the twenty-fourth of December to the eighth of January. The idea comes from the French president, Macron.", "Er soll vom vierundzwanzigsten Dezember bis zum achten Januar dauern. Die Idee kommt vom französischen Präsidenten Macron.")
pl("Zelensky says: it can work, of course, if Russia wants it too. But there is no yes from Moscow yet.", "Selenskyj sagt: Das kann natürlich funktionieren, wenn Russland es auch will. Aber ein Ja aus Moskau gibt es noch nicht.")
pl("Three short breaks or one long one? The horse would rather take the long one. And afterwards the three short ones too.", "Drei kurze Pausen oder eine lange? Das Pferd nimmt lieber die lange. Und danach auch noch die drei kurzen.")
pl("And the Crimean Bridge? It is holding, says Moscow. The trains are running again. Ukraine has not said anything about the attack yet.", "Und die Krim-Brücke? Sie hält, sagt Moskau. Die Züge fahren wieder. Die Ukraine hat zu dem Angriff noch nichts gesagt.")
pl("In the night to Saturday Russia sent one hundred and fifty-five drones and three rockets. The air defence stopped one hundred and twenty-six drones.", "In der Nacht zum Samstag hat Russland hundertfünfundfünfzig Drohnen und drei Raketen geschickt. Die Luftabwehr hat hundertsechsundzwanzig Drohnen gestoppt.")
pl("In one day eight people died. At least thirty-nine people were hurt, among them four children.", "An einem Tag sind acht Menschen gestorben. Mindestens neununddreißig Menschen waren verletzt, darunter vier Kinder.")

# ---------------- today in history ----------------
en("Today in history: 20 December 1951, Idaho: nuclear power lights four light bulbs.")
spl("Today in history.", "Heute in der Geschichte.")
pl("The twentieth of December 1951. A small house in the desert, in Idaho in the USA.", "Der zwanzigste Dezember neunzehnhunderteinundfünfzig. Ein kleines Haus in der Wüste, in Idaho in den USA.")
pl("Imagine: before that, nobody had electricity from nuclear power. Now it is twenty-three minutes past one, and four light bulbs are shining.", "Stellen Sie sich vor: Vorher hatte kein Mensch Strom aus Atomenergie. Jetzt ist es dreiundzwanzig nach eins, und vier Glühbirnen leuchten.")
pl("The director, Walter Zinn, writes in the logbook: electricity flows from atomic energy.", "Der Direktor Walter Zinn schreibt ins Logbuch: Strom fließt aus Atomenergie.")
pl("Harold Lichtenberger had to switch on the electricity. Was he proud? He said: the switches interested me more.", "Harold Lichtenberger musste den Strom einschalten. War er stolz? Er hat gesagt: Die Schalter haben mich mehr interessiert.")
pl("Nobody clapped. But sixteen men wrote their names on the wall with chalk. The names of the women came only in 1995.", "Niemand hat geklatscht. Aber sechzehn Männer haben ihre Namen mit Kreide an die Wand geschrieben. Die Namen von den Frauen sind erst neunzehnhundertfünfundneunzig gekommen.")
pl("It is afternoon, and outside it is light. Clever men build a reactor, and then they switch on the light in the daytime. It really is true. The horse needs no reactor for light. It goes outside.", "Es ist Nachmittag, und draußen ist es hell. Kluge Männer bauen einen Reaktor, und dann machen sie am Tag das Licht an. Wirklich wahr. Das Pferd braucht für Licht keinen Reaktor. Es geht nach draußen.")
pl("And Australia? To this day there is no nuclear power station here. Our four light bulbs are still ahead of us.", "Und Australien? Hier gibt es bis heute kein Atomkraftwerk. Unsere vier Glühbirnen liegen noch vor uns.")

# ---------------- good news ----------------
en("Good news: a dog lead saves Yvonne Barron, 83, from the sand.")
spl("And now, a good piece of news.", "Und jetzt eine gute Nachricht.")
pl("Yvonne Barron is eighty-three years old. A short time ago she went for a walk on the beach with her dog Frankie.", "Yvonne Barron ist dreiundachtzig Jahre alt. Vor Kurzem ist sie mit ihrem Hund Frankie am Strand spazieren gegangen.")
pl("The beach is in Western Australia, about two hundred kilometres south of Perth.", "Der Strand ist in Westaustralien, rund zweihundert Kilometer südlich von Perth.")
pl("Suddenly the sand did not hold any more. First one leg disappeared, then Yvonne was in the sand up to her waist.", "Plötzlich hat der Sand nicht mehr gehalten. Zuerst ist ein Bein verschwunden, dann war Yvonne bis zur Taille im Sand.")
pl("She says: then I thought: now I'm in trouble.", "Sie sagt: Da habe ich gedacht: Jetzt habe ich ein Problem.")
pl("But a man saw her. His name is Neil. He had a dog lead with him, and he threw it to her.", "Aber ein Mann hat sie gesehen. Er heißt Neil. Er hatte eine Hundeleine dabei, und die hat er ihr zugeworfen.")
pl("Then he tied the lead around her waist. He had to pull slowly. And he saved her!", "Dann hat er die Leine um ihre Taille gebunden. Er musste langsam ziehen. Und er hat sie gerettet!")
pl("Yvonne was full of mud. Now she is looking for Neil, because she wants to give him a present. Good luck, Yvonne!", "Yvonne war voller Schlamm. Jetzt sucht sie Neil, weil sie ihm ein Geschenk geben will. Viel Glück, Yvonne!")
pl("A lead can save a life. The horse never liked its lead. Now it says: all right, but only in the sand!", "Eine Leine kann ein Leben retten. Das Pferd hatte seine Leine nie gern. Jetzt sagt es: Na gut, aber nur im Sand!")

# ---------------- grammar of the day: clock times ----------------
spl("The grammar of the day.", "Die Grammatik des Tages.")
en("Pattern of the day: clock times. 'Halb' looks forward: halb neun = 8:30.")
pl("The forecast for Canberra comes at five past five.", "Die Vorhersage für Canberra kommt um fünf nach fünf.")
pl("At twenty-three minutes past one the first light bulb lights up.", "Um dreiundzwanzig nach eins leuchtet die erste Glühbirne.")
pl("When it is half past eight in the morning in Canberra, it is half past ten in the evening in Berlin.", "Wenn es in Canberra halb neun morgens ist, ist es in Berlin halb elf abends.")
pl("At a quarter to six the horse eats its breakfast. At a quarter past six it asks: when is breakfast?", "Um Viertel vor sechs frisst das Pferd sein Frühstück. Um Viertel nach sechs fragt es: Wann gibt es Frühstück?")

# ---------------- Hörtest (exam ear) ----------------
spl("The exam ear.", "Der Hörtest.")
en("Exam ear. German only, one time. The phone line of a cinema. Listen for the time.")
pl("Listen carefully. Afterwards comes a question. Let's go!", "Hören Sie gut zu. Nachher kommt eine Frage. Los geht's!")
p1("Guten Tag, hier ist das Kino am Bahnhof. Heute zeigen wir den Film: Das Pferd im Schnee.")
p1("Der Film fängt heute nicht um sechs Uhr an, sondern erst um Viertel nach sechs.")
p1("Eine Karte kostet elf Euro. Kinder bezahlen nur acht Euro.")
p1("Bitte kommen Sie eine halbe Stunde vorher, denn es gibt nur noch wenige Plätze.")
p1("Hunde müssen leider draußen bleiben. Viel Spaß im Kino!")
pl("Question: when does the film start?", "Frage: Wann fängt der Film an?")
pl("Answer: at a quarter past six, not at six o'clock. Were you right?", "Antwort: um Viertel nach sechs, nicht um sechs Uhr. Hatten Sie recht?")

# ---------------- recap ----------------
spl("In short.", "Kurz gesagt.")
pl("Is there enough petrol? The companies must keep more of it in the country. The opposition would rather have sixty days.", "Reicht das Benzin? Die Firmen müssen mehr davon im Land halten. Die Opposition möchte lieber sechzig Tage.")
pl("A moth without a mouth makes houses more expensive, says Michael Toby.", "Eine Motte ohne Mund macht Häuser teurer, sagt Michael Toby.")
pl("The Revolutionary Guard reports four burning tankers. Is that true? Reuters could not confirm it.", "Die Revolutionsgarde meldet vier brennende Tanker. Ist das wahr? Reuters konnte es nicht bestätigen.")
pl("Zelensky wants one long ceasefire. There is no yes from Moscow yet.", "Selenskyj möchte einen langen Waffenstillstand. Ein Ja aus Moskau gibt es noch nicht.")
pl("Four light bulbs in the desert: that is how nuclear power began.", "Vier Glühbirnen in der Wüste: So hat der Strom aus Atomenergie angefangen.")
pl("And Neil saved Yvonne, with a dog lead. He only had to pull slowly.", "Und Neil hat Yvonne gerettet, mit einer Hundeleine. Er musste nur langsam ziehen.")

# ---------------- words of the day ----------------
spl("The words of the day. Let's go!", "Die Wörter des Tages. Los geht's!")
pl("to disappear", "verschwinden")
pl("The grass disappears in the fog.", "Das Gras verschwindet im Nebel.")
pl("to hold, to keep", "halten")
pl("Suddenly the sand did not hold any more.", "Plötzlich hat der Sand nicht mehr gehalten.")
pl("to lose", "verlieren")
pl("Iran is losing a lot of money.", "Der Iran verliert viel Geld.")
pl("beforehand", "vorher")
pl("Anyone who wants to build must look for the moth beforehand.", "Wer bauen will, muss vorher die Motte suchen.")
pl("of it, about it", "davon")
pl("The horse knows nothing about it.", "Das Pferd weiß nichts davon.")
pl("rather", "lieber")
pl("The horse would rather take the long break.", "Das Pferd nimmt lieber die lange Pause.")
pl("to imagine", "sich vorstellen")
pl("Imagine: a moth without a mouth.", "Stellen Sie sich vor: eine Motte ohne Mund.")
pl("to save", "retten")
pl("A lead can save a life.", "Eine Leine kann ein Leben retten.")
pl("Good luck!", "Viel Glück!")
pl("Yvonne is looking for Neil. Good luck!", "Yvonne sucht Neil. Viel Glück!")

# ---------------- close ----------------
pl("That was the news, straight from the horse's mouth. Goodbye, listeners. See you tomorrow.", "Das waren die Nachrichten, direkt vom Pferd. Auf Wiederhören, liebe Hörer. Bis morgen.")
p1pl("Now everything again, in German only.", "Jetzt alles noch einmal, nur auf Deutsch.")

JOB = "jobs/0120-news-2026-12-20.json"
job = {
 "type": "news", "lang": "de", "voice_de": "de_DE-thorsten-medium", "speed_de": 1.0,
 "date": "2026-12-20", "music": "v5",
 "title": "Ex Ōre Equī · Deutsch · Sonntag (Sun 20 Dec 2026)",
 "summary": ("Canberra: 11–31°, partly cloudy, perhaps early fog, rain 0%, easterly wind in the evening (BOM Lyneham, issued 5:05 am Sun). Monday 13–34°. "
             "Sydney 26 (partly cloudy, shower 20%), Melbourne 26 (partly cloudy), Brisbane 26 (showers 90%), Perth 31 (chance of a storm about the hills), Adelaide 33 (sunny; WillyWeather), Hobart 24 (sunny), Darwin about 33 (rain, storms) (BOM place pages; Sydney, Brisbane, Perth and Hobart from Saturday's issue). "
             "Australia: Chris Bowen (Sat 19 Dec): the cut to the minimum fuel stock rule ends 1 Feb 2027; from 1 July 2027 30 days of petrol and 34 of diesel; 41 days of petrol in stock now, 38 fuel ships on the way, about $1.92 a litre; two refineries left (Geelong, Brisbane), four closed since 2013; the Coalition wants at least 60 days; the international recommendation is 90; Bowen: 'We have more fuel in Australia today … than we had when the war began, that puts us in very good stead for Christmas' (ABC, AAP via Yahoo). "
             "Opinion: Michael Toby, 'Green tape and the Golden Sun Moth' (Spectator Australia, 18 Dec): a protected moth that lives one to four days, 'is born without mouthparts and cannot eat'; one builder's estimate of $10,000 per home. "
             "Iran: the IRGC navy says four tankers caught fire after explosions during oil transfers in Hormuz (Reuters could not verify; Al Arabiya); about 200 incident reports read by AFP, none mentions a mine strike; eight foreign ministers in Berlin, Wadephul on diplomatic channels with Iran (Gulf News); Iran closes the strait until Sunday morning because of strong winds (state media, Reuters via MarketScreener); Brent settled at $90.02 Fri, +6.2% in the week, JPMorgan: Iran's own seaborne exports effectively zero (The Nation). "
             "Ukraine: Zelensky backs Macron's idea of one ceasefire from 24 Dec to 8 Jan: 'It can work, of course, if Russia wants it too' (CBS News); Crimean Bridge: trains run again, Khusnullin 'No critical damage has been caused' (Breitbart); night to Sat 155 drones and 3 ballistic missiles, 126 drones stopped, 8 dead and at least 39 hurt in a day (Kyiv Independent). "
             "Today in history: 20 Dec 1951, EBR-I in Idaho makes the first usable electricity from nuclear energy: 1:23 pm by the logbook, four 200-watt bulbs, Walter Zinn: 'electricity flows from atomic energy' (Idaho National Laboratory, American Nuclear Society, Argonne, Smithsonian). "
             "Good news: Yvonne Barron (83) sinks to her waist in soft sand at Port Geographe WA; a passer-by called Neil pulls her out with his dog lead (ABC 17 Dec). "
             "Grammar of the day: clock times. Exam ear: the phone line of a cinema. Every line in English, then German; then all the German again. "
             "Sources: Bureau of Meteorology; WillyWeather; ABC; AAP via Yahoo; Spectator Australia; Al Arabiya; Gulf News; MarketScreener; The Nation; CBS News; Breitbart; Kyiv Independent; INL; ANS; Argonne; Smithsonian Magazine."),
 "lines": L,
}

# target words: no card first answered on the 4 am days 19–20 Dec (his last answer 17 Dec 22:15), so his most missed cards of the last 7 days.
TARGETS = {
 "verschwinden": r"\bverschw(inden|indet|unden)\b", "halten": r"\b(halten|hält|gehalten)\b", "verlieren": r"\bverlier(en|t)\b", "vorher": r"\bvorher\b",
 "davon": r"\bdavon\b", "lieber": r"\blieber\b", "sich vorstellen": r"\bstellen sie sich vor\b|\bsich vorstellen\b", "retten": r"\b(retten|gerettet|rettet)\b",
 "Viel Glück!": r"\bviel glück\b", "Moment mal!": r"\bmoment mal\b", "hatte": r"\bhatten?\b", "musste": r"\bmusste\b", "reichen": r"\breicht?e?n?\b",
 "wahr": r"\bwahr\b", }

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
