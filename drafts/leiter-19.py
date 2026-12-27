# Ladder 19 · Deutsch: the first GERMAN ladder (27 Dec 2026). His ask: English -> German useful sentences as a dialogue,
# in pyramids; after every 20-40 sentences a short story with the same words; common words + his own card words; 30-60 min.
# F and M (the two speakers) = the same woman, Kerstin (27 Dec 16:28: the man cannot be heard on the iPhone speaker). Targets = his most missed cards, 14 days to 27 Dec.
# Kinds: ['en', English] | ['t', English, German, who] = title | ['p', English, German, who]
import json, re, collections, sys
L = []; PEAKS = []; W = 'F'
def en(t): L.append(['en', t])
def title(e, d): L.append(['t', e, d, 'M'])
def turn(who, text, peak):
    """one turn = one pyramid; peak = number (from 1) of the line that is said in the full dialogue"""
    rows = [[x.strip() for x in r.split('|')] for r in text.strip().split('\n')]
    for e, d in rows: L.append(['p', e, d, who])
    PEAKS.append(rows[peak - 1] + [who])
def dialogue():
    title('Now the whole dialogue.', 'Jetzt der ganze Dialog.')
    for e, d, w in PEAKS: L.append(['p', e, d, w])
    PEAKS.clear()
def story(n, de, text):
    title(f'The story. Part {n}.', f'Die Geschichte. Teil {de}.')
    for r in text.strip().split('\n'):
        w, e, d = [x.strip() for x in r.split('|')]; L.append(['p', e, d, w])

title('Hello, king. Five dialogues and one story.', 'Hallo, König. Fünf Dialoge und eine Geschichte.')

# ============ 1 ============
en('Set one: the weekend. Grammar: the perfect tense with to be, for movement and for staying.')
turn('F', '''Were you at home? | Warst du zu Hause?
Were you at home at the weekend? | Warst du am Wochenende zu Hause?''', 2)
turn('M', '''No, I was at the lake. | Nein, ich war am See.
No, I drove to the lake. | Nein, ich bin zum See gefahren.
No, I drove to the lake on Saturday. | Nein, ich bin am Samstag zum See gefahren.
No, I drove to the lake with my mate on Saturday. | Nein, ich bin am Samstag mit meinem Kumpel zum See gefahren.
I drove to the lake with my mate. | Ich bin mit meinem Kumpel zum See gefahren.
I drove to the lake. | Ich bin zum See gefahren.''', 4)
turn('F', '''Did you two stay there? | Seid ihr dort geblieben?
Did you two stay there for long? | Seid ihr lange dort geblieben?
How long did you two stay there? | Wie lange seid ihr dort geblieben?''', 3)
turn('M', '''We stayed there. | Wir sind dort geblieben.
We stayed there until Sunday. | Wir sind bis Sonntag dort geblieben.
We stayed there until Sunday because the weather was good. | Wir sind bis Sonntag dort geblieben, weil das Wetter gut war.
We stayed there because the weather was good. | Wir sind dort geblieben, weil das Wetter gut war.
We stayed because the weather was good. | Wir sind geblieben, weil das Wetter gut war.''', 3)
turn('F', '''What did you two do? | Was habt ihr gemacht?
What did you two do there? | Was habt ihr dort gemacht?
What did you two do there the whole time? | Was habt ihr dort die ganze Zeit gemacht?''', 3)
turn('M', '''We went for a walk. | Wir sind spazieren gegangen.
In the morning we went for a walk. | Am Morgen sind wir spazieren gegangen.
In the evening we cooked. | Am Abend haben wir gekocht.
In the evening we cooked outside. | Am Abend haben wir draußen gekocht.
In the morning we went for a walk, and in the evening we cooked outside. | Am Morgen sind wir spazieren gegangen, und am Abend haben wir draußen gekocht.
In the evening we cooked outside. | Am Abend haben wir draußen gekocht.''', 5)
turn('M', '''And you? Did you stay at home? | Und du? Bist du zu Hause geblieben?
And you? Did you stay at home the whole weekend? | Und du? Bist du das ganze Wochenende zu Hause geblieben?''', 2)
turn('F', '''Yes, I stayed at home. | Ja, ich bin zu Hause geblieben.
Yes, I stayed at home because I had visitors. | Ja, ich bin zu Hause geblieben, weil ich Besuch hatte.
Next weekend I am coming along. | Nächstes Wochenende komme ich mit.
Yes, I stayed at home, but next weekend I am coming along. | Ja, ich bin zu Hause geblieben, aber nächstes Wochenende komme ich mit.
Next weekend I am coming along. | Nächstes Wochenende komme ich mit.''', 4)
dialogue()
story('one', 'eins', '''
M | Jonas has four days off. | Jonas hat vier Tage frei.
M | On Friday he drove to the lake, because his uncle lives there. | Am Freitag ist er zum See gefahren, weil sein Onkel dort wohnt.
M | The house was old, and outside it was already dark. | Das Haus war alt, und draußen war es schon dunkel.
M | Uncle Karl? Are you at home? | Onkel Karl? Bist du zu Hause?
M | Nobody answered. But on the table there was a letter. | Niemand hat geantwortet. Aber auf dem Tisch war ein Brief.
M | Dear Jonas, stay in the house. Just don't go to the lake! | Lieber Jonas, bleib im Haus. Geh bloß nicht zum See!
M | So Jonas stayed in the house. For about five minutes. | Also ist Jonas im Haus geblieben. Etwa fünf Minuten lang.
M | Then he looked out of the window. | Dann hat er aus dem Fenster geschaut.
M | Down there on the lake there was a light. | Da unten auf dem See war ein Licht.
M | He went outside, and he went to the water. | Er ist nach draußen gegangen, und er ist zum Wasser gegangen.
M | The light was on a small boat. | Das Licht war auf einem kleinen Boot.
M | In the boat there was a dog. Only a dog. | Im Boot war ein Hund. Nur ein Hund.
M | The dog was very calm. I bet he often goes boating. | Der Hund war sehr ruhig. Er fährt bestimmt oft Boot.
M | Then somebody behind Jonas said: | Dann hat jemand hinter Jonas gesagt:
F | You did not stay in the house. | Du bist nicht im Haus geblieben.
''')

