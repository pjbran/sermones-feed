# Ex Ōre Equī · Deutsch · Mittwoch 9 Dezember 2026. Free voices (Jenny + Thorsten). English → German on every line, then all the German again.
# Level: week 2 = A1 to A2 (Perfekt, weil / dass, separable verbs, dative, comparatives). Grammar of the day (Wednesday): the past with sein.
# Sources (read 9 Dec 2026, early morning, Canberra): Bureau of Meteorology place pages (Canberra Central, The Rocks, Maidstone, Brisbane City,
# North Fremantle, North Adelaide, West Hobart, Darwin Harbour) · RBA media release 2026-33, ABC (Australia), Domain, The Nightly, YBR (Finder), CommBank ·
# The Spectator Australia (opinion) · The National, Washington Examiner, Al Jazeera, Gulf News, Xinhua, Times of Israel (Iran) ·
# Kyiv Post, LB.ua, Kyiv Independent, PBS NewsHour, RBC-Ukraine, Wise Voter (Ukraine) · Good News Network, ABC, National Tribune (good news).
import json, re
L = []
def en(t): L.append(['en', t])
def p1(t): L.append(['p1', t])
def pl(e, t): L.append(['pl', e, t])
def spl(e, t): L.append(['spl', e, t])
def p1pl(e, t): L.append(['p1pl', e, t])

# ---------------- opening ----------------
spl("Hello, listeners. This is the news, straight from the horse's mouth.", "Hallo, liebe Hörer. Hier sind die Nachrichten, direkt vom Pferd.")
pl("Today is Wednesday, the ninth of December, 2026.", "Heute ist Mittwoch, der neunte Dezember zweitausendsechsundzwanzig.")
pl("First the weather. Then Australia: the Reserve Bank has decided.", "Zuerst das Wetter. Dann Australien: Die Zentralbank hat entschieden.")
pl("Then an opinion, and the world: Iran and Ukraine.", "Dann eine Meinung und die Welt: der Iran und die Ukraine.")
pl("And at the end a good piece of news. With a farmer, his barley and more than thirty vehicles. Let's go!", "Und am Ende eine gute Nachricht. Mit einem Bauern, seiner Gerste und über dreißig Fahrzeugen. Los geht's!")

# ---------------- weather ----------------
en("The weather. Canberra today: 10 to 27, sunny, no rain, a westerly wind at midday. Thursday: 10 to 29, sunny.")
spl("The weather.", "Das Wetter.")
pl("Today in Canberra: sun. In the morning ten degrees, in the afternoon twenty-seven degrees.", "Heute in Canberra: Sonne. Am Morgen zehn Grad, am Nachmittag siebenundzwanzig Grad.")
pl("The chance of rain is zero per cent.", "Die Regenchance ist null Prozent.")
pl("The wind comes from the west: at midday twenty-five to thirty-five kilometres an hour.", "Der Wind kommt aus dem Westen: am Mittag fünfundzwanzig bis fünfunddreißig Kilometer pro Stunde.")
pl("Thirty-five kilometres an hour: on the paddock today every mane flies.", "Fünfunddreißig Kilometer pro Stunde: Auf der Weide fliegt heute jede Mähne.")
pl("Tomorrow, Thursday: ten to twenty-nine degrees and sun.", "Morgen, am Donnerstag: zehn bis neunundzwanzig Grad und Sonne.")
pl("In Sydney twenty-eight degrees and sun. In Melbourne twenty degrees, clouds and perhaps showers.", "In Sydney achtundzwanzig Grad und Sonne. In Melbourne zwanzig Grad, Wolken und vielleicht Schauer.")
pl("In Brisbane thirty degrees, a few clouds and perhaps showers. In Perth thirty-four degrees and a few clouds.", "In Brisbane dreißig Grad, ein paar Wolken und vielleicht Schauer. In Perth vierunddreißig Grad und ein paar Wolken.")
pl("In Adelaide twenty-four degrees and a few clouds. In Hobart fourteen degrees, clouds and showers.", "In Adelaide vierundzwanzig Grad und ein paar Wolken. In Hobart vierzehn Grad, Wolken und Schauer.")
pl("In Darwin thirty-five degrees, showers and in the afternoon perhaps a storm.", "In Darwin fünfunddreißig Grad, Schauer und am Nachmittag vielleicht ein Gewitter.")

