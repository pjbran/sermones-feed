# Ex Ōre Equī · Deutsch · Mittwoch 16 Dezember 2026. Free voices (Jenny + Thorsten). English → German on every line, then all the German again.
# Level: from 11 Dec = A2 (wenn, relative clauses, werden future). Grammar of the day (Wednesday): the past with sein.
# Sources (read 16 Dec 2026, early morning, Canberra): Bureau of Meteorology (Canberra MS25, The Rocks, Northcote, Bowen Hills, Perth Airport,
# Lenah Valley) + WillyWeather (West Beach Boat Ramp) + Seabreeze (Darwin) · Woolworths Group, ABC, Inside Retail, Wisevoter, Yahoo / AAP,
# The Nightly (Australia) · The Spectator Australia (opinion) · Times of Israel, Wisevoter, nation.com.pk, defconlevel, Gulf News, piqmarkets / Reuters,
# unbiasedheadlines (Iran, oil) · newscord, Khan, KFDM, JPost, Thursday Times, WLT Report (G20) · Kyiv Independent, Kyiv Post, Ukrinform, khanlist,
# KSAT (Ukraine) · NPS, History.com, Paul Revere House (history) · ABC, Good News Network (good news).
import json, re
L = []
def en(t): L.append(['en', t])
def p1(t): L.append(['p1', t])
def pl(e, t): L.append(['pl', e, t])
def spl(e, t): L.append(['spl', e, t])
def p1pl(e, t): L.append(['p1pl', e, t])

# ---------------- opening ----------------
spl("Hello, listeners. This is the news, straight from the horse's mouth.", "Hallo, liebe Hörer. Hier sind die Nachrichten, direkt vom Pferd.")
pl("Today is Wednesday, the sixteenth of December, 2026.", "Heute ist Mittwoch, der sechzehnte Dezember zweitausendsechsundzwanzig.")
pl("First the weather. Then Australia: Woolworths, the dollar, and an opinion.", "Zuerst das Wetter. Dann Australien: Woolworths, der Dollar und eine Meinung.")
pl("Then the world, today in history, and a dingo in the desert. Let's go!", "Dann die Welt, Heute in der Geschichte und ein Dingo in der Wüste. Los geht's!")

# ---------------- weather ----------------
en("Weather. Canberra: 15 to 35, partly cloudy, fire danger high, UV extreme. Thursday 14 to 38.")
spl("The weather.", "Das Wetter.")
pl("Today in Canberra: partly cloudy. In the morning fifteen degrees, in the afternoon thirty-five degrees.", "Heute in Canberra: teils bewölkt. Am Morgen fünfzehn Grad, am Nachmittag fünfunddreißig Grad.")
pl("Rain: only five per cent. The fire danger is high, and the UV radiation is extreme.", "Regen: nur fünf Prozent. Die Feuergefahr ist hoch, und die UV-Strahlung ist extrem.")
pl("Tomorrow, Thursday: fourteen to thirty-eight degrees. Thirty-eight! That is crazy.", "Morgen, am Donnerstag: vierzehn bis achtunddreißig Grad. Achtunddreißig! Das ist verrückt.")
pl("In Sydney twenty-five degrees and clouds. In Melbourne twenty-nine degrees and sun.", "In Sydney fünfundzwanzig Grad und Wolken. In Melbourne neunundzwanzig Grad und Sonne.")
pl("In Brisbane thirty-three degrees and showers, perhaps a thunderstorm. In Perth thirty-five degrees and sun.", "In Brisbane dreiunddreißig Grad und Schauer, vielleicht ein Gewitter. In Perth fünfunddreißig Grad und Sonne.")
pl("In Hobart twenty-seven degrees and a few clouds. In Darwin thirty-five degrees, probably a thunderstorm.", "In Hobart siebenundzwanzig Grad und ein paar Wolken. In Darwin fünfunddreißig Grad, wahrscheinlich ein Gewitter.")
pl("And in Adelaide: thirty-nine degrees and a lot of sun. Canberra, tomorrow it's your turn: thirty-eight.", "Und in Adelaide: neununddreißig Grad und viel Sonne. Canberra, morgen bist du dran: achtunddreißig.")
pl("The stable is ready: a lot of water, a lot of shade. And today there is only one rule: whoever moves, loses.", "Der Stall ist bereit: viel Wasser, viel Schatten. Und heute gibt es nur eine Regel: Wer sich bewegt, verliert.")

