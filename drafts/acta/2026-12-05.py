# Ex Ōre Equī · Deutsch · Samstag 5 Dezember 2026. Free voices (Jenny + Thorsten). English → German on every line, then all the German again.
# Level: week 2 = A1 to A2 (Perfekt, weil / dass, separable verbs, dative, comparatives). Grammar of the day (Saturday): separable verbs.
# Sources (read 5 Dec 2026, early morning, Canberra): Bureau of Meteorology place pages (Griffith/Canberra, The Rocks, North Hobart, Berrimah),
# WillyWeather (Melbourne, Brisbane, Mount Hawthorn, West Beach) · The Nightly, ABC politics live blog 4 Dec (Australia) · The Spectator Australia (opinion) ·
# political.org, Gulf News, CBS News, Yahoo, Al Jazeera, FinScans, Trading Economics (Iran) · Ukrinform, Kyiv Independent, Euromaidan Press, Euronews,
# Meduza (Ukraine) · Canberra Daily (good news).
import json, re
L = []
def en(t): L.append(['en', t])
def p1(t): L.append(['p1', t])
def pl(e, t): L.append(['pl', e, t])
def spl(e, t): L.append(['spl', e, t])
def p1pl(e, t): L.append(['p1pl', e, t])

# ---------------- opening ----------------
spl("Hello, listeners. This is the news, straight from the horse's mouth.", "Hallo, liebe Hörer. Hier sind die Nachrichten, direkt vom Pferd.")
pl("Today is Saturday, the fifth of December, 2026.", "Heute ist Samstag, der fünfte Dezember zweitausendsechsundzwanzig.")
pl("First the weather. After that Australia: the hole in the budget gets bigger.", "Zuerst das Wetter. Danach Australien: Das Loch im Budget wird größer.")
pl("Then an opinion, and the world: Iran and Ukraine.", "Dann eine Meinung und die Welt: der Iran und die Ukraine.")
pl("And at the end a good piece of news from Canberra. With a horse. Let's go!", "Und am Ende eine gute Nachricht aus Canberra. Mit einem Pferd. Los geht's!")

# ---------------- weather ----------------
en("The weather. Canberra today: 15 to 32, sunny, no rain. Sunday: 13 to 34, sunny.")
spl("The weather.", "Das Wetter.")
pl("Today in Canberra: sun, all day. In the morning fifteen degrees, in the afternoon thirty-two degrees.", "Heute in Canberra: Sonne, den ganzen Tag. Am Morgen fünfzehn Grad, am Nachmittag zweiunddreißig Grad.")
pl("It does not rain. The chance is zero per cent.", "Es regnet nicht. Die Chance ist null Prozent.")
pl("The wind comes from the west and the north-west: twenty to thirty kilometres an hour. In the evening it is light.", "Der Wind kommt aus dem Westen und aus dem Nordwesten: zwanzig bis dreißig Kilometer pro Stunde. Am Abend ist er schwach.")
pl("Tomorrow, Sunday: thirteen to thirty-four degrees and sun. In the early morning perhaps fog.", "Morgen, am Sonntag: dreizehn bis vierunddreißig Grad und Sonne. Am frühen Morgen vielleicht Nebel.")
pl("Thirty-four degrees and no rain. The grass gets dry. Oh dear!", "Vierunddreißig Grad und kein Regen. Das Gras wird trocken. Oh je!")
pl("In Sydney twenty-seven degrees and a few clouds. In Melbourne twenty-five degrees and a few clouds.", "In Sydney siebenundzwanzig Grad und ein paar Wolken. In Melbourne fünfundzwanzig Grad und ein paar Wolken.")
pl("In Brisbane thirty-three degrees and mostly sun. In the afternoon perhaps a thunderstorm.", "In Brisbane dreiunddreißig Grad und meistens Sonne. Am Nachmittag vielleicht ein Gewitter.")
pl("In Perth thirty-one degrees and sun. There too, perhaps a thunderstorm in the afternoon.", "In Perth einunddreißig Grad und Sonne. Auch dort am Nachmittag vielleicht ein Gewitter.")
pl("In Adelaide twenty-nine degrees and mostly sun. In Hobart twenty degrees and clouds.", "In Adelaide neunundzwanzig Grad und meistens Sonne. In Hobart zwanzig Grad und Wolken.")
pl("In Darwin thirty-six degrees and a few clouds. Thirty-six degrees: today the slowest horse is the cleverest.", "In Darwin sechsunddreißig Grad und ein paar Wolken. Sechsunddreißig Grad: Heute ist das langsamste Pferd das klügste.")

