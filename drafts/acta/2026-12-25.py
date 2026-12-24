# Ex Ōre Equī · Deutsch · Freitag 25 Dezember 2026 (erster Weihnachtstag). Free voices (Jenny + Thorsten). English → German on every line, then all the German again.
# Level: from 11 Dec = A2 (wenn, relative clauses, werden future). Grammar of the day (Friday): the future with werden.
# Sources (read 25 Dec 2026, early morning, Canberra): see the job summary.
import json, re
L = []
def en(t): L.append(['en', t])
def p1(t): L.append(['p1', t])
def pl(e, t): L.append(['pl', e, t])
def spl(e, t): L.append(['spl', e, t])
def p1pl(e, t): L.append(['p1pl', e, t])

# ---------------- opening ----------------
spl("Hello, listeners. This is the news, straight from the horse's mouth.", "Hallo, liebe Hörer. Hier sind die Nachrichten, direkt vom Pferd.")
pl("Today is Friday, the twenty-fifth of December, 2026. Today is Christmas Day. Merry Christmas!", "Heute ist Freitag, der fünfundzwanzigste Dezember zweitausendsechsundzwanzig. Heute ist der erste Weihnachtstag. Frohe Weihnachten!")
pl("First the weather. Then Australia: the hackers, an opinion and sport.", "Zuerst das Wetter. Dann Australien: die Hacker, eine Meinung und Sport.")
pl("Then the world, Christmas in the war, 1914, and a driver who sings.", "Dann die Welt, Weihnachten im Krieg, neunzehnhundertvierzehn, und ein Fahrer, der singt.")

# ---------------- weather ----------------
en("Weather. Canberra: 10 to 21, showers this evening. Tomorrow a thunderstorm.")
spl("The weather.", "Das Wetter.")
pl("In the morning ten degrees, in the afternoon twenty-one degrees. Partly cloudy.", "Am Morgen zehn Grad, am Nachmittag einundzwanzig Grad. Teilweise bewölkt.")
pl("Chance of rain: ninety per cent, mostly late in the afternoon and in the evening. The wind comes from the south, and it is strong.", "Regen: neunzig Prozent, vor allem am späten Nachmittag und am Abend. Der Wind kommt aus dem Süden, und er ist stark.")
pl("Tomorrow, Saturday: eleven to twenty-four degrees, cloudy. In the afternoon a thunderstorm probably moves over Canberra.", "Morgen, am Samstag: elf bis vierundzwanzig Grad, bewölkt. Am Nachmittag zieht wahrscheinlich ein Gewitter über Canberra.")
pl("In Sydney twenty degrees, rain and wind. Maybe a thunderstorm moves over the city, maybe a strong one.", "In Sydney zwanzig Grad, Regen und Wind. Vielleicht zieht ein Gewitter über die Stadt, vielleicht ein starkes.")
pl("In Melbourne twenty-three degrees and a few clouds. In Hobart twenty-two degrees and a lot of sun.", "In Melbourne dreiundzwanzig Grad und ein paar Wolken. In Hobart zweiundzwanzig Grad und viel Sonne.")
pl("In Perth thirty-two degrees and sun. In Darwin thirty-four degrees and a thunderstorm.", "In Perth zweiunddreißig Grad und Sonne. In Darwin vierunddreißig Grad und ein Gewitter.")
pl("And in the mountains? Christmas Eve brought snow: in Thredbo and in Perisher.", "Und in den Bergen? Heiligabend hat Schnee gebracht: in Thredbo und in Perisher.")
pl("Snow in December. Actually it belongs in July. A horse in Thredbo looked out of the stable this morning, then once more, and then it lay down in the hay again. Oh well.", "Schnee im Dezember. Eigentlich gehört der in den Juli. Ein Pferd in Thredbo hat heute Morgen aus dem Stall geschaut, dann noch einmal, und dann hat es sich wieder ins Heu gelegt. Na ja.")

