# Ex Ōre Equī · Deutsch · Freitag 11 Dezember 2026. Free voices (Jenny + Thorsten). English → German on every line, then all the German again.
# Level: from 11 Dec = A2 (wenn, relative clauses, werden future). Grammar of the day (Friday): the future with werden.
# Sources (read 11 Dec 2026, early morning, Canberra): Bureau of Meteorology place pages (MS25 Canberra, The Rocks, Port Melbourne, East Brisbane,
# Mount Hawthorn, West Hobart, Darwin Airport) + WillyWeather West Beach (Adelaide) · Finwire/Guardian, Archyde, Matrixnews, Liberal Party, CommBank,
# ABC, Woolworths Group (Australia) · The Spectator Australia (opinion) · IranWire, Gulf News, National Herald, Hurriyet Daily News, Business Recorder,
# Profile News (Iran) · Spectrum/AP, CP24/CNN, Kyiv Independent, Yahoo, Ukrinform, Kyiv Post, AJC, Euromaidan Press, Meduza (Ukraine) ·
# Yahoo, The Boston Report (US shutdown) · NASA, NSSDC, Britannica (history) · WMTV15 (good news).
import json, re
L = []
def en(t): L.append(['en', t])
def p1(t): L.append(['p1', t])
def pl(e, t): L.append(['pl', e, t])
def spl(e, t): L.append(['spl', e, t])
def p1pl(e, t): L.append(['p1pl', e, t])

# ---------------- opening ----------------
spl("Hello, listeners. This is the news, straight from the horse's mouth.", "Hallo, liebe Hörer. Hier sind die Nachrichten, direkt vom Pferd.")
pl("Today is Friday, the eleventh of December, 2026.", "Heute ist Freitag, der elfte Dezember zweitausendsechsundzwanzig.")
pl("First the weather. Then Australia: today the budget update comes. And an opinion.", "Zuerst das Wetter. Dann Australien: Heute kommt das Budget-Update. Und eine Meinung.")
pl("Then the world: Iran, Ukraine and Putin's big press conference.", "Dann die Welt: der Iran, die Ukraine und die große Pressekonferenz von Putin.")
pl("New from today: today in history. And at the end a good piece of news: a dog who disappeared. Let's go!", "Neu ab heute: Heute in der Geschichte. Und am Ende eine gute Nachricht: ein Hund, der verschwunden ist. Los geht's!")

# ---------------- weather ----------------
en("Weather. Canberra: 11 to 33, sunny. Saturday 14 to 34.")
spl("The weather.", "Das Wetter.")
pl("Today in Canberra the sun shines. In the morning eleven degrees, in the afternoon thirty-three degrees.", "Heute scheint in Canberra die Sonne. Am Morgen elf Grad, am Nachmittag dreiunddreißig Grad.")
pl("The chance of rain is zero per cent.", "Die Regenchance ist null Prozent.")
pl("At midday the wind comes from the north-west: fifteen to twenty-five kilometres an hour.", "Am Mittag kommt der Wind aus dem Nordwesten: fünfzehn bis fünfundzwanzig Kilometer pro Stunde.")
pl("Tomorrow, Saturday: fourteen to thirty-four degrees. Early in the morning perhaps fog, then sun.", "Morgen, am Samstag: vierzehn bis vierunddreißig Grad. Früh am Morgen vielleicht Nebel, dann Sonne.")
pl("At thirty-three degrees only one thing saves the afternoon: a bucket of water. And no saddle.", "Bei dreiunddreißig Grad rettet nur eins den Nachmittag: ein Eimer Wasser. Und kein Sattel.")
pl("In Sydney twenty-eight degrees, and the sun shines. In Melbourne twenty-one degrees and clouds.", "In Sydney achtundzwanzig Grad, und die Sonne scheint. In Melbourne einundzwanzig Grad und Wolken.")
pl("In Brisbane thirty-three degrees and a few clouds. In Perth twenty-six degrees, and early in the morning showers.", "In Brisbane dreiunddreißig Grad und ein paar Wolken. In Perth sechsundzwanzig Grad, und früh am Morgen Schauer.")
pl("In Adelaide thirty-one degrees and sun. In Hobart twenty-one degrees and a few clouds.", "In Adelaide einunddreißig Grad und Sonne. In Hobart einundzwanzig Grad und ein paar Wolken.")
pl("In Darwin thirty-four degrees, and the chance of rain is eighty per cent.", "In Darwin vierunddreißig Grad, und die Regenchance ist achtzig Prozent.")

