# Ex Ōre Equī · Deutsch · Dienstag 22 Dezember 2026. Free voices (Jenny + Thorsten). English → German on every line, then all the German again.
# Level: from 11 Dec = A2 (wenn, relative clauses, werden future). Grammar of the day (Tuesday): weil + the verb at the end.
# Sources (read 22 Dec 2026, early morning, Canberra): see the job summary.
import json, re
L = []
def en(t): L.append(['en', t])
def p1(t): L.append(['p1', t])
def pl(e, t): L.append(['pl', e, t])
def spl(e, t): L.append(['spl', e, t])
def p1pl(e, t): L.append(['p1pl', e, t])

# ---------------- opening ----------------
spl("Hello, listeners. This is the news, straight from the horse's mouth.", "Hallo, liebe Hörer. Hier sind die Nachrichten, direkt vom Pferd.")
pl("Today is Tuesday, the twenty-second of December, 2026. In three days it is Christmas.", "Heute ist Dienstag, der zweiundzwanzigste Dezember zweitausendsechsundzwanzig. In drei Tagen ist Weihnachten.")
pl("First the weather. Then Australia: hackers, cricket and an opinion.", "Zuerst das Wetter. Dann Australien: Hacker, Kricket und eine Meinung.")
pl("Then the world, history, and a snowplough in a winter storm.", "Dann die Welt, die Geschichte und ein Schneepflug im Wintersturm.")

# ---------------- weather ----------------
en("Weather. Canberra: 15 to 35, sunny. Wednesday 19 to 29, storms.")
spl("The weather.", "Das Wetter.")
pl("Today in Canberra: sun, sun, sun. In the morning fifteen degrees, in the afternoon thirty-five degrees.", "Heute in Canberra: Sonne, Sonne, Sonne. Am Morgen fünfzehn Grad, am Nachmittag fünfunddreißig Grad.")
pl("Rain: zero per cent. Wind from the north. The fire danger is high.", "Regen: null Prozent. Wind aus dem Norden. Die Feuergefahr ist hoch.")
pl("Tomorrow, Wednesday: nineteen to twenty-nine degrees. Rain: ninety-five per cent, and from about eleven o'clock thunderstorms. Then the heat is over.", "Morgen, am Mittwoch: neunzehn bis neunundzwanzig Grad. Regen: fünfundneunzig Prozent, und ab etwa elf Uhr Gewitter. Dann ist die Hitze vorbei.")
pl("In Sydney twenty-nine degrees and sun. In Melbourne forty-one degrees and mostly sun.", "In Sydney neunundzwanzig Grad und Sonne. In Melbourne einundvierzig Grad und meistens Sonne.")
pl("In Brisbane twenty-eight degrees, showers and a thunderstorm. In Perth twenty-nine degrees and sun.", "In Brisbane achtundzwanzig Grad, Schauer und ein Gewitter. In Perth neunundzwanzig Grad und Sonne.")
pl("In Adelaide thirty-nine degrees and later probably a thunderstorm. In Hobart also thirty-nine degrees, and perhaps a thunderstorm. In Darwin thirty-four degrees and showers.", "In Adelaide neununddreißig Grad und später wahrscheinlich ein Gewitter. In Hobart auch neununddreißig Grad und vielleicht ein Gewitter. In Darwin vierunddreißig Grad und Schauer.")
pl("Today the horse stands in the shade and waits for the rain. Tomorrow the rain comes. Then it stands in the stable and waits for the sun. The horse is never satisfied. That is true.", "Heute steht das Pferd im Schatten und wartet auf den Regen. Morgen kommt der Regen. Dann steht es im Stall und wartet auf die Sonne. Das Pferd ist nie zufrieden. Das ist wahr.")

