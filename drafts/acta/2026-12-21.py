# Ex Ōre Equī · Deutsch · Montag 21 Dezember 2026. Free voices (Jenny + Thorsten). English → German on every line, then all the German again.
# Level: from 11 Dec = A2 (wenn, relative clauses, werden future). Grammar of the day (Monday): er / sie / es + -t (and ist, hat).
# Sources (read 21 Dec 2026, early morning, Canberra): see the job summary.
import json, re
L = []
def en(t): L.append(['en', t])
def p1(t): L.append(['p1', t])
def pl(e, t): L.append(['pl', e, t])
def spl(e, t): L.append(['spl', e, t])
def p1pl(e, t): L.append(['p1pl', e, t])

# ---------------- opening ----------------
spl("Hello, listeners. This is the news, straight from the horse's mouth.", "Hallo, liebe Hörer. Hier sind die Nachrichten, direkt vom Pferd.")
pl("Today is Monday, the twenty-first of December, 2026. In four days it is Christmas.", "Heute ist Montag, der einundzwanzigste Dezember zweitausendsechsundzwanzig. In vier Tagen ist Weihnachten.")
pl("First the weather. Then Australia: Bondi, hackers before Christmas, and an opinion.", "Zuerst das Wetter. Dann Australien: Bondi, Hacker vor Weihnachten und eine Meinung.")
pl("Then the world, history, and an otter in an aeroplane.", "Dann die Welt, die Geschichte und ein Otter im Flugzeug.")

# ---------------- weather ----------------
en("Weather. Canberra: 13 to 34, sunny. Tuesday 17 to 36.")
spl("The weather.", "Das Wetter.")
pl("Today in Canberra: a lot of sun. In the morning thirteen degrees, in the afternoon thirty-four degrees.", "Heute in Canberra: viel Sonne. Am Morgen dreizehn Grad, am Nachmittag vierunddreißig Grad.")
pl("Rain: only five per cent. Little wind.", "Regen: nur fünf Prozent. Wenig Wind.")
pl("Tomorrow, Tuesday: seventeen to thirty-six degrees. On Wednesday thunderstorms come, and then the heat is over.", "Morgen, am Dienstag: siebzehn bis sechsunddreißig Grad. Am Mittwoch kommen Gewitter, und dann ist die Hitze vorbei.")
pl("In Sydney twenty-seven degrees and sun. In Melbourne thirty-six degrees, and tomorrow even forty-one.", "In Sydney siebenundzwanzig Grad und Sonne. In Melbourne sechsunddreißig Grad, und morgen sogar einundvierzig.")
pl("In Brisbane twenty-four degrees and rain. In Perth twenty-six degrees, in the morning perhaps showers.", "In Brisbane vierundzwanzig Grad und Regen. In Perth sechsundzwanzig Grad, am Morgen vielleicht Schauer.")
pl("In Adelaide forty degrees and sun. In Hobart twenty-four degrees and sun. In Darwin thirty-three degrees and thunderstorms.", "In Adelaide vierzig Grad und Sonne. In Hobart vierundzwanzig Grad und Sonne. In Darwin dreiunddreißig Grad und Gewitter.")
pl("At eight o'clock in the evening the sun is still shining on the stable. The horse says to it: off to bed! But the sun does not listen. The horse doesn't care. It sleeps standing up.", "Um acht Uhr abends scheint die Sonne immer noch auf den Stall. Das Pferd sagt zu ihr: Ab ins Bett! Aber die Sonne hört nicht zu. Dem Pferd ist das egal. Es schläft im Stehen.")