# ---------------- Australia ----------------
en("Australia. Budget update today: $13.2bn in savings, $14bn less tax.")
spl("Australia.", "Australien.")
pl("Yesterday we said: the update comes tomorrow, and the topic is savings. Today: the update comes today.", "Gestern haben wir gesagt: Das Update kommt morgen, und das Thema sind Einsparungen. Heute: Das Update kommt heute.")
pl("On Thursday the government already gave the big number: thirteen point two billion dollars in net savings, over four years.", "Am Donnerstag hat die Regierung schon die große Zahl genannt: dreizehn Komma zwei Milliarden Dollar Netto-Einsparungen, über vier Jahre.")
pl("Treasurer Jim Chalmers calls it: the biggest savings package in any budget update on record.", "Finanzminister Jim Chalmers nennt das: das größte Sparpaket in einem Budget-Update aller Zeiten.")
pl("Reports say: money for projects in the states comes later or not at all, and the public service gets smaller.", "Berichte sagen: Geld für Projekte in den Bundesstaaten kommt später oder gar nicht, und der öffentliche Dienst wird kleiner.")
pl("But there is new spending too: childcare workers get three point six billion dollars for wages, new medicines five point nine billion.", "Aber es gibt auch neue Ausgaben: Die Kita-Mitarbeiter kriegen drei Komma sechs Milliarden Dollar für Löhne, neue Medikamente fünf Komma neun Milliarden.")
pl("And the problem stays: taxes bring in fourteen billion dollars less. That means: bigger deficits.", "Und das Problem bleibt: Die Steuern bringen vierzehn Milliarden Dollar weniger ein. Das bedeutet: größere Defizite.")
pl("Thirteen billion in savings. That sounds like a lot. But is that enough? The opposition says no.", "Dreizehn Milliarden Einsparungen. Das klingt nach viel. Aber reicht das? Die Opposition sagt nein.")
pl("Opposition leader Angus Taylor says: they have lost control of their spending.", "Oppositionsführer Angus Taylor sagt: Sie haben die Kontrolle über ihre Ausgaben verloren.")
pl("Who gets the savings? Not the horse. The horse gets only the bill for the hay.", "Wer kriegt die Einsparungen? Nicht das Pferd. Das Pferd kriegt nur die Rechnung für das Heu.")
pl("Once more: today the budget update comes. Thirteen point two billion dollars in savings, but fourteen billion less in tax.", "Noch einmal: Heute kommt das Budget-Update. Dreizehn Komma zwei Milliarden Dollar Einsparungen, aber vierzehn Milliarden weniger Steuern.")

# ---------------- Woolworths / cyber ----------------
en("Cyber: Woolworths online still down.")
pl("And Woolworths? Online shopping is still closed. Last night at fourteen minutes past seven there was still no date.", "Und Woolworths? Das Online-Shopping ist immer noch geschlossen. Gestern Abend um sieben Uhr vierzehn gab es noch kein Datum.")
pl("Boss Amanda Bardwell calls the shutdown a difficult but necessary decision. Woolworths is trying to repair everything.", "Die Chefin, Amanda Bardwell, nennt die Schließung eine schwierige, aber notwendige Entscheidung. Woolworths versucht, alles zu reparieren.")
pl("A horse pulls every cart. Only not the online shopping cart.", "Ein Pferd zieht jeden Wagen. Nur nicht den Online-Einkaufswagen.")