# ---------------- Australia ----------------
en("Australia. The Reserve Bank holds the rate at 4.85%. Bullock: 'Santa can't bring me another tool.' Budget update on Friday.")
spl("Australia.", "Australien.")
pl("Yesterday: later today the Reserve Bank decides. Today: the rate stays the same.", "Gestern: Nachher entscheidet die Zentralbank. Heute: Der Zins bleibt gleich.")
pl("On Tuesday at half past two the Reserve Bank decided: the rate stays at four point eight five per cent.", "Am Dienstag um halb drei hat die Zentralbank entschieden: Der Zins bleibt bei vier Komma acht fünf Prozent.")
pl("The decision was unanimous. It is the first pause after five rises this year.", "Die Entscheidung war einstimmig. Es ist die erste Pause nach fünf Erhöhungen in diesem Jahr.")
pl("Governor Michele Bullock says: there is no other tool, and Santa can't bring me another tool. All we have is the rate.", "Zentralbankchefin Michele Bullock sagt: Es gibt kein anderes Werkzeug, und der Weihnachtsmann kann mir kein anderes Werkzeug bringen. Wir haben nur den Zins.")
pl("A tool from Santa? Nonsense. Santa brings socks. Four for every horse. No machine, no tool.", "Ein Werkzeug vom Weihnachtsmann? Unsinn. Der Weihnachtsmann bringt Socken. Für jedes Pferd vier Stück. Keine Maschine, kein Werkzeug.")
pl("Bullock also says: 2027 will be a difficult year for many Australians.", "Bullock sagt auch: Zweitausendsiebenundzwanzig wird für viele Australier ein schwieriges Jahr.")
pl("Opposition leader Angus Taylor says: the government has lost control of its spending.", "Oppositionsführer Angus Taylor sagt: Die Regierung hat die Kontrolle über ihre Ausgaben verloren.")
pl("Tim Wilson from the Opposition says: the Reserve Bank is not in a position for a rate cut and for less pressure on households.", "Tim Wilson von der Opposition sagt: Die Zentralbank ist nicht in der Position für eine Zinssenkung und für weniger Druck auf die Haushalte.")
pl("Treasurer Jim Chalmers says: inflation is much lower than at our start. But it is still far too high.", "Finanzminister Jim Chalmers sagt: Die Inflation ist viel niedriger als bei unserem Start. Aber sie ist immer noch viel zu hoch.")
pl("On Friday the budget update comes. Chalmers says: the focus is on savings, in the fight against inflation.", "Am Freitag kommt das Budget-Update. Chalmers sagt: Der Fokus liegt auf Einsparungen, im Kampf gegen die Inflation.")
pl("Once more: the rate stays at four point eight five per cent. And Bullock says: Santa can't bring me another tool.", "Noch einmal: Der Zins bleibt bei vier Komma acht fünf Prozent. Und Bullock sagt: Der Weihnachtsmann kann mir kein anderes Werkzeug bringen.")

# ---------------- opinion ----------------
en("Opinion. Jack Wright in The Spectator Australia: 'The age of luck is over.'")
spl("Now: an opinion.", "Jetzt: eine Meinung.")
pl("This is the opinion of Jack Wright in The Spectator Australia. His title: The age of luck is over. In German: the time of luck is over.", "Das ist die Meinung von Jack Wright im Spectator Australia. Sein Titel: The age of luck is over. Auf Deutsch: Die Zeit vom Glück ist vorbei.")
pl("Wright writes: Australians have long taken a warning for a compliment.", "Wright schreibt: Die Australier halten eine Warnung schon lange für ein Kompliment.")
pl("For him, Australia lives on luck, not on good management.", "Für ihn lebt Australien vom Glück, nicht von gutem Management.")
pl("He writes: the government spends too much money, and that drives inflation. Investment from abroad is falling: the interest is shrinking.", "Er schreibt: Die Regierung gibt zu viel Geld aus, und das treibt die Inflation. Investitionen aus dem Ausland gehen zurück: Das Interesse sinkt.")
pl("His solution: nuclear power stations, with Australian steel and Australian workers. Then energy costs less.", "Seine Lösung: Atomkraftwerke, mit australischem Stahl und australischen Arbeitern. Dann kostet die Energie weniger.")
pl("He writes: the solution is not complicated. It is just not trendy.", "Er schreibt: Die Lösung ist nicht kompliziert. Sie ist nur nicht trendy.")
pl("His last line: the age of luck is over. It is time we made our own.", "Sein letzter Satz: Die Zeit vom Glück ist vorbei. Es ist Zeit: Wir machen unser Glück jetzt selbst.")
pl("They say a horseshoe brings luck. But only with a horse on top. And the horse does the work.", "Ein Hufeisen bringt Glück, sagt man. Aber nur mit einem Pferd darauf. Und die Arbeit macht das Pferd.")