# ---------------- Australia: Bondi ----------------
en("Australia. A Labor assistant minister on Bondi: 'We should have done more.'")
spl("Australia.", "Australien.")
pl("Do you remember? On Friday the big report on the attack in Bondi came out.", "Erinnern Sie sich? Am Freitag ist der große Bericht über den Anschlag in Bondi herausgekommen.")
pl("Today: an assistant minister admits mistakes. His name is Matt Thistlethwaite.", "Heute: Ein stellvertretender Minister gibt Fehler zu. Er heißt Matt Thistlethwaite.")
pl("He says, in short: before the attack we did not do enough. And there were mistakes with the police too.", "Er sagt sinngemäß: Vor dem Anschlag haben wir nicht genug gemacht. Und auch bei der Polizei hat es Fehler gegeben.")
pl("The opposition leader, Angus Taylor, has another worry. He says: not a single recommendation names Islamist extremism.", "Der Oppositionsführer Angus Taylor hat noch eine andere Sorge. Er sagt: Keine einzige Empfehlung nennt den islamistischen Extremismus.")
pl("And Prime Minister Albanese? He says: I am interested in results.", "Und Premierminister Albanese? Er sagt: Mich interessieren Ergebnisse.")
pl("The secret service, ASIO, is now getting three hundred and ten million dollars more.", "Der Geheimdienst ASIO bekommt jetzt dreihundertzehn Millionen Dollar mehr.")
pl("In the stable there is an old rule: you close the door while the horse is still there. When it has gone, it is too late.", "Im Stall gibt es eine alte Regel: Man schließt die Tür, wenn das Pferd noch da ist. Wenn es gegangen ist, ist es zu spät.")

# ---------------- Australia: hackers ----------------
en("Hackers before Christmas: Home Affairs and Aldi report attacks.")
spl("The hackers.", "Die Hacker.")
pl("The online shop of Woolworths still has problems. It will only work completely again in the new year.", "Der Online-Shop von Woolworths hat immer noch Probleme. Er wird erst im neuen Jahr wieder ganz funktionieren.")
pl("And who else has a worry? The Home Affairs department. After an incident it has switched off some online services.", "Und wer hat sonst noch eine Sorge? Das Innenministerium. Nach einem Vorfall hat es einige Online-Dienste abgeschaltet.")
pl("Aldi reports a problem too. And at Kmart it is about customers' names and email addresses. Luckily not about credit cards.", "Auch Aldi meldet ein Problem. Und bei Kmart geht es um Namen und E-Mail-Adressen von Kunden. Zum Glück nicht um Kreditkarten.")
pl("More than twelve big companies in two weeks. It is almost like a game: and now it's your turn!", "Mehr als zwölf große Firmen in zwei Wochen. Es ist fast wie ein Spiel: Und jetzt bist du dran!")
pl("The energy minister, Chris Bowen, says: of course you can buy what you want for Christmas. But nobody needs to hoard.", "Der Energieminister Chris Bowen sagt: Natürlich können Sie kaufen, was Sie für Weihnachten wollen. Aber niemand muss hamstern.")
pl("To hoard is 'hamstern' in German, because a hamster does that. The horse finds that unfair. It has been collecting hay for years, and nobody says: to horse.", "Es heißt hamstern, weil ein Hamster das macht. Das Pferd findet das unfair. Es sammelt seit Jahren Heu, und niemand sagt: pferden.")
pl("And how much do Australians want to spend at Christmas? On average one thousand three hundred and ninety-nine dollars, says the website Finder. Last year it was one thousand seven hundred and fifty.", "Und wie viel wollen die Australier an Weihnachten ausgeben? Im Durchschnitt tausenddreihundertneunundneunzig Dollar, sagt die Webseite Finder. Letztes Jahr waren es tausendsiebenhundertfünfzig.")