# ---------------- Australia ----------------
en("Australia. Woolworths online: still offline. The Australian dollar at its lowest in more than a year. The Bondi report on Friday.")
spl("Australia.", "Australien.")
pl("Yesterday we said: the Woolworths online shop is still offline. Today: it is still offline. Since the eighth of December.", "Gestern haben wir gesagt: Der Online-Shop von Woolworths ist weiter offline. Heute: Er ist immer noch offline. Seit dem achten Dezember.")
pl("Of course the customers ask: when does it come back? Woolworths says: we cannot yet give a timeline.", "Natürlich fragen die Kunden: Wann kommt er zurück? Woolworths sagt: Wir können noch keinen Zeitplan nennen.")
pl("The loss: about one hundred and eighty million dollars of sales, says Woolworths.", "Der Verlust: rund hundertachtzig Millionen Dollar Umsatz, sagt Woolworths.")
pl("On Monday the share fell by almost five per cent. On Tuesday it stood at thirty-seven dollars and fifty-eight cents.", "Am Montag ist die Aktie um fast fünf Prozent gefallen. Am Dienstag lag sie bei siebenunddreißig Dollar und achtundfünfzig Cent.")
pl("Anything else? In the stable the answer is always the same: yes. One more apple.", "Sonst noch etwas? Im Stall ist die Antwort immer gleich: Ja. Noch einen Apfel.")
pl("And the Australian dollar? On Tuesday it stood at about sixty-four point four US cents. It has not been this low for more than a year.", "Und der australische Dollar? Am Dienstag lag er bei rund vierundsechzig Komma vier US-Cent. So tief war er seit mehr als einem Jahr nicht mehr.")
pl("And the people? Consumer sentiment has risen by six point seven per cent. But the worries are big.", "Und die Menschen? Die Verbraucherstimmung ist um sechs Komma sieben Prozent gestiegen. Aber die Sorgen sind groß.")
pl("And Bondi: the final report of the commission of inquiry comes on Friday. Acting prime minister Richard Marles says: if the commission recommends a law against hate speech, the government will pursue it with vigour.", "Und Bondi: Der Abschlussbericht von der Untersuchungskommission kommt am Freitag. Der Premierminister in Vertretung, Richard Marles, sagt: Wenn die Kommission ein Gesetz gegen Hassrede empfiehlt, wird die Regierung es mit Nachdruck verfolgen.")
pl("Once more: the Woolworths online shop has been offline since the eighth of December. And the dollar is as weak as it has not been for more than a year.", "Noch einmal: Der Online-Shop von Woolworths ist seit dem achten Dezember offline. Und der Dollar ist so schwach wie seit mehr als einem Jahr nicht mehr.")

# ---------------- opinion ----------------
en("Opinion: Alan Moran, The Spectator Australia: 'It isn't the 1980s!'")
spl("Now: an opinion.", "Jetzt: eine Meinung.")
pl("This is the opinion of Alan Moran in The Spectator Australia. The title: It isn't the nineteen-eighties!", "Das ist die Meinung von Alan Moran im Spectator Australia. Der Titel: Es sind nicht die Achtzigerjahre!")
pl("That sentence is Albanese's, from last Friday, on the mid-year budget.", "Der Satz ist von Albanese, vom letzten Freitag, zum Halbjahresbudget.")
pl("Moran writes: since 2022 economic output per head has fallen by three point two per cent. That is the worst result in the OECD.", "Moran schreibt: Seit zweitausendzweiundzwanzig ist die Wirtschaftsleistung pro Kopf um drei Komma zwei Prozent gefallen. Das ist das schlechteste Ergebnis in der OECD.")
pl("His worry: about ten years of deindustrialisation are coming.", "Seine Sorge: Es kommen rund zehn Jahre Deindustrialisierung.")
pl("The eighties? Back then oats were still cheap, says the oldest horse in the stable. But it says that about the seventies too.", "Die Achtzigerjahre? Damals war Hafer noch billig, sagt das älteste Pferd im Stall. Aber das sagt es auch über die Siebzigerjahre.")