# ---------------- Iran ----------------
en("Iran. New US sanctions on Iran's oil. Bessent: 'Iran has no oil on the water.' Trump: 'They have no oil.'")
spl("The world. First, Iran.", "Die Welt. Zuerst der Iran.")
pl("Yesterday: it is true, an American aircraft hit the American jet. Today: new sanctions against Iran's oil.", "Gestern: Es stimmt, ein amerikanisches Flugzeug hat den amerikanischen Jet getroffen. Heute: neue Sanktionen gegen das Öl vom Iran.")
pl("On Tuesday: new US sanctions against a network. The Treasury says: it moved Iranian oil worth hundreds of millions of dollars.", "Am Dienstag: neue US-Sanktionen gegen ein Netzwerk. Das Finanzministerium sagt: Es hat iranisches Öl im Wert von Hunderten Millionen Dollar transportiert.")
pl("US Treasury Secretary Scott Bessent says: the goal: the regime cannot sell a single drop of oil any more.", "US-Finanzminister Scott Bessent sagt: Das Ziel: Das Regime kann keinen einzigen Tropfen Öl mehr verkaufen.")
pl("And: for the first time in more than a hundred years, Iran has no oil on the water.", "Und: Zum ersten Mal seit über hundert Jahren hat der Iran kein Öl auf dem Wasser.")
pl("President Trump says: Iran is at the end of the road. We don't need to deal with Iran any more. They have no oil.", "Präsident Trump sagt: Der Iran ist am Ende vom Weg. Wir müssen mit dem Iran nicht mehr verhandeln. Sie haben kein Öl.")
pl("Vice-President Vance says: we are not in a phase of major military operations.", "Vizepräsident Vance sagt: Wir sind nicht in einer Phase von großen militärischen Operationen.")
pl("Foreign minister Araghchi says: the ball is entirely in America's court.", "Außenminister Araghchi sagt: Der Ball liegt ganz bei Amerika.")
pl("Iran's position: the Strait of Hormuz can open again in two days. But only with seven conditions. For example: the blockade must go.", "Die Position vom Iran: Die Straße von Hormus kann in zwei Tagen wieder offen sein. Aber nur unter sieben Bedingungen. Zum Beispiel: Die Blockade muss weg.")
pl("The Revolutionary Guard says: on Tuesday a tanker exploded north of Khasab. That is not confirmed.", "Die Revolutionsgarde sagt: Am Dienstag ist ein Tanker nördlich von Khasab explodiert. Das ist nicht bestätigt.")
pl("Confirmed: on Monday at eight thirty-two in the evening, local time, an unknown projectile hit a gas tanker near Khasab. The crew on board is safe.", "Bestätigt ist: Am Montag um acht Uhr zweiunddreißig am Abend, Ortszeit, hat ein unbekanntes Geschoss einen Gastanker bei Khasab getroffen. Die Besatzung an Bord ist in Sicherheit.")
pl("And today the whole of Iran has a day off. The reasons: the flu, and fuel must be saved.", "Und heute hat der ganze Iran einen freien Tag. Die Gründe: die Grippe, und man muss Benzin sparen.")
pl("A horse has no interest in oil. It runs on barley.", "Ein Pferd hat kein Interesse an Öl. Es fährt mit Gerste.")
pl("On Tuesday a barrel of Brent cost about ninety dollars. A sack of barley is worth less. But it tastes better.", "Am Dienstag hat ein Barrel Brent etwa neunzig Dollar gekostet. Ein Sack Gerste ist weniger wert. Aber er schmeckt besser.")
pl("Once more: Bessent says Iran has no oil on the water. And Vance says: no major military operations.", "Noch einmal: Bessent sagt, der Iran hat kein Öl auf dem Wasser. Und Vance sagt: keine großen militärischen Operationen.")