# ---------------- opinion ----------------
en("Opinion: Peter Smith in Quadrant: 'Leftism and Productivity Don't Mix'.")
spl("Now: an opinion.", "Jetzt: eine Meinung.")
pl("This is the opinion of Peter Smith in Quadrant. The title: Left-wing politics and productivity do not go together.", "Das ist die Meinung von Peter Smith in Quadrant. Der Titel: Linke Politik und Produktivität passen nicht zusammen.")
pl("Productivity means: how much does a person manage in one hour? Smith says: a country becomes rich through it.", "Produktivität heißt: Wie viel schafft ein Mensch in einer Stunde? Smith sagt: Davon wird ein Land reich.")
pl("His example: in 1952 a television had fifteen inches. Today it has seventy-five, and it is smart too.", "Sein Beispiel: Neunzehnhundertzweiundfünfzig hatte ein Fernseher fünfzehn Zoll. Heute hat er fünfundsiebzig, und klug ist er auch noch.")
pl("In America productivity has grown by two point two per cent a year since 1947. A great success.", "In Amerika ist die Produktivität seit neunzehnhundertsiebenundvierzig um zwei Komma zwei Prozent im Jahr gewachsen. Ein großer Erfolg.")
pl("And Australia? Smith writes: in one hour we manage less than we did four years ago.", "Und Australien? Smith schreibt: In einer Stunde schaffen wir weniger als vor vier Jahren.")
pl("He sees three reasons for it: taxes, rules and energy. His solution: the government should get out of the way.", "Er sieht drei Gründe dafür: Steuern, Regeln und Energie. Seine Lösung: Die Regierung soll aus dem Weg gehen.")
pl("In 1952 a horse ate grass. Today a horse eats grass. Productivity: plus zero per cent. But the grass tastes better than any television.", "Neunzehnhundertzweiundfünfzig hat ein Pferd Gras gefressen. Heute frisst ein Pferd Gras. Produktivität: plus null Prozent. Aber das Gras schmeckt besser als jeder Fernseher.")

# ---------------- Iran ----------------
en("Iran: a drone hits a tanker off Iraq. Rubio: not closer to a solution.")
spl("The world. First, Iran.", "Die Welt. Zuerst der Iran.")
pl("Yesterday we said: Iran closes the Strait of Hormuz, because of wind. Today: a drone has hit a tanker off Iraq.", "Gestern haben wir gesagt: Der Iran schließt die Straße von Hormus, wegen Wind. Heute: Eine Drohne hat vor dem Irak einen Tanker getroffen.")
pl("It was on Sunday, at five to two in the afternoon. Luckily nobody is hurt.", "Das war am Sonntag, um fünf vor zwei am Nachmittag. Zum Glück ist niemand verletzt.")
pl("Where did the drone come from? Nobody knows yet. It is the third such attack in less than a week.", "Woher ist die Drohne gekommen? Das weiß man noch nicht. Es ist der dritte Angriff dieser Art in weniger als einer Woche.")
pl("The Revolutionary Guard still talks about mines. Is that true? Jakob Larsen from the shipping association BIMCO says: the ships are not hitting mines.", "Die Revolutionsgarde spricht weiter von Minen. Ist das wahr? Jakob Larsen vom Schifffahrtsverband BIMCO sagt: Die Schiffe laufen nicht auf Minen.")
pl("The US secretary of state, Marco Rubio, was on Fox News. The question: are we closer to a solution? His answer: no.", "Der US-Außenminister Marco Rubio war bei Fox News. Die Frage: Sind wir näher an einer Lösung? Seine Antwort: Nein.")
pl("A politician who answers with one word. In shock, the horse's carrot fell out of its mouth. Then it ate it.", "Ein Politiker, der mit einem Wort antwortet. Dem Pferd ist vor Schreck die Karotte aus dem Maul gefallen. Dann hat es sie gefressen.")
pl("On Friday Trump said: in two weeks Iran will have no more oil. On Tuesday he meets the Israeli prime minister, Eisenkot.", "Trump hat am Freitag gesagt: In zwei Wochen hat der Iran kein Öl mehr. Am Dienstag trifft er den israelischen Premierminister Eisenkot.")

