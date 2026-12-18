# Ex Ōre Equī · Deutsch · Samstag 19 Dezember 2026. Free voices (Jenny + Thorsten). English → German on every line, then all the German again.
# Level: from 11 Dec = A2 (wenn, relative clauses, werden future). Grammar of the day (Saturday): separable verbs.
# Sources (read 19 Dec 2026, early morning, Canberra): see the job summary.
import json, re
L = []
def en(t): L.append(['en', t])
def p1(t): L.append(['p1', t])
def pl(e, t): L.append(['pl', e, t])
def spl(e, t): L.append(['spl', e, t])
def p1pl(e, t): L.append(['p1pl', e, t])

# ---------------- opening ----------------
spl("Hello, listeners. This is the news, straight from the horse's mouth.", "Hallo, liebe Hörer. Hier sind die Nachrichten, direkt vom Pferd.")
pl("Today is Saturday, the nineteenth of December, 2026.", "Heute ist Samstag, der neunzehnte Dezember zweitausendsechsundzwanzig.")
pl("First the weather. Then Australia: the big report, the Christmas shopping, and an opinion.", "Zuerst das Wetter. Dann Australien: der große Bericht, die Einkäufe für Weihnachten und eine Meinung.")
pl("Then the world, history, and a great-grandmother at a very high mountain.", "Dann die Welt, die Geschichte und eine Urgroßmutter an einem sehr hohen Berg.")

# ---------------- weather ----------------
en("Weather. Canberra: 13 to 26, cloudy, 20 per cent chance of rain. Sunday 10 to 30.")
spl("The weather.", "Das Wetter.")
pl("Today in Canberra: cloudy. In the morning thirteen degrees, in the afternoon twenty-six degrees.", "Heute in Canberra: bewölkt. Am Morgen dreizehn Grad, am Nachmittag sechsundzwanzig Grad.")
pl("Rain: only twenty per cent. Otherwise it stays dry. Wind from the east.", "Regen: nur zwanzig Prozent. Sonst bleibt es trocken. Wind aus Osten.")
pl("Tomorrow, Sunday: ten to thirty degrees, and a lot of sun. But no worry: the great heat is over.", "Morgen, am Sonntag: zehn bis dreißig Grad und viel Sonne. Aber keine Sorge: Die große Hitze ist vorbei.")
pl("In Sydney twenty-five degrees and clouds, perhaps showers. In Melbourne twenty-four degrees, partly cloudy.", "In Sydney fünfundzwanzig Grad und Wolken, vielleicht Schauer. In Melbourne vierundzwanzig Grad, teils bewölkt.")
pl("In Brisbane twenty-eight degrees and rain, perhaps a thunderstorm. In Perth thirty-six degrees and perhaps showers.", "In Brisbane achtundzwanzig Grad und Regen, vielleicht ein Gewitter. In Perth sechsunddreißig Grad und vielleicht Schauer.")
pl("In Adelaide thirty-three degrees, sun and wind. In Hobart twenty-two degrees. In Darwin thirty-four degrees and probably a thunderstorm.", "In Adelaide dreiunddreißig Grad, Sonne und Wind. In Hobart zweiundzwanzig Grad. In Darwin vierunddreißig Grad und wahrscheinlich ein Gewitter.")
pl("Twenty-six degrees and clouds. The horse looks at the grass and says only: see you in a moment! The grass says nothing. It knows what is coming.", "Sechsundzwanzig Grad und Wolken. Das Pferd sieht das Gras an und sagt nur: Bis gleich! Das Gras sagt nichts. Es weiß, was kommt.")