# ---------------- Ukraine ----------------
en("Ukraine. 129 drones overnight, 96 stopped. Zelensky in Helsinki: 'We are victims, and Russia is the aggressor.'")
spl("Now Ukraine.", "Jetzt die Ukraine.")
pl("Yesterday: the attacks go on. Today: many drones again, and Zelensky is in Finland in person.", "Gestern: Die Angriffe gehen weiter. Heute: wieder viele Drohnen, und Selenskyj ist persönlich in Finnland.")
pl("In the night to Tuesday Russia sends one hundred and twenty-nine drones.", "In der Nacht auf Dienstag schickt Russland hundertneunundzwanzig Drohnen.")
pl("The air force stops ninety-six drones. But there are hits in fifteen places.", "Die Luftwaffe stoppt sechsundneunzig Drohnen. Aber es gibt Treffer an fünfzehn Orten.")
pl("In one day: seven dead and forty-nine injured in the whole of Ukraine.", "An einem Tag: sieben Tote und neunundvierzig Verletzte in der ganzen Ukraine.")
pl("Near Vinnytsia three people die. Sixteen people are injured.", "Bei Winnyzja sterben drei Menschen. Sechzehn Menschen sind verletzt.")
pl("In most regions there are planned power cuts, hour by hour.", "In den meisten Regionen gibt es Stromabschaltungen nach Plan, Stunde für Stunde.")
pl("On Tuesday President Zelensky is in Helsinki. He says: we are the victims, and Russia is the aggressor.", "Am Dienstag ist Präsident Selenskyj in Helsinki. Er sagt: Wir sind die Opfer, und Russland ist der Angreifer.")
pl("Kremlin spokesman Peskov says: there is no clear date for the next meeting.", "Kreml-Sprecher Peskow sagt: Für das nächste Treffen gibt es kein klares Datum.")
pl("A meeting without a date is like a horseshoe without nails: it does not hold. At the first gallop it falls off.", "Ein Treffen ohne Datum ist wie ein Hufeisen ohne Nägel: Es hält nicht. Beim ersten Galopp fällt es ab.")
pl("Spy chief Budanov hopes: a big prisoner swap, more than a thousand people, by the end of this week.", "Geheimdienstchef Budanow hofft: ein großer Austausch von Gefangenen, mehr als tausend Menschen, bis Ende dieser Woche.")
pl("Once more: the attacks go on. And Zelensky says: we are the victims, and Russia is the aggressor.", "Noch einmal: Die Angriffe gehen weiter. Und Selenskyj sagt: Wir sind die Opfer, und Russland ist der Angreifer.")

# ---------------- good news ----------------
en("Good news, from Victoria. Neighbours bring in an injured firefighter's barley in a few hours.")
spl("And now, a good piece of news. From Victoria.", "Und jetzt eine gute Nachricht. Aus Victoria.")
pl("This is Phil Down. He is a farmer in the north-west of Victoria, and a volunteer firefighter.", "Das ist Phil Down. Er ist Bauer im Nordwesten von Victoria und freiwilliger Feuerwehrmann.")
pl("On the twenty-second of November, shortly after three in the afternoon, a big fire breaks out near Nandaly.", "Am zweiundzwanzigsten November, kurz nach drei am Nachmittag, bricht bei Nandaly ein großes Feuer aus.")
pl("The fire burns about two thousand hectares of grain. At four minutes past seven in the evening it is under control.", "Das Feuer verbrennt etwa zweitausend Hektar Getreide. Um vier nach sieben am Abend ist es unter Kontrolle.")
pl("But the flames caught Phil in his truck. He has bad burns.", "Aber die Flammen haben Phil in seinem Lastwagen erwischt. Er hat schwere Verbrennungen.")
pl("He is flown to the Alfred hospital in Melbourne. There the patient lies in an induced coma.", "Man fliegt ihn nach Melbourne, ins Krankenhaus Alfred. Dort liegt der Patient im künstlichen Koma.")
pl("The patient gets better. But on his field the barley is waiting. A very good harvest. And it must not get too ripe.", "Dem Patienten geht es besser. Aber auf seinem Feld wartet die Gerste. Eine sehr gute Ernte. Und sie darf nicht zu reif werden.")
pl("Barley! Every horse in the stable is jealous now.", "Gerste! Jedes Pferd im Stall ist jetzt neidisch.")
pl("Two neighbours, Matt Brady and Mark Roberts, organise a harvest with volunteers.", "Zwei Nachbarn, Matt Brady und Mark Roberts, organisieren eine Ernte mit Freiwilligen.")
pl("Roberts says: more than thirty vehicles came, in a convoy. Trucks and machines for the harvest.", "Roberts sagt: Mehr als dreißig Fahrzeuge sind gekommen, in einer Kolonne. Lastwagen und Maschinen für die Ernte.")
pl("Normally this work takes days. The neighbours are finished in a few hours. Not one second lost.", "Normalerweise dauert diese Arbeit Tage. Die Nachbarn sind in ein paar Stunden fertig. Keine Sekunde verloren.")
pl("Where there's a will, there's a way. And thirty trucks.", "Wo ein Wille ist, ist auch ein Weg. Und dreißig Lastwagen.")
pl("Phil Down says: the community has given me so much support, and I am so overwhelmed.", "Phil Down sagt: Die Gemeinschaft hat mir so viel Unterstützung gegeben, und ich bin so überwältigt.")
pl("These neighbours are angels. Angels with trucks. And we are grateful for a story like this.", "Diese Nachbarn sind Engel. Engel mit Lastwagen. Und wir sind dankbar für so eine Geschichte.")
pl("Once more: the neighbours bring in Phil's barley. Days of work in a few hours: a small miracle.", "Noch einmal: Die Nachbarn bringen die Gerste von Phil ein. Tage Arbeit in ein paar Stunden: ein kleines Wunder.")

