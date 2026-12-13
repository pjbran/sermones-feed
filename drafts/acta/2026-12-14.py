# Ex Ōre Equī · Deutsch · Montag 14 Dezember 2026. Free voices (Jenny + Thorsten). English → German on every line, then all the German again.
# Level: from 11 Dec = A2 (wenn, relative clauses, werden future). Grammar of the day (Monday): er / sie / es + -t (and sein, haben).
# Sources (read 14 Dec 2026, early morning, Canberra): Bureau of Meteorology place pages (Canberra Central, Birchgrove, Canterbury, East Brisbane,
# Como, Sandy Bay, Berrimah) + WillyWeather (West Beach, Adelaide) · Yahoo / AFP, ABC, Waverley Council, PM&C, NewsBeep, Poll Bludger (Newspoll),
# Head Topics (Resolve), The Nightly, Woolworths Group, Grafa (Australia) · The Spectator Australia (opinion) · Arab News, gCaptain, Gulf News,
# Turkiye Today, War History, Benzinga (Iran, oil) · Al Jazeera, Geo TV / Reuters, AP via News4Jax, Ukrinform, Kyiv Independent, LB.ua (G20, Ukraine) ·
# Wikipedia (Polheim), AMNH, History.com, Cool Antarctica (history) · Good News Network (good news).
import json, re
L = []
def en(t): L.append(['en', t])
def p1(t): L.append(['p1', t])
def pl(e, t): L.append(['pl', e, t])
def spl(e, t): L.append(['spl', e, t])
def p1pl(e, t): L.append(['p1pl', e, t])

# ---------------- opening ----------------
spl("Hello, listeners. This is the news, straight from the horse's mouth.", "Hallo, liebe Hörer. Hier sind die Nachrichten, direkt vom Pferd.")
pl("Today is Monday, the fourteenth of December, 2026.", "Heute ist Montag, der vierzehnte Dezember zweitausendsechsundzwanzig.")
pl("First the weather. Then Australia: one year after the attack in Bondi. And an opinion.", "Zuerst das Wetter. Dann Australien: ein Jahr nach dem Anschlag in Bondi. Und eine Meinung.")
pl("Then the world, today in history, and a fast boy. Let's go!", "Dann die Welt, Heute in der Geschichte und ein schneller Junge. Los geht's!")

# ---------------- weather ----------------
en("Weather. Canberra: 18 to 37, maybe a storm in the afternoon, fire danger high, UV extreme. Tuesday 17 to 36.")
spl("The weather.", "Das Wetter.")
pl("Today in Canberra the sun shines, with a few clouds. In the morning eighteen degrees, in the afternoon thirty-seven degrees.", "Heute scheint in Canberra die Sonne, mit ein paar Wolken. Am Morgen achtzehn Grad, am Nachmittag siebenunddreißig Grad.")
pl("But wait a moment: in the afternoon perhaps a thunderstorm comes.", "Aber warte mal: Am Nachmittag kommt vielleicht ein Gewitter.")
pl("Around midday the wind comes from the north-west: fifteen to twenty-five kilometres an hour.", "Gegen Mittag kommt der Wind aus dem Nordwesten: fünfzehn bis fünfundzwanzig Kilometer pro Stunde.")
pl("The weather service warns: the fire danger is high.", "Der Wetterdienst warnt: Die Feuergefahr ist hoch.")
pl("Today in the stable: only two sentences. First: I'd like water. Second: I'd like more water.", "Heute im Stall: nur zwei Sätze. Erstens: Ich hätte gern Wasser. Zweitens: Ich hätte gern mehr Wasser.")
pl("Tomorrow, Tuesday: seventeen to thirty-six degrees. Early in the morning perhaps fog.", "Morgen, am Dienstag: siebzehn bis sechsunddreißig Grad. Früh am Morgen vielleicht Nebel.")
pl("In Sydney thirty-four degrees, and in the afternoon probably thunderstorms. In Melbourne twenty-seven degrees and a few clouds.", "In Sydney vierunddreißig Grad, und am Nachmittag wahrscheinlich Gewitter. In Melbourne siebenundzwanzig Grad und ein paar Wolken.")
pl("In Brisbane thirty-three degrees and sun. In Perth twenty-seven degrees and sun. In Adelaide thirty degrees and sun.", "In Brisbane dreiunddreißig Grad und Sonne. In Perth siebenundzwanzig Grad und Sonne. In Adelaide dreißig Grad und Sonne.")
pl("In Hobart twenty-three degrees and a few clouds. In Darwin thirty-five degrees and showers.", "In Hobart dreiundzwanzig Grad und ein paar Wolken. In Darwin fünfunddreißig Grad und Schauer.")