# ---------------- Australia: royal commission ----------------
en("Australia. The royal commission on antisemitism: 74 recommendations. Taylor: 'not good enough'.")
spl("Australia.", "Australien.")
pl("Yesterday we said: the commission of inquiry presents its final report. Today: the report is here, with seventy-four recommendations.", "Gestern haben wir gesagt: Die Untersuchungskommission präsentiert ihren Abschlussbericht. Heute: Der Bericht ist da, mit vierundsiebzig Empfehlungen.")
pl("Do you remember? One year ago fifteen people died in the attack in Bondi.", "Erinnern Sie sich? Vor einem Jahr sind bei dem Anschlag in Bondi fünfzehn Menschen gestorben.")
pl("The report shows mistakes. Only four police officers were there, for about a thousand people. That was not enough.", "Der Bericht zeigt Fehler. Nur vier Polizisten waren dort, für rund tausend Menschen. Das hat nicht gereicht.")
pl("The report also criticises the police, over the gun licence. Chris Minns, the premier of New South Wales, says: there were big mistakes. We have to take responsibility.", "Der Bericht kritisiert auch die Polizei, wegen der Waffenlizenz. Chris Minns, der Premier von New South Wales, sagt: Da hat es große Fehler gegeben. Wir müssen die Verantwortung übernehmen.")
pl("What else does the report say? No more protest camps at universities. And the government in Canberra should pay for security at Jewish sites.", "Was sagt der Bericht sonst noch? Keine Protestcamps mehr an Universitäten. Und die Regierung in Canberra soll für die Sicherheit von jüdischen Einrichtungen bezahlen.")
pl("The leader of the opposition, Angus Taylor, says: not a single recommendation names Islamist extremism. That is not good enough.", "Der Oppositionsführer Angus Taylor sagt: Keine einzige Empfehlung nennt den islamistischen Extremismus. Das ist nicht gut genug.")
pl("And Prime Minister Albanese? He says: the government supports all the recommendations, in principle. The official answer comes in early 2027.", "Und Premierminister Albanese? Er sagt: Die Regierung unterstützt alle Empfehlungen, im Prinzip. Die offizielle Antwort kommt Anfang zweitausendsiebenundzwanzig.")
pl("In principle. Two beautiful words. In principle a horse also eats only one apple a day.", "Im Prinzip. Zwei schöne Wörter. Im Prinzip frisst ein Pferd auch nur einen Apfel am Tag.")

# ---------------- Australia: shopping ----------------
en("The last Saturday before Christmas. Woolworths online is gone until 2027.")
spl("The Christmas shopping.", "Die Einkäufe für Weihnachten.")
pl("In six days it is Christmas. Today is the last Saturday for shopping.", "In sechs Tagen ist Weihnachten. Heute ist der letzte Samstag zum Einkaufen.")
pl("The Woolworths online shop is still offline. It comes back only in the new year.", "Der Online-Shop von Woolworths ist weiter offline. Er kommt erst im neuen Jahr zurück.")
pl("When exactly? The boss, Amanda Bardwell, says: I would say weeks. And ideally well before Easter.", "Wann genau? Die Chefin, Amanda Bardwell, sagt: Ich würde sagen: Wochen. Und am besten deutlich vor Ostern.")
pl("Before Easter. The horse has only one question: before which Easter?", "Vor Ostern. Das Pferd hat nur eine Frage: vor welchem Ostern?")
pl("And at Coles? This weekend more than ten thousand deliveries come to the shops.", "Und bei Coles? An diesem Wochenende kommen mehr als zehntausend Lieferungen in die Läden.")
pl("That is thirty per cent more milk, bread, fruit and vegetables. Will that be enough?", "Das sind dreißig Prozent mehr Milch, Brot, Obst und Gemüse. Wird das reichen?")
pl("Matt Swindells from Coles says to the customers: do your shopping early, and buy only what you need.", "Matt Swindells von Coles sagt zu den Kunden: Kaufen Sie früh ein, und kaufen Sie nur, was Sie brauchen.")
pl("What can I get you? Twenty kilos of carrots, please. Of course the horse buys only what it needs.", "Was darf es sein? Zwanzig Kilo Karotten, bitte. Natürlich kauft das Pferd nur, was es braucht.")