# ---------------- Australia: hackers ----------------
en("Australia. The opposition: the government is asleep at the wheel.")
spl("Australia.", "Australien.")
pl("Yesterday we said: over Christmas many agencies are taking some online services offline. The reason: the hackers.", "Gestern haben wir gesagt: Über Weihnachten nehmen viele Behörden einige Online-Dienste vom Netz. Der Grund: die Hacker.")
pl("Yesterday the opposition attacked the government. Opposition leader Angus Taylor, Tim Wilson and Andrew Hastie write: the government is asleep at the wheel.", "Gestern hat die Opposition die Regierung angegriffen. Oppositionsführer Angus Taylor, Tim Wilson und Andrew Hastie schreiben: Die Regierung schläft am Steuer.")
pl("They speak of a tsunami of cyber attacks. And they ask: where is the prime minister? Where is the minister for cyber security? Where is the treasurer?", "Sie sprechen von einem Tsunami von Cyberangriffen. Und sie fragen: Wo ist der Premierminister? Wo ist der Minister für Cybersicherheit? Wo ist der Finanzminister?")
pl("The numbers show it: since the first of July, one thousand and eighty-nine reports. Last year, same period: six hundred and thirty-nine.", "Die Zahlen zeigen es: Seit dem ersten Juli tausendneunundachtzig Meldungen. Letztes Jahr in der gleichen Zeit: sechshundertneununddreißig.")
pl("Minister Tony Burke says: a second wave will come. The hackers will use the stolen data for new attacks.", "Minister Tony Burke sagt: Eine zweite Welle wird kommen. Die Hacker werden die gestohlenen Daten für neue Angriffe benutzen.")
pl("A horse asks only one question: where are the oats? And it already knows the answer.", "Ein Pferd stellt nur eine Frage: Wo ist der Hafer? Und die Antwort kennt es schon.")
pl("Also yesterday: the Christmas greetings. Taylor says: merry Christmas to all Australians, especially after a difficult year. Christmas means family and faith.", "Auch gestern: die Weihnachtsgrüße. Taylor sagt: Frohe Weihnachten allen Australiern, besonders nach einem schweren Jahr. Weihnachten, das heißt Familie und Glaube.")
pl("And he speaks of the cost of living and of lost jobs.", "Und er spricht von den Lebenshaltungskosten und von verlorenen Jobs.")

# ---------------- opinion ----------------
en("Opinion: Alexandra Marshall, The Spectator Australia.")
spl("Now: an opinion.", "Jetzt: eine Meinung.")
pl("This is the opinion of Alexandra Marshall in The Spectator Australia. The title: the ceiling has changed its position on Albanese.", "Das ist die Meinung von Alexandra Marshall in The Spectator Australia. Der Titel: Die Decke hat ihre Position zu Albanese geändert.")
pl("In Miami, at a press conference by Albanese, a piece of the ceiling fell down. Reporters held it up.", "In Miami, bei einer Pressekonferenz von Albanese, ist ein Stück von der Decke gefallen. Reporter haben es gehalten.")
pl("For Marshall that is a picture: the government is falling apart, and the press holds it up.", "Für Marshall ist das ein Bild: Die Regierung fällt auseinander, und die Presse stützt sie.")
pl("And she thinks: Labor has no good successor. In 2027 Albanese will go, or his party will send him away.", "Und sie meint: Labor hat keinen guten Nachfolger. Zweitausendsiebenundzwanzig wird Albanese gehen, oder seine Partei wird ihn wegschicken.")
pl("In a stable something falls from the ceiling sometimes too: hay. Nobody holds that. The horse eats it at once.", "In einem Stall fällt manchmal auch etwas von der Decke: Heu. Das hält niemand fest. Das Pferd frisst es sofort.")