# ---------------- Iran ----------------
en("Iran: the Revolutionary Guard claims two more tankers on mines. Araghchi: a two-day plan. Trump on Eisenkot. Brent at a four-month low.")
spl("The world. First, Iran.", "Die Welt. Zuerst der Iran.")
pl("Yesterday we said: Iran's navy reports three tankers on mines. Today: the Revolutionary Guard reports two more.", "Gestern haben wir gesagt: Die Marine vom Iran meldet drei Tanker auf Minen. Heute: Die Revolutionsgarde meldet noch zwei.")
pl("The Revolutionary Guard says: the two tankers ran onto mines in the night, north of Khasab, in Oman. Both are burning.", "Die Revolutionsgarde sagt: Die zwei Tanker sind in der Nacht nördlich von Khasab, im Oman, auf Minen gelaufen. Beide brennen.")
pl("Is that true at all? Nobody can check it. Again: no names.", "Ist das überhaupt wahr? Niemand kann es prüfen. Wieder: keine Namen.")
pl("And the talks? Foreign minister Araghchi says: Iran has given the USA a written plan for two days.", "Und die Gespräche? Außenminister Araghchi sagt: Der Iran hat den USA einen schriftlichen Plan für zwei Tage gegeben.")
pl("He says: if the USA fulfils these obligations today, the Strait of Hormuz will be open tomorrow.", "Er sagt: Wenn die USA diese Pflichten heute erfüllen, ist die Straße von Hormus morgen offen.")
pl("And: everything depends on the USA. So, for Araghchi, it is America's turn.", "Und: Alles hängt von den USA ab. Also sind für Araghchi die USA dran.")
pl("Trump will probably meet Israel's new prime minister, Gadi Eisenkot, next week. Trump says: the new prime minister will not allow Iran a nuclear weapon.", "Trump trifft wahrscheinlich nächste Woche den neuen Premierminister von Israel, Gadi Eisenkot. Trump sagt: Der neue Premierminister wird dem Iran keine Atomwaffe erlauben.")
pl("And the oil price? On Tuesday at midday, New York time, a barrel of Brent stood at eighty-two dollars and eighty-six cents. That was the lowest in four months.", "Und der Ölpreis? Am Dienstagmittag, in New York, lag ein Barrel Brent bei zweiundachtzig Dollar und sechsundachtzig Cent. Das war der tiefste Preis seit vier Monaten.")
pl("Just a moment! Tankers on mines, and the oil price falls? Crazy. But markets are like horses: they panic at a plastic bag and stay calm in a thunderstorm.", "Moment mal! Tanker auf Minen, und der Ölpreis fällt? Verrückt. Aber Märkte sind wie Pferde: Sie haben Panik vor einer Plastiktüte und bleiben ruhig bei einem Gewitter.")
pl("Once more: the Revolutionary Guard reports two tankers on mines. Araghchi has a plan for two days.", "Noch einmal: Die Revolutionsgarde meldet zwei Tanker auf Minen. Araghchi hat einen Plan für zwei Tage.")