# ---------------- Australia ----------------
en("Australia. Deloitte: the budget is about $40 billion worse. Chalmers and Hume fight over small businesses. Albanese: 'we'll take those lessons'.")
spl("Australia.", "Australien.")
pl("Yesterday: the taxes bring in fourteen billion dollars less. Today: the hole is even bigger.", "Gestern: Die Steuern bringen vierzehn Milliarden Dollar weniger. Heute: Das Loch ist sogar noch größer.")
pl("The firm Deloitte Access Economics says: the government gets fifteen point four billion dollars less than planned.", "Die Firma Deloitte Access Economics sagt: Die Regierung bekommt fünfzehn Komma vier Milliarden Dollar weniger als geplant.")
pl("And it spends twenty-four point six billion dollars more. Together: about forty billion dollars.", "Und sie gibt vierundzwanzig Komma sechs Milliarden Dollar mehr aus. Zusammen: etwa vierzig Milliarden Dollar.")
pl("Forty billion dollars. Oh dear! Everybody wants a piece of the cake. Only the cake is missing.", "Vierzig Milliarden Dollar. Oh je! Jeder will ein Stück vom Kuchen. Nur der Kuchen fehlt.")
pl("Unfortunately unemployment is rising: in May four point four per cent, in October four point nine per cent.", "Leider steigt die Arbeitslosigkeit: im Mai vier Komma vier Prozent, im Oktober vier Komma neun Prozent.")
pl("More people have no work, and they earn no money. And inflation is four point nine per cent too.", "Mehr Leute haben keine Arbeit, und sie verdienen kein Geld. Und die Inflation ist auch vier Komma neun Prozent.")
pl("Treasurer Jim Chalmers writes in the Daily Telegraph: more small businesses are opening than ever before.", "Finanzminister Jim Chalmers schreibt im Daily Telegraph: Mehr kleine Firmen machen auf als je zuvor.")
pl("Jane Hume, the deputy leader of the Liberals, says: an extraordinary outburst from a treasurer.", "Jane Hume, die Vizechefin von den Liberalen, sagt: ein außergewöhnlicher Ausbruch von einem Finanzminister.")
pl("And she says: every day forty-six businesses close.", "Und sie sagt: Jeden Tag machen sechsundvierzig Firmen zu.")
pl("Businesses open, businesses close. Like a stable door in the wind.", "Firmen machen auf, Firmen machen zu. Wie eine Stalltür im Wind.")
pl("Prime Minister Anthony Albanese talks about Victoria. He says: interest rates have gone up, people are under pressure, and we take these lessons with us.", "Premierminister Anthony Albanese spricht über Victoria. Er sagt: Die Zinsen sind gestiegen, die Leute sind unter Druck, und wir nehmen diese Lehren mit.")
pl("And on Tuesday at half past two the Reserve Bank decides. The rate probably stays at four point eight five per cent.", "Und am Dienstag um halb drei entscheidet die Zentralbank. Der Zins bleibt wohl bei vier Komma acht fünf Prozent.")
pl("Once more: about forty billion dollars less in the budget, and the hole gets bigger.", "Noch einmal: etwa vierzig Milliarden Dollar weniger im Budget, und das Loch wird größer.")