# ---------------- opinion ----------------
en("Opinion: Ashmit Vyas in the Spectator Australia: 'Australia's forgotten formula for prosperity'.")
spl("Now: an opinion.", "Jetzt: eine Meinung.")
pl("This is the opinion of Ashmit Vyas in the Spectator Australia. The title: Australia's forgotten formula for prosperity.", "Das ist die Meinung von Ashmit Vyas im Spectator Australia. Der Titel: Die vergessene Formel für den Wohlstand in Australien.")
pl("He writes about two prime ministers who were successful: Bob Hawke and John Howard. Both thought: clever people pull the economy forward.", "Er schreibt über zwei Premierminister, die Erfolg hatten: Bob Hawke und John Howard. Beide haben gedacht: Kluge Menschen ziehen die Wirtschaft nach vorne.")
pl("Vyas writes: from 1983 to 2007 the economy grew by two point three per cent a year per person.", "Vyas schreibt: Von neunzehnhundertdreiundachtzig bis zweitausendsieben ist die Wirtschaft pro Kopf um zwei Komma drei Prozent im Jahr gewachsen.")
pl("And today? Vyas says: the great reformers wanted to pull people up. The modern instinct holds them back.", "Und heute? Vyas sagt: Die großen Reformer wollten die Menschen nach oben ziehen. Der moderne Instinkt hält sie zurück.")
pl("His example: the tax break for electric cars. It makes a Tesla cheaper for bankers than for teachers, nurses and firefighters.", "Sein Beispiel: der Steuervorteil für Elektroautos. Er macht einen Tesla für Banker billiger als für Lehrer, Pflegekräfte und Feuerwehrleute.")
pl("In Germany, people measure the power of a car in PS. PS means: horse strength. Hundreds of horses in one Tesla, and not one of them got any hay.", "In Deutschland misst man die Kraft von einem Auto in PS. PS heißt: Pferdestärken. Hunderte Pferde in einem Tesla, und keins hat Heu bekommen.")

# ---------------- Iran ----------------
en("Iran shows a video of mine-laying in the Strait of Hormuz. Oil up over 6 per cent in a week.")
spl("The world. First, Iran.", "Die Welt. Zuerst der Iran.")
pl("Yesterday we said: in one day attacks hit at least eight tankers. Today: Iran shows a video.", "Gestern haben wir gesagt: An einem Tag haben Angriffe mindestens acht Tanker getroffen. Heute: Der Iran zeigt ein Video.")
pl("Iran says: this is the first video that shows how Iran lays mines in the Strait of Hormuz.", "Der Iran sagt: Das ist das erste Video, das zeigt, wie der Iran Minen in der Straße von Hormus legt.")
pl("The Revolutionary Guard reports: two more tankers have hit mines. Is that true? Nobody has confirmed it.", "Die Revolutionsgarde meldet: Wieder sind zwei Tanker auf Minen gelaufen. Ist das wahr? Niemand hat es bestätigt.")
pl("First secretly, and then a video for everybody. In the stable there is a horse like that too: at night it eats the oats, and in the morning it shows everybody the empty bucket.", "Zuerst heimlich, und dann ein Video für alle. Im Stall gibt es auch so ein Pferd: In der Nacht frisst es den Hafer, und am Morgen zeigt es allen den leeren Eimer.")
pl("And the talks? Foreign minister Araghchi says: there are no serious talks. The USA knows our conditions.", "Und die Gespräche? Außenminister Araghchi sagt: Es gibt keine ernsthaften Gespräche. Die USA kennen unsere Bedingungen.")
pl("But Qatar is still trying. The prime minister of Qatar says: dialogue is the only way.", "Aber Katar versucht es weiter. Der Premierminister von Katar sagt: Dialog ist der einzige Weg.")
pl("The oil price rises. Brent on Friday at five to nine, American time: eighty-nine dollars ninety-three. In one week over six per cent more.", "Der Ölpreis steigt. Brent am Freitag um fünf vor neun, amerikanische Zeit: neunundachtzig Dollar dreiundneunzig. In einer Woche über sechs Prozent mehr.")
pl("On Tuesday Trump meets Israel's prime minister, Eisenkot, in Florida.", "Am Dienstag trifft Trump den israelischen Premierminister Eisenkot in Florida.")