# ---------------- USA ----------------
en("Washington: the Democrats block the big defence bill, 56 to 42.")
spl("And America.", "Und Amerika.")
pl("The Democrats have stopped the big defence bill in the Senate. Fifty-six votes for it, forty-two against. It needed sixty.", "Die Demokraten haben im Senat das große Verteidigungsgesetz gestoppt. Sechsundfünfzig Stimmen dafür, zweiundvierzig dagegen. Nötig waren sechzig.")
pl("They wanted limits for the war against Iran. Since 1961 there has been such a bill every year.", "Sie wollten Grenzen für den Krieg gegen den Iran. Seit neunzehnhunderteinundsechzig gibt es jedes Jahr so ein Gesetz.")
pl("The vote was shortly after half past three, at night. In the stable there is only one law at this time: off to bed!", "Die Abstimmung war kurz nach halb vier, in der Nacht. Im Stall gibt es um diese Zeit nur ein Gesetz: Ab ins Bett!")

# ---------------- Ukraine ----------------
en("Ukraine: the Crimean Bridge is hit again. No more trains.")
spl("Now Ukraine.", "Jetzt die Ukraine.")
pl("Yesterday we said: on the Crimean Bridge the trains are running again. That is over. Ukraine has attacked again.", "Gestern haben wir gesagt: Auf der Krim-Brücke fahren die Züge wieder. Das ist vorbei. Die Ukraine hat wieder angegriffen.")
pl("Sergei Aksyonov runs Crimea for Russia. He talks about more than two hundred drones and missiles.", "Sergej Aksjonow leitet die Krim für Russland. Er spricht von mehr als zweihundert Drohnen und Raketen.")
pl("Ukraine's defence minister says: this bridge has only one right place: at the bottom of the Black Sea.", "Der ukrainische Verteidigungsminister sagt: Diese Brücke hat nur einen richtigen Platz: auf dem Grund vom Schwarzen Meer.")
pl("No train, no car. In earlier times somebody fetched a horse at such a moment. The horse hopes that nobody thinks of it.", "Kein Zug, kein Auto. Früher hat in so einem Moment jemand ein Pferd geholt. Das Pferd hofft, dass niemand daran denkt.")
pl("In the same night Russia sent three hundred and eleven drones. The air defence stopped two hundred and thirty of them.", "In derselben Nacht hat Russland dreihundertelf Drohnen geschickt. Die Luftabwehr hat zweihundertdreißig davon gestoppt.")
pl("Zelensky says: in one day at least four people died. Sixty-five people were hurt, among them two children.", "Selenskyj sagt: An einem Tag sind mindestens vier Menschen gestorben. Fünfundsechzig Menschen waren verletzt, darunter zwei Kinder.")
pl("And the long ceasefire? In three days it is the twenty-fourth of December. But there is still no yes from Moscow.", "Und der lange Waffenstillstand? In drei Tagen ist der vierundzwanzigste Dezember. Aber ein Ja aus Moskau gibt es immer noch nicht.")

# ---------------- today in history ----------------
en("Today in history: 21 December 1913, New York: the first crossword puzzle.")
spl("Today in history.", "Heute in der Geschichte.")
pl("The twenty-first of December 1913. In the newspaper New York World there is something new: a puzzle made of words.", "Der einundzwanzigste Dezember neunzehnhundertdreizehn. In der Zeitung New York World steht etwas Neues: ein Rätsel aus Wörtern.")
pl("The man who made it was called Arthur Wynne. He was from Liverpool.", "Der Mann, der es gemacht hat, hieß Arthur Wynne. Er war aus Liverpool.")
pl("The puzzle was called Word-Cross. A few weeks later somebody at the newspaper made a mistake. Then it was called Cross-Word. In German: Kreuzworträtsel.", "Das Rätsel hieß Word-Cross. Ein paar Wochen später hat jemand bei der Zeitung einen Fehler gemacht. Dann hieß es Cross-Word. Auf Deutsch: Kreuzworträtsel.")
pl("It was a huge success. But Wynne did not get rich from it.", "Es war ein riesiger Erfolg. Aber reich ist Wynne davon nicht geworden.")
pl("Now it's your turn! A clever, beautiful animal, five letters in German, and it starts with P. Many people write: Pudel, a poodle. That is a mistake.", "Jetzt sind Sie dran! Ein kluges, schönes Tier, fünf Buchstaben, und es fängt mit P an. Viele Leute schreiben: Pudel. Das ist ein Fehler.")