# ---------------- Australia ----------------
en("Australia. One year after the Bondi attack: a national minute of silence at 6:42 pm. Albanese is in Miami. Newspoll.")
spl("Australia.", "Australien.")
pl("Yesterday we said: Julian Leeser calls the Bondi attacks Australia's September eleventh. Today is the anniversary.", "Gestern haben wir gesagt: Julian Leeser nennt die Anschläge von Bondi den elften September von Australien. Heute ist der Jahrestag.")
pl("Today is the fourteenth of December. A year ago there was the attack on the Chanukah festival in Bondi.", "Heute ist der vierzehnte Dezember. Vor einem Jahr war der Anschlag auf das Chanukka-Fest in Bondi.")
pl("Fifteen people died that evening. In November a survivor died too, Eva Geller, ninety. So there are sixteen victims.", "Fünfzehn Menschen sind an diesem Abend gestorben. Im November ist auch eine Überlebende gestorben, Eva Geller, neunzig. Es gibt also sechzehn Opfer.")
pl("Today the flags hang at half-mast. In Bondi the surf lifesavers lowered them at half past five in the morning.", "Heute hängen die Flaggen auf halbmast. In Bondi haben die Rettungsschwimmer sie um halb sechs am Morgen gesenkt.")
pl("This evening there is a memorial ceremony in Bondi. It begins at a quarter past six. About seven thousand people are expected.", "Heute Abend gibt es eine Gedenkfeier in Bondi. Sie beginnt um Viertel nach sechs. Man erwartet rund siebentausend Menschen.")
pl("At six forty-two in the evening the whole country is silent for one minute. At that time the attack began.", "Um achtzehn Uhr zweiundvierzig schweigt das ganze Land eine Minute. Um diese Zeit hat der Anschlag begonnen.")
pl("The police say: there is no specific threat. Thank goodness.", "Die Polizei sagt: Es gibt keine konkrete Gefahr. Zum Glück.")
pl("Prime Minister Albanese is not there. He is at the G20 summit. He is away for almost a week: to Miami, there and back.", "Premierminister Albanese ist nicht da. Er ist beim G-Zwanzig-Gipfel. Er ist fast eine Woche weg: nach Miami, hin und zurück.")
pl("On Sunday he declared: an attack on Jewish Australians is an attack on all Australians and our values.", "Am Sonntag hat er erklärt: Ein Angriff auf jüdische Australier ist ein Angriff auf alle Australier und unsere Werte.")
pl("On the sixth of December opposition leader Angus Taylor said in Bondi: we will free this country from antisemitism.", "Am sechsten Dezember hat Oppositionsführer Angus Taylor in Bondi gesagt: Wir werden dieses Land vom Antisemitismus befreien.")
pl("Once more: today Australia remembers Bondi. At six forty-two in the evening the country is silent.", "Noch einmal: Heute erinnert sich Australien an Bondi. Um achtzehn Uhr zweiundvierzig schweigt das Land.")
pl("And the new Newspoll: the Coalition twenty-six per cent, plus four. One Nation also twenty-six. Labor twenty-five.", "Und die neue Newspoll-Umfrage: die Koalition sechsundzwanzig Prozent, plus vier. One Nation auch sechsundzwanzig. Labor fünfundzwanzig.")
pl("Three horses, almost head to head. A photo finish. The photographer says: please do not move. Until the next election.", "Drei Pferde, fast Kopf an Kopf. Ein Fotofinish. Der Fotograf sagt: Bitte nicht bewegen. Bis zur nächsten Wahl.")
pl("And Woolworths? The online shop has been offline since the eighth of December. The shops are open.", "Und Woolworths? Der Online-Shop ist seit dem achten Dezember offline. Die Geschäfte sind offen.")
pl("A horse does not mind: it does not shop online.", "Einem Pferd ist das egal: Es kauft nicht online.")