# ---------------- grammar of the day: the past with sein ----------------
spl("The grammar of the day.", "Die Grammatik des Tages.")
en("Pattern of the day: verbs of movement and change make the past with sein: ist gekommen, ist geblieben, ist gestorben.")
pl("The rate stayed at four point eight five per cent.", "Der Zins ist bei vier Komma acht fünf Prozent geblieben.")
pl("The Revolutionary Guard says: a tanker exploded near Khasab.", "Die Revolutionsgarde sagt: Ein Tanker ist bei Khasab explodiert.")
pl("On Tuesday President Zelensky travelled to Helsinki.", "Am Dienstag ist Präsident Selenskyj nach Helsinki gereist.")
pl("Near Vinnytsia three people died.", "Bei Winnyzja sind drei Menschen gestorben.")
pl("The fire broke out near Nandaly.", "Das Feuer ist bei Nandaly ausgebrochen.")
pl("More than thirty vehicles came.", "Mehr als dreißig Fahrzeuge sind gekommen.")
pl("The neighbours were finished in a few hours.", "Die Nachbarn sind in ein paar Stunden fertig geworden.")

# ---------------- Hörtest (exam ear) ----------------
spl("The exam ear.", "Der Hörtest.")
en("Exam ear. German only, one time. An announcement on a ferry. Listen for the time.")
pl("Listen carefully. Afterwards comes a question. Let's go!", "Hören Sie gut zu. Nachher kommt eine Frage. Los geht's!")
p1("Meine Damen und Herren, willkommen an Bord!")
p1("Die Fähre nach Kangaroo Island fährt um Viertel vor acht ab. Die Fahrt dauert etwa fünfundvierzig Minuten.")
p1("Unser Café auf Deck zwei ist heute nur bis halb neun offen.")
p1("Ein Kaffee kostet vier Dollar fünfzig, ein Stück Kuchen sechs Dollar.")
p1("Bitte bleiben Sie bei Wind nicht draußen. Wir wünschen Ihnen eine gute Fahrt!")
pl("Question: until when is the café open today?", "Frage: Bis wann ist das Café heute offen?")
pl("Answer: only until half past eight. Half past eight: that is eight thirty. Were you right?", "Antwort: nur bis halb neun. Halb neun: Das ist acht Uhr dreißig. Hatten Sie recht?")

# ---------------- recap ----------------
spl("In short.", "Kurz gesagt.")
pl("The rate stays at four point eight five per cent. Bullock says: Santa can't bring me another tool.", "Der Zins bleibt bei vier Komma acht fünf Prozent. Bullock sagt: Der Weihnachtsmann kann mir kein anderes Werkzeug bringen.")
pl("Bessent says: Iran has no oil on the water. Iran's position: the ball is with America.", "Bessent sagt: Der Iran hat kein Öl auf dem Wasser. Die Position vom Iran: Der Ball liegt bei Amerika.")
pl("In Ukraine the attacks go on. Seven people died in one day.", "In der Ukraine gehen die Angriffe weiter. Sieben Menschen sind an einem Tag gestorben.")
pl("And the neighbours brought in Phil's barley in a few hours. Angels with trucks and machines.", "Und die Nachbarn haben die Gerste von Phil in ein paar Stunden eingebracht. Engel mit Lastwagen und Maschinen.")