# ---------------- opinion ----------------
en("Opinion: Dimitri Burshtein, The Spectator Australia.")
spl("Now: an opinion.", "Jetzt: eine Meinung.")
pl("This is the opinion of Dimitri Burshtein in The Spectator Australia. His article is called: Jim Chalmers, in the business of failure.", "Das ist die Meinung von Dimitri Burshtein im Spectator Australia. Sein Artikel heißt: Jim Chalmers, im Geschäft mit dem Misserfolg.")
pl("Chalmers says: since twenty twenty-two, one point four million businesses have been created.", "Chalmers sagt: Seit zweitausendzweiundzwanzig gibt es eins Komma vier Millionen neue Firmen.")
pl("Burshtein says: that number counts registrations. Many of these companies never trade. They are only on paper.", "Burshtein sagt: Diese Zahl zählt Anmeldungen. Viele von diesen Firmen machen nie Geschäfte. Sie sind nur auf dem Papier.")
pl("A stable with a name, but without a horse. That is a business on paper.", "Ein Stall mit einem Namen, aber ohne Pferd. Das ist eine Firma auf dem Papier.")
pl("The statistics office says: in four years only about two hundred and seventy-five thousand more businesses.", "Das Statistikamt sagt: In vier Jahren nur rund zweihundertfünfundsiebzigtausend Firmen mehr.")
pl("And: around a thousand businesses a day stop trading completely. They disappear.", "Und: Rund tausend Firmen am Tag hören ganz auf. Sie verschwinden.")
pl("Burshtein writes: the credit for every new business belongs to the owners themselves. Not to the treasurer.", "Burshtein schreibt: Das Verdienst für jede neue Firma gehört den Besitzern selbst. Nicht dem Finanzminister.")

# ---------------- Iran ----------------
en("Iran. CENTCOM: $35bn of oil sales stopped. Brent under $90.")
spl("The world. First, Iran.", "Die Welt. Zuerst der Iran.")
pl("Yesterday we said: Qatar says Iran is to blame for the attack on the tanker. Today: the Americans give a new number.", "Gestern haben wir gesagt: Katar sagt, der Iran ist schuld am Angriff auf den Tanker. Heute: Die Amerikaner nennen eine neue Zahl.")
pl("On Thursday CENTCOM chief Admiral Brad Cooper said: the blockade has stopped Iranian oil sales worth more than thirty-five billion dollars.", "Am Donnerstag hat CENTCOM-Chef Admiral Brad Cooper gesagt: Die Blockade hat iranische Ölverkäufe im Wert von mehr als fünfunddreißig Milliarden Dollar gestoppt.")
pl("So Iran has lost a lot of money. Cooper says: the main shipping lanes are free of mines, and the operations go on around the clock.", "Der Iran hat also viel Geld verloren. Cooper sagt: Die Hauptrouten für Schiffe sind frei von Minen, und die Operationen gehen rund um die Uhr weiter.")
pl("Around the clock? A horse also eats around the clock. But that is not called an operation. That is called breakfast.", "Rund um die Uhr? Ein Pferd frisst auch rund um die Uhr. Das nennt man aber nicht Operation. Das nennt man Frühstück.")
pl("Iran's navy says: on Thursday a tanker hit a mine. Nobody has confirmed that.", "Die Marine vom Iran sagt: Am Donnerstag ist ein Tanker auf eine Mine gelaufen. Das hat niemand bestätigt.")
pl("And Iraq is trying to mediate. Iraq's foreign minister proposes a group of foreign ministers from the region.", "Und der Irak versucht zu vermitteln. Der Außenminister vom Irak schlägt eine Gruppe von Außenministern aus der Region vor.")
pl("On Thursday morning a barrel of Brent cost eighty-nine dollars and forty-four cents. Since the first of December the price has fallen by more than five per cent. It has fallen below ninety dollars.", "Am Donnerstagmorgen hat ein Barrel Brent neunundachtzig Dollar und vierundvierzig Cent gekostet. Seit dem ersten Dezember ist der Preis um mehr als fünf Prozent gefallen. Er ist unter neunzig Dollar gefallen.")
pl("Once more: thirty-five billion dollars of oil sales stopped, says CENTCOM. That means: Iran has lost a lot of money.", "Noch einmal: Fünfunddreißig Milliarden Dollar Ölverkäufe gestoppt, sagt das CENTCOM. Das bedeutet: Der Iran hat viel Geld verloren.")