# ---------------- opinion ----------------
en("Opinion: Stephen Fyson, The Spectator Australia: 'A phobia toward common sense'.")
spl("Now: an opinion.", "Jetzt: eine Meinung.")
pl("This is the opinion of Stephen Fyson in The Spectator Australia. His article is called: A phobia of common sense.", "Das ist die Meinung von Stephen Fyson im Spectator Australia. Sein Artikel heißt: Eine Phobie vor dem gesunden Menschenverstand.")
pl("Fyson writes: a phobia describes an irrational fear.", "Fyson schreibt: Eine Phobie beschreibt eine irrationale Angst.")
pl("The word Islamophobia actually means an irrational fear of Islam. But today, says Fyson, people use it for a reasonable worry: the worry about Islamist terror.", "Das Wort Islamophobie meint eigentlich eine irrationale Angst vor dem Islam. Aber heute, sagt Fyson, benutzt man es für eine vernünftige Sorge: die Sorge vor islamistischem Terror.")
pl("Earlier, at a memorial event in Bondi, Angus Taylor clearly named the role of Islamic extremism. For that he got applause.", "Schon vorher, bei einer Gedenkfeier in Bondi, hat Angus Taylor die Rolle von islamischem Extremismus klar benannt. Dafür hat er Applaus bekommen.")
pl("Fyson writes: but Anthony Albanese did not do that.", "Fyson schreibt: Aber Anthony Albanese hat das nicht gemacht.")
pl("And: for me the speech of the prime minister was difficult to endure.", "Und: Die Rede vom Premierminister war für mich schwer zu ertragen.")
pl("A horse with blinkers sees only straight ahead. Sometimes that is an advantage.", "Ein Pferd mit Scheuklappen sieht nur geradeaus. Manchmal ist das ein Vorteil.")

# ---------------- Iran ----------------
en("Iran: the Revolutionary Guard claims five tankers hit mines. Unverified. Brent closed Friday at $84.77.")
spl("The world. First, Iran.", "Die Welt. Zuerst der Iran.")
pl("Yesterday we said: Iran threatens a ban for two years. Today: the Revolutionary Guard reports five tankers.", "Gestern haben wir gesagt: Der Iran droht mit einem Verbot für zwei Jahre. Heute: Die Revolutionsgarde meldet fünf Tanker.")
pl("The Revolutionary Guard says: since Sunday, five tankers have hit mines in the Strait of Hormuz, and they are burning.", "Die Revolutionsgarde sagt: Seit Sonntag sind fünf Tanker in der Straße von Hormus auf Minen gelaufen, und sie brennen.")
pl("And it warns: ships must follow its instructions, otherwise there will be consequences.", "Und sie warnt: Die Schiffe müssen ihren Anweisungen folgen, sonst gibt es Konsequenzen.")
pl("Five tankers, no names, no flags. Wait a moment: these are very discreet tankers. In our stable everyone has a name. Even the cat.", "Fünf Tanker, keine Namen, keine Flaggen. Warte mal: Das sind sehr diskrete Tanker. Bei uns im Stall hat jeder einen Namen. Sogar die Katze.")
pl("The news agency Reuters has heard about it, but it cannot check it.", "Die Nachrichtenagentur Reuters hat davon gehört, aber sie kann es nicht prüfen.")
pl("Actually the American military said this week: the Strait of Hormuz is still free of sea mines.", "Eigentlich hat das amerikanische Militär in dieser Woche gesagt: Die Straße von Hormus ist weiter frei von Seeminen.")
pl("And the oil price? On Friday a barrel of Brent cost, at the close, eighty-four dollars and seventy-seven cents.", "Und der Ölpreis? Am Freitag hat ein Barrel Brent zum Schluss vierundachtzig Dollar und siebenundsiebzig Cent gekostet.")
pl("Once more: the Revolutionary Guard says: five tankers on mines. Nobody can check it.", "Noch einmal: Die Revolutionsgarde sagt: fünf Tanker auf Minen. Niemand kann es prüfen.")