# ---------------- sport ----------------
en("Sport: the Boxing Day Test begins tomorrow. And 92 yachts sail to Hobart.")
spl("Sport.", "Sport.")
pl("Yesterday we said: Mitchell Starc is out of the Boxing Day Test. Tomorrow the Test begins in Melbourne, at half past ten.", "Gestern haben wir gesagt: Mitchell Starc fällt für den Boxing-Day-Test aus. Morgen beginnt der Test in Melbourne, um halb elf.")
pl("It is the third of four Tests. New Zealand leads one to nil.", "Es ist der dritte von vier Tests. Neuseeland führt eins zu null.")
pl("Captain Pat Cummins is back, and Josh Hazlewood too. Cummins says: I should be good to go.", "Kapitän Pat Cummins ist wieder da, und Josh Hazlewood auch. Cummins sagt: Ich sollte bereit sein.")
pl("Will Australia manage to level it? Since 1993 Australia has not lost the Trans-Tasman Trophy.", "Schafft Australien den Ausgleich? Seit neunzehnhundertdreiundneunzig hat Australien die Trans-Tasman-Trophäe nicht mehr verloren.")
pl("Also tomorrow: the yacht race from Sydney to Hobart. Ninety-two yachts are at the start.", "Auch morgen: die Segelregatta von Sydney nach Hobart. Zweiundneunzig Jachten sind am Start.")
pl("We are looking forward to tomorrow: cricket and sailing.", "Wir freuen uns auf morgen: Kricket und Segeln.")
pl("Ninety-two yachts and not a single horse. Horses don't sail. They tried it once: on Noah's ark. It rained for forty days. Never again.", "Zweiundneunzig Jachten und kein einziges Pferd. Pferde segeln nicht. Sie haben es einmal versucht: auf der Arche Noah. Es hat vierzig Tage geregnet. Nie wieder.")

# ---------------- Iran ----------------
en("Iran: Trump says nothing is urgent. More attacks on ships.")
spl("The world. First, Iran.", "Die Welt. Zuerst der Iran.")
pl("Yesterday we said: Trump wants to decide in January.", "Gestern haben wir gesagt: Trump will im Januar entscheiden.")
pl("Today: Trump told Israeli television: I am thinking about it. But nothing is urgent, nothing will happen quickly.", "Heute: Trump hat dem israelischen Fernsehen gesagt: Ich denke darüber nach. Aber nichts ist dringend, nichts wird schnell passieren.")
pl("Nothing is urgent, says Trump. A horse sees that differently: an empty oat bucket is always urgent.", "Nichts ist dringend, sagt Trump. Ein Pferd sieht das anders: Ein leerer Hafereimer ist immer dringend.")
pl("And at sea? Iran's Revolutionary Guard says: on Wednesday four tankers ran onto mines. That is not confirmed.", "Und auf dem Meer? Die iranische Revolutionsgarde sagt: Am Mittwoch sind vier Tanker auf Minen gelaufen. Bestätigt ist das nicht.")
pl("But the shipping association BIMCO says: it was not mines, but drones and missiles.", "Der Schifffahrtsverband BIMCO sagt aber: Es waren keine Minen, sondern Drohnen und Raketen.")
pl("Near Sohar, in Oman, an attack hit a tanker. The British office UKMTO reports several injured or dead.", "Bei Sohar im Oman hat ein Angriff einen Tanker getroffen. Die britische Stelle UKMTO meldet mehrere Verletzte oder Tote.")
pl("And the oil? On Wednesday a barrel of Brent cost ninety dollars sixty-five at the close. That is almost three and a half per cent less.", "Und das Öl? Am Mittwoch hat ein Barrel Brent zum Schluss neunzig Dollar fünfundsechzig gekostet. Das sind fast dreieinhalb Prozent weniger.")