# ---------------- Ukraine ----------------
en("Ukraine: Zelensky wants to extend the ceasefire after 8 January. Explosions at the Crimean Bridge.")
spl("Now Ukraine.", "Jetzt die Ukraine.")
pl("Do you remember? At the holidays there are to be ceasefires, the last one until the eighth of January. And after that?", "Erinnern Sie sich? An den Feiertagen soll es Waffenstillstände geben, den letzten bis zum achten Januar. Und danach?")
pl("Zelensky says: I told President Trump: if possible, let's try to extend the ceasefire beyond the eighth of January.", "Selenskyj sagt: Ich habe Präsident Trump gesagt: Wenn es möglich ist, versuchen wir, den Waffenstillstand über den achten Januar hinaus zu verlängern.")
pl("But the war is not over. On Friday, at about twenty to four in the morning, there were explosions at the Crimean Bridge.", "Aber der Krieg ist nicht vorbei. Am Freitag, gegen zwanzig vor vier morgens, hat es Explosionen an der Krim-Brücke gegeben.")
pl("Sergey Aksyonov runs Crimea for Russia. He confirms the attack. For several hours no trains ran. Ukraine's military has not said anything about it yet.", "Sergej Aksjonow leitet die Krim für Russland. Er bestätigt den Angriff. Mehrere Stunden lang sind keine Züge gefahren. Das ukrainische Militär hat dazu noch nichts gesagt.")
pl("A clever horse stops at every bridge and first looks very carefully. People call that stubborn. The horse calls it experience.", "Ein kluges Pferd bleibt vor jeder Brücke stehen und schaut zuerst ganz genau hin. Die Menschen nennen das stur. Das Pferd nennt das Erfahrung.")
pl("In the same night Russia sent one hundred and ninety-two drones. The air defence stopped one hundred and fifty-three.", "In derselben Nacht hat Russland hundertzweiundneunzig Drohnen geschickt. Die Luftabwehr hat hundertdreiundfünfzig gestoppt.")
pl("In one day five people died. At least forty-six people were hurt, among them three children.", "An einem Tag sind fünf Menschen gestorben. Mindestens sechsundvierzig Menschen waren verletzt, darunter drei Kinder.")

# ---------------- today in history ----------------
en("Today in history: 19 December 1843, London: Charles Dickens publishes 'A Christmas Carol'.")
spl("Today in history.", "Heute in der Geschichte.")
pl("The nineteenth of December 1843. London. A new book by Charles Dickens comes out: A Christmas Carol.", "Der neunzehnte Dezember achtzehnhundertdreiundvierzig. London. Ein neues Buch von Charles Dickens kommt heraus: Eine Weihnachtsgeschichte.")
pl("Do you remember Scrooge? A rich old man who hates Christmas. In the night three spirits come and show him his life.", "Erinnern Sie sich an Scrooge? Ein reicher alter Mann, der Weihnachten hasst. In der Nacht kommen drei Geister und zeigen ihm sein Leben.")
pl("Is the story true? Of course not. But in the end Scrooge has become a good person, and he celebrates Christmas.", "Ist die Geschichte wahr? Natürlich nicht. Aber am Ende ist Scrooge ein guter Mensch geworden, und er feiert Weihnachten.")
pl("Dickens wrote the book in about six weeks. At night he walked far through London, sometimes about thirty kilometres.", "Dickens hat das Buch in rund sechs Wochen geschrieben. Nachts ist er weit durch London gegangen, manchmal rund dreißig Kilometer.")
pl("The book cost five shillings. By Christmas Eve all six thousand copies were gone. A great success!", "Das Buch hat fünf Schilling gekostet. Bis Heiligabend waren alle sechstausend Exemplare weg. Ein großer Erfolg!")
pl("But Dickens had a worry: the money. The printing was expensive, and at first he earned only about two hundred and thirty pounds.", "Aber Dickens hatte eine Sorge: das Geld. Der Druck war teuer, und er hat zuerst nur rund zweihundertdreißig Pfund verdient.")
pl("And the horse in the story? Bob Cratchit carries his little son home from church. Dickens writes: Bob was his horse. So the best horse in the book works in an office.", "Und das Pferd in der Geschichte? Bob Cratchit trägt seinen kleinen Sohn von der Kirche nach Hause. Dickens schreibt: Bob war sein Pferd. Das beste Pferd im Buch arbeitet also im Büro.")