# ---------------- good news ----------------
en("Good news: Pinky Galaxy, the lost toy otter, flies home.")
spl("And now, a good piece of news.", "Und jetzt eine gute Nachricht.")
pl("Sophie is five years old and lives in Zap, in North Dakota. Only about two hundred and twenty people live there.", "Sophie ist fünf Jahre alt und wohnt in Zap, in North Dakota. Dort wohnen nur rund zweihundertzwanzig Menschen.")
pl("Sophie has a pink toy otter. Its name is Pinky Galaxy. And suddenly Pinky was gone.", "Sophie hat einen rosa Stoffotter. Er heißt Pinky Galaxy. Und plötzlich war Pinky weg.")
pl("At the beginning of December the mechanic Kolton Reis found him at Bismarck airport. But whose otter was it? Nobody knew.", "Anfang Dezember hat der Mechaniker Kolton Reis ihn am Flughafen in Bismarck gefunden. Aber wem gehörte der Otter? Das wusste niemand.")
pl("So Kolton put photos on the internet. Soon Sophie's parents got in touch. Now everybody knew: that is Pinky!", "Also hat Kolton Fotos ins Internet gestellt. Bald haben sich die Eltern von Sophie gemeldet. Jetzt wusste jeder: Das ist Pinky!")
pl("But first Pinky had to work. In the photos he drives a forklift and sits in the cockpit.", "Aber zuerst musste Pinky arbeiten. Auf den Fotos fährt er einen Gabelstapler und sitzt im Cockpit.")
pl("Then the pilot Lilly Paxton flew him home. She is twenty years old, and she paid for the flight herself.", "Dann hat die Pilotin Lilly Paxton ihn nach Hause geflogen. Sie ist zwanzig Jahre alt, und sie hat den Flug selbst bezahlt.")
pl("After forty-five minutes Pinky was there: with sunglasses and with a new mate, a teddy bear.", "Nach fünfundvierzig Minuten war Pinky da: mit einer Sonnenbrille und mit einem neuen Kumpel, einem Teddybären.")
pl("An otter without a driving licence is allowed to drive a forklift. The horse has been asking for years. The answer is always: no, mate.", "Ein Otter ohne Führerschein darf einen Gabelstapler fahren. Das Pferd fragt seit Jahren. Die Antwort ist immer: Nein, Kumpel.")

# ---------------- grammar of the day: er / sie / es + -t ----------------
spl("The grammar of the day.", "Die Grammatik des Tages.")
en("Pattern of the day: he, she, it. The verb ends in -t, or -et after d and t: er meldet. Some verbs also change their vowel: fahren, er fährt.")
pl("To live: this is Sophie. She lives in Zap.", "Wohnen: Das ist Sophie. Sie wohnt in Zap.")
pl("To report: Aldi reports a problem.", "Melden: Aldi meldet ein Problem.")
pl("To drive: the otter drives a forklift.", "Fahren: Der Otter fährt einen Gabelstapler.")
pl("To sleep and to eat: the horse sleeps, and then it eats.", "Schlafen und fressen: Das Pferd schläft, und dann frisst es.")
pl("To be and to have: Pinky is back, and he has a new mate.", "Sein und haben: Pinky ist zurück, und er hat einen neuen Kumpel.")