# ---------------- opinion ----------------
en("Opinion. Judith Sloan in The Spectator Australia: 'Step away from the cash register, Katy'.")
spl("Now: an opinion.", "Jetzt: eine Meinung.")
pl("This is the opinion of Judith Sloan in The Spectator Australia. Her title: step away from the cash register, Katy.", "Das ist die Meinung von Judith Sloan im Spectator Australia. Ihr Titel: Weg von der Kasse, Katy.")
pl("Katy is Katy Gallagher, the finance minister. For Sloan she is one of the worst finance ministers.", "Katy ist Katy Gallagher, die Finanzministerin. Für Sloan ist sie eine von den schlechtesten Finanzministerinnen.")
pl("Sloan writes: Chalmers has misjudged the economy. He hands out free things, and that drives inflation up.", "Sloan schreibt: Chalmers hat die Wirtschaft falsch eingeschätzt. Er verteilt Gratis-Sachen, und das treibt die Inflation hoch.")
pl("And the result? For Sloan it is clear: this year five rate rises from the Reserve Bank.", "Und das Ergebnis? Für Sloan ist es klar: dieses Jahr fünf Zinserhöhungen von der Zentralbank.")
pl("She also writes: under Labor the public service has grown by almost a quarter, to almost one hundred and ninety thousand people.", "Sie schreibt auch: Unter Labor ist der Staatsdienst um fast ein Viertel gewachsen, auf fast hundertneunzigtausend Leute.")
pl("Almost a quarter more. Oh well. Like a stable with too many grooms and too few horses.", "Fast ein Viertel mehr. Na ja. Wie ein Stall mit zu vielen Stallburschen und zu wenigen Pferden.")
pl("Her advice: Dan Mulino as finance minister. And Andrew Charlton waits in reserve, for the job of Chalmers.", "Ihr Rat: Dan Mulino als Finanzminister. Und Andrew Charlton wartet in Reserve, für den Job von Chalmers.")

# ---------------- Iran ----------------
en("Iran. Trump: 'kicking the hell out of Iran… without even using major force'. Rezaei: Hormuz stays closed, 'No exceptions. No discounts.' Brent falls to $90.73.")
spl("The world. First, Iran.", "Die Welt. Zuerst der Iran.")
pl("Yesterday: Trump praises the blockade. Today: Iran answers.", "Gestern: Trump lobt die Blockade. Heute: Der Iran antwortet.")
pl("On Thursday Trump wrote: we have the best blockade in naval history, and even without major force.", "Am Donnerstag hat Trump geschrieben: Wir haben die beste Blockade in der Marinegeschichte, und das sogar ohne große Gewalt.")
pl("On Thursday the American command CENTCOM said: up to now one hundred and sixty-three ships have turned back.", "Am Donnerstag hat das amerikanische Kommando CENTCOM gesagt: Bis jetzt sind hundertdreiundsechzig Schiffe umgekehrt.")
pl("Now the Iranian side. Mohsen Rezaei from the Security Council says: the Strait of Hormuz stays closed.", "Jetzt die Seite vom Iran. Mohsen Rezaei vom Sicherheitsrat sagt: Die Straße von Hormus bleibt geschlossen.")
pl("First all seven conditions of Iran, then it is open again. No exceptions. No discounts.", "Erst alle sieben Bedingungen vom Iran, dann ist sie wieder offen. Keine Ausnahmen. Keine Rabatte.")
pl("Oh well. At the blacksmith there are no discounts either. Four horseshoes, four prices.", "Na ja. Beim Hufschmied gibt es auch keine Rabatte. Vier Hufeisen, vier Preise.")
pl("He also says: Trump has no courage. He does not admit his defeat.", "Er sagt auch: Trump hat keinen Mut. Er gibt seine Niederlage nicht zu.")
pl("The Revolutionary Guard says again: three tankers on mines, near Khasab and Musandam. But again it names no ship.", "Die Revolutionsgarde sagt wieder: drei Tanker auf Minen, bei Khasab und Musandam. Aber wieder nennt sie kein Schiff.")
pl("And: Iran still sends oil past the blockade: with trucks and over the Caspian Sea.", "Und: Der Iran schickt immer noch Öl an der Blockade vorbei: mit Lastwagen und über das Kaspische Meer.")
pl("With trucks. A horse and cart is slower. But it is never stuck in a traffic jam.", "Mit Lastwagen. Ein Pferdewagen ist langsamer. Aber er steht nie im Stau.")
pl("Pakistan offers help. On Friday Prime Minister Shehbaz Sharif meets President Pezeshkian in Tehran.", "Pakistan bietet Hilfe an. Am Freitag trifft Premierminister Shehbaz Sharif den Präsidenten Pezeshkian in Teheran.")
pl("And Trump says to NewsNation: new Israeli strikes on Iran certainly make sense, but only with a new government in Israel.", "Und Trump sagt zu NewsNation: Neue Angriffe von Israel auf den Iran sind sicher sinnvoll, aber erst mit einer neuen Regierung in Israel.")
pl("And oil? On Friday at about ten in the morning in New York a barrel of Brent costs ninety dollars and seventy-three cents. That is two dollars and twenty-one cents less.", "Und das Öl? Am Freitag um etwa zehn Uhr morgens in New York kostet ein Barrel Brent neunzig Dollar und dreiundsiebzig Cent. Das sind zwei Dollar und einundzwanzig Cent weniger.")
pl("Why? The traders do not believe the mine stories. Oh, I see! That is why the price falls.", "Warum? Die Händler glauben die Minengeschichten nicht. Ach so! Darum fällt der Preis.")
pl("Once more: the Strait of Hormuz stays closed, says Iran. And the blockade goes on.", "Noch einmal: Die Straße von Hormus bleibt geschlossen, sagt der Iran. Und die Blockade geht weiter.")