# ---------------- words of the day ----------------
spl("The words of the day. Let's go!", "Die Wörter des Tages. Los geht's!")
pl("the nonsense", "der Unsinn")
pl("A tool from Santa? Nonsense.", "Ein Werkzeug vom Weihnachtsmann? Unsinn.")
pl("the control", "die Kontrolle")
pl("At four minutes past seven the fire is under control.", "Um vier nach sieben ist das Feuer unter Kontrolle.")
pl("worth", "wert")
pl("A barrel is worth about ninety dollars.", "Ein Barrel ist etwa neunzig Dollar wert.")
pl("the miracle, the wonder", "das Wunder")
pl("No wonder.", "Kein Wunder.")
pl("in person", "persönlich")
pl("Zelensky is in Finland in person.", "Selenskyj ist persönlich in Finnland.")
pl("on board", "an Bord")
pl("The crew on board is safe.", "Die Besatzung an Bord ist in Sicherheit.")
pl("the patient", "der Patient")
pl("The patient gets better.", "Dem Patienten geht es besser.")
pl("the second", "die Sekunde")
pl("Not one second lost.", "Keine Sekunde verloren.")
pl("the will", "der Wille")
pl("Where there's a will, there's a way.", "Wo ein Wille ist, ist auch ein Weg.")
pl("to break", "brechen")
pl("A horseshoe falls off, but it does not break.", "Ein Hufeisen fällt ab, aber es bricht nicht.")
pl("grateful", "dankbar")
pl("We are grateful for a story like this.", "Wir sind dankbar für so eine Geschichte.")

# ---------------- close ----------------
pl("We thank you for listening. Have a nice Wednesday.", "Wir danken Ihnen fürs Zuhören. Einen schönen Mittwoch noch.")
pl("That was the news, straight from the horse's mouth. Goodbye, listeners. See you tomorrow.", "Das waren die Nachrichten, direkt vom Pferd. Auf Wiederhören, liebe Hörer. Bis morgen.")
p1pl("Now everything again, in German only.", "Jetzt alles noch einmal, nur auf Deutsch.")