# ---------------- G20 + Ukraine ----------------
en("The G20 in Miami: Xi in person, Putin on video, Ukraine not invited. The prisoner swap: Tuesday and Wednesday.")
spl("Now the summit in Miami, and Ukraine.", "Jetzt der Gipfel in Miami und die Ukraine.")
pl("Today and tomorrow the G20 summit is in Miami, in Trump's golf club Doral. Trump is the host.", "Heute und morgen ist der G-Zwanzig-Gipfel in Miami, im Golfklub Doral von Trump. Trump ist der Gastgeber.")
pl("The Chinese leader Xi Jinping came in person on Sunday. Putin comes only by video.", "Der chinesische Staatschef Xi Jinping ist am Sonntag selbst gekommen. Putin kommt nur per Video.")
pl("Ukraine is not invited.", "Die Ukraine ist nicht eingeladen.")
pl("On Tuesday Trump and Xi have dinner together.", "Am Dienstag essen Trump und Xi zusammen zu Abend.")
pl("Someone calls: dinner is ready! The waiter asks: what can I get you? And then the big question: who pays? And who says: keep the change?", "Jemand ruft: Essen ist fertig! Der Kellner fragt: Was darf es sein? Und dann die große Frage: Wer bezahlt? Und wer sagt: Stimmt so?")
pl("In the stable this question does not exist. There the owner always pays.", "Im Stall gibt es diese Frage nicht. Da bezahlt immer der Besitzer.")
pl("Yesterday we said: Zelensky says yes to a ceasefire at Christmas. Today: Trump puts pressure on Zelensky.", "Gestern haben wir gesagt: Selenskyj sagt Ja zu einem Waffenstillstand an Weihnachten. Heute: Trump macht Druck auf Selenskyj.")
pl("Trump says: you have to make the deal, you have to sign it, and you have to finish it.", "Trump sagt: Man muss den Deal machen, man muss ihn unterschreiben, und man muss ihn zu Ende bringen.")
pl("Zelensky says: if they do not invite Ukraine, then Ukraine is not at the centre of their agenda.", "Selenskyj sagt: Wenn sie die Ukraine nicht einladen, dann ist die Ukraine nicht im Zentrum von ihrer Agenda.")
pl("Some good news: the prisoner exchange is to be on Tuesday and Wednesday: one thousand seven hundred and two from each side. Both sides confirm it.", "Eine gute Nachricht: Der Gefangenenaustausch soll am Dienstag und Mittwoch sein: eintausendsiebenhundertzwei von jeder Seite. Beide Seiten bestätigen das.")
pl("But the war goes on. In the night to Sunday Russia sent one hundred and five drones against Ukraine. The air defence stopped eighty of them.", "Aber der Krieg geht weiter. In der Nacht auf Sonntag hat Russland hundertfünf Drohnen gegen die Ukraine geschickt. Die Luftabwehr hat achtzig davon gestoppt.")
pl("In one day two people died, and there are twenty-three injured, ten of them in Kherson.", "An einem Tag sind zwei Menschen gestorben, und es gibt dreiundzwanzig Verletzte, zehn davon in Cherson.")
pl("Once more: the prisoner exchange is to be on Tuesday and Wednesday.", "Noch einmal: Der Gefangenenaustausch soll am Dienstag und Mittwoch sein.")