# ---------------- Ukraine + Putin ----------------
en("Ukraine. Putin's year-end press conference. 105 drones overnight.")
spl("Now Ukraine and Putin.", "Jetzt die Ukraine und Putin.")
pl("Yesterday we said: today Putin holds his big press conference. Today: he held it, for several hours.", "Gestern haben wir gesagt: Heute hält Putin seine große Pressekonferenz. Heute: Er hat sie gehalten, mehrere Stunden lang.")
pl("Several hours of Putin: that sounds long.", "Mehrere Stunden Putin: Das klingt lang.")
pl("Putin said: we have the full strategic initiative. He gave no date for the end of the war.", "Putin hat gesagt: Wir haben die volle strategische Initiative. Ein Datum für das Ende vom Krieg hat er nicht genannt.")
pl("He also said: if the West stops its support, the conflict will end within a few months.", "Er hat auch gesagt: Wenn der Westen seine Hilfe stoppt, endet der Konflikt in wenigen Monaten.")
pl("And: Russia will guarantee Zelensky's safety for a meeting. Will the two sit down at one table? Zelensky says: not in Moscow.", "Und: Russland wird die Sicherheit von Selenskyj für ein Treffen garantieren. Setzen sich die beiden an einen Tisch? Selenskyj sagt: nicht in Moskau.")
pl("Two horses at one trough: that also only works when both are thirsty.", "Zwei Pferde an einer Tränke: Das klappt auch nur, wenn beide Durst haben.")
pl("In the night to Thursday Russia sent a hundred and five drones. By eight o'clock in the morning the air force stopped eighty-one.", "In der Nacht auf Donnerstag hat Russland hundertfünf Drohnen geschickt. Bis acht Uhr am Morgen hat die Luftwaffe einundachtzig gestoppt.")
pl("In Chernihiv one person died, and thirty-two were hurt, among them seven children. In Sloviansk a woman died.", "In Tschernihiw ist ein Mensch gestorben, und zweiunddreißig sind verletzt, darunter sieben Kinder. In Slowjansk ist eine Frau gestorben.")
pl("And in Washington: if there is no deal, the American government shuts down after midnight on Friday, American time. Trump said: then the aid for Ukraine stops too.", "Und in Washington: Wenn es keine Einigung gibt, macht die amerikanische Regierung nach Mitternacht am Freitag, amerikanische Zeit, zu. Trump hat gesagt: Dann stoppt auch die Hilfe für die Ukraine.")
pl("On Wednesday the House passed a short-term plan, three hundred and forty-four to seventy-four. On Friday, American time, the Senate tries. Will it make it?", "Am Mittwoch hat das Repräsentantenhaus einen kurzen Plan beschlossen, dreihundertvierundvierzig zu vierundsiebzig. Am Freitag, amerikanische Zeit, versucht es der Senat. Schafft er es?")
pl("Once more: Putin says: we have the initiative. And on Tuesday Kushner said: we hope for a prisoner swap before Christmas.", "Noch einmal: Putin sagt: Wir haben die Initiative. Und Kushner hat am Dienstag gesagt: Wir hoffen auf einen Gefangenenaustausch vor Weihnachten.")

