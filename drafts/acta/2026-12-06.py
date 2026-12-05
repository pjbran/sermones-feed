# Ex Ōre Equī · Deutsch · Sonntag 6 Dezember 2026. Free voices (Jenny + Thorsten). English → German on every line, then all the German again.
# Level: week 2 = A1 to A2 (Perfekt, weil / dass, separable verbs, dative, comparatives). Grammar of the day (Sunday): clock times.
# Sources (read 6 Dec 2026, early morning, Canberra): Bureau of Meteorology place pages (Braddon/Canberra, The Rocks, Novar Gardens, North Hobart),
# WillyWeather (Melbourne, Brisbane, Mount Hawthorn, Berrimah) · ABC, The Nightly, PS News, Finder (Australia) · The Spectator Australia (opinion) ·
# Al Jazeera, Gulf News, Arab News, Thursday Times, Euronews, Rigzone, Morung Express (Iran) · Censor.net, Kyiv Post, Al Jazeera, Yahoo / Kyiv Independent,
# The Moscow Times, Anews (Ukraine) · WPRI via Yahoo, Mass Daily News, Boston 25 (good news).
import json, re
L = []
def en(t): L.append(['en', t])
def p1(t): L.append(['p1', t])
def pl(e, t): L.append(['pl', e, t])
def spl(e, t): L.append(['spl', e, t])
def p1pl(e, t): L.append(['p1pl', e, t])

# ---------------- opening ----------------
spl("Hello, listeners. This is the news, straight from the horse's mouth.", "Hallo, liebe Hörer. Hier sind die Nachrichten, direkt vom Pferd.")
pl("Today is Sunday, the sixth of December, 2026.", "Heute ist Sonntag, der sechste Dezember zweitausendsechsundzwanzig.")
pl("First the weather. Then Australia: the government wants to save money, and on Tuesday the Reserve Bank decides.", "Zuerst das Wetter. Dann Australien: Die Regierung will Geld sparen, und am Dienstag entscheidet die Zentralbank.")
pl("Then an opinion, and the world: Iran and Ukraine.", "Dann eine Meinung und die Welt: der Iran und die Ukraine.")
pl("And at the end a good piece of news. With a dog. Let's go!", "Und am Ende eine gute Nachricht. Mit einem Hund. Los geht's!")

# ---------------- weather ----------------
en("The weather. Canberra today: 13 to 35, mostly sunny, no rain, UV extreme. Monday: 19 to 27, showers likely.")
spl("The weather.", "Das Wetter.")
pl("Today in Canberra: mostly sun. In the morning thirteen degrees, in the afternoon thirty-five degrees.", "Heute in Canberra: meistens Sonne. Am Morgen dreizehn Grad, am Nachmittag fünfunddreißig Grad.")
pl("It does not rain. The chance is zero per cent.", "Es regnet nicht. Die Chance ist null Prozent.")
pl("The wind comes from the north-west: twenty to thirty kilometres an hour in the afternoon.", "Der Wind kommt aus dem Nordwesten: am Nachmittag zwanzig bis dreißig Kilometer pro Stunde.")
pl("The UV index is twelve: extreme. From half past eight in the morning to ten past five, please protect yourself from the sun.", "Der UV-Index ist zwölf: extrem. Von halb neun am Morgen bis zehn nach fünf schützen Sie sich bitte vor der Sonne.")
pl("Tomorrow, Monday: nineteen to twenty-seven degrees and clouds. The chance of rain is eighty per cent.", "Morgen, am Montag: neunzehn bis siebenundzwanzig Grad und Wolken. Die Regenchance ist achtzig Prozent.")
pl("Eighty per cent. The grass ordered a hundred. Oh well. Eighty is good too.", "Achtzig Prozent. Das Gras hat hundert bestellt. Na ja. Achtzig ist auch gut.")
pl("In Sydney twenty-nine degrees and a few clouds. In Melbourne thirty-three degrees and sun. In the evening probably rain.", "In Sydney neunundzwanzig Grad und ein paar Wolken. In Melbourne dreiunddreißig Grad und Sonne. Am Abend wahrscheinlich Regen.")
pl("In Brisbane thirty-two degrees and mostly sun. In the afternoon perhaps a thunderstorm.", "In Brisbane zweiunddreißig Grad und meistens Sonne. Am Nachmittag vielleicht ein Gewitter.")
pl("In Perth thirty-three degrees and sun. In Adelaide thirty-seven degrees and sun.", "In Perth dreiunddreißig Grad und Sonne. In Adelaide siebenunddreißig Grad und Sonne.")
pl("In Hobart twenty-four degrees, clouds and rain. In Darwin thirty-six degrees and perhaps a thunderstorm.", "In Hobart vierundzwanzig Grad, Wolken und Regen. In Darwin sechsunddreißig Grad und vielleicht ein Gewitter.")
pl("Thirty-seven degrees in Adelaide? No problem! In the stable there is shade and enough water.", "Siebenunddreißig Grad in Adelaide? Kein Problem! Im Stall gibt es Schatten und genug Wasser.")