# ---------------- G20 ----------------
en("The G20 in Miami is over. A joint declaration? Still open at the last report. Trump on the trade truce with China: 'We'll extend it.'")
spl("Now the summit in Miami.", "Jetzt der Gipfel in Miami.")
pl("Yesterday we said: Trump promises two very successful days. Today: the summit is over.", "Gestern haben wir gesagt: Trump verspricht zwei sehr erfolgreiche Tage. Heute: Der Gipfel ist vorbei.")
pl("How did it go? On Tuesday at midday the leaders still had no joint declaration.", "Wie lief es? Am Dienstagmittag hatten die Staatschefs noch keine gemeinsame Erklärung.")
pl("It was about world trade. Brazil and China were against an American text.", "Es ging um den Welthandel. Brasilien und China waren gegen einen Text von den USA.")
pl("If there is no declaration at all, it is the first G20 summit without one since 2008.", "Wenn es überhaupt keine Erklärung gibt, ist es der erste G-Zwanzig-Gipfel ohne Erklärung seit zweitausendacht.")
pl("Trump says about the truce in the trade dispute with China: we will extend it. And he says: China has already promised to buy more soybeans.", "Trump sagt über den Waffenstillstand im Handelsstreit mit China: Wir werden ihn verlängern. Und er sagt: China hat schon versprochen, mehr Sojabohnen zu kaufen.")
pl("A new route between Armenia and Azerbaijan is called the Trump Route for International Peace and Prosperity. Why this name?", "Eine neue Route zwischen Armenien und Aserbaidschan heißt Trump-Route für internationalen Frieden und Wohlstand. Warum dieser Name?")
pl("Trump says: I don't know. I only know that they named it after me.", "Trump sagt: Ich weiß es nicht. Ich weiß nur, sie haben sie nach mir benannt.")
pl("Of course. In the stable every horse has a sign with its name. But none chose the name itself. So they say.", "Natürlich. Im Stall hat jedes Pferd ein Schild mit seinem Namen. Aber keins hat den Namen selbst gewählt. Sagen sie jedenfalls.")
pl("Once more: the summit in Miami is over. A joint declaration? That was still open.", "Noch einmal: Der Gipfel in Miami ist vorbei. Eine gemeinsame Erklärung? Das war noch offen.")

# ---------------- Ukraine ----------------
en("Ukraine: the biggest prisoner exchange of the war has begun: 500 for 500. Part two today.")
spl("Now Ukraine.", "Jetzt die Ukraine.")
pl("Yesterday we said: the prisoner exchange is to be today and tomorrow. Today: the first part is over.", "Gestern haben wir gesagt: Der Gefangenenaustausch soll heute und morgen sein. Heute: Der erste Teil ist vorbei.")
pl("On Tuesday five hundred Ukrainians came home. For five hundred Russians it went back to Russia.", "Am Dienstag sind fünfhundert Ukrainer nach Hause gekommen. Für fünfhundert Russen ging es zurück nach Russland.")
pl("The exchange took place at the border, in the Gomel region, in Belarus. It is the biggest exchange of this war.", "Der Austausch lief an der Grenze, im Gebiet Gomel, in Belarus. Es ist der größte Austausch in diesem Krieg.")
pl("Zelensky says: it is very important that our people are finally home. The next stages should come very soon.", "Selenskyj sagt: Es ist sehr wichtig, dass unsere Leute endlich zu Hause sind. Die nächsten Etappen sollen sehr bald kommen.")
pl("Coming home: every horse understands that. It finds the way to the stable even in the dark.", "Nach Hause kommen: Das versteht jedes Pferd. Es findet den Weg zum Stall auch im Dunkeln.")
pl("Today the second part is to come. In total it is to be one thousand seven hundred and two from each side.", "Heute soll der zweite Teil kommen. Insgesamt sollen es eintausendsiebenhundertzwei von jeder Seite sein.")
pl("But the war is not over. In the night to Tuesday Russia sent one hundred and thirty-one drones. The air defence stopped one hundred and thirteen.", "Aber der Krieg ist nicht vorbei. In der Nacht auf Dienstag hat Russland hunderteinunddreißig Drohnen geschickt. Die Luftabwehr hat hundertdreizehn gestoppt.")
pl("Once more: five hundred Ukrainians have come home. Today the second part is to come.", "Noch einmal: Fünfhundert Ukrainer sind nach Hause gekommen. Heute soll der zweite Teil kommen.")