# ---------------- today in history ----------------
en("Today in history: Roald Amundsen reaches the South Pole, 14 December 1911.")
spl("Today in history.", "Heute in der Geschichte.")
pl("The fourteenth of December 1911. At about three o'clock in the afternoon five men reach the South Pole.", "Der vierzehnte Dezember neunzehnhundertelf. Gegen drei Uhr nachmittags erreichen fünf Männer den Südpol.")
pl("The leader is the Norwegian Roald Amundsen.", "Der Chef ist der Norweger Roald Amundsen.")
pl("In October they set off with four sledges and fifty-two dogs. Amundsen prefers dogs.", "Im Oktober sind sie mit vier Schlitten und zweiundfünfzig Hunden losgefahren. Amundsen nimmt lieber Hunde.")
pl("Fifty-two dogs and five men. Who did most of the work, we wonder? We are only asking.", "Zweiundfünfzig Hunde und fünf Männer. Wer hat wohl die meiste Arbeit gemacht? Wir fragen nur.")
pl("At the pole they put up a tent and the Norwegian flag. They call the camp Polheim: home at the pole.", "Am Pol stellen sie ein Zelt und die norwegische Flagge auf. Sie nennen das Lager Polheim: Zuhause am Pol.")
pl("In the tent Amundsen leaves a letter for the Briton Robert Scott.", "Im Zelt lässt Amundsen einen Brief für den Briten Robert Scott zurück.")
pl("Scott comes on the seventeenth of January 1912, more than a month later.", "Scott kommt am siebzehnten Januar neunzehnhundertzwölf, mehr als einen Monat später.")
pl("For his expedition Scott had taken ten ponies, two motor sledges and twenty-two dogs.", "Scott hatte für seine Expedition zehn Ponys, zwei Motorschlitten und zweiundzwanzig Hunde mitgenommen.")
pl("Ten ponies in the eternal ice. Did anyone ask the ponies? No. Of course not.", "Zehn Ponys im ewigen Eis. Hat jemand die Ponys gefragt? Nein. Natürlich nicht.")
pl("Once more: on the fourteenth of December 1911 Roald Amundsen is the first at the South Pole.", "Noch einmal: Am vierzehnten Dezember neunzehnhundertelf ist Roald Amundsen als Erster am Südpol.")

# ---------------- good news ----------------
en("Good news: Balthazar Winter, 8 and blind, sets the first records for blind children his age.")
spl("And now, a good piece of news. From England.", "Und jetzt eine gute Nachricht. Aus England.")
pl("Balthazar Winter is eight years old and lives in England. He is blind: he sees only about two per cent.", "Balthazar Winter ist acht Jahre alt und wohnt in England. Er ist blind: Er sieht nur ungefähr zwei Prozent.")
pl("But Balthazar runs, for an athletics club in Kent.", "Aber Balthazar läuft, für einen Leichtathletikverein in Kent.")
pl("For blind children of his age there were no records. So he set the first records himself, from four hundred metres to two kilometres. He ran the two kilometres in ten minutes and seven seconds.", "Für blinde Kinder in seinem Alter hat es keine Rekorde gegeben. Also hat er selbst die ersten Rekorde aufgestellt, von vierhundert Metern bis zwei Kilometer. Die zwei Kilometer ist er in zehn Minuten und sieben Sekunden gelaufen.")
pl("At the start they ask: are you ready? Balthazar is always ready. A horse often says: five more minutes.", "Am Start fragt man: Bist du fertig? Balthazar ist immer bereit. Ein Pferd sagt oft: Noch fünf Minuten.")
pl("On the racetrack everyone shouts: be quick! Nobody has to say that to Balthazar.", "Auf der Rennbahn rufen alle: Mach schnell! Das muss man Balthazar nicht sagen.")
pl("Balthazar says: I want to win gold medals, and I want to get more blind children running.", "Balthazar sagt: Ich will Goldmedaillen gewinnen, und ich will mehr blinde Kinder zum Laufen motivieren.")