# ---------------- Australia: hackers ----------------
en("Australia. Hackers everywhere: today the national cabinet meets.")
spl("Australia.", "Australien.")
pl("Yesterday we said: more than twelve big companies in two weeks. Today the broadcaster ABC says: more than fifty big companies in one month.", "Gestern haben wir gesagt: Mehr als zwölf große Firmen in zwei Wochen. Heute sagt der Sender ABC: mehr als fünfzig große Firmen in einem Monat.")
pl("That is why the national cabinet meets today: the prime minister and the premiers of all the states. Online, of course.", "Deshalb trifft sich heute das Nationale Kabinett: der Premierminister und die Premiers von allen Bundesstaaten. Natürlich online.")
pl("And Chris Minns from New South Wales says: we are worried about it.", "Und Chris Minns aus New South Wales sagt: Wir machen uns darüber Sorgen.")
pl("The opposition says: there were many warnings. And the newspaper SMH writes: since 2024 at least nine audit reports have found mistakes.", "Die Opposition sagt: Es gab viele Warnungen. Und die Zeitung SMH schreibt: Seit zweitausendvierundzwanzig haben mindestens neun Prüfberichte Fehler gefunden.")
pl("The shadow minister for cyber security, Aaron Violi, says: the government has sat on its hands.", "Der Schattenminister für Cybersicherheit, Aaron Violi, sagt: Die Regierung hat die Hände in den Schoß gelegt.")
pl("And Woolworths? The boss, Amanda Bardwell, says: perhaps customers can only order online again at Easter.", "Und Woolworths? Die Chefin Amanda Bardwell sagt: Vielleicht können die Kunden erst zu Ostern wieder online bestellen.")
pl("The horse needs no password. It has a door, a lock and a goat that sees everything. So far no hacker has beaten the goat.", "Das Pferd braucht kein Passwort. Es hat eine Tür, ein Schloss und eine Ziege, die alles sieht. Bis jetzt hat noch kein Hacker die Ziege besiegt.")

# ---------------- Australia: cricket ----------------
en("Cricket: New Zealand beats Australia in Adelaide by 77 runs.")
spl("Sport.", "Sport.")
pl("Yesterday, in Adelaide: Australia's target was three hundred and fifty-one runs.", "Gestern in Adelaide: Das Ziel für Australien waren dreihunderteinundfünfzig Runs.")
pl("For a long time it went well. Australia stood at two hundred and twenty-three runs for three wickets.", "Lange lief es gut. Australien stand bei zweihundertdreiundzwanzig Runs für drei Wickets.")
pl("Then a run-out: Glenn Phillips got Cameron Green. After that almost nothing worked any more.", "Dann ein Run-out: Glenn Phillips hat Cameron Green erwischt. Danach ging fast nichts mehr.")
pl("At the end: two hundred and seventy-three runs. New Zealand won by seventy-seven runs.", "Am Ende: zweihundertdreiundsiebzig Runs. Neuseeland hat mit siebenundsiebzig Runs gewonnen.")
pl("It is New Zealand's first Test win in Australia since 2011.", "Es ist der erste Testsieg von Neuseeland in Australien seit zweitausendelf.")
pl("Nearly forty degrees, and eleven men run after a small ball all day. A horse of course only runs after a carrot. And only in the morning.", "Fast vierzig Grad, und elf Männer laufen den ganzen Tag hinter einem kleinen Ball her. Ein Pferd läuft natürlich nur hinter einer Karotte her. Und auch nur am Morgen.")
pl("New Zealand now leads the series one to nil. There are still two Tests. Good luck, Australia!", "Neuseeland führt jetzt in der Serie eins zu null. Es gibt noch zwei Tests. Viel Glück, Australien!")