# ---------------- Ukraine ----------------
en("Ukraine: the Christmas ceasefire mostly holds. Zelensky: no Russia can steal our Christmas.")
spl("Now Ukraine.", "Jetzt die Ukraine.")
pl("Yesterday we said: the ceasefire begins at one minute past eight. Today: it has held for one day, for the most part.", "Gestern haben wir gesagt: Der Waffenstillstand beginnt um acht Uhr eins. Heute: Er hat einen Tag lang gehalten, zum größten Teil.")
pl("No missiles and no long-range drones. But both sides say: the other side broke the ceasefire.", "Keine Raketen und keine Drohnen mit großer Reichweite. Aber beide Seiten sagen: Die andere Seite hat den Waffenstillstand gebrochen.")
pl("Russia says: Ukraine broke the ceasefire three hundred and forty-six times. Ukraine says: Russia broke it more than a hundred times.", "Russland sagt: Die Ukraine hat den Waffenstillstand dreihundertsechsundvierzigmal gebrochen. Die Ukraine sagt: Russland hat ihn mehr als hundertmal gebrochen.")
pl("Putin says: on the whole the ceasefire holds.", "Putin sagt: Im Großen und Ganzen hält der Waffenstillstand.")
pl("Since the ceasefire it is quieter. A horse loves the quiet. Then at last it hears the most important thing: how the grass grows.", "Seit dem Waffenstillstand ist es ruhiger. Ein Pferd liebt die Ruhe. Dann hört es endlich das Wichtigste: wie das Gras wächst.")
pl("Ukraine now celebrates Christmas on the twenty-fifth of December. Zelensky says: no Putin can cast a shadow over it. No Russia can steal our Christmas.", "Die Ukraine feiert Weihnachten jetzt am fünfundzwanzigsten Dezember. Selenskyj sagt: Kein Putin kann einen Schatten darauf werfen. Kein Russland kann unser Weihnachten stehlen.")
pl("The ceasefire ends tomorrow morning at one minute past eight, our time in Canberra. Nobody knows whether the quiet will hold after that.", "Der Waffenstillstand endet morgen früh um acht Uhr eins, bei uns in Canberra. Niemand weiß, ob die Ruhe danach hält.")

# ---------------- today in history ----------------
en("Today in history: Christmas 1914, the Christmas truce on the Western Front.")
spl("Today in history.", "Heute in der Geschichte.")
pl("Christmas 1914. The First World War. The Western Front, in Belgium and France.", "Weihnachten neunzehnhundertvierzehn. Der Erste Weltkrieg. Die Westfront, in Belgien und Frankreich.")
pl("On Christmas Eve British soldiers heard songs: the Germans were singing. They saw lanterns and small Christmas trees on the German trenches.", "An Heiligabend haben britische Soldaten Lieder gehört: Die Deutschen haben gesungen. Sie haben Laternen und kleine Weihnachtsbäume an den deutschen Schützengräben gesehen.")
pl("On Christmas Day the men met in no man's land. For one day enemies were mates.", "Am ersten Weihnachtstag haben sich die Männer im Niemandsland getroffen. Für einen Tag waren Feinde Kumpel.")
pl("The soldiers brought presents: food, tobacco, buttons and caps. They swapped them. And both sides buried their dead.", "Die Soldaten haben Geschenke gebracht: Essen, Tabak, Knöpfe und Mützen. Sie haben sie getauscht. Und beide Seiten haben ihre Toten begraben.")
pl("About one hundred thousand men took part, writes the magazine Time.", "Etwa hunderttausend Männer haben mitgemacht, schreibt das Magazin Time.")
pl("And football? Whether there was a real match, nobody knows exactly. But there were little games with a ball. Letters mention a three-two win for the Germans.", "Und Fußball? Ob es ein richtiges Spiel gab, weiß niemand genau. Aber es gab kleine Spiele mit dem Ball. Briefe erzählen von einem Drei-zu-zwei-Sieg für die Deutschen.")
pl("At football a horse is good, by the way: four legs, no hands, so never a handball. Only the header is a problem: the horse eats the ball.", "Beim Fußball ist ein Pferd übrigens gut: vier Beine, keine Hände, also nie Handspiel. Nur beim Kopfball gibt es ein Problem: Das Pferd frisst den Ball.")
pl("In 1915 there was no Christmas truce. The soldiers were not allowed to do that any more.", "Neunzehnhundertfünfzehn gab es keinen Weihnachtsfrieden. Die Soldaten durften das nicht mehr.")