# ============ 2 ============
en('Set two: on the way. Grammar: separable verbs. In a main clause the prefix goes to the end. In a subordinate clause it stays on the verb.')
turn('F', '''Where are you? | Wo bist du?
Where are you right now? | Wo bist du gerade?''', 2)
turn('M', '''I am on the way. | Ich bin unterwegs.
I am already on the way. | Ich bin schon unterwegs.
I am already on the way to you. | Ich bin schon unterwegs zu dir.
I am bringing something along. | Ich bringe etwas mit.
I am bringing something to eat along. | Ich bringe etwas zu essen mit.
I am already on the way to you, and I am bringing something to eat along. | Ich bin schon unterwegs zu dir, und ich bringe etwas zu essen mit.
I am already on the way to you. | Ich bin schon unterwegs zu dir.''', 6)
turn('F', '''How long do you need? | Wie lange brauchst du?
How long do you still need? | Wie lange brauchst du noch?
About how long do you still need? | Wie lange brauchst du etwa noch?''', 3)
turn('M', '''About twenty minutes. | Etwa zwanzig Minuten.
I need about twenty minutes. | Ich brauche etwa zwanzig Minuten.
I still need about twenty minutes. | Ich brauche noch etwa zwanzig Minuten.
I took the bus. | Ich habe den Bus genommen.
I took the wrong bus. | Ich habe den falschen Bus genommen.
I still need about twenty minutes because I took the wrong bus. | Ich brauche noch etwa zwanzig Minuten, weil ich den falschen Bus genommen habe.
I took the wrong bus. | Ich habe den falschen Bus genommen.''', 6)
turn('F', '''Is that enough? | Reicht das?
Will the food be enough? | Reicht das Essen?
Will the food be enough for everyone? | Reicht das Essen für alle?''', 3)
turn('M', '''Of course that is enough. | Natürlich reicht das.
Of course that is enough for everyone. | Natürlich reicht das für alle.
Of course that is enough for everyone, but I have no bread. | Natürlich reicht das für alle, aber ich habe kein Brot.
Of course that is enough for everyone, but I have hardly any bread. | Natürlich reicht das für alle, aber ich habe kaum Brot.
I have hardly any bread. | Ich habe kaum Brot.''', 4)
turn('M', '''Can you fetch bread? | Kannst du Brot holen?
Can you quickly fetch bread? | Kannst du schnell Brot holen?
Can you quickly fetch bread before I arrive? | Kannst du schnell Brot holen, bevor ich ankomme?''', 3)
turn('F', '''Of course. I'll fetch bread. | Natürlich. Ich hole Brot.
Of course. I'll fetch bread and something to drink. | Natürlich. Ich hole Brot und etwas zu trinken.
Of course. I'll fetch bread and something to drink. See you in a moment! | Natürlich. Ich hole Brot und etwas zu trinken. Bis gleich!
I'll fetch bread. See you in a moment! | Ich hole Brot. Bis gleich!''', 3)
dialogue()
story('two', 'zwei', '''
M | Behind Jonas there was an old woman. | Hinter Jonas war eine alte Frau.
M | It was Mrs Vogel, his uncle's neighbour. | Das war Frau Vogel, die Nachbarin von seinem Onkel.
M | She had a coat, a big hat and hardly any time. | Sie hatte einen Mantel, einen großen Hut und kaum Zeit.
F | Your uncle took the boat. That was about three hours ago. | Dein Onkel hat das Boot genommen. Das war vor etwa drei Stunden.
F | He went to the island. Only the dog came back with the boat. | Er ist zur Insel gefahren. Nur der Hund ist mit dem Boot zurückgekommen.
M | The dog looked at the water and said nothing. | Der Hund hat auf das Wasser geschaut und nichts gesagt.
M | Have you rung him? | Haben Sie ihn angerufen?
F | Of course. But his mobile is in his kitchen. | Natürlich. Aber sein Handy ist in seiner Küche.
M | Jonas wanted to go to the island at once. | Jonas wollte sofort zur Insel fahren.
M | Will the petrol be enough? | Reicht das Benzin?
F | It is enough for the way there. For the way back, hardly. | Für die Hinfahrt reicht es. Für die Rückfahrt kaum.
M | Jonas fetched his jacket. The dog was already in the boat. | Jonas hat seine Jacke geholt. Der Hund war schon im Boot.
M | Then they were on the way. | Dann waren sie unterwegs.
M | On the island there was a light too. | Auf der Insel war auch ein Licht.
M | And suddenly it was gone. | Und plötzlich war es weg.
''')