# ---------------- opinion ----------------
en("Opinion: John Humphreys, The Spectator Australia.")
spl("Now: an opinion.", "Jetzt: eine Meinung.")
pl("This is the opinion of John Humphreys in The Spectator Australia. The title: the government raises taxes and calls it saving.", "Das ist die Meinung von John Humphreys in The Spectator Australia. Der Titel: Die Regierung erhöht die Steuern und nennt es Sparen.")
pl("Do you remember? The government says: we are saving thirteen billion dollars over four years.", "Erinnern Sie sich? Die Regierung sagt: Wir sparen dreizehn Milliarden Dollar über vier Jahre.")
pl("Just a moment! He looked in the tables. Something else stood there: almost sixteen billion more income, above all from taxes. And two point six billion more spending.", "Moment mal! Er hat in die Tabellen geschaut. Dort stand etwas anderes: fast sechzehn Milliarden mehr Einnahmen, vor allem aus Steuern. Und zwei Komma sechs Milliarden mehr Ausgaben.")
pl("His sentence: their so-called savings all come from higher taxes.", "Sein Satz: Ihre sogenannten Einsparungen kommen alle aus höheren Steuern.")
pl("More taxes, more spending. Anything else?", "Mehr Steuern, mehr Ausgaben. Sonst noch etwas?")
pl("Humphreys says: here the word saving is a mistake. His last sentence is short: they failed.", "Humphreys sagt: Hier ist das Wort Sparen ein Fehler. Sein letzter Satz ist kurz: Sie haben versagt.")
pl("The farmer says: I am saving. Then he takes two apples away from the horse. That is not saving, says the horse. That is theft.", "Der Bauer sagt: Ich spare. Dann nimmt er dem Pferd zwei Äpfel weg. Das ist kein Sparen, sagt das Pferd. Das ist Diebstahl.")

# ---------------- Iran ----------------
en("Iran: two more ships hit in Hormuz. Eisenkot meets Trump today.")
spl("The world. First, Iran.", "Die Welt. Zuerst der Iran.")
pl("Yesterday we said: a drone has hit a tanker off Iraq. Today: all twenty-one sailors on board are safe.", "Gestern haben wir gesagt: Eine Drohne hat vor dem Irak einen Tanker getroffen. Heute: Alle einundzwanzig Seeleute an Bord sind in Sicherheit.")
pl("But on Sunday night projectiles hit two more ships in the Strait of Hormuz: a tanker and a cargo ship.", "Aber am Sonntag in der Nacht haben Geschosse in der Straße von Hormus noch zwei Schiffe getroffen: einen Tanker und ein Frachtschiff.")
pl("On the cargo ship there was a fire. Luckily nobody is hurt. And who fired? On Monday nobody knew.", "Auf dem Frachtschiff hat es gebrannt. Zum Glück ist niemand verletzt. Und wer hat geschossen? Das wusste am Montag niemand.")
pl("The American military, CENTCOM, says: the blockade is ironclad. It has turned away one hundred and seventy-four ships.", "Das amerikanische Militär, CENTCOM, sagt: Die Blockade ist eisern. Es hat hundertvierundsiebzig Schiffe umgeleitet.")
pl("And Iran? Foreign minister Araghchi says: no one in Iran will kneel before the enemy.", "Und der Iran? Außenminister Araghtschi sagt: Niemand im Iran wird vor dem Feind knien.")
pl("Nobody kneels. A horse does not like to kneel either, by the way. Only once did one kneel before a king. The king had no carrot with him. A big mistake.", "Niemand kniet. Ein Pferd kniet übrigens auch nicht gern. Nur einmal hat eins vor einem König gekniet. Der König hatte keine Karotte dabei. Ein großer Fehler.")
pl("And oil? On Monday a barrel of Brent cost about ninety dollars.", "Und das Öl? Am Montag hat ein Barrel Brent rund neunzig Dollar gekostet.")
pl("And today Trump meets the Israeli prime minister Eisenkot, in Florida at four in the afternoon. For us that is Wednesday morning, at about eight o'clock.", "Und heute trifft Trump den israelischen Premierminister Eisenkot, in Florida um vier Uhr nachmittags. Bei uns ist das Mittwochmorgen, um etwa acht Uhr.")

# ---------------- USA ----------------
en("Washington: no defence bill this year.")
spl("And America.", "Und Amerika.")
pl("Yesterday we said: the Democrats have stopped the big defence bill. Today: this year there will be no new vote.", "Gestern haben wir gesagt: Die Demokraten haben das große Verteidigungsgesetz gestoppt. Heute: In diesem Jahr gibt es keine neue Abstimmung.")
pl("The Senate has no more session days. So it is over: for sixty-five years there was this bill every year. Not this year.", "Der Senat hat keine Sitzungstage mehr. Also ist es vorbei: Fünfundsechzig Jahre lang gab es jedes Jahr dieses Gesetz. Dieses Jahr nicht.")
pl("Trump writes: the Democrats have given Iran a hope certificate. Iran is losing badly.", "Trump schreibt: Die Demokraten haben dem Iran ein Hoffnungszertifikat gegeben. Der Iran verliert schwer.")
pl("A hope certificate. The horse has one too. Every morning it hopes for oats. The certificate hangs in the stable. There are no oats for it.", "Ein Hoffnungszertifikat. Das Pferd hat auch eins. Jeden Morgen hofft es auf Hafer. Das Zertifikat hängt im Stall. Hafer gibt es dafür keinen.")

