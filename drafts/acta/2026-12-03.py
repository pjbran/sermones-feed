# Ex Ōre Equī · Deutsch · Donnerstag 3 Dezember 2026. Free voices (Jenny + Thorsten). English → German on every line, then all the German again.
# Level: week 1 = A1 (main clauses, present tense; past only war/hatte). Grammar of the day (Thursday): war / hatte.
# Sources (read 3 Dec 2026, early morning, Canberra): Bureau of Meteorology place pages (Lyneham, Carlton, Northcote, South Brisbane, Ascot,
# Ethelton, Lenah Valley, Darwin) · ABS, ABC, MacroBusiness, PS News, Liberal Party, The Nightly, SMH, Pound Sterling Live, CommBank, Ticker News,
# SBS (Australia) · Al Jazeera, CBS, Jewish Insider, ABC News (US), LNG Prime, Business Recorder/Reuters, PiQ, EnergyNow, IMF PortWatch (Iran) ·
# Ukrinform, Daily Sabah, Censor.net, Glavnoe, ABC News, Meduza, UNN (Ukraine) · El Plural, Qué!, antigua.news (Spain) · Good News Network /
# Washington Post (good news, Michigan).
import json, re
L = []
def en(t): L.append(['en', t])
def p1(t): L.append(['p1', t])
def pl(e, t): L.append(['pl', e, t])
def spl(e, t): L.append(['spl', e, t])
def p1pl(e, t): L.append(['p1pl', e, t])

# ---------------- opening ----------------
spl("Hello, listeners. This is the news, straight from the horse's mouth.", "Hallo, liebe Hörer. Hier sind die Nachrichten, direkt vom Pferd.")
pl("Today is Thursday, the third of December, 2026.", "Heute ist Donnerstag, der dritte Dezember zweitausendsechsundzwanzig.")
pl("First the weather. After that Australia: the economy grows, but only a little.", "Zuerst das Wetter. Danach Australien: Die Wirtschaft wächst, aber nur ein bisschen.")
pl("Then the world: Iran and Ukraine, and briefly Spain.", "Dann die Welt: der Iran und die Ukraine, und kurz Spanien.")
pl("Then a good piece of news, from America, with an old red truck. After that the grammar of the day and the words of the day.", "Dann eine gute Nachricht, aus Amerika, mit einem alten roten Lastwagen. Danach die Grammatik des Tages und die Wörter des Tages.")

# ---------------- weather ----------------
en("The weather. Canberra today: 14 to 33, sunny. Friday: 18 to 33, mostly sunny.")
spl("The weather.", "Das Wetter.")
pl("Today in Canberra: sun, and only a few clouds.", "Heute in Canberra: Sonne und nur ein paar Wolken.")
pl("In the morning fourteen degrees, in the afternoon thirty-three degrees. Quite hot. It probably does not rain.", "Am Morgen vierzehn Grad, am Nachmittag dreiunddreißig Grad. Ziemlich heiß. Es regnet wohl nicht.")
pl("The wind comes from the north-west: up to thirty-five kilometres an hour.", "Der Wind kommt aus dem Nordwesten: bis zu fünfunddreißig Kilometer pro Stunde.")
pl("Tomorrow, Friday, it stays hot: eighteen to thirty-three degrees. Mostly sun. Perhaps a shower, but probably not.", "Morgen, am Freitag, bleibt es heiß: achtzehn bis dreiunddreißig Grad. Meistens Sonne. Vielleicht ein Schauer, aber wohl nicht.")
pl("In Sydney thirty-seven degrees. In the afternoon perhaps a thunderstorm.", "In Sydney siebenunddreißig Grad. Am Nachmittag vielleicht ein Gewitter.")
pl("Thirty-seven degrees. Please drink a lot of water. For a horse a whole bucket is quite normal.", "Siebenunddreißig Grad. Bitte viel Wasser trinken. Für ein Pferd ist ein ganzer Eimer ganz normal.")
pl("In Melbourne thirty-two degrees and mostly sun.", "In Melbourne zweiunddreißig Grad und meistens Sonne.")
pl("In Brisbane thirty-one degrees and mostly sun.", "In Brisbane einunddreißig Grad und meistens Sonne.")
pl("In Perth thirty degrees and sun.", "In Perth dreißig Grad und Sonne.")
pl("In Adelaide twenty-five degrees. First clouds, then sun.", "In Adelaide fünfundzwanzig Grad. Zuerst Wolken, dann Sonne.")
pl("In Hobart twenty-four degrees and a few clouds. In the evening perhaps a shower.", "In Hobart vierundzwanzig Grad und ein paar Wolken. Am Abend vielleicht ein Schauer.")
pl("In Darwin thirty-five degrees, showers and thunderstorms.", "In Darwin fünfunddreißig Grad, Schauer und Gewitter.")