# ============ 3 ============
en('Set three: an honest answer. Grammar: because and if start a subordinate clause, so in German the verb goes to the end.')
turn('F', '''How is it going? | Wie läuft es?
How is it going with your German? | Wie läuft es mit deinem Deutsch?''', 2)
turn('M', '''Honestly? It is going well. | Ehrlich? Es läuft gut.
Honestly? It is going better. | Ehrlich? Es läuft besser.
Honestly? It is somehow going better. | Ehrlich? Es läuft irgendwie besser.
Honestly? It is somehow going better than I thought. | Ehrlich? Es läuft irgendwie besser, als ich gedacht habe.
It is going better than I thought. | Es läuft besser, als ich gedacht habe.
It is going better. | Es läuft besser.''', 4)
turn('F', '''What is hard? | Was ist schwer?
What is actually hard? | Was ist eigentlich schwer?
What is actually hard for you? | Was ist eigentlich schwer für dich?''', 3)
turn('M', '''The verb is at the end. | Das Verb steht am Ende.
It is hard because the verb is at the end. | Es ist schwer, weil das Verb am Ende steht.
It is sometimes hard because the verb is at the end. | Es ist manchmal schwer, weil das Verb am Ende steht.
It is sometimes hard because the verb is at the end, but I can manage it. | Es ist manchmal schwer, weil das Verb am Ende steht, aber ich schaffe es.
It is sometimes hard, but I can manage it. | Es ist manchmal schwer, aber ich schaffe es.
I can manage it. | Ich schaffe es.''', 4)
turn('F', '''Is it necessary? | Ist es nötig?
Is it necessary to practise? | Ist es nötig, zu üben?
Is it necessary to practise every day? | Ist es nötig, jeden Tag zu üben?''', 3)
turn('M', '''Yes, it is necessary. | Ja, es ist nötig.
Yes, it is necessary if I want to speak. | Ja, es ist nötig, wenn ich sprechen will.
Yes, it is necessary if I want to speak well. | Ja, es ist nötig, wenn ich gut sprechen will.
Yes, it is necessary to practise every day if I want to speak well. | Ja, es ist nötig, jeden Tag zu üben, wenn ich gut sprechen will.
I practise every day because I want to speak well. | Ich übe jeden Tag, weil ich gut sprechen will.
I want to speak well. | Ich will gut sprechen.''', 4)
turn('M', '''Did you understand me? | Hast du mich verstanden?
Did you understand me just now? | Hast du mich eben verstanden?''', 2)
turn('F', '''The truth? I understood everything. | Die Wahrheit? Ich habe alles verstanden.
The truth? I understood almost everything. | Die Wahrheit? Ich habe fast alles verstanden.
The truth? I understood almost everything, and I am glad. | Die Wahrheit? Ich habe fast alles verstanden, und ich freue mich.
The truth? I understood almost everything, and I am glad for you. | Die Wahrheit? Ich habe fast alles verstanden, und ich freue mich für dich.
I am glad for you. | Ich freue mich für dich.
I am glad. | Ich freue mich.''', 4)
dialogue()
story('three', 'drei', '''
M | The boat was slow, and the lake was big. | Das Boot war langsam, und der See war groß.
M | Mrs Vogel was somehow too calm. | Frau Vogel war irgendwie zu ruhig.
M | Honestly, are you worried about my uncle? | Mal ehrlich, haben Sie Angst um meinen Onkel?
F | Actually, no. | Eigentlich nicht.
M | Why not? | Warum nicht?
F | The truth is: I cannot lie. That is why I am saying nothing now. | Die Wahrheit ist: Ich kann nicht lügen. Deshalb sage ich jetzt nichts.
M | The dog said nothing either. | Der Hund hat auch nichts gesagt.
M | Is it dangerous on the island? | Ist es auf der Insel gefährlich?
F | Only for the cake. Oh no! | Nur für den Kuchen. Oh nein!
M | Which cake? | Welcher Kuchen?
F | There is no cake. Forget the cake! | Es gibt keinen Kuchen. Vergiss den Kuchen!
M | Jonas understood nothing, but somehow he was hungry now. | Jonas hat nichts verstanden, aber irgendwie hatte er jetzt Hunger.
M | Will we make it to the island? | Schaffen wir es bis zur Insel?
M | Mrs Vogel looked up. The sky was black. | Frau Vogel hat nach oben geschaut. Der Himmel war schwarz.
F | We will make it if no wind comes. | Wir schaffen es, wenn kein Wind kommt.
M | The wind came. | Der Wind ist gekommen.
''')