# ---------------- Ukraine ----------------
en("Ukraine: trains on the Crimean Bridge again.")
spl("Now Ukraine.", "Jetzt die Ukraine.")
pl("Yesterday we said: on the Crimean Bridge no trains are running any more. Today: since Monday trains are running again, says Russia.", "Gestern haben wir gesagt: Auf der Krim-Brücke fahren keine Züge mehr. Heute: Seit Montag fahren wieder Züge, sagt Russland.")
pl("But only the local trains. The long-distance trains go by ferry.", "Aber nur die Nahverkehrszüge. Die Fernzüge fahren mit der Fähre.")
pl("A long train on a ferry. A horse once went on a ferry too. It was very seasick. It does not like to talk about it.", "Ein langer Zug auf einer Fähre. Ein Pferd ging auch einmal auf eine Fähre. Es war sehr seekrank. Es spricht nicht gern darüber.")
pl("In the night to Monday Russia sent one hundred and twenty-six drones. By half past seven in the morning the air defence had stopped one hundred and one of them.", "In der Nacht zum Montag hat Russland hundertsechsundzwanzig Drohnen geschickt. Bis halb acht am Morgen hat die Luftabwehr hunderteins davon gestoppt.")
pl("In one day six people died and twenty-six were hurt, above all in Zaporizhzhia.", "An einem Tag sind sechs Menschen gestorben, und sechsundzwanzig waren verletzt, vor allem in Saporischschja.")
pl("And the ceasefire? Kremlin spokesman Peskov says: Moscow knows nothing about a longer ceasefire.", "Und der Waffenstillstand? Kreml-Sprecher Peskow sagt: Moskau weiß nichts von einem längeren Waffenstillstand.")
pl("So there are only the three short breaks, the first from the twenty-fourth of December, the last until the eighth of January. Then it is over.", "Es gibt also nur die drei kurzen Pausen, die erste ab dem vierundzwanzigsten Dezember, die letzte bis zum achten Januar. Dann ist es vorbei.")

# ---------------- today in history ----------------
en("Today in history: 22 December 1989, the Brandenburg Gate.")
spl("Today in history.", "Heute in der Geschichte.")
pl("The twenty-second of December 1989. Berlin. It is raining, but more than one hundred thousand people are standing at the Brandenburg Gate.", "Der zweiundzwanzigste Dezember neunzehnhundertneunundachtzig. Berlin. Es regnet, aber mehr als hunderttausend Menschen stehen am Brandenburger Tor.")
pl("Everybody knew this gate. But for twenty-eight years nobody went through it.", "Jeder kannte dieses Tor. Aber achtundzwanzig Jahre lang ging niemand hindurch.")
pl("Since the thirteenth of August 1961 it stood right at the Wall, between East and West.", "Seit dem dreizehnten August neunzehnhunderteinundsechzig stand es direkt an der Mauer, zwischen Ost und West.")
pl("On this day two men opened a new crossing at the gate. The man from the West was Chancellor Helmut Kohl. The man from the East was called Hans Modrow.", "An diesem Tag haben zwei Männer am Tor einen neuen Übergang geöffnet. Der Mann aus dem Westen war Bundeskanzler Helmut Kohl. Der Mann aus dem Osten hieß Hans Modrow.")
pl("Kohl said: we want peace, we want freedom.", "Kohl hat gesagt: Wir wollen Frieden, wir wollen Freiheit.")
pl("On top of the gate there are four horses, by the way. For twenty-eight years they looked to the East. They never complained. They are made of copper.", "Oben auf dem Tor stehen übrigens vier Pferde. Achtundzwanzig Jahre lang haben sie nach Osten geschaut. Sie haben sich nie beschwert. Sie sind aus Kupfer.")