# ---------------- Ukraine ----------------
en("Ukraine. 71 drones overnight; 11 dead across Ukraine in a day. Germany promises more air defence. Talks in Washington: 'meaningful progress'.")
spl("Now Ukraine.", "Jetzt die Ukraine.")
pl("Yesterday: a drone hits a shopping centre in Kyiv. Today: the attacks go on.", "Gestern: Eine Drohne trifft ein Einkaufszentrum in Kiew. Heute: Die Angriffe gehen weiter.")
pl("In the night to Friday Russia sends seventy-one drones. By eight in the morning the air force stops forty-four.", "In der Nacht auf Freitag schickt Russland einundsiebzig Drohnen. Bis acht Uhr morgens stoppt die Luftwaffe vierundvierzig.")
pl("In one day at least eleven people die in Ukraine. Seventy-seven are injured.", "An einem Tag sterben in der Ukraine mindestens elf Menschen. Siebenundsiebzig sind verletzt.")
pl("Unfortunately the power is gone too. In many regions there are power cuts, all day and all night.", "Leider ist auch der Strom weg. In vielen Regionen gibt es Stromabschaltungen, den ganzen Tag und die ganze Nacht.")
pl("Germany reacts to the attack near its embassy. Foreign Minister Johann Wadephul says: unacceptable.", "Deutschland reagiert auf den Angriff bei seiner Botschaft. Außenminister Johann Wadephul sagt: inakzeptabel.")
pl("And Germany promises more IRIS-T missiles. So Ukraine gets more air defence.", "Und Deutschland verspricht mehr IRIS-T-Raketen. Also bekommt die Ukraine mehr Luftabwehr.")
pl("And the talks? In Washington the American envoys Witkoff and Kushner meet security advisers from Britain, Germany and France.", "Und die Gespräche? In Washington treffen die amerikanischen Gesandten Witkoff und Kushner Sicherheitsberater aus Großbritannien, Deutschland und Frankreich.")
pl("Witkoff says: productive. Kushner says: meaningful progress.", "Witkoff sagt: produktiv. Kushner sagt: echte Fortschritte.")
pl("Talks are good. But words do not heat a stable in winter.", "Gespräche sind gut. Aber Worte heizen keinen Stall im Winter.")
pl("Once more: Russia sends seventy-one drones. And Germany promises more air defence.", "Noch einmal: Russland schickt einundsiebzig Drohnen. Und Deutschland verspricht mehr Luftabwehr.")