# ---------------- Australia ----------------
en("Australia. GDP grows just 0.3% in the September quarter; per person, nothing. The Coalition: an 'Albanese household recession'.")
spl("Australia.", "Australien.")
pl("Yesterday: house prices fall fast. Today: the new numbers on the economy are here.", "Gestern: Die Hauspreise fallen schnell. Heute: Die neuen Zahlen zur Wirtschaft sind da.")
pl("What is wrong with the economy? It grows, but only a little. That is quite little.", "Was ist los mit der Wirtschaft? Sie wächst, aber nur ein bisschen. Das ist ziemlich wenig.")
pl("The statistics office ABS says: in three months, from July to September, plus zero point three per cent.", "Das Statistikamt ABS sagt: in drei Monaten, von Juli bis September, plus null Komma drei Prozent.")
pl("In one year plus one point nine per cent. The economists were more optimistic: zero point five and two point one per cent.", "In einem Jahr plus eins Komma neun Prozent. Die Ökonomen waren optimistischer: null Komma fünf und zwei Komma eins Prozent.")
pl("And per head? Zero per cent. Basically the economy does not grow per person. Oh dear.", "Und pro Kopf? Null Prozent. Im Grunde wächst die Wirtschaft pro Person nicht. Oh je.")
pl("Per head: zero. And per horse? Nobody knows. The statistics do not count horses. A big mistake.", "Pro Kopf: null. Und pro Pferd? Das weiß niemand. Die Statistik zählt keine Pferde. Ein großer Fehler.")
pl("The Coalition, with shadow treasurer Tim Wilson, says the following: this is an Albanese household recession. Australians are poorer.", "Die Koalition, mit Schatten-Finanzminister Tim Wilson, sagt Folgendes: Das ist eine Albanese-Haushaltsrezession. Die Australier sind ärmer.")
pl("Is the government celebrating the numbers? No. Treasurer Jim Chalmers says: higher oil prices and higher interest rates are a burden on growth.", "Feiert die Regierung die Zahlen? Nein. Finanzminister Jim Chalmers sagt: Höhere Ölpreise und höhere Zinsen sind eine Last für das Wachstum.")
pl("And the houses? The Sydney Morning Herald says: houses lose more than four billion dollars in value a day.", "Und die Häuser? Der Sydney Morning Herald sagt: Häuser verlieren jeden Tag mehr als vier Milliarden Dollar an Wert.")
pl("Four billion a day. That is quite a lot of money. Money like hay.", "Vier Milliarden am Tag. Das ist ziemlich viel Geld. Geld wie Heu.")
pl("What happens on Tuesday, the eighth of December? At half past two the Reserve Bank decides. The banks say: the rate probably stays at four point eight five per cent.", "Was passiert am Dienstag, dem achten Dezember? Um halb drei entscheidet die Zentralbank. Die Banken sagen: Der Zins bleibt wohl bei vier Komma acht fünf Prozent.")
pl("Is the bank boss Michele Bullock glad? No. She says: inflation is uncomfortably high.", "Freut sich die Bankchefin Michele Bullock? Nein. Sie sagt: Die Inflation ist unangenehm hoch.")
pl("And Victoria? Labor has only three seats. Is Labor celebrating? No. The party says: this result is devastating.", "Und Victoria? Labor hat nur drei Sitze. Feiert Labor? Nein. Die Partei sagt: Dieses Ergebnis ist verheerend.")
pl("Premier Jess Wilson wants to scrap the Treaty law in the first hundred days.", "Premierin Jess Wilson will das Vertragsgesetz in den ersten hundert Tagen streichen.")
pl("Once more: the economy grows by only zero point three per cent. Per person: zero. And on Tuesday the Reserve Bank decides.", "Noch einmal: Die Wirtschaft wächst nur um null Komma drei Prozent. Pro Person: null. Und am Dienstag entscheidet die Zentralbank.")