# ---------------- Australia ----------------
en("Australia. The government promises savings in the budget update. The Coalition: $31.3 billion in savings. The Reserve Bank decides on Tuesday.")
spl("Australia.", "Australien.")
pl("Yesterday: about forty billion dollars less in the budget. Today: the government wants to save money.", "Gestern: etwa vierzig Milliarden Dollar weniger im Budget. Heute: Die Regierung will Geld sparen.")
pl("The hole in the budget has become bigger. On Wednesday the Treasury already said: fourteen billion dollars less tax in the next four years.", "Das Loch im Budget ist größer geworden. Schon am Mittwoch hat das Finanzministerium gesagt: vierzehn Milliarden Dollar weniger Steuern in den nächsten vier Jahren.")
pl("In the next two weeks the budget update comes. Health Minister Mark Butler says: we save more than we spend.", "In den nächsten zwei Wochen kommt das Budget-Update. Gesundheitsminister Mark Butler sagt: Wir sparen mehr, als wir ausgeben.")
pl("Save more than you spend. A good idea. Every stable owner has had that idea. Nobody had enough oats.", "Mehr sparen als ausgeben. Eine gute Idee. Jeder Stallbesitzer hat sie schon gehabt. Keiner hatte genug Hafer.")
pl("The Coalition says: we have savings plans for thirty-one point three billion dollars. We can vote for them tomorrow.", "Die Koalition sagt: Wir haben Sparpläne für einunddreißig Komma drei Milliarden Dollar. Wir können schon morgen dafür stimmen.")
pl("And the Reserve Bank? The website Finder asked thirty-seven experts. Thirty-five say: the rate stays at four point eight five per cent.", "Und die Zentralbank? Die Webseite Finder hat siebenunddreißig Experten gefragt. Fünfunddreißig sagen: Der Zins bleibt bei vier Komma acht fünf Prozent.")
pl("That is the highest rate in eighteen years.", "Das ist der höchste Zins seit achtzehn Jahren.")
pl("Thirty-five experts, one horse. On the racetrack that is boring: everybody bets on the same horse.", "Fünfunddreißig Experten, ein Pferd. Auf der Rennbahn ist das langweilig: Alle wetten auf dasselbe Pferd.")
pl("Once more: the government wants to save more than it spends. And on Tuesday the Reserve Bank decides.", "Noch einmal: Die Regierung will mehr sparen, als sie ausgibt. Und am Dienstag entscheidet die Zentralbank.")

# ---------------- opinion ----------------
en("Opinion. Michael de Percy in The Spectator Australia: 'Hazardous to your wealth!'")
spl("Now: an opinion.", "Jetzt: eine Meinung.")
pl("This is the opinion of Michael de Percy in The Spectator Australia. His title: hazardous to your wealth!", "Das ist die Meinung von Michael de Percy im Spectator Australia. Sein Titel: Gefährlich für Ihr Geld!")
pl("It was in the Spectator yesterday, at eight minutes past eleven.", "Das hat gestern um acht nach elf im Spectator gestanden.")
pl("De Percy compares the government of Albanese with the Soviet Union under Brezhnev. His word: stagnation.", "De Percy vergleicht die Regierung von Albanese mit der Sowjetunion unter Breschnew. Sein Wort: Stagnation.")
pl("His numbers: in October Australia lost about forty-four thousand jobs. Unemployment was four point nine per cent. It was last that high five years ago.", "Seine Zahlen: Im Oktober hat Australien etwa vierundvierzigtausend Jobs verloren. Die Arbeitslosigkeit war vier Komma neun Prozent. So hoch war sie zuletzt vor fünf Jahren.")
pl("Stagnation. Every horse knows it: a whole winter in the stable, and outside no grass grows.", "Stagnation. Das kennt jedes Pferd: einen ganzen Winter im Stall, und draußen wächst kein Gras.")
pl("De Percy writes: the simple fact is that Labor is hazardous to your wealth. It is like socialism with Labor characteristics.", "De Percy schreibt: Die einfache Wahrheit ist, dass Labor gefährlich für Ihr Geld ist. Es ist wie Sozialismus mit Labor-Besonderheiten.")