# ============ 4 ============
en('Set four: the storm. Grammar: word order. After that is why, and after an if clause, the verb comes before the subject.')
turn('F', '''What is going on? | Was ist los?
What is going on down there? | Was ist da unten los?''', 2)
turn('M', '''The water is dangerous. | Das Wasser ist gefährlich.
The water is dangerous today. | Das Wasser ist heute gefährlich.
The water is too dangerous today. | Das Wasser ist heute zu gefährlich.
The water is too dangerous today because the wind is strong. | Das Wasser ist heute zu gefährlich, weil der Wind stark ist.
The water is too dangerous today. | Das Wasser ist heute zu gefährlich.
The water is too dangerous. | Das Wasser ist zu gefährlich.''', 4)
turn('F', '''Can we go swimming? | Können wir schwimmen gehen?
Can we go swimming anyway? | Können wir trotzdem schwimmen gehen?''', 2)
turn('M', '''Just don't go into the water! | Geh bloß nicht ins Wasser!
Just don't go into the water alone! | Geh bloß nicht allein ins Wasser!
I came out just now. | Ich bin eben herausgekommen.
I came out just now because it was dangerous. | Ich bin eben herausgekommen, weil es gefährlich war.
I came out just now because it was too dangerous. | Ich bin eben herausgekommen, weil es zu gefährlich war.
Just don't go into the water! I came out just now because it was too dangerous. | Geh bloß nicht ins Wasser! Ich bin eben herausgekommen, weil es zu gefährlich war.
Just don't go into the water! | Geh bloß nicht ins Wasser!''', 6)
turn('F', '''And where is your mate? | Und wo ist dein Kumpel?
And where has your mate gone? | Und wohin ist dein Kumpel gegangen?''', 2)
turn('M', '''He went up. | Er ist nach oben gegangen.
He went up to the car. | Er ist nach oben zum Auto gegangen.
He hates the wind. | Er hasst den Wind.
He hates the wind. That is why he went up to the car. | Er hasst den Wind. Deshalb ist er nach oben zum Auto gegangen.
That is why he went up to the car. | Deshalb ist er nach oben zum Auto gegangen.
That is why he went up. | Deshalb ist er nach oben gegangen.''', 4)
turn('M', '''What do we do now? | Was machen wir jetzt?
What do we do if it rains? | Was machen wir, wenn es regnet?''', 2)
turn('F', '''We drive home. | Wir fahren nach Hause.
If it rains, we drive home. | Wenn es regnet, fahren wir nach Hause.
There we have our peace and quiet. | Dort haben wir unsere Ruhe.
If it rains, we drive home. There we have our peace and quiet. | Wenn es regnet, fahren wir nach Hause. Dort haben wir unsere Ruhe.
If it rains, we drive home. | Wenn es regnet, fahren wir nach Hause.''', 4)
dialogue()
story('four', 'vier', '''
M | Suddenly the water was dangerous. | Plötzlich war das Wasser gefährlich.
M | First the wind took the lamp. | Zuerst hat der Wind die Lampe genommen.
M | Then it took Mrs Vogel's hat. | Dann hat er den Hut von Frau Vogel genommen.
F | I hate the wind! | Ich hasse den Wind!
M | Just don't stand up! | Stehen Sie bloß nicht auf!
M | Then they had no petrol left. | Dann hatten sie kein Benzin mehr.
M | Only the dog stayed calm. | Nur der Hund ist ruhig geblieben.
M | He looked at the water, and then he jumped out of the boat. | Er hat auf das Wasser geschaut, und dann ist er aus dem Boot gesprungen.
F | No! Stay here! | Nein! Bleib hier!
M | But the dog did not swim. He could stand. | Aber der Hund ist nicht geschwommen. Er konnte stehen.
M | The water was about thirty centimetres deep. | Das Wasser war etwa dreißig Zentimeter tief.
M | They were already at the island. | Sie waren schon an der Insel.
M | Jonas said nothing. Mrs Vogel said nothing. Then they went up. | Jonas hat nichts gesagt. Frau Vogel hat nichts gesagt. Dann sind sie nach oben gegangen.
M | The dog was faster. | Der Hund war schneller.
M | At the top there was an old house, and everything was dark. | Oben war ein altes Haus, und alles war dunkel.
M | Jonas opened the door, and somebody said: Now! | Jonas hat die Tür aufgemacht, und jemand hat gesagt: Jetzt!
''')