# ---------------- Iran ----------------
en("Iran. Trump: 'We don't need an agreement any longer.' Rubio: Iran's economy is devastated. Iran claims five tankers hit mines; a US official says no ships were struck.")
spl("The world. First, Iran.", "Die Welt. Zuerst der Iran.")
pl("Yesterday: Iran says a third tanker is on a mine. Today: Donald Trump says: we do not need an agreement any more.", "Gestern: Der Iran sagt: ein dritter Tanker auf einer Mine. Heute: Donald Trump sagt: Wir brauchen kein Abkommen mehr.")
pl("No agreement. No treaty. Not even a slip of paper. Oh dear.", "Kein Abkommen. Kein Vertrag. Nicht einmal ein Zettel. Oh je.")
pl("Basically Trump says: the blockade stays. How long? As long as necessary.", "Im Grunde sagt Trump: Die Blockade bleibt. Wie lange? So lange wie nötig.")
pl("Does the blockade work? US Secretary of State Marco Rubio, in Brussels, says the following: Iran's economy is destroyed.", "Funktioniert die Blockade? US-Außenminister Marco Rubio sagt in Brüssel Folgendes: Die Wirtschaft vom Iran ist zerstört.")
pl("And: the Iranians themselves are to blame. A military strike is not necessary at the moment.", "Und: Die Iraner sind selbst schuld. Ein Militärschlag ist im Moment nicht nötig.")
pl("What is going on in the Strait of Hormuz? The Revolutionary Guard says: five tankers on mines on Tuesday.", "Was ist los in der Straße von Hormus? Die Revolutionsgarde sagt: fünf Tanker auf Minen am Dienstag.")
pl("The tankers use a route in the south. The Revolutionary Guard says: this route is not allowed.", "Die Tanker benutzen eine Route im Süden. Die Revolutionsgarde sagt: Diese Route ist nicht erlaubt.")
pl("Who allows a route on the sea? The Revolutionary Guard, says the Revolutionary Guard.", "Wer erlaubt eine Route auf dem Meer? Die Revolutionsgarde, sagt die Revolutionsgarde.")
pl("But a US official says: no mine hits a ship. Iran says five, the official says zero.", "Aber ein US-Beamter sagt: Keine Mine trifft ein Schiff. Der Iran sagt fünf, der Beamte sagt null.")
pl("So the truth lies somewhere between zero and five. A very precise number.", "Die Wahrheit liegt also irgendwo zwischen null und fünf. Eine sehr genaue Zahl.")
pl("What is confirmed: near Khasab a gas tanker is hit by an unknown missile. The crew is safe.", "Bestätigt ist: Bei Khasab trifft ein unbekanntes Geschoss einen Gastanker. Die Besatzung ist in Sicherheit.")
pl("The speaker of Iran's parliament, Ghalibaf, says the following: if we cannot export oil, then nobody can export oil. Oh dear.", "Der Parlamentspräsident vom Iran, Ghalibaf, sagt Folgendes: Wir können kein Öl exportieren? Dann kann niemand Öl exportieren. Oh je.")
pl("Normally about eighty-five ships go through the strait each day. On the twenty-ninth of November: three.", "Normalerweise fahren etwa fünfundachtzig Schiffe am Tag durch die Straße. Am neunundzwanzigsten November: drei.")
pl("Three ships. That is not normal. There is more traffic in a paddock.", "Drei Schiffe. Das ist nicht normal. Auf einer Koppel ist mehr Verkehr.")
pl("And oil? On Wednesday at twenty past ten in New York a barrel of Brent costs ninety-six dollars and nineteen cents.", "Und das Öl? Am Mittwoch um zwanzig nach zehn in New York kostet ein Barrel Brent sechsundneunzig Dollar und neunzehn Cent.")
pl("Once more: Trump says: we do not need an agreement any more. Iran says: five tankers on mines. A US official says: no ship.", "Noch einmal: Trump sagt: Wir brauchen kein Abkommen mehr. Der Iran sagt: fünf Tanker auf Minen. Ein US-Beamter sagt: kein Schiff.")