# ---------------- good news ----------------
en("Good news, from Canberra. A horse falls in its float at a roundabout in Wright; strangers stop and help.")
spl("And now, a good piece of news. From Canberra.", "Und jetzt eine gute Nachricht. Aus Canberra.")
pl("Gillian Burns is a vet from Sydney. She has two horses: Eli, fifteen years old, and Mako.", "Gillian Burns ist Tierärztin aus Sydney. Sie hat zwei Pferde: Eli, fünfzehn Jahre alt, und Mako.")
pl("On Sunday, the twenty-second of November, she drives home from a vaulting competition at Mount Stromlo.", "Am Sonntag, dem zweiundzwanzigsten November, fährt sie von einem Voltigierturnier am Mount Stromlo nach Hause.")
pl("At a roundabout in Wright, in Canberra, Eli falls down in the horse float.", "An einem Kreisverkehr in Wright, in Canberra, fällt Eli im Pferdeanhänger hin.")
pl("Burns tells: his hind legs slipped away, and he fell down.", "Burns erzählt: Seine Hinterbeine sind weggerutscht, und er ist hingefallen.")
pl("Oh dear! A horse on the floor in a float. That is no small thing.", "Oh je! Ein Pferd am Boden im Anhänger. Das ist keine Kleinigkeit.")
pl("Burns stops at once, at the entrance to the roundabout. The traffic stands still.", "Burns hält sofort an, an der Einfahrt zum Kreisverkehr. Der Verkehr steht still.")
pl("She tells: about five cars were behind me, and they looked at me very questioningly.", "Sie erzählt: Etwa fünf Autos waren hinter mir, und sie haben mich sehr fragend angesehen.")
pl("Then the drivers see the horse. Oh, I see!", "Dann sehen die Fahrer das Pferd. Ach so!")
pl("Strangers stop and offer help.", "Fremde halten an und bieten Hilfe an.")
pl("Piece by piece they take the walls in the float apart. So Eli is free.", "Stück für Stück bauen sie die Wände im Anhänger ab. So ist Eli frei.")
pl("Others hold Mako, fetch water and put up cones for the traffic.", "Andere halten Mako, holen Wasser und stellen Leitkegel für den Verkehr auf.")
pl("Soon even the fire brigade and the police arrive.", "Bald kommen sogar die Feuerwehr und die Polizei an.")
pl("And Mako? She eats grass, for about half an hour. A stranger holds her.", "Und Mako? Sie frisst Gras, etwa eine halbe Stunde lang. Ein Fremder hält sie.")
pl("Half an hour of grass at a roundabout in Canberra. For Mako the best day of the year.", "Eine halbe Stunde Gras an einem Kreisverkehr in Canberra. Für Mako der beste Tag im Jahr.")
pl("Eli gets up again. He has only small injuries on one front leg.", "Eli steht wieder auf. Er hat nur kleine Verletzungen an einem Vorderbein.")
pl("Burns tells: he is at home in his paddock, he eats, drinks and rests.", "Burns erzählt: Er ist zu Hause auf seiner Koppel, er frisst, trinkt und ruht sich aus.")
pl("And her advice: stop and ask: can I help? That never does any harm.", "Und ihr Rat: Halten Sie an und fragen Sie: Kann ich helfen? Das schadet nie.")
pl("Get well soon, Eli!", "Gute Besserung, Eli!")

# ---------------- grammar of the day: separable verbs ----------------
spl("The grammar of the day.", "Die Grammatik des Tages.")
en("Pattern of the day: separable verbs. The small front part goes to the end: anhalten → Burns hält an; aufstehen → Eli steht wieder auf.")
pl("Burns stops at once.", "Burns hält sofort an.")
pl("Eli gets up again.", "Eli steht wieder auf.")
pl("Soon the fire brigade arrives.", "Bald kommt die Feuerwehr an.")
pl("Pakistan offers help.", "Pakistan bietet Hilfe an.")
pl("The government spends more money.", "Die Regierung gibt mehr Geld aus.")
pl("Every day forty-six businesses close, says Jane Hume.", "Jeden Tag machen sechsundvierzig Firmen zu, sagt Jane Hume.")
pl("Trump does not admit his defeat, says Rezaei.", "Trump gibt seine Niederlage nicht zu, sagt Rezaei.")
pl("The attacks in Ukraine do not stop.", "Die Angriffe in der Ukraine hören nicht auf.")

# ---------------- Hörtest (exam ear) ----------------
spl("The exam ear.", "Der Hörtest.")
en("Exam ear. German only, one time. A message on the phone. Listen for the day and the time.")
pl("Listen carefully. Let's go!", "Hören Sie gut zu. Los geht's!")
p1("Guten Tag, Herr Weber. Hier ist die Autowerkstatt Schmidt.")
p1("Leider ist Ihr Auto heute noch nicht fertig. Wir warten noch auf ein Teil für den Motor.")
p1("Sie können das Auto erst am Montag holen, um Viertel nach vier.")
p1("Die Reparatur kostet zweihundertzwanzig Euro. Bitte rufen Sie uns sofort zurück. Danke und auf Wiederhören!")
pl("Question: when can Mr Weber collect his car?", "Frage: Wann kann Herr Weber sein Auto holen?")
pl("Answer: on Monday, at a quarter past four. Were you right?", "Antwort: am Montag, um Viertel nach vier. Hatten Sie recht?")