# ---------------- Iran ----------------
en("Iran. A US F-16 goes down near Hormuz; the pilot is rescued. Iran gives two stories. In Doha, Qatar's prime minister speaks of a stalemate. Brent: $91.63.")
spl("The world. First, Iran.", "Die Welt. Zuerst der Iran.")
pl("Yesterday: Iran says: the Strait of Hormuz stays closed. Today: an American fighter jet has gone down.", "Gestern: Der Iran sagt: Die Straße von Hormus bleibt geschlossen. Heute: Ein amerikanischer Kampfjet ist abgestürzt.")
pl("On Friday a fighter jet of the type F-16 went down near the Strait of Hormuz, off the coast of Oman.", "Am Freitag ist ein Kampfjet vom Typ F-sechzehn bei der Straße von Hormus abgestürzt, vor der Küste von Oman.")
pl("The pilot had to get out with the ejector seat. He was in the water for less than an hour.", "Der Pilot musste mit dem Schleudersitz aussteigen. Er ist weniger als eine Stunde im Wasser gewesen.")
pl("A drone boat found him and fetched him out of the water. CENTCOM says: he is well.", "Ein Drohnenboot hat ihn gefunden und aus dem Wasser geholt. CENTCOM sagt: Es geht ihm gut.")
pl("Trump says: perhaps it was a hit, or perhaps it was a problem with the plane itself.", "Trump sagt: Vielleicht war es ein Treffer, oder vielleicht war es ein Problem mit dem Flugzeug selbst.")
pl("And Iran has given two different answers. The news agency Mehr: the Iranian air defence shot it down. Then: that is not correct. The army command: another American F-16, by mistake. None of this is confirmed.", "Und der Iran hat zwei verschiedene Antworten gegeben. Die Agentur Mehr: Die iranische Luftabwehr hat ihn abgeschossen. Dann: Das stimmt nicht. Das Armeekommando: eine andere amerikanische F-sechzehn, aus Versehen. Nichts davon ist bestätigt.")
pl("And Foreign Minister Araghchi has spoken in Doha. He says: perhaps the hands of God were involved.", "Und Außenminister Araghchi hat in Doha gesprochen. Er sagt: Vielleicht waren die Hände von Gott im Spiel.")
pl("One plane, five explanations. With a horse there is only one: it did not feel like it.", "Ein Flugzeug, fünf Erklärungen. Bei einem Pferd gibt es nur eine: Es hatte keine Lust.")
pl("At the Doha Forum the prime minister of Qatar says: the mediation has many difficulties. Sometimes we get into a stalemate.", "Beim Doha-Forum sagt der Premierminister von Katar: Die Vermittlung hat viele Schwierigkeiten. Manchmal kommen wir in ein Patt.")
pl("A stalemate: two horses in front of one door. Neither goes first.", "Ein Patt: zwei Pferde vor einer Tür. Keines geht zuerst.")
pl("And Pakistan? Prime Minister Shehbaz Sharif has spoken with President Pezeshkian. No deal. But Sharif offers talks in Islamabad.", "Und Pakistan? Premierminister Shehbaz Sharif hat mit Präsident Pezeshkian gesprochen. Kein Deal. Aber Sharif bietet Gespräche in Islamabad an.")
pl("Trump has spoken with the Emir of Qatar too.", "Trump hat auch mit dem Emir von Katar gesprochen.")
pl("And oil? On Friday a barrel of Brent closed at ninety-one dollars and sixty-three cents. This week oil has become cheaper.", "Und das Öl? Am Freitag hat ein Barrel Brent zum Schluss einundneunzig Dollar und dreiundsechzig Cent gekostet. Diese Woche ist das Öl billiger geworden.")
pl("Once more: an American jet has gone down near Hormuz. The pilot was lucky. Very lucky.", "Noch einmal: Ein amerikanischer Jet ist bei Hormus abgestürzt. Der Pilot hat Glück gehabt. Großes Glück.")