# ---------------- Ukraine ----------------
en("Ukraine. Russian drones kill nine in Kyiv; an attack on a bus station in Kharkiv kills six. Zelensky: 'terror for the sake of terror'.")
spl("Now Ukraine.", "Jetzt die Ukraine.")
pl("Yesterday: one hundred and five drones, and one dead in Zaporizhzhia. Today: the attacks do not stop.", "Gestern: hundertfünf Drohnen und ein Toter in Saporischschja. Heute: Die Angriffe hören nicht auf.")
pl("In the night to Wednesday Russia sends seventy-seven drones. The air force stops fifty-seven.", "In der Nacht auf Mittwoch schickt Russland siebenundsiebzig Drohnen. Die Luftwaffe stoppt siebenundfünfzig.")
pl("In Kharkiv an attack hits a bus station in the morning. Six people die, more than ten are injured.", "In Charkiw trifft ein Angriff am Morgen einen Busbahnhof. Sechs Menschen sterben, mehr als zehn sind verletzt.")
pl("In Kyiv nine people are dead and forty-nine are injured, by twenty to eight in the evening.", "In Kiew sind bis zwanzig vor acht am Abend neun Menschen tot und neunundvierzig verletzt.")
pl("In eight regions there are power cuts. In the region of Chernihiv there is no power at all.", "In acht Regionen gibt es Stromausfälle. In der Region Tschernihiw gibt es gar keinen Strom.")
pl("Zelensky says the following: this is simply Russian terror, terror for terror's sake.", "Selenskyj sagt Folgendes: Das ist einfach russischer Terror, Terror für den Terror.")
pl("And: friendship with these murderers makes nothing better.", "Und: Freundschaft mit diesen Mördern macht nichts besser.")
pl("What does Ukraine wish for? Zelensky says: we need sanctions.", "Was wünscht sich die Ukraine? Selenskyj sagt: Wir brauchen Sanktionen.")
pl("And what happens with the prisoner exchange? Russia offers: one thousand one hundred and seventy-five for one thousand one hundred and seventy-five.", "Und was passiert mit dem Austausch von Gefangenen? Russland bietet an: tausendeinhundertfünfundsiebzig für tausendeinhundertfünfundsiebzig.")
pl("Ukraine wants more than one thousand five hundred. That is not horse-trading. Those are people.", "Die Ukraine will mehr als tausendfünfhundert. Das ist kein Pferdehandel. Das sind Menschen.")
pl("Once more: nine dead in Kyiv, six dead in Kharkiv. The attacks do not stop. And still no date for the exchange.", "Noch einmal: neun Tote in Kiew, sechs Tote in Charkiw. Die Angriffe hören nicht auf. Und noch kein Termin für den Austausch.")

# ---------------- Spain (short) ----------------
en("Spain, briefly. Vox wants a deal with the People's Party in December.")
spl("Briefly, Spain.", "Kurz: Spanien.")
pl("What is going on in Spain? Yesterday: the talks begin. Today: Vox has a plan for December.", "Was ist los in Spanien? Gestern: Die Gespräche beginnen. Heute: Vox hat einen Plan für Dezember.")
pl("Vox says: we have the whole of December. First the programme, then the government. So Vox is not celebrating yet.", "Vox sagt: Wir haben den ganzen Dezember. Zuerst das Programm, dann die Regierung. Vox feiert also noch nicht.")
pl("Santiago Abascal gives the People's Party his hand and invites it to talks. The People's Party is optimistic.", "Santiago Abascal gibt der Volkspartei die Hand und lädt sie zu Gesprächen ein. Die Volkspartei ist optimistisch.")
pl("The People's Party says: better a good deal than a fast deal. Good things take time. Every jockey knows that.", "Die Volkspartei sagt: lieber ein guter Vertrag als ein schneller Vertrag. Gut Ding will Weile haben. Das weiß jeder Jockey.")
pl("What happens then? The vote on the head of government probably comes in January.", "Was passiert dann? Die Abstimmung über den Regierungschef kommt wohl im Januar.")