# ---------------- recap ----------------
spl("In short.", "Kurz gesagt.")
pl("Deloitte says: about forty billion dollars less in the budget. The hole gets bigger.", "Deloitte sagt: etwa vierzig Milliarden Dollar weniger im Budget. Das Loch wird größer.")
pl("More people have no work, and they earn no money. Unemployment is four point nine per cent.", "Mehr Leute haben keine Arbeit, und sie verdienen kein Geld. Die Arbeitslosigkeit ist vier Komma neun Prozent.")
pl("Iran says: the Strait of Hormuz stays closed. No discounts. And oil gets cheaper.", "Der Iran sagt: Die Straße von Hormus bleibt geschlossen. Keine Rabatte. Und das Öl wird billiger.")
pl("Russia sends seventy-one drones. Ukraine gets more air defence from Germany.", "Russland schickt einundsiebzig Drohnen. Die Ukraine bekommt mehr Luftabwehr aus Deutschland.")
pl("And in Canberra strangers stop and help a horse. Get well soon, Eli!", "Und in Canberra halten Fremde an und helfen einem Pferd. Gute Besserung, Eli!")

# ---------------- words of the day ----------------
spl("The words of the day. Let's go!", "Die Wörter des Tages. Los geht's!")
pl("Oh, I see!", "Ach so!")
pl("Then the drivers see the horse. Oh, I see!", "Dann sehen die Fahrer das Pferd. Ach so!")
pl("to offer", "anbieten")
pl("Strangers stop and offer help.", "Fremde halten an und bieten Hilfe an.")
pl("the piece", "das Stück")
pl("Everybody wants a piece of the cake.", "Jeder will ein Stück vom Kuchen.")
pl("Oh well.", "Na ja.")
pl("Oh well. At the blacksmith there are no discounts either.", "Na ja. Beim Hufschmied gibt es auch keine Rabatte.")
pl("to tell", "erzählen")
pl("Burns tells: he is at home in his paddock.", "Burns erzählt: Er ist zu Hause auf seiner Koppel.")
pl("at once", "sofort")
pl("Burns stops at once.", "Burns hält sofort an.")
pl("to earn", "verdienen")
pl("More people have no work, and they earn no money.", "Mehr Leute haben keine Arbeit, und sie verdienen kein Geld.")
pl("Get well soon!", "Gute Besserung!")
pl("Get well soon, Eli!", "Gute Besserung, Eli!")

# ---------------- close ----------------
pl("We thank you for listening. Have a good weekend.", "Wir danken Ihnen fürs Zuhören. Ein schönes Wochenende.")
pl("That was the news, straight from the horse's mouth. Goodbye, listeners. See you tomorrow.", "Das waren die Nachrichten, direkt vom Pferd. Auf Wiederhören, liebe Hörer. Bis morgen.")
p1pl("Now everything again, in German only.", "Jetzt alles noch einmal, nur auf Deutsch.")