# ---------------- grammar of the day: er / sie / es + -t ----------------
spl("The grammar of the day.", "Die Grammatik des Tages.")
en("Pattern of the day: with he, she and it, the verb ends in -t: er sagt, sie meldet, es brennt. And two special ones: er ist, er hat.")
pl("Balthazar runs two kilometres.", "Balthazar läuft zwei Kilometer.")
pl("He sees only two per cent, but he runs against the clock.", "Er sieht nur zwei Prozent, aber er läuft gegen die Uhr.")
pl("The Revolutionary Guard reports: a tanker is burning.", "Die Revolutionsgarde meldet: Ein Tanker brennt.")
pl("Xi comes in person. Putin is only on a screen.", "Xi kommt selbst. Putin ist nur auf einem Bildschirm.")
pl("Amundsen has fifty-two dogs. Scott has ten ponies.", "Amundsen hat zweiundfünfzig Hunde. Scott hat zehn Ponys.")
pl("The country is silent at six forty-two in the evening.", "Das Land schweigt um achtzehn Uhr zweiundvierzig.")

# ---------------- Hörtest (exam ear) ----------------
spl("The exam ear.", "Der Hörtest.")
en("Exam ear. German only, one time. A phone message from a friend. Listen for the time.")
pl("Listen carefully. Afterwards comes a question. Let's go!", "Hören Sie gut zu. Nachher kommt eine Frage. Los geht's!")
p1("Hallo Tom, hier ist Anna. Ich bin schon am Bahnhof. Am Schalter hat der Mann gefragt: Was darf es sein?")
p1("Ich habe gesagt: Ich hätte gern zwei Fahrkarten nach Sydney, hin und zurück. Beide zusammen kosten hundertneunundsiebzig Dollar.")
p1("Der Zug fährt um zehn nach acht, nicht um halb neun. Also mach schnell, sonst fahren wir ohne dich!")
p1("Eigentlich ist mir das egal: Wenn du lieber den Bus nimmst, ist das auch okay. Bis gleich!")
pl("Question: when does the train leave?", "Frage: Wann fährt der Zug?")
pl("Answer: at ten past eight. Not at half past eight. And both tickets cost one hundred and seventy-nine dollars. Were you right?", "Antwort: um zehn nach acht. Nicht um halb neun. Und beide Fahrkarten kosten hundertneunundsiebzig Dollar. Hatten Sie recht?")

# ---------------- recap ----------------
spl("In short.", "Kurz gesagt.")
pl("Today Australia remembers Bondi. At six forty-two in the evening the country is silent for one minute.", "Heute erinnert sich Australien an Bondi. Um achtzehn Uhr zweiundvierzig schweigt das Land eine Minute.")
pl("The Revolutionary Guard says: five tankers on mines. Nobody can check it.", "Die Revolutionsgarde sagt: fünf Tanker auf Minen. Niemand kann es prüfen.")
pl("The prisoner exchange is to be on Tuesday and Wednesday.", "Der Gefangenenaustausch soll am Dienstag und Mittwoch sein.")
pl("In 1911 Amundsen reaches the South Pole, with dogs.", "Neunzehnhundertelf erreicht Amundsen den Südpol, mit Hunden.")