# ---------------- today in history ----------------
en("Today in history: Apollo 17, 1972.")
spl("Today in history.", "Heute in der Geschichte.")
pl("Do you remember? The eleventh of December, nineteen seventy-two, American time. Apollo seventeen lands on the Moon.", "Erinnern Sie sich? Der elfte Dezember neunzehnhundertzweiundsiebzig, amerikanische Zeit. Apollo siebzehn landet auf dem Mond.")
pl("On board: Eugene Cernan and Harrison Schmitt, a geologist: the first scientist on the Moon.", "An Bord: Eugene Cernan und Harrison Schmitt, ein Geologe: der erste Wissenschaftler auf dem Mond.")
pl("Imagine: seventy-five hours on the Moon. Three moonwalks, together twenty-two hours.", "Stellen Sie sich vor: fünfundsiebzig Stunden auf dem Mond. Drei Mondspaziergänge, zusammen zweiundzwanzig Stunden.")
pl("The two sit down in a moon car. They manage thirty point five kilometres.", "Die beiden setzen sich in ein Mondauto. Sie schaffen dreißig Komma fünf Kilometer.")
pl("Thirty kilometres? A horse manages that before breakfast. But on the Moon there is no grass. So nobody pulls the car.", "Dreißig Kilometer? Das schafft ein Pferd vor dem Frühstück. Aber auf dem Mond gibt es kein Gras. Also zieht niemand den Wagen.")
pl("They bring a hundred and ten kilos of moon rock home.", "Sie bringen hundertzehn Kilo Mondgestein nach Hause.")
pl("Since then nobody has walked on the Moon. Cernan and Schmitt are the last people on the Moon, until today.", "Seitdem ist niemand mehr auf dem Mond gelaufen. Cernan und Schmitt sind die letzten Menschen auf dem Mond, bis heute.")

# ---------------- good news ----------------
en("Good news: Mooka the husky.")
spl("And now, a good piece of news. From America.", "Und jetzt eine gute Nachricht. Aus Amerika.")
pl("This is Mooka. She is a husky, six years old, from Beloit in Wisconsin.", "Das ist Mooka. Sie ist ein Husky, sechs Jahre alt, aus Beloit in Wisconsin.")
pl("More than two years ago Mooka disappeared. Her owner Alleeah Graves did not see her again.", "Vor mehr als zwei Jahren ist Mooka verschwunden. Ihre Besitzerin Alleeah Graves hat sie nicht wiedergesehen.")
pl("Then, on a Sunday, someone in the Town of Turtle finds two dogs on the terrace.", "Dann, an einem Sonntag, findet jemand in der Town of Turtle zwei Hunde auf der Terrasse.")
pl("The police read Mooka's microchip. Police chief Timothy Stec says: she called us before we were able to call her.", "Die Polizei liest den Mikrochip von Mooka. Polizeichef Timothy Stec sagt: Sie hat uns angerufen, bevor wir sie anrufen konnten.")
pl("Alleeah Graves says: I definitely wasn't expecting to ever hear from her again. And: I instantly knew.", "Alleeah Graves sagt: Ich habe wirklich nicht erwartet, jemals wieder von ihr zu hören. Und: Ich habe es sofort gewusst.")
pl("Does Mooka remember? A dog remembers a smell for a long time. A horse remembers every apple.", "Erinnert sich Mooka? Ein Hund erinnert sich lange an einen Geruch. Ein Pferd erinnert sich an jeden Apfel.")
pl("And the second dog, Sailor? A foster family is looking after him. He is still waiting for his owner.", "Und der zweite Hund, Sailor? Eine Pflegefamilie kümmert sich um ihn. Er wartet noch auf seinen Besitzer.")
pl("Once more: Mooka disappeared for more than two years. Now she is at home again.", "Noch einmal: Mooka war mehr als zwei Jahre verschwunden. Jetzt ist sie wieder zu Hause.")