JOB = "jobs/0105-news-2026-12-05.json"
job = {
 "type": "news", "lang": "de", "voice_de": "de_DE-thorsten-medium", "speed_de": 1.0,
 "date": "2026-12-05", "music": "v5",
 "title": "Ex Ōre Equī · Deutsch · Samstag (Sat 5 Dec 2026)",
 "summary": ("Canberra: 15–32°, sunny, 0% rain, W–NW 20–30 km/h, light by late evening. Sunday 13–34°, sunny, possible early fog. "
             "Sydney 27 (partly cloudy), Melbourne 25 (partly cloudy), Brisbane 33 (mostly sunny, slight chance of an afternoon storm), Perth 31 (sunny, chance of an afternoon storm), Adelaide 29 (mostly sunny), Hobart 20 (cloudy), Darwin 36 (partly cloudy). "
             "Australia: Deloitte Access Economics expects revenue $15.4bn lower and spending $24.6bn higher (~$40bn), net debt 23.4% of GDP by 2029-30; unemployment 4.4% (May) to 4.9% (Oct), inflation 4.9%; "
             "Chalmers (Daily Telegraph): 'more small businesses are opening their doors than ever', ~25,000 registrations in October; Jane Hume: 'extraordinary outburst from a treasurer', 46 businesses close every day; "
             "Albanese on Victoria: 'We've seen interest rates increase. We've seen people under pressure, and we'll take those lessons'; Mark Butler: MYEFO this month, no 'slash and burn'; RBA Tue 8 Dec 2:30 pm, hold at 4.85% expected. "
             "Opinion: Judith Sloan, 'Step away from the cash register, Katy' (The Spectator Australia): Chalmers fed inflation with 'free stuff' (bulk-billing, student debt, 5% deposits); five rate rises this year; Gallagher among the worst finance ministers; "
             "public service up nearly a quarter to ~190,000; Dan Mulino for finance, Andrew Charlton in reserve. "
             "Iran: Trump (Truth Social): 'kicking the hell out of Iran, with the best Blockade in Naval history, and without even using major force'; CENTCOM: 163 vessels turned back (11 Nov: Iran kept from exporting >$30bn of crude); "
             "Mohsen Rezaei: 'The Strait of Hormuz will remain closed until Iran's seven conditions are fully met. No exceptions. No discounts.', Trump 'lacks the courage to admit defeat'; IRGC claims 3 tankers hit mines near Khasab and Musandam (unverified, no ships named); "
             "Iran moves oil by truck and over the Caspian; Pakistan PM Shehbaz Sharif meets Pezeshkian in Tehran Fri 4 Dec; Trump to NewsNation: renewed Israeli strikes would 'certainly make sense' once Israel has a new government; Brent −$2.21 to $90.73 Fri ~10 am New York. "
             "Ukraine: 71 drones / 44 downed by 8 am (night to Fri 4 Dec); ≥11 killed, 77 injured in a day, Kyiv 5 dead / 36 injured; Kyiv 1–3 Dec 19 dead, ~160 injured; outage schedules across regions; Wadephul: strike near the embassy 'unacceptable'; more IRIS-T SLM for Ukraine; "
             "Witkoff and Kushner meet UK, German and French security advisers in Washington: 'productive', 'meaningful progress'. "
             "Good news: vet Gillian Burns (Sydney), horses Eli (15) and Mako; Sun 22 Nov, from a vaulting competition at Mount Stromlo; Eli fell in the float at a roundabout in Wright; 'about five cars behind me looking at me very questioningly'; "
             "strangers took the float's inside walls apart, held Mako, brought water, set out cones; fire brigade and police came; Mako grazed ~30 min; Eli up with minor front-leg injuries, 'home in his paddock, eating, drinking and resting'; 'It never hurts to stop and ask if you can help.' "
             "Grammar of the day: separable verbs. Exam ear: a phone message from a garage. Every line in English, then German; then all the German again. "
             "Sources: Bureau of Meteorology; WillyWeather; The Nightly; ABC; The Spectator Australia; political.org; Gulf News; CBS News; Yahoo; Al Jazeera; FinScans; Trading Economics; Ukrinform; Kyiv Independent; Euromaidan Press; Euronews; Meduza; Canberra Daily."),
 "lines": L,
}

# target words: no card was first answered on the 4 am days 4–5 Dec (his last answer 4 Dec 12:18; the 3 Dec cards were yesterday's targets),
# so the 15 are his most missed cards of the last 7 days (+ Gute Besserung). Skipped: heiraten (care rule), falls (ceiling), greetings,
# household nouns, Öffnungszeiten, überweisen: no natural place.
TARGETS = {
 "Ach so!": r"\bAch so\b", "anbieten": r"\b(an)?biete[nt]?\b|\bangeboten\b", "das Stück": r"\bStück\b", "holen": r"\bhol(en|t|e)\b|\bgeholt\b",
 "schicken": r"\bschick\w*\b|\bgeschickt\b", "Oh je!": r"\bOh je\b", "bleiben": r"\bbleib\w*\b|\bgeblieben\b", "sofort": r"\bsofort\b",
 "Na ja.": r"\bNa ja\b", "erzählen": r"\berzähl\w*\b", "leider": r"\bleider\b", "erst": r"\berst\b", "sogar": r"\bsogar\b",
 "bekommen": r"\bbekomm\w*\b", "verdienen": r"\bverdien\w*\b", "Gute Besserung!": r"\bGute Besserung\b",
}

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