# ---------------- good news ----------------
en("Good news: Roslyn Hansford, 81, from Cairns, walks to Everest Base Camp.")
spl("And now, a good piece of news.", "Und jetzt eine gute Nachricht.")
pl("Roslyn Hansford from Cairns is eighty-one years old. She has five great-grandchildren, and the sixth is coming soon.", "Roslyn Hansford aus Cairns ist einundachtzig Jahre alt. Sie hat fünf Urenkel, und der sechste kommt bald.")
pl("Roslyn remembers: in Year Three she heard about Mount Everest. From then on she had a dream.", "Roslyn erinnert sich: In der dritten Klasse hat sie vom Mount Everest gehört. Seitdem hatte sie einen Traum.")
pl("She trained for two years, with a heavy backpack. In October she walked to the base camp at Everest.", "Sie hat zwei Jahre trainiert, mit einem schweren Rucksack. Im Oktober ist sie zum Basislager am Everest gegangen.")
pl("How far is that? One hundred and thirty-two kilometres, in two weeks, up to more than five thousand three hundred metres.", "Wie weit ist das? Hundertzweiunddreißig Kilometer, in zwei Wochen, bis auf mehr als fünftausenddreihundert Meter.")
pl("Two people in the group got altitude sickness. Roslyn did not. Perhaps she is the oldest woman who has ever managed it.", "Zwei Leute aus der Gruppe sind höhenkrank geworden. Roslyn nicht. Vielleicht ist sie die älteste Frau, die das je geschafft hat.")
pl("She says: some people think it is a bit stupid at that age. But it was wonderful.", "Sie sagt: Manche Leute denken, das ist in diesem Alter ein bisschen dumm. Aber es war wunderbar.")
pl("And her tip? Don't look up, just keep going.", "Und ihr Tipp? Nicht nach oben schauen, einfach weitergehen.")
pl("One hundred and thirty-two kilometres on foot, and no oats at the end. The horse has heard the story three times. It still does not understand it.", "Hundertzweiunddreißig Kilometer zu Fuß, und am Ende kein Hafer. Das Pferd hat die Geschichte dreimal gehört. Es versteht sie immer noch nicht.")

# ---------------- grammar of the day: separable verbs ----------------
spl("The grammar of the day.", "Die Grammatik des Tages.")
en("Pattern of the day: separable verbs. The small front part goes to the end of the sentence.")
pl("To go shopping: today many people do their shopping early.", "Einkaufen: Heute kaufen viele Menschen früh ein.")
pl("To come back: the online shop comes back only in the new year.", "Zurückkommen: Der Online-Shop kommt erst im neuen Jahr zurück.")
pl("To hold back: the modern instinct holds people back.", "Zurückhalten: Der moderne Instinkt hält die Menschen zurück.")
pl("To keep going: Roslyn does not look up. She keeps going.", "Weitergehen: Roslyn schaut nicht nach oben. Sie geht weiter.")
pl("To eat up: the horse looks at the carrots. Then it eats them all up.", "Auffressen: Das Pferd sieht die Karotten an. Dann frisst es alle auf.")

# ---------------- Hörtest (exam ear) ----------------
spl("The exam ear.", "Der Hörtest.")
en("Exam ear. German only, one time. A phone message from a friend. Listen for the time.")
pl("Listen carefully. Afterwards comes a question. Let's go!", "Hören Sie gut zu. Nachher kommt eine Frage. Los geht's!")
p1("Hallo Lena, hier ist Jonas. Wir feiern heute Abend bei mir, und du bist natürlich eingeladen!")
p1("Das Essen fängt nicht um sieben an, sondern erst um halb acht.")
p1("Ich kaufe jetzt Brot und Käse ein. Kannst du bitte einen Salat mitbringen?")
p1("Meine neue Wohnung ist nicht weit: Du nimmst den Bus Nummer zwölf und steigst am Markt aus.")
p1("Wenn du Fragen hast, ruf mich einfach an. Bis heute Abend!")
pl("Question: when does the meal start?", "Frage: Wann fängt das Essen an?")
pl("Answer: at half past seven, not at seven. And Lena brings a salad. Were you right?", "Antwort: um halb acht, nicht um sieben. Und Lena bringt einen Salat mit. Hatten Sie recht?")