# ---------------- today in history ----------------
en("Today in history: 16 December 1773: the Boston Tea Party.")
spl("Today in history.", "Heute in der Geschichte.")
pl("The sixteenth of December 1773. Boston, in America. Boston still belongs to Britain.", "Der sechzehnte Dezember siebzehnhundertdreiundsiebzig. Boston, in Amerika. Boston gehört noch zu Großbritannien.")
pl("The people are angry about a tax on tea. At ten in the morning almost five thousand people come to the Old South Meeting House.", "Die Menschen sind wütend über eine Steuer auf Tee. Um zehn Uhr am Morgen kommen fast fünftausend Menschen ins Old South Meeting House.")
pl("At ten past six in the evening about a hundred and fifty men go onto three ships. The ships were called Dartmouth, Eleanor and Beaver.", "Um zehn nach sechs am Abend gehen rund hundertfünfzig Männer auf drei Schiffe. Die Schiffe hießen Dartmouth, Eleanor und Beaver.")
pl("In about three hours, by nine o'clock, they throw all three hundred and forty-two chests of tea into the water.", "In rund drei Stunden, bis neun Uhr, werfen sie alle dreihundertzweiundvierzig Kisten Tee ins Wasser.")
pl("Just a moment! Three hundred and forty-two chests of tea in the water, and nobody asked for milk?", "Moment mal! Dreihundertzweiundvierzig Kisten Tee im Wasser, und niemand hat nach Milch gefragt?")
pl("The next day Paul Revere rode to New York with the news. There and back: ten days.", "Am nächsten Tag ist Paul Revere mit der Nachricht nach New York geritten. Hin und zurück: zehn Tage.")
pl("Ten days of riding. Everybody knows the name Paul Revere. And the horses? Nobody talks about them. Typical.", "Zehn Tage reiten. Alle kennen den Namen Paul Revere. Und die Pferde? Von denen spricht niemand. Typisch.")
pl("Once more: in 1773 men in Boston threw tea into the water. The ships were called Dartmouth, Eleanor and Beaver.", "Noch einmal: Siebzehnhundertdreiundsiebzig haben Männer in Boston Tee ins Wasser geworfen. Die Schiffe hießen Dartmouth, Eleanor und Beaver.")

# ---------------- good news ----------------
en("Good news: in the Simpson Desert a mother dingo approaches a car. Her pup is buried in the sand.")
spl("And now, a good piece of news. From the desert.", "Und jetzt eine gute Nachricht. Aus der Wüste.")
pl("Chris Wallace, from the Lake Mac Zoo, drove through the Simpson Desert.", "Chris Wallace vom Lake Mac Zoo ist durch die Simpsonwüste gefahren.")
pl("Then a dingo mother came to his car. She howled and did not hide.", "Dann ist eine Dingo-Mutter zu seinem Auto gekommen. Sie hat geheult und sich nicht versteckt.")
pl("Wallace found her pup. It lay under the sand, in its broken den. You could see only the nose, the ears and the eyes.", "Wallace hat ihr Junges gefunden. Es lag unter dem Sand, in seiner kaputten Höhle. Man sah nur die Nase, die Ohren und die Augen.")
pl("Then he carried it into the shade of a tree. And the pup ran to its mother.", "Dann hat er es in den Schatten von einem Baum getragen. Und das Junge lief zu seiner Mutter.")
pl("A dingo expert, Doctor Daniel Hunter, says: that pup was very lucky. It was in the right place at the right time.", "Ein Dingo-Experte, Doktor Daniel Hunter, sagt: Das Junge hatte viel Glück. Es war am richtigen Ort zur richtigen Zeit.")
pl("A mother who asks for help. A mare does that too: she neighs until somebody comes. Usually with an apple.", "Eine Mutter, die um Hilfe bittet. Eine Stute macht das auch: Sie wiehert, bis jemand kommt. Meistens mit einem Apfel.")
pl("Good luck! We wish the little dingo that. And next time: a better den.", "Viel Glück! Das wünschen wir dem kleinen Dingo. Und nächstes Mal: eine bessere Höhle.")