JOB = "jobs/0109-news-2026-12-09.json"
job = {
 "type": "news", "lang": "de", "voice_de": "de_DE-thorsten-medium", "speed_de": 1.0,
 "date": "2026-12-09", "music": "v5",
 "title": "Ex Ōre Equī · Deutsch · Mittwoch (Wed 9 Dec 2026)",
 "summary": ("Canberra: 10–27°, sunny, 0% rain, light winds then NW 20–30, W 25–35 km/h around midday. Thursday 10–29°, sunny. "
             "Sydney 28 (sunny), Melbourne 20 (cloudy, showers possible), Brisbane 30 (partly cloudy, showers possible), Perth 34 (partly cloudy), Adelaide 24 (partly cloudy), Hobart 14 (cloudy, showers), Darwin 35 (showers, afternoon storm possible). "
             "Australia: RBA (Tue 8 Dec, 2:30 pm) leaves the cash rate at 4.85%, unanimous, first hold since August after five rises in 2026; next meeting 9 Feb 2027; "
             "Bullock: 'There is no other tool and Santa can't bring me another tool. All we've got is the interest rate.' 'Unfortunately, there is no painless way to get rid of high inflation.' "
             "'The reality is in 2027, it's going to be a difficult year for many Australians.' Another rise: 'It's unclear.'; Finder: an average loan costs ~$542 a month more than in January; "
             "Taylor: the government 'lost control of its spending'; Tim Wilson: 'The Reserve Bank is not in a position to cut interest rates and ease the pressure on Australian households'; "
             "Chalmers: 'Inflation is much lower than when we came to office but it's still far too high'; MYEFO Fri 11 Dec: 'a substantial focus on savings to help in the fight against inflation'; "
             "Woolworths shuts online shopping after a 'further cyber security incident', systems isolated, stores open. "
             "Opinion: Jack Wright, 'The age of luck is over' (The Spectator Australia, Flat White, 8 Dec): 'Australians have long mistaken a warning for a compliment'; spending feeds inflation; nuclear power with Australian steel and workers; "
             "'the solution is not complicated, it's just not trendy'; 'The age of luck is over. It is time we made our own.' "
             "Iran: US Treasury sanctions an oil network (Tue 8 Dec) that allegedly moved 'hundreds of millions of dollars' worth' of Iranian oil; Bessent: 'to ensure it cannot sell a single drop of oil', "
             "'For the first time since it started exporting crude at the beginning of the 20th century, Iran has no oil on the water'; Trump: Iran is 'at the end of the road', 'We don't need to deal with Iran anymore. They have no oil.'; "
             "Vance: 'we are not in a stage of major combat operations'; Araghchi: the 'ball is entirely in America's court', Hormuz could reopen within 2 days if 7 conditions are met (incl. lifting the blockade); Araghchi to Baghdad Wed 9 Dec; "
             "IRGC: a tanker 'exploded and caught fire' north of Khasab Tue (unverified); UKMTO: an LNG tanker hit by an unidentified projectile ~9 nm NE of Khasab, 8:32 pm UAE time Mon 7 Dec, crew safe; Qatar: its tanker Umm Slal, a 'hostile act'; "
             "Iran declares Wed 9 Dec a public holiday (influenza, fuel saving); Brent ~$90 Tue 8 Dec. "
             "Ukraine: night to Tue 8 Dec: 129 drones, 96 downed or suppressed, hits at 15 locations; 7 killed, 49 injured in a day; Vinnytsia outskirts 3 killed, 16 injured; Poltava apartment block 8 injured incl. a child, 200+ flats damaged; hourly outages in most regions; "
             "Zelensky in Helsinki: 'We are victims, and Russia is the aggressor'; Finland finalises a €340m military package; Trump: in a shutdown (deadline Friday) 'we will not be in a position to give any further Foreign Aid, including to Ukraine'; "
             "Peskov: 'There is no clear understanding of when the next meeting will take place', 'If necessary, such contacts can be arranged very quickly'; Budanov hopes for a 1,000+ POW swap by the end of the week. "
             "Good news: CFA volunteer and farmer Phil Down was badly burned fighting a ~2,000 ha crop fire at Nandaly (Vic) on 22 Nov (call shortly after 3 pm, under control 7:04 pm), flown to the Alfred, induced coma, now better; "
             "neighbours Matt Brady and Mark Roberts organised a volunteer harvest of his barley: 30+ vehicles, days of work done in a few hours; Down: 'the community has given me so much support and I'm so overwhelmed'; he changed his middle name to 'Slow' for road safety. "
             "Grammar of the day: the past with sein. Exam ear: a ferry announcement. Every line in English, then German; then all the German again. "
             "Sources: Bureau of Meteorology; RBA; ABC; Domain; The Nightly; YBR/Finder; CommBank; The Spectator Australia; The National; Washington Examiner; Al Jazeera; Gulf News; Xinhua; Times of Israel; "
             "Kyiv Post; LB.ua; Kyiv Independent; PBS NewsHour; RBC-Ukraine; Wise Voter; Good News Network; National Tribune."),
 "lines": L,
}

# target words: cards first answered on the 4 am days 8–9 Dec (50); the 30 with the most wrong answers, then the newest.
# Skipped (no natural place / fewer than 3 / length): das Interesse, die Operation, das System, die Energie (used, but under 3), die Freiheit, betrunken, die Prinzessin, die Hälfte, schwören, der Geist, der Raum, die Dame, der König, heilig, der Drink.
TARGETS = {
 "der Unsinn": r"\bUnsinn\b", "dankbar": r"\bdankbar\b", "der Wille": r"\bWille\w*\b",
 "die Kontrolle": r"\bKontrolle\b", "die Sekunde": r"\bSekunde\w*\b", "wert": r"\bwert\b", "brechen": r"(brech|brich|gebrochen)", "die Maschine": r"\bMaschine\w*\b", "der Patient": r"\bPatient\w*\b", "der Präsident": r"\bPräsident\b",
 "an Bord": r"\ban Bord\b", "persönlich": r"\bpersönlich\b", "das Wunder": r"\bWunder\b", "die Position": r"\bPosition\b", "der Engel": r"\bEngel\b",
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