# ---------------- Hörtest (exam ear) ----------------
spl("The exam ear.", "Der Hörtest.")
en("Exam ear. German only, one time. An announcement in a department store. Listen for the time.")
pl("Listen carefully. Afterwards comes a question. Let's go!", "Hören Sie gut zu. Nachher kommt eine Frage. Los geht's!")
p1("Liebe Kundinnen und Kunden, wir haben im ersten Stock einen kleinen Teddybären gefunden.")
p1("Er trägt eine rote Jacke und sitzt jetzt bei uns an der Information.")
p1("Bitte holen Sie ihn heute ab. Wir schließen nicht um neun, sondern schon um Viertel vor neun.")
p1("Und noch ein Tipp: Im Café kostet ein Stück Kuchen heute nur zwei Euro achtzig.")
p1("Wir wünschen Ihnen schöne Weihnachten!")
pl("Question: when does the shop close today?", "Frage: Wann schließt das Geschäft heute?")
pl("Answer: at a quarter to nine, not at nine. Were you right?", "Antwort: um Viertel vor neun, nicht um neun. Hatten Sie recht?")

# ---------------- recap ----------------
spl("In short.", "Kurz gesagt.")
pl("An assistant minister admits mistakes: before Bondi the government did not do enough.", "Ein stellvertretender Minister gibt Fehler zu: Vor Bondi hat die Regierung nicht genug gemacht.")
pl("The hackers do not stop. Now Aldi and the Home Affairs department have a worry too.", "Die Hacker hören nicht auf. Jetzt haben auch Aldi und das Innenministerium eine Sorge.")
pl("A drone has hit a tanker off Iraq. Are we closer to a solution? Rubio says no.", "Eine Drohne hat vor dem Irak einen Tanker getroffen. Sind wir näher an einer Lösung? Rubio sagt nein.")
pl("On the Crimean Bridge no trains are running any more.", "Auf der Krim-Brücke fahren keine Züge mehr.")
pl("The crossword was first called Word-Cross. And Pinky is back home. Luckily!", "Das Kreuzworträtsel hieß zuerst Word-Cross. Und Pinky ist wieder zu Hause. Zum Glück!")

# ---------------- words of the day ----------------
spl("The words of the day. Let's go!", "Die Wörter des Tages. Los geht's!")
pl("the worry", "die Sorge")
pl("Who else has a worry?", "Wer hat sonst noch eine Sorge?")
pl("otherwise, else", "sonst")
pl("The door must be closed. Otherwise the horse is gone.", "Die Tür muss zu sein. Sonst ist das Pferd weg.")
pl("over", "vorbei")
pl("On Wednesday the heat is over.", "Am Mittwoch ist die Hitze vorbei.")
pl("true", "wahr")
pl("A hamster has its own verb. That is really true.", "Ein Hamster hat ein eigenes Verb. Das ist wirklich wahr.")
pl("knew", "wusste")
pl("Nobody knew whose otter it was.", "Niemand wusste, wem der Otter gehörte.")
pl("the success", "der Erfolg")
pl("The puzzle was a huge success.", "Das Rätsel war ein riesiger Erfolg.")
pl("all the same", "egal")
pl("The sun is still shining. The horse doesn't care.", "Die Sonne scheint noch. Dem Pferd ist das egal.")
pl("It's your turn!", "Du bist dran!")
pl("The horse says to the hamster: it's your turn!", "Das Pferd sagt zum Hamster: Du bist dran!")
pl("Off to bed!", "Ab ins Bett!")
pl("It is half past three at night. Off to bed!", "Es ist halb vier in der Nacht. Ab ins Bett!")

# ---------------- close ----------------
pl("That was the news, straight from the horse's mouth. Goodbye, listeners. See you tomorrow.", "Das waren die Nachrichten, direkt vom Pferd. Auf Wiederhören, liebe Hörer. Bis morgen.")
p1pl("Now everything again, in German only.", "Jetzt alles noch einmal, nur auf Deutsch.")