# ---------------- Ukraine ----------------
en("Ukraine. 123 drones and 25 cruise missiles in the night to Saturday; all 25 missiles down. Zelensky: 'We need Patriot missiles.' Europe calls for four-way talks.")
spl("Now Ukraine.", "Jetzt die Ukraine.")
pl("Yesterday: Germany promises more air defence. Today: Russia attacks again, with drones and missiles.", "Gestern: Deutschland verspricht mehr Luftabwehr. Heute: Russland greift wieder an, mit Drohnen und Raketen.")
pl("In the night to Saturday Russia sends one hundred and twenty-three drones and twenty-five cruise missiles. And ballistic missiles too.", "In der Nacht auf Samstag schickt Russland hundertdreiundzwanzig Drohnen und fünfundzwanzig Marschflugkörper. Und auch ballistische Raketen.")
pl("The air force stops all twenty-five cruise missiles and ninety-two drones.", "Die Luftwaffe stoppt alle fünfundzwanzig Marschflugkörper und zweiundneunzig Drohnen.")
pl("But President Zelensky says: with the ballistic missiles the situation is difficult. Four people are dead, in Kyiv and in Kaniv.", "Aber Präsident Selenskyj sagt: Mit den ballistischen Raketen ist die Lage schwierig. Vier Menschen sind tot, in Kiew und in Kaniw.")
pl("Zelensky says: we need Patriot missiles. Then we can protect lives from this ballistic terror.", "Selenskyj sagt: Wir brauchen Patriot-Raketen. Dann können wir Leben vor diesem ballistischen Terror schützen.")
pl("And he says to the BBC: the Europeans have already paid for forty-eight Patriot missiles. But US defence secretary Hegseth has not yet given his okay.", "Und er sagt der BBC: Die Europäer haben schon für achtundvierzig Patriot-Raketen bezahlt. Aber US-Verteidigungsminister Hegseth hat noch kein Okay gegeben.")
pl("And the talks? On Friday Europe, NATO and Ukraine want talks with four sides soon: Ukraine, Russia, Europe and America.", "Und die Gespräche? Am Freitag wollen Europa, die NATO und die Ukraine bald Gespräche mit vier Seiten: die Ukraine, Russland, Europa und Amerika.")
pl("Talks with four sides. Like a coach with four horses: all must pull in the same direction.", "Gespräche mit vier Seiten. Wie eine Kutsche mit vier Pferden: Alle müssen in die gleiche Richtung ziehen.")
pl("An answer has come from the Kremlin: Europe must clarify its position.", "Aus dem Kreml ist eine Antwort gekommen: Europa muss seine Position klären.")
pl("And the prisoner swap? It was supposed to come at the end of November or the start of December. Up to now there is no date.", "Und der Gefangenenaustausch? Er sollte Ende November oder Anfang Dezember kommen. Bis jetzt gibt es keinen Termin.")
pl("Once more: Russia attacks with drones and missiles. Four people are dead. And Zelensky asks for Patriot missiles.", "Noch einmal: Russland greift mit Drohnen und Raketen an. Vier Menschen sind tot. Und Selenskyj bittet um Patriot-Raketen.")