# ---------------- good news ----------------
en("Good news: a singing Amazon driver gets 5,170 dollars.")
spl("And now, a good piece of news.", "Und jetzt eine gute Nachricht.")
pl("In Canton, in the American state of Georgia, a family had an idea for the delivery drivers.", "In Canton, im amerikanischen Bundesstaat Georgia, hatte eine Familie eine Idee für die Paketfahrer.")
pl("At the door there were snacks and a sign. Whoever sings or performs something for the door camera may take snacks.", "An der Tür gab es Snacks und ein Schild. Wer für die Türkamera singt oder etwas vorführt, darf Snacks nehmen.")
pl("What can I get you? First a song, please.", "Was darf es sein? Zuerst ein Lied, bitte.")
pl("Amazon driver Amos Jackson sang: Have Yourself a Merry Little Christmas.", "Der Amazon-Fahrer Amos Jackson hat gesungen: Have Yourself a Merry Little Christmas.")
pl("Actually the family wanted to give him five hundred dollars. They put the video online.", "Eigentlich wollte die Familie ihm fünfhundert Dollar geben. Sie hat das Video ins Internet gestellt.")
pl("More than one hundred and ninety people donated online.", "Mehr als hundertneunzig Menschen haben online gespendet.")
pl("But who is the driver? Friends of the family found him: he drove to their house with a parcel, and their camera showed him.", "Aber wer ist der Fahrer? Freunde von der Familie haben ihn gefunden: Er ist mit einem Paket zu ihrem Haus gefahren, und ihre Kamera hat ihn gezeigt.")
pl("On the eighth of December the family gave him the money: five thousand one hundred and seventy dollars.", "Am achten Dezember hat die Familie ihm das Geld gegeben: fünftausendeinhundertsiebzig Dollar.")
pl("Amos Jackson says: I am overwhelmed. I am grateful. And we say: congratulations, Amos!", "Amos Jackson sagt: Ich bin überwältigt. Ich bin dankbar. Und wir sagen: Herzlichen Glückwunsch, Amos!")
pl("A horse also neighed for a camera once. No snacks. Only a complaint from the neighbour. Oh well.", "Auch ein Pferd hat einmal für eine Kamera gewiehert. Keine Snacks. Nur eine Beschwerde vom Nachbarn. Na ja.")

# ---------------- grammar of the day: werden + infinitive ----------------
spl("The grammar of the day.", "Die Grammatik des Tages.")
en("Pattern of the day: the future: werden, and the infinitive at the end.")
pl("Tomorrow a thunderstorm will move over Canberra.", "Morgen wird ein Gewitter über Canberra ziehen.")
pl("Many online services will only come back on the fourth of January.", "Viele Online-Dienste werden erst am vierten Januar zurückkommen.")
pl("Tomorrow at half past ten the Test will begin in Melbourne.", "Morgen um halb elf wird der Test in Melbourne beginnen.")
pl("Nothing will happen quickly, says Trump.", "Nichts wird schnell passieren, sagt Trump.")
pl("The ceasefire will end tomorrow morning.", "Der Waffenstillstand wird morgen früh enden.")
pl("Next comes the exam ear. See you in a moment!", "Danach kommt der Hörtest. Bis gleich!")