# ---------------- grammar of the day: the past with sein ----------------
spl("The grammar of the day.", "Die Grammatik des Tages.")
en("Pattern of the day: verbs of moving and changing make the past with sein: er ist gekommen, sie ist gefallen.")
pl("Five hundred Ukrainians have come home.", "Fünfhundert Ukrainer sind nach Hause gekommen.")
pl("The share fell by almost five per cent.", "Die Aktie ist um fast fünf Prozent gefallen.")
pl("Chris Wallace drove through the Simpson Desert.", "Chris Wallace ist durch die Simpsonwüste gefahren.")
pl("Paul Revere rode to New York.", "Paul Revere ist nach New York geritten.")
pl("The mare stayed in the shade all day.", "Die Stute ist den ganzen Tag im Schatten geblieben.")

# ---------------- Hörtest (exam ear) ----------------
spl("The exam ear.", "Der Hörtest.")
en("Exam ear. German only, one time. A phone message from a supermarket. Listen for the time.")
pl("Listen carefully. Afterwards comes a question. Let's go!", "Hören Sie gut zu. Nachher kommt eine Frage. Los geht's!")
p1("Guten Tag, hier ist der Frischmarkt in der Hauptstraße. Eine Nachricht für Frau Becker.")
p1("Seit Montag haben wir leider Probleme mit unserem Computer. Das tut uns leid.")
p1("Ihre Bestellung liegt nicht heute, sondern erst morgen ab halb elf für Sie bereit.")
p1("Sie kostet dreiundvierzig Euro und zwanzig Cent. Brauchen Sie sonst noch etwas? Dann rufen Sie uns bitte an. Auf Wiederhören!")
pl("Question: from when is the order ready?", "Frage: Ab wann liegt die Bestellung bereit?")
pl("Answer: tomorrow, from half past ten. Not today. And it costs forty-three euros and twenty cents. Were you right?", "Antwort: morgen ab halb elf. Nicht heute. Und sie kostet dreiundvierzig Euro und zwanzig Cent. Hatten Sie recht?")

# ---------------- recap ----------------
spl("In short.", "Kurz gesagt.")
pl("The Woolworths online shop has been offline since the eighth of December.", "Der Online-Shop von Woolworths ist seit dem achten Dezember offline.")
pl("The Revolutionary Guard reports two tankers on mines. Is that true? Nobody knows.", "Die Revolutionsgarde meldet zwei Tanker auf Minen. Ist das wahr? Das weiß niemand.")
pl("Five hundred Ukrainians have come home.", "Fünfhundert Ukrainer sind nach Hause gekommen.")
pl("The little dingo was very lucky. It ran to its mother.", "Der kleine Dingo hatte viel Glück. Er lief zu seiner Mutter.")

# ---------------- words of the day ----------------
spl("The words of the day. Let's go!", "Die Wörter des Tages. Los geht's!")
pl("the worry", "die Sorge")
pl("over, ended", "vorbei")
pl("since", "seit")
pl("true", "wahr")
pl("crazy", "verrückt")
pl("ready", "bereit")
pl("of course", "natürlich")
pl("at all", "überhaupt")
pl("Good luck!", "Viel Glück!")
pl("Just a moment!", "Moment mal!")
pl("It's your turn!", "Du bist dran!")
pl("Anything else?", "Sonst noch etwas?")
pl("lay, stood (past of liegen)", "lag")
pl("ran (past of laufen)", "lief")
pl("went (past of gehen)", "ging")
pl("was called (past of heißen)", "hieß")