# ============ 5 ============
en('Set five: the party. Grammar: the dative case. The verb to belong takes the dative: to me, to us, to whom.')
turn('F', '''What are you all celebrating? | Was feiert ihr?
What are you all celebrating out here? | Was feiert ihr hier draußen?''', 2)
turn('M', '''Our team won. | Unser Team hat gewonnen.
Our team finally won. | Unser Team hat endlich gewonnen.
We are celebrating because our team won. | Wir feiern, weil unser Team gewonnen hat.
We are celebrating because our team finally won. | Wir feiern, weil unser Team endlich gewonnen hat.
Our team finally won. | Unser Team hat endlich gewonnen.''', 4)
turn('F', '''Congratulations! | Herzlichen Glückwunsch!
Congratulations! Was it hard? | Herzlichen Glückwunsch! War es schwer?
Congratulations! Was the game hard? | Herzlichen Glückwunsch! War das Spiel schwer?''', 3)
turn('M', '''We were lucky. | Wir haben Glück gehabt.
We were very lucky. | Wir haben viel Glück gehabt.
We played badly. | Wir haben schlecht gespielt.
Honestly? We played badly. | Ehrlich? Wir haben schlecht gespielt.
Honestly? We played badly, but we were very lucky. | Ehrlich? Wir haben schlecht gespielt, aber wir haben viel Glück gehabt.
We were very lucky. | Wir haben viel Glück gehabt.''', 5)
turn('F', '''Who does the cake belong to? | Wem gehört der Kuchen?
Who does the big cake belong to? | Wem gehört der große Kuchen?''', 2)
turn('M', '''It belongs to me. | Er gehört mir.
It belongs to us. | Er gehört uns.
It belongs to us, but you may eat some of it. | Er gehört uns, aber du darfst davon essen.
It belongs to us, but of course you may eat some of it. | Er gehört uns, aber du darfst natürlich davon essen.
Of course you may eat some of it. | Du darfst natürlich davon essen.
You may eat some of it. | Du darfst davon essen.''', 4)
turn('M', '''Are you glad? | Freust du dich?
Are you glad that you came? | Freust du dich, dass du gekommen bist?''', 2)
turn('F', '''Yes, I am glad. | Ja, ich freue mich.
Yes, I am glad that I came. | Ja, ich freue mich, dass ich gekommen bin.
Yes, I am glad that I did not stay at home. | Ja, ich freue mich, dass ich nicht zu Hause geblieben bin.
I did not stay at home. | Ich bin nicht zu Hause geblieben.''', 3)
dialogue()
story('five', 'fünf', '''
M | Suddenly there was light. | Plötzlich war da Licht.
F | Congratulations! | Herzlichen Glückwunsch!
M | Uncle Karl was there, and Jonas's friends were there too. | Onkel Karl war da, und die Freunde von Jonas waren auch da.
M | It was Jonas's birthday, but he did not think of it. | Jonas hatte Geburtstag, aber er hat nicht daran gedacht.
M | You did not stay in the house, Uncle Karl said. | Du bist nicht im Haus geblieben, hat Onkel Karl gesagt.
M | Jonas asked: Why didn't you ring? | Jonas hat gefragt: Warum hast du nicht angerufen?
M | I wanted to. But my mobile is in the kitchen. | Das wollte ich. Aber mein Handy ist in der Küche.
M | Then they wanted to eat the cake, but there was hardly any of it left. | Dann wollten sie den Kuchen essen, aber es war kaum noch etwas davon da.
M | The dog looked at the wall. | Der Hund hat an die Wand geschaut.
M | Who does this dog actually belong to? | Wem gehört eigentlich dieser Hund?
F | He belongs to me. And honestly, today he won. | Er gehört mir. Und ganz ehrlich, heute hat er gewonnen.
M | They stayed until the morning, and they celebrated. | Sie sind bis zum Morgen geblieben, und sie haben gefeiert.
M | Then Jonas got a small key from Uncle Karl. | Dann hat Jonas von Onkel Karl einen kleinen Schlüssel bekommen.
M | What is it for? | Wofür ist der?
M | Uncle Karl looked at the lake. That is another story. | Onkel Karl hat auf den See geschaut. Das ist eine andere Geschichte.
''')
L.append(['p1t', 'Now everything again, in German only.', 'Jetzt alles noch einmal, nur auf Deutsch.', 'M'])