# ---------------- grammar of the day: werden + infinitive ----------------
spl("The grammar of the day.", "Die Grammatik des Tages.")
en("Pattern of the day: the future with werden: werden in second place, the infinitive at the end.")
pl("Today the government will show the budget update.", "Heute wird die Regierung das Budget-Update zeigen.")
pl("The public service will get smaller.", "Der öffentliche Dienst wird kleiner werden.")
pl("On Friday the Senate will vote.", "Am Freitag wird der Senat abstimmen.")
pl("Will Putin and Zelensky sit down at one table?", "Werden sich Putin und Selenskyj an einen Tisch setzen?")
pl("Tomorrow the sun will shine in Canberra again.", "Morgen wird in Canberra wieder die Sonne scheinen.")
pl("Sailor will hopefully find his owner soon too.", "Sailor wird hoffentlich auch bald seinen Besitzer finden.")

# ---------------- Hörtest (exam ear) ----------------
spl("The exam ear.", "Der Hörtest.")
en("Exam ear. German only, one time. A phone message. Listen for the day and the time.")
pl("Listen carefully. Afterwards comes a question. Let's go!", "Hören Sie gut zu. Nachher kommt eine Frage. Los geht's!")
p1("Guten Tag, hier ist die Praxis von Doktor Weber.")
p1("Leider ist Doktor Weber am Montag krank. Wir entschuldigen uns.")
p1("Ihr neuer Termin ist am Dienstag um Viertel nach zehn.")
p1("Bitte kommen Sie zehn Minuten früher und bringen Sie Ihre Karte mit.")
p1("Wenn der Termin nicht passt, rufen Sie uns bitte an. Vielen Dank und auf Wiederhören!")
pl("Question: when is the new appointment?", "Frage: Wann ist der neue Termin?")
pl("Answer: on Tuesday at a quarter past ten. Not on Monday: on Monday the doctor is sick. And the practice apologises. Were you right?", "Antwort: am Dienstag um Viertel nach zehn. Nicht am Montag: Am Montag ist der Arzt krank. Und die Praxis entschuldigt sich. Hatten Sie recht?")

# ---------------- recap ----------------
spl("In short.", "Kurz gesagt.")
pl("Today the budget update comes: thirteen point two billion dollars in savings. Taylor says: they have lost control.", "Heute kommt das Budget-Update: dreizehn Komma zwei Milliarden Dollar Einsparungen. Taylor sagt: Sie haben die Kontrolle verloren.")
pl("Woolworths online is still closed.", "Woolworths online ist immer noch geschlossen.")
pl("CENTCOM says: thirty-five billion dollars of oil sales stopped. The oil price falls.", "Das CENTCOM sagt: fünfunddreißig Milliarden Dollar Ölverkäufe gestoppt. Der Ölpreis fällt.")
pl("Putin says: we have the initiative. In Chernihiv and Sloviansk two people died.", "Putin sagt: Wir haben die Initiative. In Tschernihiw und Slowjansk sind zwei Menschen gestorben.")
pl("In nineteen seventy-two Apollo seventeen landed on the Moon.", "Neunzehnhundertzweiundsiebzig ist Apollo siebzehn auf dem Mond gelandet.")
pl("And Mooka is home again, after more than two years.", "Und Mooka ist wieder zu Hause, nach mehr als zwei Jahren.")