# ---------------- Hörtest (exam ear) ----------------
spl("The exam ear.", "Der Hörtest.")
en("Exam ear. German only, one time. An announcement from a bus company. Listen for the time.")
pl("Listen carefully. Afterwards comes a question. Let's go!", "Hören Sie gut zu. Nachher kommt eine Frage. Los geht's!")
p1("Liebe Fahrgäste, heute ist der erste Weihnachtstag.")
p1("Unsere Busse fahren heute wie an einem Sonntag, nur einmal in der Stunde.")
p1("Bitte beachten Sie: Der letzte Bus ins Zentrum fährt nicht um acht Uhr, sondern schon um Viertel nach sieben.")
p1("Und heute ist jede Fahrt kostenlos. Wir wünschen Ihnen frohe Weihnachten!")
pl("Question: when does the last bus to the centre leave?", "Frage: Wann fährt der letzte Bus ins Zentrum?")
pl("Answer: at a quarter past seven, not at eight. Were you right?", "Antwort: um Viertel nach sieben, nicht um acht. Hatten Sie recht?")

# ---------------- recap ----------------
spl("In short.", "Kurz gesagt.")
pl("Today we celebrate Christmas. In Canberra: twenty-one degrees, showers in the evening.", "Heute feiern wir Weihnachten. In Canberra: einundzwanzig Grad, am Abend Schauer.")
pl("The opposition says: the government is asleep at the wheel. Minister Burke says: the hackers will use the stolen data.", "Die Opposition sagt: Die Regierung schläft am Steuer. Minister Burke sagt: Die Hacker werden die gestohlenen Daten benutzen.")
pl("Trump says about Iran: nothing is urgent.", "Trump sagt zum Iran: Nichts ist dringend.")
pl("The ceasefire in Ukraine holds, for the most part. Zelensky: no Russia can steal our Christmas.", "Der Waffenstillstand in der Ukraine hält, zum größten Teil. Selenskyj: Kein Russland kann unser Weihnachten stehlen.")
pl("In 1914 enemies were mates for one day. And a driver who sings got five thousand one hundred and seventy dollars.", "Neunzehnhundertvierzehn waren Feinde für einen Tag Kumpel. Und ein Fahrer, der singt, hat fünftausendeinhundertsiebzig Dollar bekommen.")

# ---------------- words of the day ----------------
spl("The words of the day. Let's go!", "Die Wörter des Tages. Los geht's!")
pl("to celebrate", "feiern")
pl("Ukraine now celebrates Christmas on the twenty-fifth of December.", "Die Ukraine feiert Weihnachten jetzt am fünfundzwanzigsten Dezember.")
pl("to belong", "gehören")
pl("Snow actually belongs in July.", "Schnee gehört eigentlich in den Juli.")
pl("to look forward to", "sich freuen auf")
pl("We are looking forward to tomorrow.", "Wir freuen uns auf morgen.")
pl("may, to be allowed to", "dürfen")
pl("Whoever sings may take snacks.", "Wer singt, darf Snacks nehmen.")
pl("whether", "ob")
pl("Nobody knows whether the quiet will hold.", "Niemand weiß, ob die Ruhe hält.")
pl("the mate", "der Kumpel")
pl("For one day enemies were mates.", "Für einen Tag waren Feinde Kumpel.")
pl("has brought", "hat gebracht")
pl("Christmas Eve brought snow.", "Heiligabend hat Schnee gebracht.")
pl("has gone (in a vehicle)", "ist gefahren")
pl("The driver drove to the house with a parcel.", "Der Fahrer ist mit einem Paket zum Haus gefahren.")
pl("to manage, to get done", "schaffen")
pl("Will Australia manage to level it?", "Schafft Australien den Ausgleich?")
pl("to show", "zeigen")
pl("The numbers show it.", "Die Zahlen zeigen es.")
pl("What can I get you?", "Was darf es sein?")
pl("What can I get you? First a song, please.", "Was darf es sein? Zuerst ein Lied, bitte.")
pl("Oh well.", "Na ja.")
pl("Snow in December. Oh well.", "Schnee im Dezember. Na ja.")
pl("Congratulations!", "Herzlichen Glückwunsch!")
pl("Congratulations, Amos!", "Herzlichen Glückwunsch, Amos!")