# ---------------- good news ----------------
en("Good news, from Massachusetts. Annie the dog goes home with her old owner after eight months.")
spl("And now, a good piece of news. From America.", "Und jetzt eine gute Nachricht. Aus Amerika.")
pl("This is Annie. Annie is a female dog. She lives in Massachusetts, in America.", "Das ist Annie. Annie ist eine Hündin. Sie lebt in Massachusetts, in Amerika.")
pl("A woman got Annie as a puppy. Annie was only two weeks old.", "Eine Frau hat Annie als Welpen bekommen. Annie war erst zwei Wochen alt.")
pl("For almost ten years Annie was with her.", "Fast zehn Jahre ist Annie bei ihr gewesen.")
pl("But then the woman had a housing problem. She had no place for Annie.", "Aber dann hatte die Frau ein Problem mit der Wohnung. Sie hatte keinen Platz für Annie.")
pl("She could not keep Annie. In April she gave her to the animal shelter Nevins Farm, in Methuen.", "Sie konnte Annie nicht behalten. Im April hat sie Annie ins Tierheim Nevins Farm in Methuen gegeben.")
pl("In May another family adopted Annie. But at the end of November Annie came back to the shelter. It was not the family's fault, says the shelter.", "Im Mai hat eine andere Familie Annie adoptiert. Aber Ende November ist Annie ins Tierheim zurückgekommen. Die Familie konnte nichts dafür, sagt das Tierheim.")
pl("And the woman? She never forgot Annie.", "Und die Frau? Sie hat Annie nie vergessen.")
pl("She wanted to take Annie back, if necessary.", "Sie wollte Annie zurücknehmen, falls nötig.")
pl("At the same time she found a new flat. And she called the shelter and asked about Annie.", "Zur gleichen Zeit hat sie eine neue Wohnung gefunden. Und sie hat im Tierheim angerufen und nach Annie gefragt.")
pl("The next day she came and took Annie home.", "Am nächsten Tag ist sie gekommen und hat Annie nach Hause geholt.")
pl("After almost eight months she has seen Annie again.", "Nach fast acht Monaten hat sie Annie wiedergesehen.")
pl("A dog hears 'Come here!' and comes at once. A horse thinks about it first.", "Ein Hund hört „Komm her!“ und kommt sofort. Ein Pferd denkt zuerst nach.")
pl("The story was on the shelter's social media page on Wednesday.", "Die Geschichte hat am Mittwoch auf der Social-Media-Seite vom Tierheim gestanden.")
pl("Now Annie and her owner are at home together, over the holidays.", "Jetzt sind Annie und ihre Besitzerin zusammen zu Hause, über die Feiertage.")
pl("A woman and a home: for a dog that is the whole world.", "Eine Frau und ein Zuhause: Für einen Hund ist das die ganze Welt.")

# ---------------- grammar of the day: clock times ----------------
spl("The grammar of the day.", "Die Grammatik des Tages.")
en("Pattern of the day: clock times. 'Halb drei' is half past two: 'halb' looks to the next hour. 'Zehn nach fünf' is ten past five.")
pl("On Tuesday at half past two the Reserve Bank decides.", "Am Dienstag um halb drei entscheidet die Zentralbank.")
pl("Half past two: that is fourteen thirty.", "Halb drei: Das ist vierzehn Uhr dreißig.")
pl("Protect yourself from the sun from half past eight to ten past five.", "Schützen Sie sich von halb neun bis zehn nach fünf vor der Sonne.")
pl("The article was in the Spectator at eight minutes past eleven.", "Der Artikel hat um acht nach elf im Spectator gestanden.")
pl("A quarter to eleven, a quarter past eleven, half past eleven.", "Viertel vor elf, Viertel nach elf, halb zwölf.")
pl("The pilot was in the water for less than an hour: less than sixty minutes.", "Der Pilot ist weniger als eine Stunde im Wasser gewesen: weniger als sechzig Minuten.")

# ---------------- Hörtest (exam ear) ----------------
spl("The exam ear.", "Der Hörtest.")
en("Exam ear. German only, one time. An announcement in a supermarket. Listen for the time.")
pl("Listen carefully. Let's go!", "Hören Sie gut zu. Los geht's!")
p1("Liebe Kundinnen und Kunden, willkommen im Supermarkt Frisch.")
p1("Heute ist Sonntag, und unser Markt schließt schon um halb sechs.")
p1("Unsere Bäckerei schließt heute schon um Viertel nach fünf.")
p1("Im Angebot: Äpfel aus Deutschland, ein Kilo für nur einen Euro neunundneunzig.")
p1("Vielen Dank für Ihren Einkauf und einen schönen Sonntag!")
pl("Question: when does the supermarket close today?", "Frage: Wann schließt der Supermarkt heute?")
pl("Answer: at half past five. The bakery closes at a quarter past five. Were you right?", "Antwort: um halb sechs. Die Bäckerei schließt um Viertel nach fünf. Hatten Sie recht?")

# ---------------- recap ----------------
spl("In short.", "Kurz gesagt.")
pl("The government wants to save more than it spends. And on Tuesday at half past two the Reserve Bank decides.", "Die Regierung will mehr sparen, als sie ausgibt. Und am Dienstag um halb drei entscheidet die Zentralbank.")
pl("An American jet has gone down near Hormuz. The pilot was lucky.", "Ein amerikanischer Jet ist bei Hormus abgestürzt. Der Pilot hat Glück gehabt.")
pl("Oil has become cheaper: ninety-one dollars and sixty-three cents.", "Das Öl ist billiger geworden: einundneunzig Dollar und dreiundsechzig Cent.")
pl("Russia attacks with drones and missiles. Four people are dead.", "Russland greift mit Drohnen und Raketen an. Vier Menschen sind tot.")
pl("And Annie the dog is at home again. Her owner found a new flat and never forgot Annie.", "Und die Hündin Annie ist wieder zu Hause. Ihre Besitzerin hat eine neue Wohnung gefunden und Annie nie vergessen.")