# ---------------- good news ----------------
en("Good news: a snowplough for a newborn baby.")
spl("And now, a good piece of news.", "Und jetzt eine gute Nachricht.")
pl("Montpelier, in the US state of Idaho, on the twentieth of November. A baby was born. Her name is Amaya Faith.", "Montpelier, im US-Bundesstaat Idaho, am zwanzigsten November. Ein Baby ist zur Welt gekommen. Es heißt Amaya Faith.")
pl("Amaya had to go to another hospital for special care. But outside there was a winter storm, and the road was dangerous.", "Amaya musste für besondere Pflege in ein anderes Krankenhaus. Aber draußen war ein Wintersturm, und die Straße war gefährlich.")
pl("So a colleague asked the snowplough driver Deloy Kunz for help. Kunz waited at the hospital.", "Also hat ein Kollege den Schneepflugfahrer Deloy Kunz um Hilfe gebeten. Kunz hat am Krankenhaus gewartet.")
pl("Then Kunz sat in his snowplough, in front of the ambulance. He cleared the road. Fifty miles, that is about eighty kilometres.", "Dann saß Kunz in seinem Schneepflug, vor dem Krankenwagen. Er hat die Straße freigemacht. Fünfzig Meilen, das sind rund achtzig Kilometer.")
pl("Everything went well. Amaya was in intensive care for eleven days. Now she is at home.", "Alles lief gut. Amaya war elf Tage auf der Intensivstation. Jetzt ist sie zu Hause.")
pl("Kunz says: I don't really think that I am a hero.", "Kunz sagt: Ich glaube nicht wirklich, dass ich ein Held bin.")
pl("In the old days a horse ran in front of the sleigh through the snow. Afterwards it always wanted applause and a carrot. And Kunz? He does not even think that he is a hero.", "Früher lief ein Pferd vor dem Schlitten durch den Schnee. Danach wollte es immer Applaus und eine Karotte. Und Kunz? Er glaubt nicht einmal, dass er ein Held ist.")

# ---------------- grammar of the day: weil + verb at the end ----------------
spl("The grammar of the day.", "Die Grammatik des Tages.")
en("Pattern of the day: after weil (because), the verb goes to the very end.")
pl("Woolworths is offline, because hackers have attacked.", "Woolworths ist offline, weil Hacker angegriffen haben.")
pl("New Zealand is happy, because it won in Adelaide.", "Neuseeland ist glücklich, weil es in Adelaide gewonnen hat.")
pl("There is no defence bill, because the Democrats said no.", "Es gibt kein Verteidigungsgesetz, weil die Demokraten Nein gesagt haben.")
pl("The people were happy, because the gate was open again.", "Die Menschen waren glücklich, weil das Tor wieder offen war.")
pl("The snowplough drove in front, because the road was full of snow.", "Der Schneepflug ist vorne gefahren, weil die Straße voller Schnee war.")
pl("Amaya is at home, because everything went well.", "Amaya ist zu Hause, weil alles gut gelaufen ist.")
pl("Next comes the exam ear. See you in a moment!", "Danach kommt der Hörtest. Bis gleich!")

# ---------------- Hörtest (exam ear) ----------------
spl("The exam ear.", "Der Hörtest.")
en("Exam ear. German only, one time. An announcement at the airport. Listen for the time.")
pl("Listen carefully. Afterwards comes a question. Let's go!", "Hören Sie gut zu. Nachher kommt eine Frage. Los geht's!")
p1("Achtung, eine Durchsage für alle Fluggäste nach Berlin.")
p1("Ihr Flug startet heute nicht um zehn Uhr, sondern erst um zwanzig nach elf.")
p1("Bitte gehen Sie zu Gate zwölf, nicht zu Gate acht.")
p1("Im Café neben Gate zwölf bekommen Sie einen Kaffee für nur zwei Euro. Natürlich gibt es dort auch Tee.")
p1("Wir wünschen Ihnen einen guten Flug und schöne Feiertage!")
pl("Question: when does the flight to Berlin leave?", "Frage: Wann startet der Flug nach Berlin?")
pl("Answer: at twenty past eleven, not at ten. Were you right?", "Antwort: um zwanzig nach elf, nicht um zehn. Hatten Sie recht?")