# ---------------- good news ----------------
en("Good news. A stranger gives a young tow-truck driver his late grandfather's old truck.")
spl("And now, a good piece of news. From America.", "Und jetzt eine gute Nachricht. Aus Amerika.")
pl("Today we tell the story of a truck. The Washington Post tells it first.", "Heute erzählen wir die Geschichte von einem Lastwagen. Die Washington Post erzählt sie zuerst.")
pl("Cole Schmidt is twenty-eight. He lives in Whitehall, in Michigan, and he drives a tow truck.", "Cole Schmidt ist achtundzwanzig. Er wohnt in Whitehall, in Michigan, und er fährt einen Abschleppwagen.")
pl("His grandfather Ron Vink was a mechanic, too. He had an old red truck from 1968.", "Sein Großvater Ron Vink war auch Mechaniker. Er hatte einen alten roten Lastwagen von neunzehnhundertachtundsechzig.")
pl("In 2015 the grandfather sells the truck. He needs the money for the doctors.", "Zweitausendfünfzehn verkauft der Großvater den Lastwagen. Er braucht das Geld für die Ärzte.")
pl("Now Cole sees the truck online. The price: six thousand five hundred dollars.", "Jetzt sieht Cole den Lastwagen im Internet. Der Preis: sechstausendfünfhundert Dollar.")
pl("Cole offers one thousand two hundred dollars, and he sends photos of his grandfather with the truck.", "Cole bietet tausendzweihundert Dollar an, und er schickt Fotos von seinem Großvater mit dem Lastwagen.")
pl("The seller is Rob Allor, a former soldier and mechanic. He says: no, there is a higher offer.", "Der Verkäufer ist Rob Allor, ein früherer Soldat und Mechaniker. Er sagt: Nein, es gibt ein höheres Angebot.")
pl("But that is a trick. A very good trick. Allor tells the family everything, and he writes: he must not know anything!", "Aber das ist ein Trick. Ein sehr guter Trick. Allor erzählt der Familie alles, und er schreibt: Er darf nichts wissen!")
pl("On the twelfth of October Allor drives five hours with a trailer, and the truck is on the trailer.", "Am zwölften Oktober fährt Allor fünf Stunden mit einem Anhänger, und der Lastwagen ist auf dem Anhänger.")
pl("Then he gives Cole the truck. For free. The trick works.", "Dann schenkt er Cole den Lastwagen. Gratis. Der Trick funktioniert.")
pl("Five hours on the road, and at the end a present. Every buyer wishes for a seller like that.", "Fünf Stunden auf der Straße, und am Ende ein Geschenk. So einen Verkäufer wünscht sich jeder Käufer.")
pl("The family invites him to dinner, and he stays.", "Die Familie lädt ihn zum Essen ein, und er bleibt.")
pl("Allor says: the truck belongs to this family. My soul and my heart say: do it.", "Allor sagt: Der Lastwagen gehört zu dieser Familie. Meine Seele und mein Herz sagen: Mach das.")
pl("Cole is very glad. He says: I am grateful for ever.", "Cole freut sich sehr. Er sagt: Ich bin für immer dankbar.")
pl("Now Cole repairs the truck. First he repairs the brakes.", "Jetzt repariert Cole den Lastwagen. Zuerst repariert er die Bremsen.")
pl("Brakes first. Very sensible. Without brakes a truck is basically a horse without a rider.", "Zuerst die Bremsen. Sehr vernünftig. Ohne Bremsen ist ein Lastwagen im Grunde ein Pferd ohne Reiter.")
pl("We wish Cole a good trip.", "Wir wünschen Cole gute Fahrt.")
pl("Once more: Rob Allor gives Cole Schmidt the old red truck of Cole's grandfather. And Cole is glad.", "Noch einmal: Rob Allor schenkt Cole Schmidt den alten roten Lastwagen von Coles Großvater. Und Cole freut sich.")

# ---------------- grammar of the day: war / hatte ----------------
spl("The grammar of the day.", "Die Grammatik des Tages.")
en("Pattern of the day: for the past of 'to be' and 'to have', German uses war and hatte: er war, sie hatte, wir waren, sie hatten.")
pl("The grandfather was a mechanic.", "Der Großvater war Mechaniker.")
pl("He had an old red truck.", "Er hatte einen alten roten Lastwagen.")
pl("Rob Allor had a very good idea.", "Rob Allor hatte eine sehr gute Idee.")
pl("In June growth was two per cent. Now it is one point nine.", "Im Juni war das Wachstum zwei Prozent. Jetzt ist es eins Komma neun.")
pl("In April the middle house price was about nine hundred and forty-nine thousand dollars.", "Im April war der mittlere Hauspreis etwa neunhundertneunundvierzigtausend Dollar.")
pl("On Tuesday the price of a barrel of Brent was ninety-four dollars and seventy-nine cents.", "Am Dienstag war der Preis für ein Barrel Brent vierundneunzig Dollar und neunundsiebzig Cent.")
pl("Before, Labor had the majority in Victoria. Now it has only three seats.", "Früher hatte Labor die Mehrheit in Victoria. Jetzt hat Labor nur drei Sitze.")