# ---------------- words of the day ----------------
spl("The words of the day. Let's go!", "Die Wörter des Tages. Los geht's!")
pl("No problem!", "Kein Problem!")
pl("Thirty-seven degrees in Adelaide? No problem!", "Siebenunddreißig Grad in Adelaide? Kein Problem!")
pl("enough", "genug")
pl("Nobody had enough oats.", "Keiner hatte genug Hafer.")
pl("Come here!", "Komm her!")
pl("A dog hears 'Come here!' and comes at once.", "Ein Hund hört „Komm her!“ und kommt sofort.")
pl("to forget", "vergessen")
pl("She never forgot Annie.", "Sie hat Annie nie vergessen.")
pl("could, was able to", "konnte")
pl("She could not keep Annie.", "Sie konnte Annie nicht behalten.")
pl("had to", "musste")
pl("The pilot had to get out with the ejector seat.", "Der Pilot musste mit dem Schleudersitz aussteigen.")
pl("wanted", "wollte")
pl("She wanted to take Annie back, if necessary.", "Sie wollte Annie zurücknehmen, falls nötig.")
pl("was supposed to", "sollte")
pl("The prisoner swap was supposed to come at the end of November or the start of December.", "Der Gefangenenaustausch sollte Ende November oder Anfang Dezember kommen.")
pl("has seen", "hat gesehen")
pl("After almost eight months she has seen Annie again.", "Nach fast acht Monaten hat sie Annie wiedergesehen.")

# ---------------- close ----------------
pl("We thank you for listening. Have a nice Sunday.", "Wir danken Ihnen fürs Zuhören. Einen schönen Sonntag noch.")
pl("That was the news, straight from the horse's mouth. Goodbye, listeners. See you tomorrow.", "Das waren die Nachrichten, direkt vom Pferd. Auf Wiederhören, liebe Hörer. Bis morgen.")
p1pl("Now everything again, in German only.", "Jetzt alles noch einmal, nur auf Deutsch.")