# ---------------- recap ----------------
spl("In short.", "Kurz gesagt.")
pl("The hackers do not stop. Today the national cabinet meets.", "Die Hacker hören nicht auf. Heute trifft sich das Nationale Kabinett.")
pl("Projectiles have hit two more ships in the Strait of Hormuz. Today Trump meets Eisenkot.", "In der Straße von Hormus haben Geschosse noch zwei Schiffe getroffen. Heute trifft Trump Eisenkot.")
pl("In 1989 the Brandenburg Gate was open again. And Amaya is at home. Luckily!", "Neunzehnhundertneunundachtzig war das Brandenburger Tor wieder offen. Und Amaya ist zu Hause. Zum Glück!")

# ---------------- words of the day ----------------
spl("The words of the day. Let's go!", "Die Wörter des Tages. Los geht's!")
pl("the worry", "die Sorge")
pl("We are worried about it.", "Wir machen uns darüber Sorgen.")
pl("true", "wahr")
pl("The horse is never satisfied. That is true.", "Das Pferd ist nie zufrieden. Das ist wahr.")
pl("Just a moment!", "Moment mal!")
pl("Just a moment! He looked in the tables.", "Moment mal! Er hat in die Tabellen geschaut.")
pl("Anything else?", "Sonst noch etwas?")
pl("More taxes, more spending. Anything else?", "Mehr Steuern, mehr Ausgaben. Sonst noch etwas?")
pl("Good luck!", "Viel Glück!")
pl("There are still two Tests. Good luck, Australia!", "Es gibt noch zwei Tests. Viel Glück, Australien!")
pl("See you in a moment!", "Bis gleich!")
pl("Next comes the exam ear. See you in a moment!", "Danach kommt der Hörtest. Bis gleich!")
pl("knew (a fact)", "wusste")
pl("Who fired? On Monday nobody knew.", "Wer hat geschossen? Das wusste am Montag niemand.")
pl("knew (a person or a place)", "kannte")
pl("Everybody knew this gate.", "Jeder kannte dieses Tor.")
pl("was called", "hieß")
pl("The man from the East was called Hans Modrow.", "Der Mann aus dem Osten hieß Hans Modrow.")
pl("sat", "saß")
pl("Kunz sat in his snowplough, in front of the ambulance.", "Kunz saß in seinem Schneepflug, vor dem Krankenwagen.")

# ---------------- close ----------------
pl("That was the news, straight from the horse's mouth. Goodbye, listeners. See you tomorrow.", "Das waren die Nachrichten, direkt vom Pferd. Auf Wiederhören, liebe Hörer. Bis morgen.")
p1pl("Now everything again, in German only.", "Jetzt alles noch einmal, nur auf Deutsch.")