# ---------------- words of the day ----------------
spl("The words of the day. Let's go!", "Die Wörter des Tages. Los geht's!")
pl("What can I get you?", "Was darf es sein?")
pl("I'd like …", "Ich hätte gern …")
pl("there and back", "hin und zurück")
pl("Keep the change.", "Stimmt so.")
pl("Who pays? And who says: keep the change?", "Wer bezahlt? Und wer sagt: Stimmt so?")
pl("otherwise, or else", "sonst")
pl("rather (I would rather)", "lieber")
pl("Be quick!", "Mach schnell!")
pl("Are you ready?", "Bist du fertig?")
pl("At the start they ask: are you ready?", "Am Start fragt man: Bist du fertig?")
pl("Wait a moment!", "Warte mal!")
pl("Dinner is ready!", "Essen ist fertig!")
pl("Someone calls: dinner is ready!", "Jemand ruft: Essen ist fertig!")
pl("all the same (I do not mind)", "egal")
pl("Thank goodness!", "Zum Glück!")
pl("The police say: there is no specific threat. Thank goodness.", "Die Polizei sagt: Es gibt keine konkrete Gefahr. Zum Glück.")

# ---------------- close ----------------
pl("That was the news, straight from the horse's mouth. Goodbye, listeners. See you tomorrow.", "Das waren die Nachrichten, direkt vom Pferd. Auf Wiederhören, liebe Hörer. Bis morgen.")
p1pl("Now everything again, in German only.", "Jetzt alles noch einmal, nur auf Deutsch.")