# ---------------- recap ----------------
spl("In short.", "Kurz gesagt.")
pl("The report on the attack in Bondi shows mistakes. Four police officers were not enough.", "Der Bericht über den Anschlag in Bondi zeigt Fehler. Vier Polizisten haben nicht gereicht.")
pl("Iran shows a video with mines. The oil price rises.", "Der Iran zeigt ein Video mit Minen. Der Ölpreis steigt.")
pl("Zelensky is trying to extend the ceasefire. The war is not over.", "Selenskyj versucht, den Waffenstillstand zu verlängern. Der Krieg ist nicht vorbei.")
pl("The book by Dickens was a great success. Scrooge has become a good person.", "Das Buch von Dickens war ein großer Erfolg. Scrooge ist ein guter Mensch geworden.")
pl("Roslyn, eighty-one years old, walked far, all the way to Everest. What a success!", "Roslyn, einundachtzig Jahre alt, ist weit gegangen, bis zum Everest. Was für ein Erfolg!")

# ---------------- words of the day ----------------
spl("The words of the day. Let's go!", "Die Wörter des Tages. Los geht's!")
pl("the worry", "die Sorge")
pl("No worry: the great heat is over.", "Keine Sorge: Die große Hitze ist vorbei.")
pl("otherwise", "sonst")
pl("Otherwise it stays dry.", "Sonst bleibt es trocken.")
pl("true", "wahr")
pl("Is the story true? Of course not.", "Ist die Geschichte wahr? Natürlich nicht.")
pl("to pull", "ziehen")
pl("Clever people pull the economy forward.", "Kluge Menschen ziehen die Wirtschaft nach vorne.")
pl("to be enough", "reichen")
pl("Will that be enough?", "Wird das reichen?")
pl("to go shopping", "einkaufen")
pl("Do your shopping early!", "Kaufen Sie früh ein!")
pl("to celebrate", "feiern")
pl("Scrooge celebrates Christmas.", "Scrooge feiert Weihnachten.")
pl("What can I get you?", "Was darf es sein?")
pl("What can I get you? Twenty kilos of carrots, please.", "Was darf es sein? Zwanzig Kilo Karotten, bitte.")
pl("See you in a moment!", "Bis gleich!")
pl("The horse says to the grass: see you in a moment!", "Das Pferd sagt zum Gras: Bis gleich!")

# ---------------- close ----------------
pl("That was the news, straight from the horse's mouth. Goodbye, listeners. See you tomorrow.", "Das waren die Nachrichten, direkt vom Pferd. Auf Wiederhören, liebe Hörer. Bis morgen.")
p1pl("Now everything again, in German only.", "Jetzt alles noch einmal, nur auf Deutsch.")