JOB = "jobs/0121-news-2026-12-21.json"
job = {
 "type": "news", "lang": "de", "voice_de": "de_DE-thorsten-medium", "speed_de": 1.0,
 "date": "2026-12-21", "music": "v5",
 "title": "Ex Ōre Equī · Deutsch · Montag (Mon 21 Dec 2026)",
 "summary": ("Canberra: 13–34°, mostly sunny, rain 5%, light winds; Tuesday 17–36°; Wednesday showers and storms, 19–30° (BOM, issued 5:00 am Mon). "
             "Sydney 27 (sunny), Melbourne 36 (Tue 41), Brisbane 24 (showers), Perth 26 (morning showers), Adelaide 40 (mostly sunny), Hobart 24 (mostly sunny), Darwin 33 (storms) (BOM suburb pages; Sydney and Melbourne from Sunday night's issue). "
             "Australia: assistant immigration minister Matt Thistlethwaite on Bondi: 'we all recognise that we should have done more', 'There were failings in terms of the police that were allocated to the event on the day' (The Nightly); Taylor: 'There is not a single recommendation in the report that mentions Islamist extremism. That is not good enough'; Albanese: 'What I'm interested in is outcomes'; $310m more for ASIO (ABC). "
             "Hackers: Home Affairs takes some online services offline (SBS), Aldi 'security incident', Kmart customers' names and emails, more than a dozen big brands in a fortnight, Bowen: 'Buy what you want for Christmas by all means, but there's no need for hoarding' (AAP via Yahoo); Finder: the average Australian plans to spend $1,399 this festive season, $1,750 last year (Drinks Digest). "
             "Opinion: Peter Smith, 'Leftism and Productivity Don't Mix' (Quadrant, 20 Dec): 'government generates increased productivity by getting out of the way'. "
             "Iran: a drone of unknown origin hits the tanker SHT2 in Iraqi waters on Sunday, 1:55 pm local, no casualties (AFP via Arab News; Reuters via gCaptain); BIMCO's Jakob Larsen: 'Ships are not hitting mines'; Rubio on Fox News, closer to a resolution? 'No' (Türkiye Today); Trump (Fri): 'In another two weeks, they have no oil', Eisenkot meeting on Tuesday (Breitbart). "
             "USA: the Senate blocks the defence bill 56–42 at 3:36 am Sun, 60 needed (Fox News, Fortune, Türkiye Today). "
             "Ukraine: the Crimean Bridge attacked again, rail traffic suspended, Aksyonov: over 200 drones and missiles; 311 Russian drones, 230 stopped (ABC News); defence minister Khmara: 'The only place where the Kerch Bridge truly belongs is at the bottom of the Black Sea' (political.org); at least 4 dead and 65 hurt in 24 hours, no positive signal from Moscow on one ceasefire (RFE/RL). "
             "Today in history: 21 Dec 1913, Arthur Wynne's 'Word-Cross' in the New York World, the first crossword (Guinness World Records, Smithsonian, biography.com). "
             "Good news: Pinky Galaxy, the toy otter of Sophie (5) of Zap, North Dakota, flies home with pilot Lilly Paxton (The Independent via AOL, 16 Dec). "
             "Grammar of the day: er / sie / es + -t. Exam ear: a department store announcement. Every line in English, then German; then all the German again."),
 "lines": L,
}

# target words: no card first answered on the 4 am days 20–21 Dec (his last answer 17 Dec 22:15), so his most missed cards of the last 7 days.
TARGETS = {
 "die Sorge": r"\bsorgen?\b", "sonst": r"\bsonst\b", "wahr": r"\bwahr\b", "vorbei": r"\bvorbei\b", "wusste": r"\bwusste\b", "hieß": r"\bhieß\b",
 "der Fehler": r"\bfehler\b", "der Kumpel": r"\bkumpel\b", "Ab ins Bett!": r"\bab ins bett\b", "davon": r"\bdavon\b", "der Erfolg": r"\berfolg\b",
 "Zum Glück!": r"\bzum glück\b", "egal": r"\begal\b", "Du bist dran!": r"\bdu bist dran\b|\bbist du dran\b", }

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