# ---------------- close ----------------
pl("That was the news, straight from the horse's mouth. Goodbye, listeners. See you tomorrow.", "Das waren die Nachrichten, direkt vom Pferd. Auf Wiederhören, liebe Hörer. Bis morgen.")
p1pl("Now everything again, in German only.", "Jetzt alles noch einmal, nur auf Deutsch.")

JOB = "jobs/0125-news-2026-12-25.json"
job = {
 "type": "news", "lang": "de", "voice_de": "de_DE-thorsten-medium", "speed_de": 1.0,
 "date": "2026-12-25", "music": "v5",
 "title": "Ex Ōre Equī · Deutsch · Freitag (Fri 25 Dec 2026)",
 "summary": ("Canberra: 10–21°, partly cloudy, 90% showers (1–10 mm) most likely late afternoon/evening, southerly 25–40 km/h; Sat 26 Dec 11–24°, cloudy, 95% showers, a thunderstorm likely afternoon/early evening (BOM Palmerston ACT place page, issued 5:00 am Fri 25 Dec). "
             "Sydney 20 (rain, windy, possible severe storm; BOM Strathfield 4:15 am), Melbourne 23 (partly cloudy; East Melbourne 4:05 am), Perth 32 (sunny; Mount Hawthorn), Hobart 22 (mostly sunny; North Hobart), Darwin 34 (showers, storm; Berrimah) — all 25 Dec issues; Brisbane and Adelaide had no fresh issue, left out. Snow at Thredbo and Perisher on Christmas Eve (Weatherzone 24 Dec). "
             "Australia: joint statement 24 Dec by Angus Taylor, Tim Wilson and Andrew Hastie: the government 'asleep at the wheel' in a 'tsunami of cyber attacks'; 'Where is the Prime Minister? Where is the Minister for Cyber Security? Where is the Treasurer?' (internewscast 24 Dec); ASIC services suspended to 4 Jan; ASD 1,089 reports since 1 July vs 639; Burke: a second wave, 'a wave of the data being used for the next part of attacks' (ABC 23 Dec). Christmas messages (ABC 24 Dec): Albanese 'so much to be thankful for and so much to look forward to'; Taylor 'A merry Christmas to all Australians, especially after a difficult year', 'family and faith', cost of living and job losses. "
             "Opinion: Alexandra Marshall, 'The ceiling changed its position on Albanese' (The Spectator Australia, Flat White, 23 Dec): a ceiling panel fell during Albanese's press conference at Trump National Doral Miami and reporters held it up; the government is falling apart and the press props it up; you must go back to Howard, 30 years, for a positive achievement; no credible successor; Albanese gone in 2027 (steps down or pushed out). "
             "Sport: Boxing Day Test, 3rd of 4 Tests, MCG 26–30 Dec, first ball 10:30 am AEDT, NZ lead 1-0 (Perth drawn, NZ won Adelaide by 77 runs); Starc out (hamstring, 34 straight Tests end); Cummins (captain) and Hazlewood return, Cummins 'I should be good to go' (cricket.com.au; ICC 24 Dec; ABC 22 Dec); Australia have not lost the Trans-Tasman Trophy since 1993 (The Nightly). Sydney to Hobart: 81st race, starts Boxing Day 26 Dec, 92 yachts; BOM's Brandon Creagh: possible thunderstorms, seas 2.5–3.5 m (Sailweb 24 Dec; Boating NZ). "
             "Iran: Trump to Israel's Channel 12, Wed 23 Dec: 'I'm considering it. But there is nothing urgent, nothing that will happen quickly.' (Iran International live blog); IRGC claims four tankers hit mines on 23 Dec during 'unauthorized ship-to-ship transfers' (unverified); BIMCO: hit by drones and missiles, not mines; CENTCOM: 175 ships turned back since July, 8 disabled (Euronews 23 Dec); UKMTO: a tanker anchored 22 nm north of Sohar, Oman, hit with 'multiple casualties' (The National 24 Dec); Brent settled $90.65 Wed, −$3.25 (−3.46%) (EnergyNow), $90.61 Thu 10:53 GMT, no trading Friday, up 49% for the year (Reuters via Business Recorder). "
             "Ukraine: the 48 h truce from 23:01 Kyiv 23 Dec to 23:01 25 Dec (= 8:01 am Sat Canberra) mostly holds: no missiles or long-range drones after 23:00 (Kyiv Post); Russia's MoD claims '346 ceasefire violations' by Ukraine (DPA via Yahoo); Ukraine's General Staff 'more than 100' Russian violations by 15:07 (ua.news); Putin: observed 'on the whole' (Reuters via AOL); Trump: 'I expect both sides to fully honor their commitments.'; Ukraine wants one truce to ~7–8 Jan (Al Jazeera 24 Dec); Peskov: no discussions of a long-term ceasefire (Censor.net); DTEK: ~350,000 on Kyiv's Left Bank lost power, 300,000 reconnected by 20:05 (ua.news); Zelensky: 'No Putin can cast a shadow over this. No Russia can steal our Christmas.' (Interfax-Ukraine 24 Dec), 'One date, one star in the sky for us all' (Ukrinform 24 Dec); Ukraine marks Christmas on 25 Dec since its 2023 law. "
             "Today in history: the Christmas Truce, 24–25 Dec 1914: Germans singing, lanterns and small fir trees on the trenches; men met in No Man's Land, swapped gifts (food, tobacco, buttons, caps), buried their dead; best-known photo at Ploegsteert; lines in places only 30 yards apart (IWM); Pope Benedict XV's call for a truce ignored (History.com); about 100,000 took part (Time); kickabouts well documented, a full match disputed, letters mention a 3–2 German win (NAM, IWM); no truce in 1915, a veteran recalled a 'strict order… that no fraternisation was allowed' (History.com; IWM). "
             "Good news: Amazon driver Amos Jackson sang 'Have Yourself a Merry Little Christmas' for the Ring camera of Richard and Natasha Dunn and daughter Bailey (Canton, Georgia), who offered snacks to drivers who sang or performed; they planned $500; GoFundMe $4,600+ from 190+ donors; found by friends Joshua and Jenny Melton via their doorbell camera; $5,170 handed over on 8 Dec; Jackson: 'I'm overwhelmed. I'm grateful.'; the snacks were left beside a sign (Good News Network 21 Dec, citing CBS News Atlanta and FOX 5 Atlanta). "
             "Grammar of the day: the future with werden. Exam ear: a bus company announcement. Every line in English, then German; then all the German again."),
 "lines": L,
}

# target words: NO card first answered on the 4 am days 24–25 Dec (his last answer 24 Dec 20:47), so his most missed cards of the last 7 days.
TARGETS = {
 "Na ja.": r"\bna ja\b", "gehören": r"\b(gehören|gehört|gehörte)\b", "feiern": r"\b(feiern|feiert|gefeiert)\b",
 "ziehen": r"\b(ziehen|zieht|gezogen)\b", "schaffen": r"\b(schaffen|schafft|geschafft)\b", "sich freuen": r"\bfreu(en|t)\b",
 "dürfen": r"\b(dürfen|durften|durfte|darf)\b(?! es sein)", "Was darf es sein?": r"\bwas darf es sein\b", "eigentlich": r"\beigentlich\b",
 "ob": r"\bob\b", "stehlen": r"\b(stehlen|stiehlt|gestohlen\w*)\b", "zeigen": r"\b(zeigen|zeigt|gezeigt)\b",
 "der Kumpel": r"\bkumpel\b", "hat gebracht": r"\bgebracht\b", "ist gefahren": r"\bgefahren\b", "Herzlichen Glückwunsch!": r"\bherzlichen glückwunsch\b", }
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