# ---------------- recap ----------------
spl("In short.", "Kurz gesagt.")
pl("The economy grows by only zero point three per cent. Per person: zero. Oh dear.", "Die Wirtschaft wächst nur um null Komma drei Prozent. Pro Person: null. Oh je.")
pl("On Tuesday the Reserve Bank decides. The rate probably stays at four point eight five per cent.", "Am Dienstag entscheidet die Zentralbank. Der Zins bleibt wohl bei vier Komma acht fünf Prozent.")
pl("Trump says: we do not need an agreement any more. The blockade stays.", "Trump sagt: Wir brauchen kein Abkommen mehr. Die Blockade bleibt.")
pl("Iran says: five tankers on mines, on a route without permission. A US official says: no ship.", "Der Iran sagt: fünf Tanker auf Minen, auf einer Route ohne Erlaubnis. Ein US-Beamter sagt: kein Schiff.")
pl("In Ukraine the attacks do not stop: nine dead in Kyiv, six dead in Kharkiv.", "In der Ukraine hören die Angriffe nicht auf: neun Tote in Kiew, sechs Tote in Charkiw.")
pl("And Rob Allor gives Cole the old truck, and Cole repairs it.", "Und Rob Allor schenkt Cole den alten Lastwagen, und Cole repariert ihn.")

spl("The words of the day.", "Die Wörter des Tages.")
pl("to give as a present", "schenken")
pl("Then he gives Cole the truck. For free.", "Dann schenkt er Cole den Lastwagen. Gratis.")
pl("to repair", "reparieren")
pl("First he repairs the brakes.", "Zuerst repariert er die Bremsen.")
pl("to be glad", "sich freuen")
pl("Cole is very glad.", "Cole freut sich sehr.")
pl("to invite", "einladen")
pl("The family invites him to dinner.", "Die Familie lädt ihn zum Essen ein.")
pl("to work, to function", "funktionieren")
pl("The trick works.", "Der Trick funktioniert.")
pl("to use", "benutzen")
pl("The tankers use a route in the south.", "Die Tanker benutzen eine Route im Süden.")
pl("basically", "im Grunde")
pl("Basically the economy does not grow per person.", "Im Grunde wächst die Wirtschaft pro Person nicht.")

# ---------------- close ----------------
pl("That was the news, straight from the horse's mouth. Goodbye, listeners. See you tomorrow.", "Das waren die Nachrichten, direkt vom Pferd. Auf Wiederhören, liebe Hörer. Bis morgen.")
p1pl("Now everything again, in German only.", "Jetzt alles noch einmal, nur auf Deutsch.")