JOB = "jobs/0119-news-2026-12-19.json"
job = {
 "type": "news", "lang": "de", "voice_de": "de_DE-thorsten-medium", "speed_de": 1.0,
 "date": "2026-12-19", "music": "v5",
 "title": "Ex Ōre Equī · Deutsch · Samstag (Sat 19 Dec 2026)",
 "summary": ("Canberra: 13–26°, cloudy, rain 20%, E–SE winds 15–30 km/h (BOM Tuggeranong, issued 4:15 am Sat; min from Canberra Central). Sunday 10–30°, mostly sunny, 5%. "
             "Sydney 25 (cloudy, showers 30%), Melbourne 24 (partly cloudy), Brisbane 28 (showers 90%, chance of a storm), Perth 36 (shower or two, 60%), Adelaide 33 (sunny, windy), Hobart 22 (partly cloudy), Darwin 34 (storm likely; issued Thu) (BOM place pages). "
             "Australia: the antisemitism royal commission (Virginia Bell): final report handed over and published Fri 18 Dec, 74 recommendations (some confidential); four officers on site for about 1,000 people, 'inadequate'; NSW Police 'did not act with maximum effectiveness in determining to issue the firearms licence'; no university encampments; Commonwealth to pay security costs for Jewish sites and events; Minns: 'There were major failings as it relates to the firearms licensing. We have to accept responsibility for that'; "
             "Albanese: 'The Government supports, in principle, all of Commissioner Bell's recommendations'; Taylor: 'There is not a single recommendation in the report that mentions Islamist extremism. That is not good enough.'; formal response early 2027 (ABC, SBS, J-Wire, Australian Jewish News). "
             "Christmas shopping: Woolworths online not back until 2027, Bardwell: 'Certainly I would say weeks, and ideally well before Easter, that's for sure.' (InDaily Qld, SBS); some empty Woolworths shelves; Coles: more than 10,000 store deliveries this weekend, 30% more milk, bread and fresh produce; Matt Swindells: 'We're encouraging customers to shop early and buy only what they need.' (ABC). "
             "Opinion: Ashmit Vyas, 'Australia's forgotten formula for prosperity' (Spectator Australia, 17 Dec): real GDP per capita +2.3% a year 1983–2007; 'Where our great reformers sought to lift people up, the modern instinct is to hold them back'; the EV tax exemption 'makes Teslas cheaper for investment bankers than for teachers, nurses and firefighters'. "
             "Iran: first footage of mine-laying in Hormuz; IRGC: two tankers hit mines (unverified); Qatar's PM: 'dialogue is the only path to sustainable solutions' (Gulf News); Araghchi: no serious negotiations, 'Our conditions are clear to them' (The New Arab); Brent $89.93 at 8:55 am EST Fri, a weekly gain of over 6% (GV Wire); Eisenkot meets Trump at Mar-a-Lago Tue 22 Dec 4 pm ET (The New Arab). "
             "Ukraine: Zelensky (18 Dec): 'I told President Trump exactly that: if possible, let's try to extend the ceasefire after the 8th (of January).'; explosions at the Crimean Bridge at 3:38 am Fri, Aksyonov confirms, rail traffic halted for several hours, no comment from Ukraine's military (Kyiv Independent); 192 drones, 153 stopped (Ukrinform); 5 killed, 46+ hurt incl. 3 children in a day (Kyiv Independent). "
             "Today in history: 19 Dec 1843, Dickens publishes A Christmas Carol: six weeks of writing, night walks of 15–20 miles, 6,000 copies sold out by Christmas Eve, five shillings, about £230 earned at first; Bob Cratchit was Tiny Tim's 'blood horse' all the way from church (Library of Congress, History Today, Penguin, OUP, Project Gutenberg). "
             "Good news: Roslyn Hansford (81, Cairns), great-grandmother of five, walks 132 km to Everest Base Camp (5,364 m) in October, perhaps the oldest woman to do it: 'Some people think it's a bit of a stupid thing to do at that age but it was wonderful.' (ABC 16 Dec). "
             "Grammar of the day: separable verbs. Exam ear: a phone message from a friend. Every line in English, then German; then all the German again. "
             "Sources: Bureau of Meteorology; ABC; SBS; J-Wire; Australian Jewish News; InDaily Qld; Spectator Australia; Gulf News; The New Arab; GV Wire; Kyiv Independent; Ukrinform; Library of Congress; History Today; Penguin; OUP Blog; Project Gutenberg."),
 "lines": L,
}

# target words: no card first answered on the 4 am days 18–19 Dec (his last answer 17 Dec 22:15), so his most missed cards of the last 7 days.
TARGETS = {
 "die Sorge": r"\bsorgen?\b", "sonst": r"\bsonst\b", "wahr": r"\bwahr\b", "vorbei": r"\bvorbei\b", "sich erinnern": r"\berinner(n|t)\b",
 "der Fehler": r"\bfehler\b", "reichen": r"\b(reichen|reicht|gereicht)\b", "ziehen": r"\bzieh(en|t)\b", "Bis gleich!": r"\bbis gleich\b",
 "Was darf es sein?": r"was darf es sein", "ist geworden": r"\bgeworden\b", "einkaufen": r"\beinkaufen\b|\bkauf(en|e|t)\b[^.?!]* ein\b",
 "zeigen": r"\bzeig(en|t)\b", "weit": r"\bweit\b", "natürlich": r"\bnatürlich\b", "der Erfolg": r"\berfolg\b", "feiern": r"\bfeier(n|t)\b",
 "versuchen": r"\bversuch(en|t)\b", }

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