# ---------------- words of the day ----------------
spl("The words of the day. Let's go!", "Die Wörter des Tages. Los geht's!")
pl("to save, to rescue", "retten")
pl("Only a bucket of water saves the afternoon.", "Nur ein Eimer Wasser rettet den Nachmittag.")
pl("to be enough", "reichen")
pl("Thirteen billion. Is that enough?", "Dreizehn Milliarden. Reicht das?")
pl("to mean", "bedeuten")
pl("Fourteen billion less in tax. That means: bigger deficits.", "Vierzehn Milliarden weniger Steuern. Das bedeutet: größere Defizite.")
pl("to sound", "klingen")
pl("Several hours of Putin: that sounds long.", "Mehrere Stunden Putin: Das klingt lang.")
pl("to try", "versuchen")
pl("Woolworths is trying to repair everything.", "Woolworths versucht, alles zu reparieren.")
pl("to shine", "scheinen")
pl("In Sydney the sun shines.", "In Sydney scheint die Sonne.")
pl("to pull", "ziehen")
pl("A horse pulls every cart.", "Ein Pferd zieht jeden Wagen.")
pl("to look after", "sich kümmern um")
pl("A foster family is looking after Sailor.", "Eine Pflegefamilie kümmert sich um Sailor.")
pl("to apologise", "sich entschuldigen")
pl("The practice apologises.", "Die Praxis entschuldigt sich.")
pl("to imagine", "sich vorstellen")
pl("Imagine: seventy-five hours on the Moon.", "Stellen Sie sich vor: fünfundsiebzig Stunden auf dem Mond.")
pl("to hope", "hoffen")
pl("Kushner hopes for a prisoner swap before Christmas.", "Kushner hofft auf einen Gefangenenaustausch vor Weihnachten.")

# ---------------- close ----------------
pl("That was the news, straight from the horse's mouth. Goodbye, listeners. See you tomorrow.", "Das waren die Nachrichten, direkt vom Pferd. Auf Wiederhören, liebe Hörer. Bis morgen.")
p1pl("Now everything again, in German only.", "Jetzt alles noch einmal, nur auf Deutsch.")