JOB = "jobs/0103-news-2026-12-03.json"
job = {
 "type": "news", "lang": "de", "voice_de": "de_DE-thorsten-medium", "speed_de": 1.0,
 "date": "2026-12-03", "music": "v5",
 "title": "Ex Ōre Equī · Deutsch · Donnerstag (Thu 3 Dec 2026)",
 "summary": ("Canberra: 14–33°, sunny, 10% rain, NW 25–35 km/h. Friday 18–33°, mostly sunny, 20% rain. "
             "Sydney 37 (mostly sunny, afternoon thunderstorm possible), Melbourne 32, Brisbane 31 (mostly sunny), Perth 30 (sunny), Adelaide 25 (cloud clearing), Hobart 24 (partly cloudy, evening shower possible), Darwin 35 (showers, storms). "
             "Australia: ABS September-quarter GDP +0.3% (expected 0.5%), +1.9% over the year (June 2%), per capita nil; business investment +6.6% (data centres); household saving ratio 5.1%. "
             "Chalmers: 'Higher oil prices and higher interest rates were already weighing on growth to September.' Coalition (Tim Wilson, Jane Hume): 'Albanese Household Recession Leaves Aussies Poorer', 'the economy actually shrank per person'. "
             "SMH: property shedding more than $4 billion in value a day. RBA Tue 8 Dec 2:30 pm, hold at 4.85% expected; Bullock: inflation 'uncomfortably high'. "
             "Victoria: Labor on 3 seats, 'This result is devastating for our movement'; Premier Jess Wilson to repeal the Treaty Act within 100 days. "
             "Iran: Trump: 'We don't think we need an agreement any longer', blockade 'as long as we need'; Rubio (NATO, Brussels): 'Their economy is devastated, and they brought it upon themselves', 'no need for military action at this point in time'; "
             "IRGC claims five tankers hit mines Tuesday on an 'unauthorized southern route' (unverified); a US official: 'no ships were struck'; UKMTO: an LNG carrier struck by an unknown projectile near Khasab, crew safe; "
             "Ghalibaf: 'If we are not going to export oil in the Persian Gulf, nobody else can export oil either'; Qatar: 'a long, arduous and difficult road'; PortWatch 29 Nov: 3 transits vs ~85 normal, 74 ships waiting; Brent $96.19 at 10:21 am NY Wed (Tue settle $94.79). "
             "Ukraine: 77 drones / 57 downed overnight; Kharkiv bus station 6 dead, 12–13 hurt; Kyiv 35 jet drones, 9 dead, 49 hurt by ~19:40; power cuts in 8 regions, Chernihiv region without power; "
             "Zelensky: 'Simply Russian terror for the sake of terror', ''Friendship' with these murderers will not change anything for the better', 'What is needed are sanctions'; POW swap: Medinsky '1,175 for 1,175', Kyiv wants 1,500+, Kushner 'by the end of 2026', Witkoff 'Difficult decisions remain for all parties'. "
             "Spain: Vox (Garriga): 'We have this entire month of December ahead of us', 'First we talk about the program, then the government'; Abascal extends his hand to the PP; PP 'optimistic', 'better a good deal than a fast deal'; investiture expected in January. "
             "Good news: Cole Schmidt, 28, tow-truck driver from Whitehall, Michigan, finds his late grandfather Ron Vink's 1968 International Harvester (ex-Grand Rapids fire truck) for sale at $6,500, offers $1,200; seller Rob Allor (Army veteran, ex-diesel mechanic, St. Ignace) "
             "pretends to take a higher bid, then on 12 Oct drives ~5 hours with a trailer and gives it to him free, stays for a meal; 'my soul and my heart just told me to do it'; Cole: 'I'm forever grateful'; Cole is restoring it, brakes first. "
             "Grammar of the day: war / hatte. Every line in English, then German; then all the German again. "
             "Sources: Bureau of Meteorology; ABS; ABC; MacroBusiness; PS News; Liberal Party; The Nightly; SMH; Pound Sterling Live; CommBank; Ticker News; SBS; Al Jazeera; CBS; Jewish Insider; ABC News (US); LNG Prime; Reuters; PiQ; IMF PortWatch; "
             "Ukrinform; Daily Sabah; Censor.net; Meduza; UNN; El Plural; Qué!; Good News Network / Washington Post."),
 "lines": L,
}

# target words: cards first answered on the 4 am days 1–2 Dec = 37 (all on 2 Dec); heiraten (care rule), während, wegen (above the week-1
# ceiling), Tagebucheintrag, Notfallsanitäterin, überweisen and the household / greeting words skipped: no natural place / length.
TARGETS = {
 "Oh je!": r"\bOh je\b", "Was ist los?": r"\bWas ist los\b", "im Grunde": r"\bim Grunde\b", "Folgendes": r"\bFolgendes\b",
 "passieren": r"\bpassier\w*", "funktionieren": r"\bfunktionier\w*", "reparieren": r"\breparier\w*", "schenken": r"\bschenk\w*",
 "ziemlich": r"\bziemlich\b", "normal": r"\bnormal\w*", "erzählen": r"\berzähl\w*", "sich freuen": r"\bfreu\w*",
 "aufhören": r"\baufhör\w*|\bhör(t|en|e)\b[^.?!:]{0,40}\bauf\b", "erlauben": r"\berlaub\w*", "feiern": r"\bfeier\w*",
 "einladen": r"\blädt\b|\beinlad\w*", "wünschen": r"\bwünsch\w*", "benutzen": r"\bbenutz\w*",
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