JOB = "jobs/0114-news-2026-12-14.json"
job = {
 "type": "news", "lang": "de", "voice_de": "de_DE-thorsten-medium", "speed_de": 1.0,
 "date": "2026-12-14", "music": "v5",
 "title": "Ex Ōre Equī · Deutsch · Montag (Mon 14 Dec 2026)",
 "summary": ("Canberra: 18–37°, partly cloudy, slight chance of a shower, chance of an afternoon thunderstorm, rain 20%, W–NW 15–25 km/h around midday, easterly late evening, fire danger High, UV 13 Extreme (BOM, issued 5:14 am). Tuesday 17–36°, early fog, chance of an afternoon storm. "
             "Sydney 34 (afternoon storms likely), Melbourne 27 (partly cloudy), Brisbane 33 (mostly sunny), Perth 27 (sunny), Adelaide 30 (sunny, WillyWeather), Hobart 23 (partly cloudy), Darwin 35 (showers, storm likely). "
             "Australia: first anniversary of the Bondi Chanukah attack (14 Dec 2025): 15 killed on the day; survivor Eva Geller, 90, died in November = 16 victims; flags at half-mast all day; surf lifesavers' dawn service (flags lowered 5:30 am); 'A Moment for Bondi' at Bondi tonight from 6:15 pm, ~7,000 expected; national minute's silence 6:42 pm; police: 'no specific threat'. "
             "Albanese at the G20 in Miami; his Sunday statement: 'An attack on Jewish Australians is an attack on all Australians and our values', 'We know we have much more to do'; action after the antisemitism royal commission's final report (Fri 18 Dec). "
             "Leeser: 'The Bondi attacks were our 9/11'. Taylor (We Are One, 6 Dec): 'We will rid this nation of the evil of antisemitism.' Resolve: 46% say Labor has not done enough on antisemitism and Islamophobia. "
             "Newspoll (The Australian, 13 Dec): Coalition 26 (+4), One Nation 26, Labor 25, Greens 15; Albanese approval 33/64. Woolworths online offline since 8 Dec, stores open; Jefferies ~$28m a day lost revenue. "
             "Opinion: Stephen Fyson, 'A phobia toward common sense' (The Spectator Australia, 14 Dec): 'A phobia describes an irrational fear'; Islamophobia now used for reasonable worry about Islamist terror; 'Angus Taylor received appropriate applause because he strongly named the role of Islamic extremism… But Anthony Albanese did not'; 'I found the Prime Minister's speech difficult to endure'; the government's 'lovely distractions'. "
             "Iran: IRGC navy claims five tankers hit mines and caught fire since Sunday 13 Dec on 'unauthorized' routes, no names or flags; ships ignoring its instructions 'would face action'; Reuters could not verify; CENTCOM's Adm. Brad Cooper earlier: the strait 'remains clear of sea mines', blockade cost Iran >$35bn of oil revenue; "
             "Pezeshkian to parliament: the US and Israel gave up forcing surrender by military means, now exploit internal divisions; Brent closed Fri 11 Dec $84.77; markets reopen ~10 am Monday Sydney. "
             "G20 at Trump National Doral, Miami, 14–15 Dec: Xi arrived Sun, Putin by video (Trump: 'President Putin will be working, will be going through Zoom'), Lavrov in person, Ukraine not invited, South Africa excluded; Trump–Xi dinner Tue; trade truce expires 10 Jan, Trump: 'We'll extend it'; White House: 'We are not expecting any announcements'. "
             "Ukraine: Trump: 'You gotta get the deal done, you gotta get it signed and you gotta get it finished', 'Russia's a member of the G20, Zelenskiy's not'; Zelensky: 'if they don't invite Ukraine, then Ukraine is not in the centre of their agenda'; POW swap 1,702 each on 15–16 Dec (Ushakov; Zelensky confirmed, the biggest of the war); "
             "night to Sun 13 Dec 105 drones, 80 downed (air force); past day 2 killed, 23 injured, 10 in Kherson (Kyiv Independent). "
             "Today in history: 14 Dec 1911, Roald Amundsen and four men reach the South Pole about 3 pm; left in October with 4 sledges and 52 dogs; Polheim tent and flag, letters for Scott and King Haakon VII; Scott arrives 17 Jan 1912 with four men; Scott took 10 ponies, 2 motor sledges, 22 dogs (AMNH, Wikipedia, History.com). "
             "Good news: Balthazar Winter (8, Kent, registered blind, ~2% vision, Invicta East Kent AC) sets the first records for blind children his age over 400 m, 800 m, 1.5 km and 2 km (2 km in 10:07), sent to World Athletics; 2nd of 26 in a 400 m race in October; 'I want to compete so I can get gold medals and encourage more blind kids to run'; hopes for the 2032 Paralympics (Good News Network, 12 Dec). "
             "Grammar of the day: er / sie / es + -t. Exam ear: a phone message about train tickets. Every line in English, then German; then all the German again. "
             "Sources: Bureau of Meteorology; WillyWeather; Yahoo / AFP; ABC; Waverley Council; PM&C; NewsBeep; Poll Bludger; Head Topics; The Nightly; Woolworths Group; Grafa; The Spectator Australia; Arab News; gCaptain; Gulf News; Turkiye Today; War History; Benzinga; "
             "Al Jazeera; Geo TV / Reuters; AP via News4Jax; Ukrinform; Kyiv Independent; LB.ua; Wikipedia; AMNH; History.com; Cool Antarctica; Good News Network."),
 "lines": L,
}

# target words: cards first answered on the 4 am days 13–14 Dec = 16 (all scene 63; his last answer 14 Dec 05:29).
TARGETS = {
 "davon": r"\bdavon\b", "hin und zurück": r"\bhin und zurück\b", "Warte mal!": r"\bwarte mal\b", "Mach schnell!": r"\bmach schnell\b",
 "Was darf es sein?": r"\bwas darf es sein\b", "Stimmt so.": r"\bstimmt so\b", "gegen": r"\bgegen\b", "sonst": r"\bsonst\b",
 "Essen ist fertig!": r"\bessen ist fertig\b", "Bist du fertig?": r"\bbist du fertig\b", "beide": r"\bbeide\w*\b",
 "Ich hätte gern": r"\bich hätte gern\b", "lieber": r"\blieber\b", "egal": r"\begal\b", "eigentlich": r"\beigentlich\b", "Zum Glück!": r"\bzum glück\b", }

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