# ---------------- checks ----------------
de = [x[2] for x in L if x[0] != 'en']; words = lambda t: re.findall(r"[^\W\d_]+", t.lower())
assert not any(re.search(r'\d', d) for d in de), 'digits'
cue = collections.defaultdict(set)
for x in L:
    if x[0] != 'en': cue[x[1]].add(x[2])
for k, v in cue.items():
    if len(v) > 1: print('ONE CUE, TWO ANSWERS', k, v)
c = collections.Counter(w for d in de for w in words(d))
T = 'geblieben gegangen gefahren natürlich davon genommen gehabt etwa kaum irgendwie ehrlich unten bloß eben nötig geschaut gefährlich gewonnen see kumpel gleich gedacht deshalb wahrheit ruhe eigentlich feiern plötzlich unterwegs draußen endlich schlecht freue gehört holen reicht schaffe hasst team'.split()
print({t: c[t] for t in T})
g, e = sum(len(words(d)) for d in de), sum(len(x[1].split()) for x in L)
print(len(L), 'lines;', g, 'German words,', e, 'English;', len(c), 'different; estimate', round((2 * g + e) * .0062, 1), 'min')
print('once only:', ' '.join(w for w, n in c.items() if n == 1))
if len(sys.argv) > 1:
    json.dump({'type': 'lesson', 'lang': 'de', 'voices_de': {'F': 'de_DE-kerstin-low', 'M': 'de_DE-kerstin-low'}, 'music': 'v5',
      'slug': 'leiter-19-licht-am-see-frau', 'replaces': 'bonus-leiter-19-licht-am-see.mp3', 'title': 'Ladder 19 · Deutsch · Das Licht am See (5 dialogues + a story)',
      'summary': 'The first German ladder. Five dialogues built as pyramids (the weekend, on the way, an honest answer, the storm, the party). After each one: the whole dialogue, then the next part of a story, The Light on the Lake. English → German, then everything again in German only. Built on your most missed cards: ist geblieben, ist gegangen, ist gefahren, hat genommen, gefährlich, natürlich, davon. Free voices.',
      'lines': L}, open(sys.argv[1], 'w'), indent=0, ensure_ascii=False)