# ---------------- close ----------------
pl("That was the news, straight from the horse's mouth. Goodbye, listeners. See you tomorrow.", "Das waren die Nachrichten, direkt vom Pferd. Auf Wiederhören, liebe Hörer. Bis morgen.")
p1pl("Now everything again, in German only.", "Jetzt alles noch einmal, nur auf Deutsch.")

JOB = "jobs/0116-news-2026-12-16.json"
job = {
 "type": "news", "lang": "de", "voice_de": "de_DE-thorsten-medium", "speed_de": 1.0,
 "date": "2026-12-16", "music": "v5",
 "title": "Ex Ōre Equī · Deutsch · Mittwoch (Wed 16 Dec 2026)",
 "summary": ("Canberra: 15–35°, partly cloudy, rain 5%, light wind becoming N–NW 15–20 km/h early afternoon, easterly in the evening, fire danger High, UV 13 Extreme (BOM MS25, issued 5:00 am). Thursday 14–38°, partly cloudy, slight chance of a shower afternoon/evening (20%). "
             "Sydney 25 (cloudy, slight chance of a light shower), Melbourne 29 (sunny), Brisbane 33 (showers, chance of a thunderstorm), Perth 35 (sunny), Adelaide 39 (mostly sunny), Hobart 27 (partly cloudy) (BOM place pages; WillyWeather West Beach Boat Ramp); Darwin 35, showers, thunderstorm likely (Seabreeze, not BOM). "
             "Australia: Woolworths websites and apps 'remain offline', home delivery and Direct to Boot not available (Woolworths Group updates); Mon 14 Dec: 'not yet able to provide a timeline', ~$180m sales hit; shares −4.72% to $37.32 Mon, +0.70% to $37.58 Tue; gaps worst in SE Queensland, Adelaide, Sydney, Melbourne; spokesperson 'We have plenty of supply available', 'a difficult few days' (ABC). "
             "AUD ~64.40 US cents Tue, lowest in more than a year (RBA on hold, markets eye a cut by mid-2027, Fed still tightening); Westpac-MI consumer sentiment +6.7% to 83.5, Hassan: 'in the bottom 10% of readings since the survey began in the 1970s' (ABC 15 Dec). "
             "Bondi royal commission (Virginia Bell) final report Fri 18 Dec; acting PM Marles: a hate-speech law recommendation would be pursued 'with vigour' (Wisevoter). "
             "Opinion: Alan Moran, 'It isn't the 1980s!' (The Spectator Australia, Flat White, 16 Dec): Albanese's MYEFO line; GDP per capita −3.2% since 2022, worst in the OECD, OECD average +7.7%; MYEFO left energy subsidies in place; warns of about a decade of deindustrialisation. "
             "Iran: IRGC Navy claims two tankers hit mines overnight north of Khasab, Oman, fires on both (unverified, no names; nation.com.pk); UKMTO counts four attacks Mon 14 Dec incl. Qatar's LNG tanker Al Kharsaah hit by an 'unidentified object', no injuries (defconlevel, Gulf News); "
             "CENTCOM's Capt. Tim Hawkins on the claimed drone attack on Ali Al Salem air base, Kuwait: drones 'successfully intercepted', 'The IRGC's claims are false'; Araghchi Tue: a written 'two-day plan', 'If the US fulfills these obligations today, the Strait of Hormuz will be open tomorrow', 'everything depends on the United States' (Wisevoter); "
             "Trump Tue at the G20: likely to meet Eisenkot next week, 'I believe that Gadi is a great warrior', 'The new prime minister will not allow Iran to have a nuclear weapon' (Times of Israel); Brent $82.86 (−2.3%) Tue 11:57 am ET, a four-month low, demand worries outweigh shipping threats (Reuters via piqmarkets / Investing). "
             "G20 Doral: at 17:41 UTC Tue leaders had not approved the draft declaration; Brazil and China objected to US WTO most-favoured-nation wording; first G20 without a declaration since 2008 if it fails (newscord, Khan); Trump on the China trade truce (expires 10 Jan): 'We'll extend it', China 'already promised' more soybeans (Thursday Times); "
             "'He loves China. I love the United States.' (WLT Report); Trump Route for International Peace and Prosperity signing (Armenia–Azerbaijan): 'I don't know. I only know that they named it after me.' (KFDM, JPost); Albanese pushed AI safeguards; Trump: 'We want to see if guardrails will be necessary.' (Yahoo / AAP). "
             "Ukraine: POW swap stage 1 Tue 15 Dec, 500 for 500 at the Nova Huta crossing, Gomel region, Belarus, the largest exchange of the war; some returnees with wounds or amputations; Zelensky: 'It is very important that today our people are finally home. The next stages should continue very soon.'; Trump: 'a wonderful gift for these families'; stage 2 due Wed, 1,702 each in total (Kyiv Independent, Kyiv Post, Nationpress); "
             "night to Tue: 131 drones, 113 shot down or jammed; 11 injured, 9 in Zaporizhzhia; outages in 8 regions (Ukrinform, khanlist); Zelensky meets Macron in Paris Wed (KSAT). "
             "Today in history: Boston Tea Party, 16 Dec 1773: ~5,000 at Old South Meeting House at 10 am (about a third of Boston); at 6:10 pm ~150 men boarded the Dartmouth, Eleanor and Beaver at Griffin's Wharf; 342 chests destroyed in about 3 hours (by 9 pm) (NPS); 45 tons, nearly $1,000,000 today, men dressed as Native Americans (History.com); Paul Revere's ride to New York on 17 Dec, 'ten days, round trip' (Paul Revere House). "
             "Good news: in the Simpson Desert a mother dingo approached Chris Wallace's car (Lake Mac Zoo); her pup was buried in a collapsed den, only snout, ears and eyes showing; about 5 minutes and a couple of bottles of water to clean its face; carried to the shade, it ran to its mother; Wallace: 'It was pretty special'; Dr Daniel Hunter: 'That pup was very lucky. It was in the right place at the right time.' (ABC 6 Dec, Good News Network 15 Dec). "
             "Grammar of the day: the past with sein. Exam ear: a phone message from a supermarket. Every line in English, then German; then all the German again. "
             "Sources: Bureau of Meteorology; WillyWeather; Seabreeze; Woolworths Group; ABC; Inside Retail; Wisevoter; Yahoo / AAP; The Nightly; The Spectator Australia; Times of Israel; nation.com.pk; defconlevel; Gulf News; piqmarkets / Reuters; unbiasedheadlines; newscord; Khan; KFDM; JPost; Thursday Times; WLT Report; "
             "Kyiv Independent; Kyiv Post; Nationpress; Ukrinform; khanlist; KSAT; NPS; History.com; Paul Revere House; Good News Network."),
 "lines": L,
}

# target words: cards first answered on the 4 am day 15 Dec = 54 (scene 64 phrases + scenes 85–87 past forms + scene 101); his last answer 15 Dec 22:42.
# Picked 16 with a natural place; most other past forms (saß, tat, kannte, stand, wusste, mochte, durfte …), Liebe, Spiel, Abteilung, parken, nee, runter skipped.
TARGETS = {
 "die Sorge": r"\bsorgen?\b", "vorbei": r"\bvorbei\b", "wahr": r"\bwahre?\b", "verrückt": r"\bverrückt\w*\b",
 "seit": r"\bseit\b", "bereit": r"\bbereit\b", "natürlich": r"\bnatürlich\b", "überhaupt": r"\büberhaupt\b",
 "Viel Glück!": r"\bviel glück\b", "Moment mal!": r"\bmoment mal\b", "Du bist dran!": r"\bdran\b", "Sonst noch etwas?": r"\bsonst noch etwas\b",
 "lag": r"\blag\b", "lief": r"\blief\b", "hieß": r"\bhieß(en)?\b", "ging": r"\bging\b", }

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