JOB = "jobs/0111-news-2026-12-11.json"
job = {
 "type": "news", "lang": "de", "voice_de": "de_DE-thorsten-medium", "speed_de": 1.0,
 "date": "2026-12-11", "music": "v5",
 "title": "Ex Ōre Equī · Deutsch · Freitag (Fri 11 Dec 2026)",
 "summary": ("Canberra: 11–33°, mostly sunny, 0% rain, NW 15–25 km/h in the middle of the day. Saturday 14–34°, fog early, then mostly sunny. "
             "Sydney 28 (sunny), Melbourne 21 (cloudy), Brisbane 33 (partly cloudy), Perth 26 (partly cloudy, early showers), Adelaide 31 (sunny), Hobart 21 (partly cloudy), Darwin 34 (80% rain). "
             "Australia: MYEFO due Fri 11 Dec; pre-release (Thu 10 Dec): $13.2bn net savings over four years, 100+ decisions, Chalmers: 'the biggest net savings package in any Myefo on record'; "
             "reported cuts: state infrastructure delayed or cancelled, public service trimmed, Defence recruitment freeze 2027; new spending $3.6bn childcare worker wages, $5.9bn new PBS medicines; "
             "revenue $14bn lower over the forward estimates, bigger deficits; Taylor: 'they've lost control of their spending', 'Labor has engineered a cost-of-living and a cost-of-doing-business crisis'. "
             "Woolworths online still down at 7:14 pm Thu, no timeframe; Bardwell: 'difficult but necessary decision'; NAB online banking offline after a DDoS attack; Australia Post: data of 5m+ Australians accessed. "
             "Opinion: Dimitri Burshtein, 'Jim Chalmers: in the business of failure' (The Spectator Australia, 10 Dec): Chalmers' 1.4m businesses since 2022 counts registrations incl. shelf companies; "
             "ABS net growth ~275,000 in four years (<190 a day); 'around 1,000 a day stopped trading entirely'; 'the credit for every new business belongs to the owners themselves'. "
             "Iran: CENTCOM's Adm. Brad Cooper (Thu 10 Dec): the blockade has stopped 'the sale of more than $35 billion worth of Iranian oil', main lanes clear of mines, operations 'around the clock'; "
             "Rubio (Wed): Iran will have 'less money and less resources'; Iran's navy: a tanker hit a mine Thu (unverified); "
             "Iraq's FM Fuad Hussein proposes a regional group of foreign ministers to mediate; Brent $89.44 Thu 4:06 am ET, down >5% since 1 Dec. "
             "Ukraine: Putin's year-end press conference Thu 10 Dec (several hours, 3m+ questions): 'We have full strategic initiative'; no end date; if the West stopped its support 'the conflict would end within a few months'; "
             "US: 'many areas for potential cooperation', 'up to the United States'; Russia would 'guarantee' Zelensky's safety for a meeting; Zelensky: no meeting in Moscow (AP); "
             "night to Thu 10 Dec: 105 drones, 81 down by 8 am; Chernihiv 1 dead, 32 hurt incl. 7 children; Sloviansk 1 dead (a woman, 48); "
             "US shutdown deadline after midnight Fri 11 Dec (US time); House stopgap 344–74 (Wed), Senate vote Fri; Trump: a shutdown could stop aid to Ukraine; "
             "Today in history: 11 Dec 1972 (US time) Apollo 17 lands in Taurus-Littrow; Cernan and Schmitt (first scientist on the Moon), Evans in orbit; 75 hours, 3 moonwalks (22 h), rover 30.5 km, 110.4 kg of samples; the last humans on the Moon (NASA, Britannica). "
             "Good news: Mooka, a 6-year-old husky from Beloit, Wisconsin, missing 2+ years, found with another dog on a deck in the Town of Turtle on a Sunday; microchip; owner Alleeah Graves: "
             "'I definitely wasn't expecting to ever hear from her again', 'And I instantly knew'; Police Chief Timothy Stec: 'She called us before we were able to call her'; Sailor in foster care (WMTV15). "
             "Grammar of the day: the future with werden. Exam ear: a phone message from a doctor's practice. Every line in English, then German; then all the German again. "
             "Sources: Bureau of Meteorology; WillyWeather; Finwire/Guardian; Archyde; Matrixnews; Liberal Party; CommBank; ABC; Woolworths Group; The Spectator Australia; IranWire; Gulf News; National Herald; "
             "Hurriyet Daily News; Business Recorder; Profile News; Spectrum/AP; CP24/CNN; Kyiv Independent; Yahoo; Ukrinform; Kyiv Post; AJC; Euromaidan Press; Meduza; The Boston Report; NASA; Britannica; WMTV15."),
 "lines": L,
}

# target words: cards first answered on the 4 am days 10–11 Dec (25, all on 10 Dec). The 30 with the most wrong answers, then the newest.
TARGETS = {
 "retten": r"\b(rett\w*|gerettet)\b", "verlieren": r"\b(verlier\w*|verloren)\b", "verschwinden": r"\b(verschwind\w*|verschwunden)\b",
 "fallen": r"\b(fallen|fällt|gefallen)\b", "sich vorstellen": r"\b(stell\w* (Sie )?sich\b.*\bvor\b|vorstell\w*)",
 "reichen": r"\b(reich|reicht|reichen)\b", "sich kümmern um": r"\bkümmer\w*", "ziehen": r"\b(zieh\w*|gezogen)\b",
 "versuchen": r"\b(versuch\w*)\b", "sich setzen": r"\b(setz\w*)\b", "bedeuten": r"\bbedeut\w*",
 "sich erinnern": r"\berinner\w*", "kriegen": r"\b(kriegt|kriegen|gekriegt)\b",
 "nennen": r"\b(nenn\w*|genannt)\b", "schaffen": r"\b(schaff\w*|geschafft)\b",
 "klingen": r"\b(kling\w*|geklungen)\b", "scheinen": r"\b(schein\w*|geschienen)\b", "sich entschuldigen": r"\bentschuldig\w*",
 "hoffen": r"\b(hoff(e|en|t|st)|gehofft)\b", "sterben": r"\b(sterb\w*|stirbt|gestorben)\b",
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