JOB = "jobs/0106-news-2026-12-06.json"
job = {
 "type": "news", "lang": "de", "voice_de": "de_DE-thorsten-medium", "speed_de": 1.0,
 "date": "2026-12-06", "music": "v5",
 "title": "Ex Ōre Equī · Deutsch · Sonntag (Sun 6 Dec 2026)",
 "summary": ("Canberra: 13–35°, mostly sunny, 0% rain, N–NW 15–25 km/h then W–NW 20–30 km/h, UV 12 (extreme, sun protection 8:30 am–5:10 pm), fire danger High. Monday 19–27°, cloudy, 80% chance of showers (0–5 mm). "
             "Sydney 29 (partly cloudy), Melbourne 33 (sunny, showers in the evening), Brisbane 32 (mostly sunny, possible afternoon storm), Perth 33 (sunny), Adelaide 37 (sunny, possible shower), Hobart 24 (cloudy, showers), Darwin 36 (partly cloudy, possible storm). "
             "Australia: Treasury tax receipts $14bn lower over four years to 2029-30, first revenue downgrade in a budget update since the pandemic (ABC); cuts in at least six areas incl. the public service and EV / home-battery discounts; "
             "Mark Butler: 'We'll save more than we spend in the budget update that's delivered in the next couple of weeks'; Coalition: $31.3bn of savings it would pass 'tomorrow'; RBA Tue 8 Dec 2:30 pm: 35 of 37 Finder experts tip a hold at 4.85%, an 18-year high after five hikes in 2026, ~$542 a month more on the average loan than in January; "
             "Victoria: Jess Wilson to repeal the Treaty within 100 days, saving ~$1bn over 10 years. "
             "Opinion: Michael de Percy, 'Hazardous to your wealth!' (The Spectator Australia, 5 Dec, 11:08 am): Brezhnev-style stagnation, ~44,000 jobs lost in October, unemployment 4.9% (five-year high), youth 11.3%, real disposable income per person −3.7% since Labor took office; "
             "'The simple fact is that Labor is hazardous to your wealth.' 'It's like socialism with Labor characteristics.' "
             "Iran: US F-16 down near Hormuz Fri 4 Dec, 'emergency ejection off the coast of Oman', pilot rescued by a Saronic Corsair drone boat after under an hour, 'in good condition', cause 'under investigation' (CENTCOM); unnamed US official to CBS: believed hit by a surface-to-air missile; "
             "Trump: 'Could have been hit or it could have been some kind of a problem with the plane itself'; Mehr: shot down by Iran's air defence, then retracted as 'not accurate'; Khatam al-Anbiya: another US F-16 by mistake (unverified); Araghchi at Doha: 'Perhaps the hands of God were involved', 'The situation is dangerous, no doubt about that'; "
             "Qatar PM at the 24th Doha Forum: mediation 'facing a lot of challenges', 'sometimes we get into a stalemate situation'; Sharif–Pezeshkian: no deal, Sharif offers to host US-Iran talks in Islamabad; Trump spoke to Emir Tamim; Trump: Iran exports 'zero barrels of oil per day'; "
             "tanker hit by an unknown projectile ~18 nm east of Fujairah, fire out, crew safe (UKMTO); Brent settled $91.63 Fri, −1.4%, lower on the week (Rigzone). "
             "Ukraine: night to Sat 5 Dec: 123 drones, 25 Kh-101 cruise missiles + ballistic missiles; all 25 cruise missiles and 92 drones downed; Zelensky: 4 killed in Kyiv and Kaniv, 'We need Patriot missiles so that we have the opportunity to protect lives from this ballistic terror'; "
             "Kaniv: infrastructure site hit, traffic stopped on the dam; Kremenchuk: drone hits a road, 2 killed, 16 injured (4 children); Zelensky to the BBC: Hegseth has not approved 48 Patriots already paid for by Europeans (PURL); "
             "EU, E5, NATO and Ukraine call for four-way talks soon; Peskov: Europe must clarify its position; POW swap still pending. "
             "Good news: Annie the dog (Methuen, Massachusetts): with her owner from 2 weeks old for nearly 10 years; housing crisis; surrendered to MSPCA Nevins Farm in April; adopted in May; returned late November 'due to circumstances beyond the family's control'; "
             "the owner found a new home, called to check on Annie, picked her up the next day; MSPCA post Wed 2 Dec: 'Not a day went by where she didn't grieve and question that decision.'; 1 in 3 dog surrenders at MSPCA shelters are housing-related. "
             "Grammar of the day: clock times. Exam ear: a supermarket announcement. Every line in English, then German; then all the German again. "
             "Sources: Bureau of Meteorology; WillyWeather; ABC; The Nightly; PS News; Finder; The Spectator Australia; Al Jazeera; Gulf News; Arab News; Thursday Times; Euronews; Rigzone; Morung Express; Censor.net; Kyiv Post; Yahoo / Kyiv Independent; The Moscow Times; Anews; WPRI; Mass Daily News; Boston 25 News."),
 "lines": L,
}

# target words: the 30 cards first answered on the 4 am day 5 Dec (his last answer 5 Dec 20:57; none on 4 Dec).
# Used: 21. Skipped: kam, gab, fand, sah, sprach, aß, wurde (strong-verb Präteritum: above the week-2 ceiling), die Scheiße (not for the show), bevor (clause), hat gestanden is used in the idiom "hat ... im Spectator gestanden".
TARGETS = {
 "die Welt": r"\bWelt\b", "tot": r"\btot\b", "genug": r"\bgenug\b", "vergessen": r"\bvergessen\b", "Kein Problem!": r"\bKein Problem\b",
 "Komm her!": r"\bKomm her\b", "war": r"\bwar\b", "hatte": r"\bhatten?\b", "ist gewesen": r"\bgewesen\b", "hat gehabt": r"\bgehabt\b",
 "konnte": r"\bkonnte\b", "musste": r"\bmusste\b", "wollte": r"\bwollte\b", "sollte": r"\bsollte\b", "ist gekommen": r"\w*gekommen\b",
 "hat gegeben": r"\bgegeben\b", "hat gefunden": r"\bgefunden\b", "hat gesehen": r"\w*gesehen\b", "hat gesprochen": r"\bgesprochen\b",
 "ist geworden": r"\bgeworden\b", "hat gestanden": r"\bgestanden\b",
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