JOB = "jobs/0122-news-2026-12-22.json"
job = {
 "type": "news", "lang": "de", "voice_de": "de_DE-thorsten-medium", "speed_de": 1.0,
 "date": "2026-12-22", "music": "v5",
 "title": "Ex Ōre Equī · Deutsch · Dienstag (Tue 22 Dec 2026)",
 "summary": ("Canberra: 15–35°, sunny, rain 0%, N–NW winds, fire danger High; Wednesday 19–29°, 95% rain, storms from about 11 am (BOM, issued 5:11 am Tue). "
             "Sydney 29 (sunny), Melbourne 41 (mostly sunny), Brisbane 28 (showers, storm), Perth 29 (sunny), Adelaide 39 (storm later; Monday's issue), Hobart 39 (shower or two, possible storm), Darwin 34 (showers) (BOM place pages). "
             "Australia: virtual national cabinet today on cyber attacks and AI, more than 50 major businesses hit in a month; Malinauskas: 'this is now looking like a new normal'; Minns: 'We are concerned about it' (ABC, 22 Dec); at least 9 audit reports since 2024 found failings; shadow cyber minister Aaron Violi: 'the government has sat on their hands' (SMH via HeadTopics); Woolworths online offline since 8 Dec, probe closing in on the hacker (court documents), Bardwell: ordering perhaps not until 'as late as Easter' (The Nightly, 21 Dec). "
             "Cricket: New Zealand beat Australia by 77 runs in Adelaide (Australia 273 chasing 351; from 223-3; Phillips ran out Green), first Test win in Australia since 2011, NZ lead 1-0; Smith captain for the injured Cummins (Al Jazeera, Vavel, 21 Dec). "
             "Opinion: John Humphreys, 'Government raises tax and calls it savings' (The Spectator Australia, 22 Dec): $13b 'savings' = +$15.9b revenue minus +$2.6b spending; 145 decisions, 118 up, 27 down; 'Their so-called savings all come from higher tax revenue'; 'They failed.' "
             "Iran: all 21 Indian crew on SHT2 safe (Gulf News); UKMTO: unknown projectiles hit a tanker and a bulk carrier in Hormuz on Sunday night, fire on the bulk carrier, no casualties, nobody claimed it; CENTCOM 'ironclad blockade', 174 vessels redirected; Rubio: 'The only oil that's not getting out of the Middle East now is Iranian oil'; Araghchi: 'No one in Iran will kneel before the enemy' (Al Jazeera, 21 Dec); IRGC deputy commander Izadi: measures to break the blockade 'will be carried out at the appropriate time' (IranWire); Brent ~$90 Monday (Reuters via Yahoo, The Edge); Eisenkot meets Trump at Mar-a-Lago Tue 4 pm local, 'the main issue on the agenda is Iran' (Times of Israel, Asharq Al-Awsat). "
             "USA: no new NDAA vote this year, no more Senate session days, the 65-year streak ends, new Congress 3 Jan (The Defense Post); Trump: Democrats gave Iran a 'hope certificate', 'Iran is losing badly', 'This move will cost us time and lives', 'We will WIN regardless' (The Hill via Yahoo). "
             "Ukraine: Kerch Bridge rail traffic resumed Monday, long-distance trains by ferry (AP via KSAT); 126 drones, 101 stopped by 7:30 am; 6 dead and 26 hurt in a day, Zaporizhzhia worst hit (Kyiv Independent); Peskov: Moscow 'knows nothing' about a truce past 8 Jan (NV); Pope Leo XIV: 'that the guns will truly fall silent' (Kyiv Independent). "
             "Today in history: 22 Dec 1989, Kohl and Modrow open a crossing at the Brandenburg Gate, more than 100,000 people, rain; 'Wir wollen Frieden, wir wollen Freiheit' (Bundesregierung, Deutsche Kinemathek, Chronik der Wende). "
             "Good news: snowplough driver Deloy Kunz clears 50 miles ahead of the ambulance for newborn Amaya Faith (Montpelier, Idaho; 11 days in NICU; 'I don't really think I am a hero') (Sunny Skyz / ABC4, 15 Dec). "
             "Grammar of the day: weil + the verb at the end. Exam ear: an airport announcement. Every line in English, then German; then all the German again."),
 "lines": L,
}

# target words: NO card first answered on the 4 am days 21–22 Dec (his last answer 17 Dec 22:15), so his most missed cards of the last 7 days.
TARGETS = {
 "die Sorge": r"\bsorgen?\b", "wahr": r"\bwahr\b", "vorbei": r"\bvorbei\b", "wusste": r"\bwusste\b", "lief": r"\blief\b", "hieß": r"\bhieß\b",
 "kannte": r"\bkannte\b", "saß": r"\bsaß\b", "stand": r"\bstand\b", "ging": r"\bging\b", "der Fehler": r"\bfehler\b",
 "Moment mal!": r"\bmoment mal\b", "Viel Glück!": r"\bviel glück\b", "natürlich": r"\bnatürlich\b", "Sonst noch etwas?": r"\bsonst noch etwas\b", "Bis gleich!": r"\bbis gleich\b", }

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
